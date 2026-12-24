# nihilityer/Qwen4-35B-A3B-int6

## Resumen

Qwen4-35B-A3B-int6 es una cuantización de los pesos de Qwen/Qwen4-35B-A3B publicada por el usuario nihilityer, empaquetada específicamente para el motor de inferencia nihility-iq (niq). El modelo base es un MoE de Qwen de nomenclatura 35B-A3B, y esta variante mantiene el pipeline image-text-to-text (torre visual más modelo de lenguaje), por lo que sirve tanto para texto como para imágenes. La cuantización reduce los expertos enrutados a INT6 con grupos de 64 y las proyecciones PLE a INT8 fila a fila, mientras que el resto del modelo (tronco no experto, `lm_head`, torre visual de 27 capas ViT con merger y proyecciones/norm/conv de PLE) se conserva en BF16.

El objetivo principal es ejecutar el modelo en GPUs Intel Arc con arquitectura DG2 (por ejemplo, una Arc A770 de 16 GB), usando kernels precompilados XMX/ESIMD del motor niq sobre Level Zero. El autor indica que los expertos INT6 ocupan aproximadamente 25,17 GB de memoria USM host bloqueada, por lo que recomienda al menos 32 GB de RAM de sistema. El repositorio ocupa 52,5 GB en 34 ficheros safetensors, e incluye el índice `model.safetensors.index.json`, tokenizadores, plantilla de chat y configuración de preprocesador y procesador.

Es relevante porque muestra el patrón de cuantizaciones "nativas" ligadas a un motor concreto: los ficheros son safetensors estándar, pero la disposición interna de bytes de expertos y PLE está pensada para niq, no para motores genéricos como vLLM o llama.cpp. Se publica con licencia Apache-2.0 heredada del modelo base, mientras que el código del motor niq usa MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con torre visual ViT de 27 capas y merger, según la model card |
| Parámetros totales | no disponible (el nombre indica 35B, pero no se verifica en la información proporcionada) |
| Parámetros activos | no disponible (el nombre indica A3B; no se confirma el detalle) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT6 group-64 en expertos enrutados; INT8 fila a fila en PLE n-gram; BF16 en tronco no experto, `lm_head`, torre visual y proyecciones/norm/conv de PLE; I64 en partes de PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (motor niq: MIT) |
| Formato de pesos | safetensors (34 shards; índice `model.safetensors.index.json`; torre visual en `model-visual.safetensors`) |

## Arquitectura y entrenamiento

La model card describe la disposición de pesos de la variante cuantizada: 40 capas con 256 expertos cada una, con expertos enrutados almacenados como un único tensor `U8` llamado `int6_slab` de forma `[256, 2457600]` por capa y cuantizados en INT6 con group-64, con un error RMS relativo aproximado del 2,43 %. Las proyecciones PLE y sus normas, convoluciones y proyecciones se mantienen en BF16/I64, y los embeddings PLE n-gram se almacenan como `U8` `[rows, 130]` (128 pesos int8 más 2 bytes de escala BF16). La torre visual, con 27 capas ViT y merger, se mantiene en BF16 y en un shard separado.

No se proporcionan en la información disponible detalles sobre el dataset de entrenamiento, número de tokens, proceso de alineación (RLHF/DPO) ni innovaciones de decodificación especulativa del modelo original Qwen4-35B-A3B. La información técnica disponible se centra en el empaquetado para niq, Level Zero y las GPU Intel Arc DG2, con kernels XMX/ESIMD precompilados específicamente para esa arquitectura.

## Capacidades

- Generación de texto conversacional (pipeline conversational / image-text-to-text).
- Comprensión de imágenes: la variante conserva la torre visual ViT de 27 capas en BF16 y el procesador (`processor_config.json`, `preprocessor_config.json`).
- Razonamiento multimodal entrada imagen + texto, ya que el pipeline declarado es image-text-to-text.
- Plantilla de chat incluida (`chat_template.jinja`), con soporte nativo de conversación.
- Modo de razonamiento desactivable mediante la opción `--no-think` que muestra el autor en el comando de ejemplo (`niq chat --no-think`), es decir, el modelo soporta etiquetas think.
- Servidor compatible con API de chat: el motor niq expone `niq serve --port 8091 --model-id qwen4-35b-a3b`.
- Soporte de tool calling, agentes, matemáticas o código: no disponible en la información proporcionada.
- Capacidades multilingües concretas: no disponible.

