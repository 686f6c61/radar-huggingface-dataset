# VisualInference/MOSS-Image-SFT-Turbo-MLX

## Resumen

MOSS-Image-SFT-Turbo-MLX es un LoRA de destilación para acelerar la inferencia de MOSS-Image-SFT (OpenMOSS-Team) sobre Apple Silicon mediante MLX. Lo publica el usuario VisualInference dentro del ecosistema de la herramienta `moss-image-mlx` de felix-ab, y se distribuye como adaptador LoRA (rango 64, 252 proyecciones, fp32, 595 MB) que se aplica sobre el transformer SFT del modelo base. Su función es reducir drásticamente el coste de muestreo: 15 pasadas de red frente a 100 del modelo completo, lo que en un M4 Pro equivale a unos 119 segundos por imagen de ~1 MP frente a ~743 segundos (factor de 6,2×).

La relevancia es práctica: permite generar imágenes con el modelo MOSS-Image en portátiles y equipos de escritorio con chip Apple Silicon dentro de una ventana de tiempo razonable, manteniendo una alta fidelidad respecto a la imagen que produce el modelo completo con la misma semilla (diferencia media de píxel de 0,090 en escala 0–1) y sin degradar de forma apreciable el detalle fino ni la coherencia de texturas. El objetivo declarado del autor es evitar la distorsión de texturas típica de destilaciones agresivas tipo DMD, aprendiendo a seguir la trayectoria de muestreo del modelo base en lugar de reemplazarla por completo.

