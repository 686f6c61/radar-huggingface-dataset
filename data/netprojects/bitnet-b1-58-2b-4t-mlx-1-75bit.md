# netprojects/BitNet-b1.58-2B-4T-MLX-1.75bit

## Resumen

BitNet-b1.58-2B-4T-MLX-1.75bit es un reempaquetado sin pérdida (lossless) del modelo ternario microsoft/bitnet-b1.58-2B-4T de Microsoft, preparado por netprojects para Apple silicon mediante la librería mlx-ternary-pack. El modelo base emplea pesos ternarios (-1, 0, +1 multiplicados por una escala por grupo) y este repositorio almacena esos mismos pesos con 5 valores por byte, es decir, 1,75 bits por peso incluyendo la escala fp16 de grupo, lo que reduce el tamaño de los ficheros de pesos aproximadamente un 20 % respecto al build MLX original de 2 bits (1,11 GB frente a 1,18 GB).

No hay recuantización: los pesos empaquetados son exactamente los originales y, según la model card, los primeros 32 tokens en decodificación greedy coincidieron con el modelo original en ambos modos. Por tanto, todas las métricas de calidad del modelo de Microsoft se mantienen sin cambios. Su relevancia radica en que permite ejecutar un modelo de 2B en Macs con memoria unificada limitada, con dos modos de carga (empaquetado en memoria o desempaquetado a 2 bits al cargar) y un servidor compatible con OpenAI incluido en la herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (BitNet b1.58) del modelo base; pesos empaquetados con mlx-ternary-pack |
| Parametros totales | 768.378.880 (metadatos del Hub); el modelo base se denomina 2B-4T |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Ternaria nativa (-1, 0, +1 con escala por grupo); empaquetado de 1,75 bits por peso (5 pesos por byte) y modo alternativo de 2 bits al desempaquetar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX); 210 capas empaquetadas; tamano del repo 1,1 GB |
| Libreria | mlx (requiere mlx-ternary-pack; mlx-lm y mlx-vlm estandar no pueden cargar la carpeta) |
| Modelo base | microsoft/bitnet-b1.58-2B-4T (revision 04c3b9ad) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura BitNet b1.58 del modelo base de Microsoft: un transformer cuyos pesos lineales son ternarios, con cada peso tomado de {-1, 0, +1} multiplicado por una escala por grupo. Este repositorio no modifica el entrenamiento ni los pesos, solo su representación en disco: mlx-ternary-pack empaqueta 5 pesos ternarios por byte (1,75 bits por peso contando la escala fp16 de grupo) frente a los códigos de 2 bits del build MLX original. El proceso es sin pérdida: los pesos empaquetados son idénticos a los originales y la model card indica que los primeros 32 tokens greedy coincidieron con el modelo original en ambos modos.

