# VisualInference/MOSS-Image-SFT-Turbo-MLX

## Resumen

MOSS-Image-SFT-Turbo-MLX es un adaptador LoRA de destilación para acelerar la inferencia del modelo de generación de imágenes OpenMOSS-Team/MOSS-Image-SFT sobre Apple Silicon mediante MLX. Lo desarrolla el usuario VisualInference (autor del paquete moss-image-mlx) y reduce el coste de muestreo de 100 pasadas de red a 15, manteniendo una fidelidad alta respecto a la imagen que produce el modelo completo con la misma semilla. En una M4 Pro con el tier de 8 bits, esto supone pasar de unos 12 minutos y 23 segundos a 1 minuto y 59 segundos por imagen de aproximadamente 1 MP, es decir, una aceleración de 6,2 veces.

El repositorio contiene únicamente el LoRA entrenado (rango 64 sobre el transformer SFT, 252 proyecciones, fp32, 595 MB); el paquete de código descarga automáticamente el tier de 8 bits del modelo base, este LoRA y un LoRA de eliminación de bandas. La relevancia actual está en que permite ejecutar un modelo de difusión de texto a imagen de calidad en hardware de consumo Apple, sin GPU dedicada, con un coste de entrenamiento declarado de unos 37 dólares en A100 alquiladas.

El modelo base es de tipo text-to-image, soporta inglés y chino, y se distribuye bajo licencia Apache 2.0. No se trata de un modelo autónomo: requiere el checkpoint MOSS-Image-SFT y la librería mlx para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre transformer de difusion MOSS-Image-SFT; muestreo hibrido con DPM-Solver++(2M) |
| Parametros totales | no disponible (el adaptador ocupa 595 MB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, sin contexto de texto medido) |
| Tipos de cuantizacion | tier 8 bits (por defecto en Macs con 24 GB o mas); tier compact; bf16; el LoRA se guarda en fp32 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors via libreria MLX (adaptador LoRA); el repo pesa 0,6 GB |
| Resolucion de entrenamiento | ~1 MP en 9 relaciones de aspecto (de 768x1360 a 1360x768) |
| Pasadas de red | 15 (frente a 100 del modelo completo) |
| Memoria pico | 9,4 GB (8 bits, M4 Pro) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre 252 proyecciones del transformer del modelo base MOSS-Image-SFT. El esquema de muestreo combina tres fases: una LoRA pequena fija la composicion en 5 pasos sin CFG; el modelo completo ejecuta un unico paso con CFG en la tercera posicion (donde se forman las formas de las letras grandes); y finalmente el modelo completo dibuja el detalle fino en 4 pasos de DPM-Solver++(2M) sin pasos destilados. En cada pasada se aplica el LoRA de eliminacion de bandas de nynxz con escala 1,5, tambien presente en los datos de entrenamiento.

El entrenamiento se realizo sobre las propias trayectorias de muestreo del modelo completo, con unos 2.000 prompts en ingles y chino (texto, layouts, personas, productos, lugares y materiales). Cuando la LoRA se desviaba de una trayectoria guardada, se reejecutaba el modelo completo desde ese punto y se entrenaba sobre el resultado; forzar el retorno directo a la trayectoria producia dobles exposiciones. El autor descarta la destilacion DMD paso a paso porque, segun sus pruebas, convierte texturas naturales en patrones repetitivos. El coste total de entrenamiento fue de aproximadamente 37 dolares en A100 alquiladas.

## Capacidades

- Generacion de imagenes texto a imagen de aproximadamente 1 MP en 9 relaciones de aspecto.
- Renderizado de texto legible en ingles dentro de la imagen (OCR del 94,7% en 4 prompts) y soporte de texto en chino en los prompts.
- Composicion guiada por prompts complejos (escenas, productos, retratos, materiales, carteles).
- Muestreo rapido en 15 pasadas de red, con la misma semantica de semilla que el modelo completo.
- Generacion por lotes: multiples semillas en una sola carga del modelo (`--seeds`) y multiples prompts desde fichero JSONL (`--batch`).
- Control de tamano mediante `--width` y `--height`.
- Integracion con el ecosistema MLX para Apple Silicon.

## Casos de uso

