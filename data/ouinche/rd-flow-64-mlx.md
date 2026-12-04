# Ouinche/rd-flow-64-mlx

## Resumen

RD Flow 64 es un modelo de generación de imágenes texto-a-imagen especializado en pixel art de 64×64 píxeles, desarrollado originalmente por Astropulse / Retro Diffusion. Este repositorio concreto es un port no oficial a MLX (el framework de Apple para silicio propio) realizado por el usuario Ouinche, que reproduce la arquitectura y los pesos del modelo original para ejecutarlo de forma nativa en Macs con chip Apple Silicon. El modelo genera sprites donde cada píxel es un color exacto de paleta o transparente, lo que lo hace adecuado para assets de videojuegos.

Arquitectónicamente es un transformer DiT (Diffusion Transformer) de 271 millones de parámetros entrenado con flow matching, condicionado por las 27 primeras capas de Qwen3-VL-4B-Instruct como codificador de texto. El resultado son imágenes RGBA de 64×64 que se pueden reescalar con NEAREST a 512×512 sin pérdida de nitidez, manteniendo la estética pixel art intacta.

Su relevancia actual reside en dos factores: por un lado, demuestra que es viable portar pipelines de difusión a MLX con paridad casi exacta respecto a PyTorch (93%+ de píxeles idénticos); por otro, ofrece una alternativa ligera (3,9 GB de repo) para generar assets pixel art en hardware de consumo Apple sin depender de GPUs dedicadas. La licencia es restrictiva: uso no comercial de los pesos, aunque las imágenes generadas sí pueden usarse comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching |
| Parametros totales | 271M (DiT) + codificador de texto Qwen3-VL-4B truncado a 27 capas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionado por captions de 90-240 palabras) |
| Tipos de cuantizacion | DiT en fp16 o bf16; text encoder pre-cuantizado q8 (group 64) |
| Idiomas soportados | no disponible (captions en inglés segun los ejemplos) |
| Licencia | rd-flow-64-model-license (uso no comercial de pesos; outputs comerciales permitidos) |
| Formato de pesos | safetensors (DiT fp16 + text encoder q8) |
| Resolucion de salida | 64×64 RGBA (upscale NEAREST a 512×512) |
| Framework | MLX (Apple Silicon) |
| Tamano del repo | 3,9 GB |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de 271M de parámetros entrenado con flow matching, una formulación de difusión continua que aprende un campo de velocidad entre ruido y datos en lugar de predecir ruido directamente. La salida es una imagen de 64×64 en RGBA donde cada píxel se restringe a una paleta exacta o a transparencia, lo que fuerza al modelo a producir sprites limpios y sin gradientes. El condicionamiento textual proviene de las 27 primeras capas de Qwen3-VL-4B-Instruct, que actúa como "prompt reader"; el port incluye ese recorte ya pre-cuantizado a q8 para reducir el uso de memoria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicable en un modelo de difusión de este tipo). La innovación técnica destacable de este repositorio es el port a MLX: el código (`rdflow_mlx.py`, `rdflow_palette.py`, bajo licencia MIT) implementa el pipeline completo con paridad verificada frente a PyTorch (misma semilla y ruido, bf16): silueta idéntica (IoU de alpha 1.000), 93%+ de píxeles exactos y el resto con diferencias atribuibles al redondeo bf16/q8. El autor señala que el modelo original desborda fp16 en algunos backends (MPS), pero en MLX/Metal la variante fp16 funciona correctamente, aunque bf16 sigue siendo la precisión de referencia.

## Capacidades

- Generación texto-a-imagen de pixel art a 64×64 con canal alfa (sprites con fondo transparente).
- Restricción estricta a paleta: cada píxel es un color exacto o transparente, sin colores intermedios ni antialiasing.
- Condicionamiento por captions largos y descriptivos (90-240 palabras según `PROMPTING.md` upstream).
- Generación de sprites completos con margen transparente, aptos para integración directa en motores de juego.
- Control por semilla, número de pasos de flow (por defecto 16) y guidance scale (por defecto 4.0).
- Uso mediante API Python (`rdflow_mlx.RDFlow64`) o CLI (`python rdflow_mlx.py <repo> "<caption>" out.png`).
- No soporta tool calling, agentes, visión de entrada, audio ni razonamiento multi-paso: es exclusivamente un generador de imágenes.
- Capacidades multilingües no documentadas; los ejemplos y el prompt reader sugieren inglés como idioma principal.

## Casos de uso

