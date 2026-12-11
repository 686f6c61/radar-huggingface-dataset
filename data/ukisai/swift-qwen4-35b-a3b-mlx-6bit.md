# ukisai/Swift-Qwen4-35B-A3B-MLX-6bit

## Resumen

Swift Qwen4-35B-A3B es un derivado de razonamiento eficiente de Qwen4-35B-A3B, desarrollado por UkisAI. El modelo base es un transformer MoE con atención híbrida y capacidades multimodales (pipeline image-text-to-text). La variante que nos ocupa, `ukisai/Swift-Qwen4-35B-A3B-MLX-6bit`, es una cuantización afín de 6 bits (group size 64) en formato nativo MLX, pensada para ejecución en Apple Silicon.

El objetivo declarado del autor es reducir el "sobrepensamiento" del modelo base: según la model card, genera un 54,2 % menos de tokens de razonamiento (mediana en Terminal-Bench 2.1; 48,2 % menos en media) manteniendo o mejorando los resultados en código, matemáticas, seguimiento de instrucciones y tareas agénticas. El entrenamiento combina destilación on-policy contextual con "adaptive entropy-sparing" y destilación on-policy desacoplada por módulos, adaptada a la arquitectura MoE con atención híbrida de Qwen4.

Es relevante para quien quiera desplegar localmente un modelo MoE multimodal de gran tamaño en Mac con MLX, con licencia Apache 2.0 y un sesgo explícito hacia la eficiencia de tokens (menor coste de inferencia en tareas de razonamiento largo). El repositorio declara 56.823.261.843 parámetros totales en safetensors, aunque el nombre comercial indica 35B-A3B (35B totales, 3B activos); esta discrepancia no se aclara en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (qwen4_moe) |
| Parámetros totales | 56.823.261.843 (safetensors); nombre comercial 35B-A3B |
| Parámetros activos | 3B (según denominación A3B; no verificado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6-bit affine, group size 64 (MLX); el repo incluye también tag gguf |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), gguf (según tags) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atención híbrida, según se deduce de la mención a "hybrid-attention MoE architecture" en la model card. La variante Swift se obtiene mediante un proceso de destilación on-policy en el que se identifican tokens de alta entropía asociados a sobrepensamiento patológico y se penalizan sin recompensar directamente una longitud de razonamiento más corta. Sobre esa base se añade "adaptive entropy-sparing" y, en esta iteración, destilación on-policy desacoplada por módulos: en los bloques MoE/MLP enrutados se fuerza una reducción agresiva de tokens y ganancias en matemáticas y código, mientras que las capas de atención se anclan con KL respecto al modelo base para preservar la precisión agéntica de horizonte largo.

La model card cita dos artículos (arXiv:2608.07935 sobre destilación on-policy contextual y arXiv:2611.11901 sobre adaptive entropy-sparing). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización MLX 6-bit afín con group size 64 es una compresión post-entrenamiento del checkpoint Swift en BF16.

## Capacidades

- Generación de texto y razonamiento con modo de "pensamiento eficiente" (etiquetas think), optimizado para reducir tokens de razonamiento.
- Generación de código y resolución de problemas de ingeniería (evaluado en Terminal-Bench 2.1, LiveCodeBench y DeepSWE v1.1).
- Razonamiento matemático (evaluado en AIME 2026).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Seguimiento de instrucciones (declarado como mejora frente al base).
- Tareas agénticas y de múltiples pasos (declarado, con énfasis en precisión de horizonte largo).
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades multilingües: no disponible en la información.

## Casos de uso

