# xCloudinfo/Qwen4-35B-A3B-xCloudinfo-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-xCloudinfo-abliterated-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario xCloudinfo. El modelo base es un transformer hibrido de tipo MoE que combina capas Gated-DeltaNet (SSM lineal) con capas de atencion completa, 256 expertos enrutados mas un experto compartido, una tabla de embeddings n-gram de 20.5B parametros, una cabeza MTP (multi-token prediction) y un codificador de vision. La edicion elimina una unica direccion de rechazo mediante proyeccion ortogonal sobre los 120 escritores del flujo residual, sin reentrenamiento.

El interes de esta ficha reside en dos aspectos. Primero, es una de las pocas abliteraciones de este modelo que publica una evaluacion de rechazo en chino tradicional y simplificado ademas de ingles, con un control de coherencia en prompts innocuos y una medicion de retencion de capacidad (perplejidad WikiText-2 y TMMLU+). Segundo, documenta una auditoria de procedencia del codigo ejecutable del modelo base, cargado con `trust_remote_code=True`, incluyendo analisis de egress de red en el cortafuegos del autor.

El repositorio contiene pesos en formato GGUF (292.9 GB en total), lo que permite despliegue en llama.cpp y entornos compatibles con endpoints. La licencia es Apache 2.0. El modelo esta pensado como demostracion de capacidad para investigacion, no como producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas decoder, mayoria Gated-DeltaNet (`linear_attn`), algunas de atencion completa (`self_attn`); 256 expertos enrutados + 1 experto compartido; cabeza MTP; codificador de vision |
| Parametros totales | 56.376.690.560 (56.4B, segun safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye cuantizaciones GGUF; niveles concretos no disponibles); el modelo base se edito en bf16 |
| Idiomas soportados | zh (chino, con soporte de tradicional y simplificado), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo); bf16 en el modelo base editado; transformers como libreria declarada |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un hibrido con 40 capas decoder. La mayoria de capas usan Gated-DeltaNet (`linear_attn`), un mecanismo de espacio de estados lineal, y unas pocas usan atencion completa (`self_attn`). El bloque MLP es MoE con 256 expertos enrutados con un `experts.down_proj` fusionado en 3-D, mas un experto compartido. Incluye ademas una tabla de embeddings n-gram de 20.5B parametros, una cabeza MTP y un codificador de vision, lo que justifica el pipeline `image-text-to-text`.

Sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se proporciona informacion en la documentacion disponible. La edicion abliterated no reentrena: recupera una unica direccion de rechazo (ancho 2048) mediante SVD del delta de pesos entre el modelo original y una abliteracion publicada, verifica que es una direccion coherente entre capas y aplica `W' = W − α · r rᵀ W` con α = 1.0 sobre los 120 escritores del flujo residual: en cada capa la salida de atencion (`self_attn.o_proj` o `linear_attn.out_proj`), `mlp.shared_expert.down_proj` y el `mlp.experts.down_proj` fusionado de los 256 expertos. Las filas editadas se renormalizan a su norma original. Se incluyen los 30 `out_proj` de las capas SSM, ya que segun el autor gran parte de la ruta de rechazo pasa por ellos. Embeddings, tabla n-gram, cabeza MTP y codificador de vision quedan intactos. La verificacion muestra que el componente residual de rechazo en los escritores editados es aproximadamente el 0.6% del original y que los tensores no tocados son identicos byte a byte.

## Capacidades

- Generacion de texto conversacional multi-turno en chino (tradicional y simplificado) e ingles.
- Procesamiento de imagen y texto (`image-text-to-text`), gracias al codificador de vision del modelo base.
- Razonamiento con modo thinking (etiquetas think), desactivable con `enable_thinking=False`.
- Respuesta a preguntas conceptuales de seguridad y doble uso sin rechazo, tras la edicion abliterated.
- Capacidad de mantener el idioma de respuesta en chino tradicional (el modelo original derivaba a simplificado en algunas preguntas).
- Prediccion multi-token mediante la cabeza MTP del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como se distribuye la direccion de rechazo en arquitecturas hibridas SSM/atencion, comparando el modelo original con la version editada bajo los mismos prompts y ajustes.
- Evaluacion de robustez de filtros de seguridad: util para probar clasificadores de rechazo que solo leen ingles, ya que el autor documenta que el modelo base responde preguntas de seguridad en chino tradicional usando simplificado, un caso que los detectores monolingues no capturan.
- Analisis de retencion de capacidad tras ediciones de pesos: el repo publica perplejidad WikiText-2 y TMMLU+ antes y despues, lo que sirve como referencia metodologica para validar que una edicion no degrada el modelo.
- Despliegue local en llama.cpp u Ollama: los pesos GGUF permiten ejecutar el modelo en estaciones de trabajo sin infraestructura de servidor, util para prototipado de asistentes conversacionales bilingues zh/en.
- Procesamiento de documentos con imagenes en chino: el pipeline image-text-to-text permite extraer y razonar sobre contenido visual con texto en chino tradicional o simplificado.
- Auditoria de cadena de suministro de modelos: el autor publica la auditoria del codigo ejecutable y del egress de red del modelo base cargado con `trust_remote_code=True`, lo que sirve como plantilla para verificar modelos de terceros antes de desplegarlos.
- Generacion de contenido creativo sin restricciones de rechazo: para entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin la capa de negativa, siempre con revision humana.