El repositorio contiene exclusivamente los pesos del adaptador (0,6 GB) para la librería `diffusion-single-file`; la instalación del paquete `moss-image-mlx` (≥ 0.2.0) descarga además el tier 8-bit del modelo base y el LoRA de eliminación de bandas de nynxz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64, 252 proyecciones) sobre transformer de difusión MOSS-Image-SFT |
| Parametros totales | No disponible (LoRA de 595 MB en fp32; el base no declara parámetros en la información) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generación de imagen, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | No disponible para el LoRA (fp32); el paquete usa por defecto el tier 8-bit del base |
| Idiomas soportados | Inglés y chino (prompts de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivo único de difusión (single-file LoRA en fp32); modelo base en MLX/8-bit, compact y bf16 |
| Pipeline | text-to-image |
| Resolución de entrenamiento | ~1 MP en 9 proporciones (de 768×1360 a 1024×1024 y 1360×768) |
| Pasadas de red | 15 (frente a 100 del base con 50 pasos) |
| Pico de memoria | 9,4 GB en M4 Pro con tier 8-bit |

## Arquitectura y entrenamiento

El adaptador no sustituye al modelo base, sino que interviene en las primeras fases del muestreo. La estrategia se divide en tres bloques: un LoRA de rango 64 fija la composición en 5 pasos sin CFG; el modelo completo ejecuta un único paso con CFG (concretamente en la tercera posición de la secuencia, donde se forman las formas de las letras grandes); y finalmente el modelo completo pinta el detalle fino en 4 pasos de DPM-Solver++(2M), sin pasos destilados. En todas las pasadas se aplica el LoRA de eliminación de bandas de nynxz a fuerza 1,5, también durante la generación de los datos de entrenamiento.

El entrenamiento se hizo sobre las propias trayectorias de muestreo del modelo completo para aproximadamente 2.000 prompts en inglés y chino (texto, layouts, personas, productos, lugares, materiales). Cuando el LoRA se desviaba de una trayectoria guardada, se volvía a ejecutar el modelo base desde esa posición y se entrenaba o sobre su resultado; corregir directamente hacia la trayectoria guardada producía doble exposición. El autor descarta la destilación DMD paso a paso porque, a más pasos DMD en mitad del proceso, las texturas naturales se convertían en patrones repetitivos. El coste de entrenamiento fue de unos 37 dólares en A100 alquiladas. El resultado se midió sobre 32 prompts fuera del conjunto de entrenamiento con semilla 101 y relación de aspecto propia.

## Capacidades

- Generación de imágenes texto-a-imagen de alta fidelidad a ~1 MP con fidelidad muy alta respecto al modelo base de 50 pasos.
- Fidelidad de texto renderizado en imagen: OCR del 94,7 % en inglés (n=4) frente al 93,4 % del modelo completo.
- Soporte de prompts en inglés y chino, incluidos textos multilingües dentro de la imagen (carteles, envoltorios, portadas).
- Soporte de 9 proporciones de aspecto en el rango 768×1360 a 1360×768, configurable con `--width` y `--height`.
- Muestreo multi-semilla (`--seeds 1,2,3`) y procesado por lotes (`--batch jobs.jsonl`).
- No es un modelo de lenguaje: no soporta tool calling, no genera código ni matemáticas, no tiene modo de razonamiento ni visión.
- Integración con el ecosistema MLX de Apple, con soporte de pesos locales mediante `--turbo-weights FILE`.

## Casos de uso

- **Prototipado rápido en portátiles Apple Silicon.** Un desarrollador puede generar bocetos de ~1 MP en unos 2 minutos por imagen en un M4 Pro, suficiente para iterar prompts y comparar composiciones sin recurrir a la nube ni a GPUs dedicadas.
- **Generación de ilustraciones con texto legible.** Gracias al 94,7 % de acierto OCR en inglés, resulta adecuado para portadas, carteles luminosos, envoltorios o infografías con titulares, como el ejemplo del propio autor (`A highway LED sign at sunset that reads "HELLO MLX"`).
- **Producción de variantes a escala sobre un Mac.** Con `--batch jobs.jsonl` y `--seeds` se pueden renderizar decenas de prompts con una sola carga de modelo, útil para catálogos de producto o fondos de sitios web generados por lotes.
- **Investigación en destilación de modelos de difusión.** El paquete incluye reproducibilidad bit a bit respecto a las imágenes del informe técnico, lo que sirve como banco de pruebas para estudiar destilación por trayectoria frente a DMD.
- **Generación de material visual multilingüe.** Los prompts en chino e inglés permiten crear envoltorios de té, cartelería o material de marketing para mercados asiáticos sin cambiar de herramienta.
- **Integración en pipelines CI/CD de validación de prompts.** Se puede ejecutar en un runner macOS con Apple Silicon para comprobar que un conjunto de prompts no regresa en calidad (texto, texturas, brillo) tras cambios de configuración.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 32 prompts fuera del conjunto de entrenamiento, semilla 101, en M4 Pro con tier 8-bit:

| Métrica | `--turbo` | Modelo completo, 50 pasos |
|---|---|---|
| Pasadas de red | 15 | 100 |
| Tiempo por imagen ~1 MP (M4 Pro, 8-bit) | ~119 s | ~743 s |
| Diferencia media de píxel (escala 0–1) | 0,090 | 0 |
| Puntuación de textura repetida (relativa, n=8) | −0,006 (sin repetición extra) | 0 |
| Detalle fino (energía de alta frecuencia, relativa) | −0,004 | 0 |
| Brillo (relativo) | +0,011 | 0 |
| OCR correcto en inglés (n=4) | 94,7 % | 93,4 % |
| OCR en texto pequeño y denso (n=8) | 95,7 % | 97,0 % |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/pico de memoria:** 9,4 GB en M4 Pro con tier 8-bit (9,3 GB para el modelo completo). Se requiere hardware Apple Silicon (MLX); no funciona en GPU NVIDIA ni CPU x86.
- **GPU recomendadas:** Apple Silicon con ≥ 24 GB para el tier 8-bit por defecto; tiers compact y bf16 disponibles para configuraciones menores, aunque el autor declara no haberlos probado con `--turbo`.
- **Cabe en consumer GPU:** sí, en Mac con chip Apple Silicon de ≥ 24 GB de memoria unificada; las cifras de 2 minutos por imagen corresponden a M4 Pro.
- **Opciones de despliegue:** paquete `moss-image-mlx` (≥ 0.2.0) con la CLI `moss-mlx` y la bandera `--turbo`; no se soporta vLLM, llama.cpp, Ollama ni TGI porque es un modelo de difusión con backend MLX.
- **Latencia y throughput estimados:** ~119 s por imagen de ~1 MP en M4 Pro con tier 8-bit; ~743 s con el modelo completo a 50 pasos. El coste por pasada de red es el mismo en ambos casos.

## Comparativa con modelos similares

| Modelo | Tipo | Pasadas | Tiempo/imagen (~1 MP, M4 Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT-Turbo-MLX (esta ficha) | LoRA destilado sobre MOSS-Image-SFT | 15 | ~119 s | Apache 2.0 | Hugging Face |
| MOSS-Image-SFT (OpenMOSS-Team) | Modelo base de difusión | 100 | ~743 s | No disponible en la información | Hugging Face |
| MOSS-Image-SFT-MLX-8bit | Tier cuantizado 8-bit del base | 100 (no probado con turbo) | No disponible | No disponible en la información | Hugging Face |
| MOSS-Image-SFT-MLX-compact | Tier compacto del base | 100 (no probado con turbo) | No disponible | No disponible en la información | Hugging Face |

No se han identificado en la información proporcionada alternativas de modelos de texto-a-imagen de otros fabricantes con métricas comparables.

## Limitaciones y advertencias

- **Texto pequeño y denso:** el OCR cae al 95,7 % frente al 97,0 % del modelo completo (n=8), por lo que para infografías densas conviene validar o recurrir al modelo base.
- **Patrones regulares:** sombras de valla metálica o hileras de máquinas pueden salir irregulares; el autor lo señala como un fallo conocido.
- **Composiciones:** suelen coincidir con el modelo completo para la misma semilla, pero no siempre.
- **Sin probar:** resoluciones fuera de ~1 MP, proporciones de aspecto diferentes de las 9 entrenadas, los tiers compact y bf16 con `--turbo`, y el checkpoint Base.
- **Parámetros ignorados:** en modo turbo, `--steps` y `--shift` se ignoran; la calidad no puede ajustarse por número de pasos.
- **Plataforma:** dependiente exclusivamente de Apple Silicon y de la librería MLX; sin soporte de CUDA ni de despliegue estándar de difusión en servidores Linux.
- **Licencia:** Apache 2.0 permite uso comercial, pero el modelo base del que depende tiene su propia licencia, que no se detalla en la información disponible y debe verificarse antes de producción.
- **Riesgo de sesgo y alucinación:** no disponible en la información proporcionada; al ser un modelo de difusión, la "alucinación" se manifiesta como errores de texto o texturas repetidas.
- **Estado del repositorio:** 0 descargas y 2 likes en el momento de la consulta; el mantenedor es un usuario individual, no un laboratorio corporativo, lo que implica riesgo de discontinuidad de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/VisualInference/MOSS-Image-SFT-Turbo-MLX
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repositorio de código `moss-image-mlx`: https://github.com/felix-ab/moss-image-mlx
- Informe técnico: https://github.com/felix-ab/moss-image-mlx/blob/main/research/turbo/docs/technical-writeup.md
- Documentación de las métricas: https://github.com/felix-ab/moss-image-mlx/blob/main/research/turbo/docs/how-the-numbers-work.md
- Cuaderno de laboratorio de investigación: https://github.com/felix-ab/moss-image-mlx/tree/main/research/turbo
- Tier 8-bit: https://huggingface.co/VisualInference/MOSS-Image-SFT-MLX-8bit
- Tier compact: https://huggingface.co/VisualInference/MOSS-Image-SFT-MLX-compact
- LoRA de eliminación de bandas (nynxz): https://huggingface.co/nynxz/MOSS-Image