- Prototipado rapido de conceptos visuales en un Mac: iterar sobre prompts y semillas en minutos en lugar de decenas de minutos, lo que permite explorar variantes de diseno en una sesion de trabajo.
- Generacion de carteles y rotulos con texto: el modelo conserva la legibilidad de letras grandes gracias al paso con CFG en la tercera posicion; util para mockups de senaletica o portadas.
- Creacion de material grafico para blogs y documentacion tecnica: imagenes de ~1 MP en relaciones de aspecto horizontales y verticales listas para incrustar.
- Generacion por lotes de ilustraciones para catalogos: el modo `--batch` procesa muchos prompts con una sola carga del modelo, adecuado para previsualizaciones de producto.
- Experimentacion en investigacion de difusion: el repositorio incluye cuaderno de laboratorio y metricas reproducibles, util para estudiar destilacion few-step y sus fallos.
- Demos y aplicaciones locales en macOS: al no requerir GPU dedicada, permite integrar generacion de imagenes en herramientas de escritorio para Apple Silicon.
- Generacion bilingue de imagenes para mercados angloparlantes y sinoparlantes, con prompts en ingles o chino.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 32 prompts no vistos en entrenamiento, semilla 101, en una M4 Pro con el tier de 8 bits:

| Metrica | Turbo (15 pasadas) | Modelo completo, 50 pasos |
|---|---|---|
| Pasadas de red | 15 | 100 |
| Tiempo por imagen ~1 MP | ~119 s | ~743 s |
| Diferencia media de pixel (escala 0-1) | 0,090 | 0 |
| Repeticion de texturas (relativa) | -0,006 (sin repeticion extra) | 0 |
| Detalle fino (energia de alta frecuencia) | -0,004 | 0 |
| Brillo relativo | +0,011 | 0 |
| Texto en ingles leido por OCR (n=4) | 94,7% | 93,4% |

Memoria pico de 9,4 GB frente a 9,3 GB del modelo completo. No se han publicado resultados en benchmarks estandar (MMLU, FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- Hardware: Mac con Apple Silicon; el autor midio todo en una M4 Pro.
- VRAM (memoria unificada) estimada: 9,4 GB de pico con el tier de 8 bits, por lo que se recomienda un Mac con 24 GB o mas.
- El tier compact y el bf16 no se han probado con `--turbo` segun el autor.
- Despliegue: paquete `moss-image-mlx` (version 0.2.0 o superior) mediante el comando `moss-mlx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato MLX.
- Latencia medida: ~119 s por imagen de ~1 MP en M4 Pro con 8 bits; el modelo completo tarda ~743 s.
- Almacenamiento: el repo del adaptador ocupa 0,6 GB; el paquete descarga ademas el tier de 8 bits y el LoRA de eliminacion de bandas.

## Comparativa con modelos similares

| Modelo | Tipo | Pasadas | Tiempo por imagen (M4 Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT-Turbo-MLX | LoRA de aceleracion | 15 | ~119 s | Apache 2.0 | Hugging Face, via moss-image-mlx |
| MOSS-Image-SFT (completo) | Modelo base text-to-image | 100 | ~743 s | no disponible en la informacion | Hugging Face (OpenMOSS-Team) |
| MOSS-Image-SFT-MLX-8bit | Tier cuantizado del base | 100 | no disponible | no disponible en la informacion | Hugging Face (VisualInference) |
| MOSS-Image-SFT-MLX-compact | Tier compacto del base | 100 | no disponible | no disponible en la informacion | Hugging Face (VisualInference) |

No se dispone de datos de otros modelos de difusion few-step comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El texto pequeno y denso presenta algo mas de errores que el modelo completo: OCR del 95,7% frente al 97,0% en 8 prompts.
- Los patrones regulares (sombras de vallas, filas de maquinas) pueden salir irregulares.
- La composicion suele coincidir con la del modelo completo para la misma semilla, pero no siempre.
- Sin probar: tamanos fuera de ~1 MP y de las 9 relaciones de aspecto entrenadas, los tiers compact y bf16 con `--turbo`, y el checkpoint Base (la CLI rechaza `--transform`).
- En modo turbo se ignoran `--steps` y `--shift`.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA sin conversion.
- Riesgo de alucinacion visual y de texto mal renderizado en prompts complejos, comun en modelos de difusion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el LoRA de terceros (nynxz) deben verificarse por separado.
- El adaptador depende de una revision fijada del modelo base y del paquete; cambios de version pueden romper la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/VisualInference/MOSS-Image-SFT-Turbo-MLX
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Tier 8 bits: https://huggingface.co/VisualInference/MOSS-Image-SFT-MLX-8bit
- Tier compacto: https://huggingface.co/VisualInference/MOSS-Image-SFT-MLX-compact
- LoRA de eliminacion de bandas: https://huggingface.co/nynxz/MOSS-Image
- Codigo: https://github.com/felix-ab/moss-image-mlx
- Write-up tecnico: https://github.com/felix-ab/moss-image-mlx/blob/main/research/turbo/docs/technical-writeup.md
- Definicion de metricas: https://github.com/felix-ab/moss-image-mlx/blob/main/research/turbo/docs/how-the-numbers-work.md
- Cuaderno de laboratorio: https://github.com/felix-ab/moss-image-mlx/tree/main/research/turbo
