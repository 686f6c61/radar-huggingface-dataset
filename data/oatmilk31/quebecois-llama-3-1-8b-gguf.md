# oatmilk31/quebecois-llama-3.1-8b-gguf

## Resumen

quebecois-llama-3.1-8b-gguf es una adaptacion del modelo Meta Llama 3.1 8B Instruct, afinada por el usuario oatmilk31 y distribuida en formato GGUF para su uso con llama.cpp y Ollama. El nombre sugiere un ajuste orientado al frances de Quebec, aunque la model card no documenta explicitamente el dataset de afinamiento ni el objetivo concreto del entrenamiento. El modelo parte de la base Llama 3.1 8B Instruct, una arquitectura transformer densa de 8.030 millones de parametros con una ventana de contexto nativa de 128.000 tokens.

La relevancia de esta publicacion es principalmente practica: ofrece los pesos en cuantizacion Q4_K_M (aproximadamente 4,9 GB), lo que permite ejecutar un modelo de 8B en GPUs de consumo como una RTX 3060 de 12 GB o incluso en equipos con 8 GB de VRAM. Incluye un Modelfile de Ollama y sigue el formato de plantilla Jinja que llama.cpp espera para el chat template de Llama 3.1.

No obstante, el repositorio presenta senales de baja madurez: cero descargas, cero likes, licencia no declarada y ausencia de documentacion sobre el proceso de entrenamiento, los datos utilizados o las evaluaciones realizadas. Cualquier uso en produccion deberia tratarse con cautela hasta verificar la calidad del ajuste y los terminos legales aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Meta Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1; no confirmado en la model card) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible (presumiblemente frances e ingles por la base Llama 3.1; no declarado) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors como origen del afinamiento) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con 32 capas, atencion por cabezas agrupadas (GQA) con 8 cabezas KV, embeddings rotatorios (RoPE) y normalizacion RMSNorm. El modelo original fue entrenado por Meta sobre aproximadamente 15 billones de tokens y posteriormente alineado mediante SFT y RLHF con DPO. La ventana de contexto de 128.000 tokens se logra mediante ajuste de RoPE.

Sobre el proceso de afinamiento especifico de esta version no hay informacion en la model card: no se indica el numero de tokens de entrenamiento, la composicion del dataset, si se aplico LoRA/QLoRA o un fine-tuning completo, ni si hubo etapas de RLHF o DPO adicionales. La unica informacion tecnica concreta es que el entrenamiento y la conversion a GGUF se realizaron con Unsloth, y que se ajusto el comportamiento del token BOS para compatibilidad con GGUF. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Llama 3.1 Instruct.
- Razonamiento basico y respuesta a instrucciones en formato chat (chat template de Llama 3.1 via Jinja).
- Generacion de codigo y matematicas a nivel de un modelo 8B de su generacion.
- Soporte de tool calling / function calling heredado de Llama 3.1 Instruct (no verificado tras el afinamiento).
- Capacidades multilingues de Llama 3.1 (8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), presumiblemente reforzadas en frances de Quebec, aunque no declarado.
- Despliegue sencillo via llama.cpp (`llama-cli`), llama-server y Ollama mediante el Modelfile incluido.
- No se declaran capacidades de vision, audio ni modo "thinking" explicito.

## Casos de uso

- Prototipado local de asistentes conversacionales en frances de Quebec: el modelo puede desplegarse con Ollama o llama.cpp en una estacion de trabajo y usarse para probar respuestas en registro quebecois antes de invertir en infraestructura mayor.
- Chatbot de atencion al cliente en frances canadiense: con 128.000 tokens de contexto (heredados) puede gestionar conversaciones largas y documentacion de soporte en una sola sesion, siempre que se valide la calidad del ajuste.
- Generacion de codigo en entornos con GPU de consumo: la cuantizacion Q4_K_M permite ejecutar el modelo en una RTX 3060/4060 Ti y usarlo como asistente de programacion local sin enviar codigo a la nube.
- Educacion y tutoria en frances: util para generar ejercicios, explicaciones y resumenes de material didactico en frances quebecois, con la ventaja de ejecucion offline.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre contratos o informes de hasta decenas de miles de tokens, aprovechando la ventana extendida de Llama 3.1.
- Traduccion y adaptacion de contenido al frances de Quebec: el ajuste puede emplearse para localizar textos del frances metropolitano al registro quebecois, con revision humana obligatoria por el riesgo de alucinacion.
- Base para experimentacion con Unsloth: al estar entrenado y convertido con Unsloth, sirve como punto de partida para nuevos afinamientos LoRA en el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,9 GB para el archivo Q4_K_M, mas overhead de contexto KV cache (crece con la longitud de contexto; a 8.000 tokens puede anadir 1-2 GB adicionales).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M; en 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF. No se ha publicado version para vLLM o TGI en este repositorio.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y del backend. Como referencia orientativa, un 8B en Q4_K_M suele generar entre 20 y 60 tokens/s en GPUs de consumo modernas, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| quebecois-llama-3.1-8b-gguf | 8,03B | 128.000 (heredado) | no disponible | GGUF en HF |
| Meta Llama 3.1 8B Instruct | 8,03B | 128.000 | Llama 3.1 Community License | safetensors y GGUF oficiales |
| Mistral 7B Instruct | 7,24B | 32.000 | Apache 2.0 | safetensors y GGUF |
| Qwen2.5 7B Instruct | 7,62B | 128.000 | Apache 2.0 | safetensors y GGUF |

La comparativa de rendimiento no puede establecerse porque no hay benchmarks publicados para este ajuste. Frente a Llama 3.1 8B Instruct oficial, la diferencia es el afinamiento (presuntamente en frances de Quebec) y la cuantizacion unica disponible; frente a Mistral 7B y Qwen2.5 7B, la ventaja principal es la ventana de contexto de 128.000 tokens y la licencia, que en este caso no esta declarada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; la licencia de Llama 3.1 Community License impone restricciones (por ejemplo, a empresas con mas de 700 millones de usuarios mensuales) que probablemente se hereden, pero no esta confirmado.
- Sin documentacion del dataset de afinamiento: no se puede evaluar el riesgo de sesgos introducidos, la calidad del frances de Quebec ni la posible contaminacion de datos.
- Riesgo de alucinacion: inherente a los modelos 8B; el afinamiento puede haber degradado capacidades de instruccion o tool calling de la base.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- Solo una cuantizacion (Q4_K_M): no hay opciones de mayor precision (Q8_0, F16) ni de menor tamano (Q3, Q2) en el repositorio.
- Idiomas no declarados: el soporte real del frances de Quebec no esta verificado; podria limitarse a un tono superficial sin dominio lexico profundo.
- Comportamiento del token BOS modificado: puede causar diferencias sutiles en la tokenizacion respecto a la version original de Llama 3.1; conviene validar con el chat template Jinja.
- Fecha de creacion futura (2026-12-10): metadato anomalo que sugiere un repositorio de prueba o un error de publicacion; tratar con escepticismo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oatmilk31/quebecois-llama-3.1-8b-gguf
- Unsloth (herramienta de entrenamiento y conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia): https://github.com/ggerganov/llama.cpp
- Modelo base Meta Llama 3.1 8B Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
