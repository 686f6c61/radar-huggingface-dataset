# reaperdoesntknow/qwenredux

## Resumen

qwenredux es un checkpoint de lenguaje personalizado publicado por el usuario reaperdoesntknow en Hugging Face, construido sobre el backbone Qwen/Qwen3-0.6B (revision c1899de289a04d12100db370d81485cdf75e47ca) y exportado con una arquitectura propietaria denominada Qwen3Redux (model_type qwen3_redux). No es un checkpoint estandar de Qwen3 ni un reemplazo directo de este: anade capas simbolicas, memoria y configuracion de razonamiento iterativo sobre el transformer base.

El modelo ocupa 2,4 GB en el repositorio y declara 601.188.367 parametros en los metadatos del Hub, con 28 capas transformer, hidden size de 1024 y 16 cabezas de atencion (8 cabezas key/value). Su interes actual es principalmente de investigacion: explora una extension de la familia Qwen3 con modulos simbolicos y pasos de razonamiento configurables, pero carece de receta de entrenamiento documentada, benchmarks y licencia declarada.

La relevancia practica es limitada por ahora: el repositorio no incluye la implementacion personalizada de Qwen3Redux ni un auto_map en config.json, por lo que no puede cargarse con AutoModelForCausalLM.from_pretrained sin obtener las clases custom correspondientes. Cualquier evaluacion seria requiere primero localizar o reproducir esa implementacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3Redux (model_type: qwen3_redux), transformer con capas simbolicas y modulo de memoria |
| Parametros totales | 601.188.367 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 posiciones (maximum_position_embeddings) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no declarada en el repositorio) |
| Formato de pesos | safetensors |

Detalles adicionales de configuracion publicados en config.json:

| Parametro | Valor |
|---|---|
| Backbone | Qwen/Qwen3-0.6B (revision c1899de289a04d12100db370d81485cdf75e47ca) |
| Capas transformer | 28 |
| Hidden size | 1024 |
| Intermediate size | 3072 |
| Cabezas de atencion | 16 |
| Cabezas key/value | 8 |
| Capas simbolicas | 2 |
| Dimension simbolica | 256 |
| Cabezas simbolicas | 4 |
| Tamano de memoria | 256 |
| Thought depth | 3 |
| Pasos de razonamiento | 3 |
| Discrepancy samples | 8 |
| Intent count | 6 |
| Tamano de vocabulario | 151.936 |
| Dtype configurado | float32 |
| Version de Transformers registrada | 4.57.6 |
| Use cache | true |
| Tamano del repositorio | 2,4 GB |

## Arquitectura y entrenamiento

La arquitectura Qwen3Redux parte de un transformer decoder-only estilo Qwen3 con 28 capas, hidden size 1024, 16 cabezas de atencion con 8 cabezas key/value (GQA) e intermediate size 3072. Sobre ese backbone, la configuracion anade dos capas simbolicas con dimension 256 y 4 cabezas simbolicas, un modulo de memoria de tamano 256, y una configuracion de razonamiento iterativo con thought depth 3, 3 pasos de razonamiento, 8 muestras de discrepancia y 6 intenciones. Estos campos describen la implementacion configurada, no capacidades de razonamiento demostradas.

No hay informacion disponible sobre el entrenamiento: la model card indica explicitamente que no documenta receta de entrenamiento completa, datasets, licencias de datos, preprocesado, numero de tokens, duracion, optimizador, hardware ni criterios de seleccion de checkpoints. Tampoco se declara el uso de RLHF, DPO u otras tecnicas de alineamiento. La model card advierte que el repositorio es distinto de Qwen3_Redux-0.6B y que compartir el identificador de backbone no implica pesos, historial de entrenamiento ni capacidades identicas.

## Capacidades

- Generacion de texto autoregresiva sobre el backbone Qwen3-0.6B, condicionada a que el runtime custom de Qwen3Redux este disponible.
- Configuracion de razonamiento iterativo con 3 pasos y thought depth 3 (definidos en config.json, sin evaluacion publicada).
- Modulo de memoria de tamano 256 y capas simbolicas (2 capas, 4 cabezas, dimension 256) como mecanismos propietarios de la arquitectura.
- Tokenizer y chat template incluidos en el repositorio, lo que sugiere soporte de formato conversacional.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y multi-step reasoning: no disponible como capacidad demostrada; solo hay parametros de configuracion.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (vision, audio, thinking mode verificado): no disponible. La model card menciona campos de razonamiento iterativo, pero no se reportan resultados.

## Casos de uso