La herramienta ofrece dos modos sobre los mismos ficheros: `--mode small` (por defecto), que mantiene los pesos empaquetados en memoria y decodifica a aproximadamente el 90-95 % de la velocidad del build de 2 bits, y `--mode fast`, que desempaqueta a 2 bits al cargar para obtener la velocidad y el uso de memoria del build original. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generación de código heredados del modelo base BitNet b1.58-2B-4T (capacidades concretas no detalladas en la información disponible).
- Ejecución local en Apple silicon mediante MLX, con dos modos de memoria/velocidad.
- Servidor compatible con OpenAI a través de `mlx-ternary-pack server`, lo que habilita integración con clientes y frameworks que hablan la API de OpenAI.
- Interfaz de chat interactiva (`mlx-ternary-pack chat`).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Macs con memoria unificada limitada: el empaquetado de 1,75 bits reduce los ficheros de pesos a 1,11 GB y, en modo `small`, mantiene los pesos empaquetados en memoria, lo que permite cargar un modelo de 2B en equipos Apple silicon con poca RAM.
- Prototipado de aplicaciones de chat en local: `mlx-ternary-pack chat` ofrece una interfaz conversacional directa sin necesidad de infraestructura de servidor.
- Integración con clientes compatibles con OpenAI: `mlx-ternary-pack server --port 8080` expone una API OpenAI-compatible que se puede conectar a herramientas y SDKs existentes.
- Evaluación de modelos ternarios en investigación: al ser un reempaquetado sin pérdida, sirve para reproducir resultados del modelo original de Microsoft con menor huella de disco y memoria.
- Despliegue en entornos con almacenamiento restringido: los 1,11 GB de pesos frente a 1,18 GB del build de 2 bits reducen el coste de distribución y copia del modelo.
- Comparación de rendimiento entre modos: los modos `small` y `fast` permiten medir el compromiso entre memoria y velocidad de decodificación (90-95 % de velocidad en `small`) para elegir la configuración adecuada en producción local.
- Generación de texto por lotes en Apple silicon: la CLI `mlx-ternary-pack generate` permite ejecutar prompts desde scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los primeros 32 tokens greedy coincidieron con el modelo original en ambos modos y que todas las métricas de calidad del modelo base de Microsoft se aplican sin cambios.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros de pesos ocupan 1,11 GB; en modo `small` los pesos permanecen empaquetados en memoria (menor consumo), en modo `fast` se desempaquetan a 2 bits al cargar (consumo equivalente al build MLX de 2 bits). La memoria total necesaria con overhead de ejecución no está detallada en la información disponible.
- GPU recomendadas: Apple silicon exclusivamente (tag apple-silicon, librería mlx). No hay soporte indicado para GPU NVIDIA ni AMD.
- Cabe en consumer: sí, en equipos Apple silicon con memoria unificada suficiente para un modelo de 2B; no se especifican modelos concretos de Mac.
- Opciones de despliegue: mlx-ternary-pack (CLI `generate`, `chat` y `server` OpenAI-compatible). mlx-lm y mlx-vlm estándar no pueden cargar la carpeta sin la extensión; es posible llamar a `mlx_ternary_pack.patch_mlx_lm()` antes de `mlx_lm.load`. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en modo `small` la decodificación es aproximadamente el 90-95 % de la velocidad del build MLX de 2 bits; en modo `fast` la velocidad es la del build de 2 bits. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| netprojects/BitNet-b1.58-2B-4T-MLX-1.75bit | 768.378.880 (metadatos) | no disponible | 1,75 bits empaquetado (5 pesos/byte), safetensors MLX | MIT | Apple silicon (MLX) |
| microsoft/bitnet-b1.58-2B-4T (build MLX 2 bits) | 2B (modelo base) | no disponible | 2 bits, ~1,18 GB de pesos | MIT | Apple silicon (MLX) |
| microsoft/bitnet-b1.58-2B-4T (original) | 2B (modelo base) | no disponible | Ternaria nativa | MIT | Multiplataforma (según el repo original) |

El reempaquetado de netprojects es un 20 % más pequeño en disco que el build MLX de 2 bits (1,11 GB frente a 1,18 GB) con pesos idénticos, a costa de requerir mlx-ternary-pack y de una decodificación ligeramente más lenta en modo `small` (90-95 %). No hay datos de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- Requiere mlx-ternary-pack: mlx-lm y mlx-vlm estándar no cargan esta carpeta sin la extensión o sin llamar a `mlx_ternary_pack.patch_mlx_lm()`.
- Exclusivo para Apple silicon (MLX); no hay soporte para CUDA, ROCm ni CPU genérica en la información disponible.
- En modo `small` la decodificación es un 90-95 % de la velocidad del build de 2 bits; en modo `fast` se pierde la ventaja de memoria del empaquetado.
- El modelo base es de 2B con pesos ternarios: su capacidad de razonamiento, código y matemáticas está acotada por el tamaño y no se han publicado benchmarks en la información disponible.
- Sesgos conocidos y riesgo de alucinación del modelo base: no disponible en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles; conviene verificar en la model card del modelo base antes de usarlo en producción multilingüe o con contextos largos.
- Licencia MIT heredada del modelo base; la model card indica que se conservan los ficheros de licencia y avisos originales. Verificar el cumplimiento de los términos del modelo base de Microsoft antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un reempaquetado de terceros, no oficial de Microsoft.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/BitNet-b1.58-2B-4T-MLX-1.75bit
- Modelo base: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T
- Herramienta de empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- Autor: https://netprojects.com