- Asistencia de código en local sobre Mac: el formato MLX 6-bit permite ejecutar el modelo en Apple Silicon con memoria unificada, integrándolo en editores o terminales para tareas de generación y revisión de código con menor consumo de tokens de razonamiento.
- Agentes de terminal y automatización de shell: el modelo está evaluado en Terminal-Bench 2.1 y declara mejoras agénticas, por lo que encaja en pipelines que ejecutan comandos y corrigen errores de forma iterativa.
- Resolución de problemas matemáticos con presupuesto de tokens ajustado: la reducción de tokens de pensamiento (48,2 % de media) abarata la inferencia en escenarios de matemáticas competitivas o verificación formal.
- Prototipado multimodal en local: al ser image-text-to-text, sirve para experimentar con descripción de imágenes y preguntas sobre documentos escaneados sin depender de la nube.
- Evaluación comparativa de eficiencia de razonamiento: útil como referencia para estudiar técnicas de destilación on-policy y entropy-sparing en arquitecturas MoE.
- Despliegue en estaciones de trabajo Apple para investigación: permite reproducir benchmarks de código y matemáticas con pesos cuantizados y licencia Apache 2.0, sin restricciones comerciales declaradas.
- Fine-tuning o adaptación sobre MLX: al estar en formato nativo MLX, facilita ajustes posteriores y experimentación con LoRA en hardware Apple.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa base vs. Swift (resultados en BF16, media de cinco semillas en evaluaciones de un solo turno). Los datos numéricos de la tabla no están completos en la información proporcionada: solo se recogen las variaciones declaradas en el texto.

| Benchmark | Base | Swift | Variación declarada |
|---|---|---|---|
| Terminal-Bench 2.1 | no disponible | no disponible | ~+7,0 pp |
| LiveCodeBench | no disponible | no disponible | +7,1 pp |
| AIME 2026 | no disponible | no disponible | +1,3 pp |
| DeepSWE v1.1 | no disponible | no disponible | +1,2 pp |
| Reducción de tokens de pensamiento (mediana, Terminal-Bench 2.1) | — | — | 54,2 % menos |
| Reducción de tokens de pensamiento (media) | — | — | 48,2 % menos |

No se han publicado en la información disponible los valores absolutos de los benchmarks ni resultados de la versión MLX 6-bit (los datos son del checkpoint BF16).

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 96,4 GB; una cuantización 6-bit de un modelo de ~56,8B parámetros requiere del orden de 40-45 GB solo para pesos, más overhead de KV cache y activaciones. Cifra exacta no disponible.
- GPU recomendadas: no disponible para CUDA; el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: en Apple Silicon, sí en configuraciones con memoria unificada alta (por ejemplo, Mac Studio o MacBook Pro con 64 GB o más); en GPUs NVIDIA de consumo (24 GB) no cabe en 6-bit.
- Opciones de despliegue: MLX (librería declarada); el tag gguf sugiere compatibilidad con llama.cpp, aunque no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift Qwen4-35B-A3B-MLX-6bit | 56,8B (3B activos según nombre) | no disponible | Apache 2.0 | Hugging Face (gated) | Cuantización MLX 6-bit, razonamiento eficiente |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible | Hugging Face | Modelo original sin optimización de tokens |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

No se dispone de información suficiente para comparar con otras alternativas concretas de la misma categoría (MoE multimodal de ~35B).

## Limitaciones y advertencias

- El repositorio está marcado como `gated: true`: requiere aceptar condiciones de acceso en Hugging Face.
- Discrepancia entre el nombre comercial (35B-A3B) y los parámetros declarados en safetensors (56,8B); conviene verificar antes de planificar memoria.
- La cuantización 6-bit introduce pérdida de precisión respecto al BF16; los benchmarks publicados corresponden al checkpoint BF16, no a esta versión MLX.
- No hay datos sobre sesgos, idiomas soportados ni riesgo de alucinación en la información disponible.
- El autor declara mejoras frente al base, pero no se aportan valores absolutos de benchmarks en el extracto disponible, lo que impide verificación independiente.
- El formato MLX limita el despliegue a ecosistema Apple; para CUDA habría que recurrir a otra variante.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales.
- La reducción de tokens de razonamiento puede degradar tareas que requieren deliberación larga; el propio autor limita el alcance de las evaluaciones a protocolos guardados y cinco semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-6bit
- Modelo base (safetensors): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://ukisai.com
- Página de producto: https://ukisai.com/products/swift
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Paper destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Demo en vídeo: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/resolve/main/swift-qwen4-demo-7x.mp4
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-6bit/blob/main/LICENSE
