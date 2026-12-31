# zenlm/zen3

## Resumen

Zen 3 (8B) es un modelo de lenguaje denso de 8.000 millones de parametros publicado por zenlm (Hanzo AI, Inc. y Zoo Labs Foundation) como una cuantizacion en 8 bits para Apple Silicon del checkpoint canonico Qwen/Qwen3-8B. Se distribuye en formato MLX con cuantizacion afin de 8 bits (`group_size=64`), ocupando 9,87 GB repartidos en cinco shards de safetensors, y mantiene la arquitectura Qwen3ForCausalLM del modelo base con 36 capas, 4.096 de dimension oculta y una ventana de contexto nativa de 40.960 posiciones RoPE.

El modelo hereda del base Qwen3-8B el modo de razonamiento conmutable (etiquetas think), capacidades conversacionales y multilingues en ingles, chino y otros idiomas, y se publica bajo licencia Apache 2.0. Su relevancia practica reside en ofrecer una version lista para ejecutar en macOS con `mlx-lm` o `hanzo-engine` sin necesidad de GPU dedicada, reduciendo el peso del checkpoint BF16 original a menos de 10 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM, 36 capas, hidden size 4.096) |
| Parametros totales | 8B (denso) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 posiciones RoPE nativas |
| Tipos de cuantizacion | MLX affine 8-bit (group_size=64) |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 5 shards, 9,87 GB) |

## Arquitectura y entrenamiento

Zen 3 es una cuantizacion directa del checkpoint Qwen/Qwen3-8B en BF16 a MLX affine 8-bit con `group_size=64`. No se ha realizado un reentrenamiento desde cero ni un ajuste fino posterior: la model card indica explicitamente que esta "freshly quantized from its canonical 16-bit BF16 checkpoint". Por tanto, la arquitectura, los datos de entrenamiento y las tecnicas de alineacion (RLHF, DPO, etc.) son las del modelo base Qwen3-8B, sobre las que esta ficha no aporta informacion adicional verificable.

La innovacion destacable de esta publicacion es operativa, no arquitectonica: empaquetar el modelo en cinco shards safetensors compatibles con MLX para ejecucion nativa en Apple Silicon, con verificacion de integridad mediante SHA256SUMS y soporte tanto en `mlx-lm` como en el motor propio `hanzo-engine`.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Modo de razonamiento conmutable (etiquetas think), heredado de Qwen3.
- Generacion de codigo, con ejemplos en la model card como diseno de estructuras de datos en Rust.
- Soporte multilingue: ingles, chino y otros idiomas.
- Capacidad de seguir instrucciones y mantener contexto largo (hasta 40.960 tokens).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (aunque el modelo base Qwen3-8B lo soporta, esta ficha no lo documenta explicitamente).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo local en macOS: con `mlx_lm.generate` o `hanzo-engine serve`, el modelo puede generar y revisar codigo en equipos Apple Silicon sin GPU dedicada, aprovechando el formato MLX 8-bit de 9,87 GB.
- Chat conversacional con contexto largo: la ventana de 40.960 tokens permite mantener conversaciones extensas o procesar documentos tecnicos completos en una sola pasada.
- Razonamiento con modo think para tareas de analisis: activando las etiquetas think, el modelo puede descomponer problemas complejos antes de responder, util en depuracion o diseño de arquitectura.
- Procesamiento multilingue ingles-chino: adecuado para traduccion, resumen o atencion al cliente en entornos bilingues.
- Prototipado e investigacion en local: al ser Apache 2.0 y ejecutable en portatiles Apple, sirve para experimentar con tecnicas de prompting o evaluacion sin infraestructura cloud.
- Despliegue en pipelines de desarrollo: puede integrarse via `hanzo-engine serve` como endpoint local para autocompletado o generacion de tests en entornos de desarrollo.
- Generacion de documentacion tecnica: el modelo puede redactar explicaciones y comentarios de codigo a partir de fragmentos fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en memoria: 9,87 GB de pesos en 8-bit MLX (5 shards safetensors).
- Hardware recomendado: Apple Silicon (M-series) con al menos 16 GB de memoria unificada; el modelo esta empaquetado especificamente para MLX.
- GPU NVIDIA/AMD: no es el objetivo de esta publicacion; para CUDA seria necesario usar el checkpoint base Qwen3-8B en otro formato.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y `hanzo-engine serve --model zenlm/zen3`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen3 | 8B denso | 40.960 | MLX 8-bit | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-8B | 8B denso | 40.960 | BF16 original | Apache 2.0 | Hugging Face |
| Otros derivados 8B de Qwen3 | 8B denso | no disponible | GGUF/MLX | Apache 2.0 | no disponible |

La comparativa se limita al modelo base Qwen3-8B, del que Zen 3 es una cuantizacion; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion 8-bit: puede introducir perdida de precision frente al checkpoint BF16 original, especialmente en tareas sensibles a matices.
- Riesgo de alucinacion inherente a modelos de 8B; no hay evaluaciones publicadas en esta ficha que lo cuantifiquen.
- Idiomas: la model card declara ingles, chino y multilingue; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial con atribucion; debe consultarse el archivo NOTICE para la atribucion upstream a Qwen/Qwen3-8B.
- El recuento de parametros de la plataforma no esta verificado; el tamano de pesos debe tomarse de la model card (9,87 GB).
- Formato MLX: no es directamente portable a vLLM, llama.cpp o TGI sin conversion previa.
- El modelo fue publicado en diciembre de 2026; el ecosistema de herramientas MLX puede requerir versiones recientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen3
- Licencia: https://huggingface.co/zenlm/zen3/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen3/raw/main/NOTICE
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