- Investigacion de arquitecturas alternativas sobre Qwen3: el checkpoint permite estudiar el efecto de anadir capas simbolicas y memoria sobre un backbone de 600M, una vez se obtenga la implementacion custom de Qwen3Redux.
- Reproduccion de experimentos de razonamiento iterativo: los campos thought depth, reasoning steps y discrepancy samples permiten disenar estudios controlados sobre iteraciones de razonamiento, comparando con el Qwen3-0.6B base.
- Desarrollo de implementaciones de referencia: al no incluir el codigo custom, el repositorio sirve como especificacion de facto (config.json) para que terceros reimplementen las clases Qwen3Redux y Qwen3ReduxConfig.
- Analisis de checkpoints derivados: util para auditores que comparan pesos y configuracion frente al backbone original Qwen/Qwen3-0.6B en la revision c1899de.
- Prototipado en entornos de investigacion con GPU modestas: con 601M de parametros y repo de 2,4 GB, el checkpoint puede cargarse en GPUs consumer de gama media-alta en float32 o en cuantizaciones posteriores, siempre que el runtime exista.
- Docencia sobre arquitecturas transformer extendidas: sirve como ejemplo didactico de como un config.json puede describir modulos adicionales (simbolicos, memoria, razonamiento) mas alla del transformer estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni claims de produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, ~2,4 GB solo de pesos (601M parametros x 4 bytes) mas overhead de activaciones y KV cache; en float16/bf16, ~1,2 GB de pesos. No se declaran cuantizaciones soportadas ni GGUF publicados.
- GPU recomendadas: el tamano cabe en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100; para float32 puro sin offload, se recomienda al menos 4-6 GB de VRAM efectiva considerando activaciones y KV cache con contexto largo.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con >=4 GB en bf16/fp16 y >=6 GB en float32.
- Opciones de despliegue: el repositorio solo documenta la libreria transformers, pero requiere clases custom Qwen3Redux y no incluye auto_map. vLLM, llama.cpp, Ollama y TGI no estan soportados de serie porque no existe conversor ni implementacion publica en esos runtimes.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento / extras | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwenredux (Qwen3Redux) | 601M | 40.960 posiciones configuradas | Capas simbolicas, memoria 256, 3 pasos de razonamiento configurados, sin evaluacion | no disponible | Hugging Face, requiere implementacion custom |
| Qwen3-0.6B | 596M aprox. | 32.768 posiciones (segun Qwen3) | Modelo base estandar, tool calling documentado | Apache 2.0 (segun Qwen) | Amplia (transformers, vLLM, llama.cpp, Ollama) |
| Qwen3_Redux-0.6B | no disponible | no disponible | Segun la model card, repositorio distinto aunque comparta backbone | no disponible | Hugging Face (repositorio distinto) |
| Gemma-3-1B | ~1.000M | no disponible en esta ficha | Modelo base estandar | Gemma Terms | Amplia |

Nota: los datos de Qwen3-0.6B y Gemma-3-1B se incluyen solo como referencia de categoria; la model card de qwenredux no publica comparativas y no se dispone de mediciones cruzadas.

## Limitaciones y advertencias

- No es un modelo listo para produccion: la model card no declara receta de entrenamiento, datasets, benchmarks ni claims de calidad.
- No se puede cargar con AutoModelForCausalLM.from_pretrained estandar: falta la implementacion custom Qwen3Redux y no hay auto_map en config.json. Sustituir model_type por qwen3 no reproduce la arquitectura.
- El repositorio no incluye el codigo custom ni dependencias asociadas; cualquier uso requiere localizar o reimplementar esas clases.
- Riesgo de alucinacion y sesgos: inherente a cualquier modelo de lenguaje; la model card recomienda evaluar precision, sesgo, memorizacion y seguridad antes de usar salidas en cualquier aplicacion.
- Longitud de contexto: los 40.960 tokens configurados no equivalen a calidad probada en contexto largo; no hay evidencia empirica publicada.
- Licencia: no hay licencia declarada en el repositorio. No se puede asumir la licencia Apache 2.0 del backbone Qwen3. Confirmar terminos con el propietario antes de redistribuir o desplegar.
- Idiomas: no declarados; no hay garantia de calidad multilingue.
- Capacidad de razonamiento: los campos de configuracion (thought depth, reasoning steps, discrepancy samples) son parametros, no resultados demostrados.
- Reproducibilidad: la model card indica que este export no es el mismo que Qwen3_Redux-0.6B, aunque compartan backbone.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/qwenredux
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/qwenredux/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/qwenredux/blob/main/config.json
- Backbone Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Revision del backbone: c1899de289a04d12100db370d81485cdf75e47ca
