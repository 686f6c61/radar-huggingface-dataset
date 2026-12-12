# ZeYoru/TMC-1.3-1B

## Resumen

TMC-1.3-1B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-1.7B, desarrollado por el usuario ZeYoru y publicado en Hugging Face. Está orientado a conversación en alemán con un tono directo, honesto y útil, según declara el propio autor en la model card. El modelo conserva la arquitectura y el tamaño del modelo base Qwen3-1.7B, con 1.720.574.976 parámetros reales según los pesos en safetensors.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para su uso en LM Studio, con cuantizaciones GGUF ya publicadas (F16, Q8_0 y Q4_K_M). Soporta los idiomas alemán e inglés, según los metadatos del repositorio. No es un modelo de propósito general de gran escala, sino una adaptación ligera de un modelo pequeño para chat en alemán.

La relevancia de este modelo es limitada: se trata de un fine-tune comunitario con muy poca tracción (0 descargas, 1 like en el momento de la consulta) y sin benchmarks publicados. Su interés principal es como ejemplo de adaptación de Qwen3-1.7B a un idioma y estilo conversacional concretos, y por su facilidad de despliegue en hardware de consumo gracias a su reducido tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF publicados); safetensors en precision original |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3-1.7B, por lo que hereda la arquitectura transformer del modelo base. No se dispone de detalles sobre la composición del dataset de ajuste fino, el número de tokens utilizados, ni si se emplearon técnicas de RLHF, DPO o SFT. La model card únicamente indica que fue entrenado para "chat alemán honesto, directo y útil".

No se documentan innovaciones técnicas adicionales ni modificaciones arquitectónicas respecto al modelo base. Tampoco se especifican los hiperparámetros de entrenamiento ni la metodología de ajuste (full fine-tune, LoRA, QLoRA, etc.).

## Capacidades

- Generación de texto y conversación multi-turno en alemán e inglés.
- Estilo de respuesta directo y honesto, según la intención declarada del autor.
- Compatible con LM Studio y con el formato GGUF para inferencia local.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Chat conversacional en alemán en local: el modelo puede desplegarse en LM Studio con la cuantización Q4_K_M (~1,0 GB) para conversaciones en escritorio con hardware modesto.
- Asistente de escritorio para usuarios germanoparlantes: al caber en GPU de consumo, permite un asistente privado sin conexión a servicios en la nube.
- Prototipado rápido de aplicaciones de chat: su tamaño reducido facilita iterar sobre prompts y estilos de respuesta en entornos de desarrollo.
- Generación de texto en alemán para borradores: puede emplearse para redactar respuestas, correos o textos breves con un tono directo.
- Evaluación de fine-tunes pequeños: sirve como referencia para comparar adaptaciones de Qwen3-1.7B a idiomas concretos.
- Despliegue en entornos con recursos limitados: la cuantización Q8_0 (~1,8 GB) permite ejecución en CPU o GPU de gama baja para tareas de chat no críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,0 GB con Q4_K_M, ~1,8 GB con Q8_0, ~3,4 GB con F16 (tamaños de archivo indicados por el autor; la VRAM real puede ser algo superior por el contexto y el overhead).
- GPU recomendadas: cualquier GPU de consumo con al menos 2-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4/Q8; F16 requiere alrededor de 4 GB.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas e incluso en CPU para cuantizaciones bajas.
- Opciones de despliegue: LM Studio (soporte explícito del autor), llama.cpp y otros runners compatibles con GGUF; los pesos safetensors permiten su uso con frameworks estándar de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TMC-1.3-1B | 1,72 B | no disponible | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible | Apache 2.0 | Hugging Face |
| Fine-tunes comunitarios de Qwen3-1.7B para aleman | ~1,7 B | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente al modelo base es desconocido.
- Riesgo de alucinación inherente a modelos de este tamaño; no apto para tareas que requieran alta fiabilidad factual sin verificación.
- Soporte idiomático limitado a alemán e inglés según los metadatos; el comportamiento en otros idiomas no está garantizado.
- Longitud de contexto no documentada; conviene verificar la configuración del modelo base antes de usarlo con contextos largos.
- Modelo con muy poca adopción (0 descargas, 1 like); no hay evidencia comunitaria de calidad ni de estabilidad en producción.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el autor no ofrece garantías ni soporte; para producción conviene evaluar el modelo frente al base Qwen3-1.7B.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeYoru/TMC-1.3-1B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