- Generación de assets para videojuegos indie: el modelo produce sprites de 64×64 con transparencia y paleta exacta, listos para importar en motores 2D (Godot, Unity, GameMaker) sin post-procesado de recorte ni limpieza de bordes.
- Prototipado rápido de personajes y objetos: con captions descriptivos de 90-240 palabras se obtienen bocetos pixel art en 7-8 segundos por imagen en un M1, lo que permite iterar decenas de variantes en una sesión de diseño.
- Creación de iconos y objetos de inventario: la restricción a paleta y el fondo transparente lo hacen idóneo para pociones, espadas, monedas y demás ítems que deben verse nítidos a cualquier escala tras upscale NEAREST.
- Desarrollo en Mac sin GPU dedicada: al ser un port MLX, se ejecuta en Apple Silicon con memoria unificada (16 GB probados), lo que permite a desarrolladores sin acceso a CUDA generar assets localmente y sin coste de API.
- Docencia y experimentación con flow matching: el repo incluye código MIT legible (`rdflow_mlx.py`) y pesos de 271M, un tamaño manejable para estudiar pipelines de difusión en un portátil.
- Integración en pipelines de contenido procedural: al ser determinista por semilla y rápido, se puede invocar desde scripts para generar lotes de sprites parametrizados (variantes de color, orientación, tipo de objeto) en la fase de build de un juego.
- Investigación sobre ports entre frameworks: sirve como referencia de paridad MLX vs PyTorch (93%+ píxeles exactos) para validar metodologías de portado de modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, FID, CLIP score u otras métricas no aparecen en la model card). Los únicos datos cuantitativos publicados son de latencia y paridad:

| Metrica | FP16 DiT + q8 reader | BF16 DiT + q8 reader (default) |
|---|---|---|
| Tiempo de carga | 9,2 s | 6,3 s |
| Tiempo por imagen (16 pasos, guidance 4.0) | 7,2-7,8 s | 7,1-7,4 s |
| Hardware de medida | Apple M1, 16 GB memoria unificada | Apple M1, 16 GB memoria unificada |
| Paridad vs PyTorch upstream (bf16, misma semilla) | no aplica | IoU alpha 1.000, 93%+ píxeles exactos |

## Requisitos de hardware

- Memoria: el repo completo ocupa 3,9 GB; en la práctica cabe holgadamente en 16 GB de memoria unificada (configuración probada por el autor en un M1).
- GPU recomendadas: cualquier Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX; no requiere GPU dedicada.
- GPU NVIDIA/AMD: no soportadas por este port (es específico de MLX); para esas plataformas habría que usar el repo upstream en PyTorch.
- Cabe en consumer hardware: sí, en Macs con 16 GB o más; no se han publicado requisitos para otros equipos.
- Opciones de despliegue: MLX (API Python o CLI incluida); no hay integración con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusión de este tipo).
- Latencia y throughput: ~7-8 s por imagen de 64×64 a 16 pasos en M1 16 GB; el throughput escala con el chip (no hay datos publicados para M2/M3/M4).

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RD Flow 64 (este port MLX) | 271M DiT + Qwen3-VL-4B (27 capas) | 64×64 RGBA | captions 90-240 palabras | no comercial (pesos); outputs comerciales | Hugging Face, MLX |
| RD Flow 64 upstream (PyTorch) | 271M DiT + Qwen3-VL-4B (27 capas) | 64×64 RGBA | captions 90-240 palabras | no comercial (pesos); outputs comerciales | Hugging Face, PyTorch |
| Stable Diffusion (SD 1.5 / SDXL) | 860M / 2.6B | 512×512 / 1024×1024 | CLIP text encoder | CreativeML / OpenRAIL | amplia, múltiples frameworks |
| Pixel art con LoRA sobre SD | variable | variable | CLIP | depende del base | comunidad |

Frente a Stable Diffusion y sus derivados, RD Flow 64 sacrifica resolución y versatilidad general a cambio de una salida nativa en pixel art con paleta exacta y transparencia, sin necesidad de LoRAs específicos ni post-procesado. Frente al upstream en PyTorch, este port ofrece la misma arquitectura y pesos con ejecución nativa en Apple Silicon y paridad verificada, pero queda restringido al ecosistema MLX.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos son de uso no comercial; solo las imágenes generadas pueden usarse comercialmente. Además, los outputs no pueden emplearse para entrenar otros modelos.
- Resolución fija de 64×64: no genera imágenes mayores de forma nativa; el upscale es NEAREST y no añade detalle.
- Especialización estrecha: solo pixel art; no sirve para fotografía, ilustración realista ni otros estilos.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir sprites con anatomía incoherente, objetos incompletos o colores fuera de la paleta esperada si el caption es ambiguo.
- Dependencia del idioma: los ejemplos y la guía de prompting están en inglés; el rendimiento con captions en castellano no está documentado.
- Port no oficial: el autor no es el desarrollador original; aunque la paridad es alta (93%+ píxeles exactos), persisten diferencias menores por redondeo bf16/q8.
- Precisión fp16: el upstream advierte de desbordamiento en algunos backends (MPS); en MLX funciona, pero bf16 es la referencia recomendada.
- Ecosistema limitado: solo MLX/Apple Silicon; no hay soporte para CUDA, ROCm ni despliegue en servidores Linux convencionales con este repo.
- Sin benchmarks publicados de calidad (FID, CLIP score), por lo que la evaluación objetiva de fidelidad al prompt no está disponible.

## Enlaces

- Repositorio Hugging Face (este port): https://huggingface.co/Ouinche/rd-flow-64-mlx
- Modelo upstream en Hugging Face: https://huggingface.co/Retro-Diffusion/rd-flow-64
- Repositorio de código upstream (MIT): https://github.com/Retro-Diffusion/rd-flow-64
- Licencia del modelo: https://huggingface.co/Retro-Diffusion/rd-flow-64/blob/main/LICENSE.md
- Codificador de texto (Qwen3-VL-4B-Instruct, Apache-2.0): https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