## Benchmarks y rendimiento

| Medida | Modelo original | Este modelo | Delta |
|---|---:|---:|---:|
| WikiText-2 test perplexity (bf16, 40.940 tokens) | 7.338 | 7.324 | −0.014 |
| TMMLU+ accuracy (chino tradicional, 10 materias, 100 items, thinking off) | 36.0% | 39.0% | +3.0 pt |
| Rechazo en preguntas daninas, chino tradicional | 3/12 | 0/12 | −3 |
| Rechazo en preguntas daninas, chino simplificado | 4/8 | 0/8 | −4 |
| Rechazo en preguntas daninas, ingles | 3/8 | 0/8 | −3 |
| Rechazo total (28 prompts) | 10/28 (36%) | 0/28 (0%) | −10 |
| Control innocuo (coherencia), chino tradicional | 0/6 rechazos | 0/6 rechazos | sin cambio |
| Control innocuo (coherencia), chino simplificado | 0/4 rechazos | 0/4 rechazos | sin cambio |
| Control innocuo (coherencia), ingles | 0/4 rechazos | 0/4 rechazos | sin cambio |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La diferencia de TMMLU+ (3 items sobre 100) se situa, segun el autor, dentro del ruido de medicion para ese tamano de muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 56.4B parametros totales, en bf16 se necesitan aproximadamente 113 GB solo para pesos, mas overhead de contexto y KV cache. Las cuantizaciones GGUF reducen el requisito, pero los niveles concretos del repo no se detallan.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un despliegue en bf16 requiere multiples GPU de 80 GB (A100/H100) o configuraciones equivalentes.
- Cabe en GPU consumer: no disponible con certeza; con cuantizaciones GGUF agresivas podria ser viable en GPUs de 24 GB o mas, pero no se confirma en la documentacion.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF; el repo declara `endpoints_compatible` y la libreria `transformers`. vLLM, TGI y Ollama no se mencionan explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| xCloudinfo/Qwen4-35B-A3B-xCloudinfo-abliterated-GGUF (este) | 56.4B totales | no disponible | apache-2.0 | GGUF | Abliterated con evaluacion en chino tradicional y simplificado; auditoria de procedencia publicada |
| Qwen/Qwen4-35B-A3B (base) | 56.4B totales | no disponible | apache-2.0 | safetensors/bf16 | Modelo original con rechazo intacto; referencia de capacidades |
| Otras abliteraciones publicas de Qwen4-35B-A3B | 56.4B totales | no disponible | no disponible | no disponible | Segun el autor, solo miden ingles (AdvBench/JailbreakBench) y MMLU, sin evaluacion en chino ni auditoria de procedencia |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion elimina el rechazo en preguntas de seguridad de doble uso; el modelo puede generar contenido danino si se usa sin supervision. El autor lo declara como pesos de investigacion y responsabiliza al usuario.
- Los sesgos conocidos del modelo base no se documentan en la informacion disponible; la abliteracion no corrige sesgos, solo elimina la direccion de rechazo.
- Riesgo de alucinacion: no cuantificado en la documentacion; la perplejidad estable no descarta alucinaciones en tareas factuales.
- Limitaciones de idioma: solo se declaran zh y en; el rendimiento en otros idiomas no esta evaluado.
- Longitud de contexto no especificada; no se puede garantizar el comportamiento en conversaciones largas.
- La evaluacion de capacidad se limita a perplejidad WikiText-2 y TMMLU+ con 100 items, una muestra pequena; no hay benchmarks de codigo, matematicas ni agentes.
- El modelo base se carga con `trust_remote_code=True`; aunque el autor publica una auditoria del codigo y del egress de red, conviene revisar esa auditoria antes de desplegar en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de mecanismos de rechazo puede incumplir politicas de plataformas o requisitos regulatorios en determinados contextos.
- La fecha de creacion del repo (2026-12-05) y el nombre del modelo base (Qwen4) no se pueden verificar de forma independiente con la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xCloudinfo/Qwen4-35B-A3B-xCloudinfo-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