## Casos de uso

- Inferencia local en GPU Intel Arc DG2: usar `niq` con `niq chat` o `niq serve` para desplegar el modelo en una Arc A770 de 16 GB con aproximadamente 25,17 GB de expertos INT6 en memoria USM host y 32 GB de RAM de sistema.
- Aplicaciones de visión y lenguaje en local: al conservar la torre visual ViT en BF16, el modelo puede procesar entradas de imagen y texto para tareas de descripción, preguntas visuales o asistencia multimodal donde no se dispone de GPU NVIDIA.
- Servidor interno de chat: el comando `niq serve --port 8091 --model-id qwen4-35b-a3b` proporciona un endpoint HTTP para integrar conversaciones multi-turno con plantilla `chat_template.jinja`.
- Experimentación con cuantizaciones low-bit: el design de `int6_slab` group-64 con ~2,43 % de error RMS relativo sirve como referencia para investigar calidad/precisión frente a BF16 en el tronco no experto.
- Despliegue aislado con proxy corporativo: la descarga mediante `niq model download --source huggingface --proxy http://127.0.0.1:1080` o `--source hf-mirror` facilita entornos con restricciones de red, y ModelScope como alternativa directa.
- Análisis y evaluación comparativa de MoE cuantizados: 34 shards safetensors con índice estándar permiten inspeccionar tensor a tensor la distribución BF16/INT6/INT8 y validar la reproducibilidad frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/GPU: Intel Arc A770 (DG2, 16 GB), con kernels XMX/ESIMD precompilados específicamente para DG2.
- Memoria de sistema: recomendación del autor de al menos 32 GB de RAM; aproximadamente 25,17 GB de todos los expertos INT6 residentes como memoria USM host bloqueada.
- Almacenamiento: el repositorio ocupa 52,5 GB en safetensors.
- Sistemas operativos: Linux o Windows; el autor indica que la preparación de kernel y runtime está más completa en Linux.
- Motor de despliegue: nihility-iq (`niq`) sobre Level Zero, disponible en binarios de GitHub Releases o compilando con `cargo build --release --workspace`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (los expertos usan un layout interno específico de niq).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| nihilityer/Qwen4-35B-A3B-int6 | safetensors con layout nativo niq (INT6/INT8/BF16) | Intel Arc DG2, Level Zero | Apache-2.0 (motor MIT) | Hugging Face y ModelScope |
| Qwen/Qwen4-35B-A3B | safetensors BF16 (modelo base) | GPUs con VRAM suficiente para BF16 | Apache-2.0 | Hugging Face |
| Cuantizaciones GGUF del mismo base | GGUF | CPU/GPU con llama.cpp | Apache-2.0 (según derivado) | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores de expertos (`int6_slab`) y PLE tienen un layout pensado para niq; no se garantiza su carga en motores genéricos.
- Hardware objetivo estrecho: los kernels precompilados se dirigen a Intel Arc DG2; otras GPUs no están soportadas según la model card.
- Requisito de memoria elevado: ~25,17 GB en USM host bloqueada más 52,5 GB de descarga en disco.
- Calidad cuantizada: los expertos INT6 group-64 introducen un error RMS relativo aproximado del 2,43 %; no hay benchmarks que cuantifiquen el impacto en tareas.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingüe ni la longitud de contexto del base.
- Sesgos y alucinación: no se documentan en la model card; son heredados del modelo base no verificables con la información disponible.
- Recuento de parámetros sin verificar: el nombre sugiere 35B totales y 3B activos, pero no se ha verificado el conteo real de parámetros.
- Licencia: Apache-2.0 para los pesos (permite uso comercial); MIT para el código del motor niq. Comprobar el cumplimiento si se redistribuye.
- Repositorio recién creado (23-12-2026) con 0 descargas y 0 likes; sin validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nihilityer/Qwen4-35B-A3B-int6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor niq (repositorio): https://github.com/nihilityer/niq
- Releases de niq: https://github.com/nihilityer/niq/releases
- Espejo en ModelScope: https://www.modelscope.cn/models/nihilityers/Qwen4-35B-A3B-int6
