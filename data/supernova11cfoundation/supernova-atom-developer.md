# Supernova11cfoundation/Supernova-Atom-Developer

## Resumen

Supernova-Atom-Developer es un modelo de lenguaje causal decoder-only de tipo base, desarrollado por Supernova AI and Software Foundations (bajo el identificador Supernova11cfoundation en Hugging Face). Se trata de un modelo experimental de muy pequeno tamano, con 8,916,224 parametros (8,916M), disenado especificamente para la prediccion de siguiente token sobre prefijos de codigo en 13 lenguajes de programacion y consulta. No es un asistente de codigo instruido: no sigue instrucciones en lenguaje natural ni garantiza codigo ejecutable.

El modelo emplea una arquitectura transformer decoder-only clasica con 6 capas, hidden size de 256, 8 cabezas de atencion de dimension 32, SwiGLU con tamano intermedio 704, normalizacion RMSNorm y codificacion posicional RoPE con theta 10,000. El vocabulario es de 16,000 tokens mediante BPE a nivel de byte, con embeddings de entrada y salida atados. La longitud maxima de contexto es de 512 tokens.

Su relevancia es fundamentalmente educativa y de investigacion: sirve como checkpoint de partida para experimentos controlados de entrenamiento y evaluacion de modelos decoder-only pequenos, y como caso de estudio de las limitaciones de los modelos base entrenados exclusivamente con codigo. El modelo fue entrenado durante 19,000 pasos sobre 311,296,000 tokens extraidos de bloques de codigo del dataset `nampdn-ai/tiny-codes`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (base pretrained) |
| Parametros totales | 8,916,224 (8,916M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado en codigo de 13 lenguajes de programacion) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`pytorch_model.bin`); no se han subido los artefactos de runtime |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 16,000 |
| Hidden size | 256 |
| Capas transformer | 6 |
| Cabezas de atencion | 8 |
| Dimension de cabeza | 32 |
| Tamano intermedio SwiGLU | 704 |
| Codificacion posicional | RoPE, theta 10,000 |
| Normalizacion | RMSNorm, epsilon 1e-5 |
| Embeddings | Atados entrada/salida |
| Pasos de entrenamiento | 19,000 |
| Tokens procesados | 311,296,000 |
| Mejor validation loss registrada | 1.5633 |
| Validation loss de evaluacion | 1.5691 |
| Perplejidad de evaluacion | 4.8023 |
| Tokenizer | BPE a nivel de byte, tokens especiales PAD, UNK, BOS, EOS |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only causal de 6 capas con atencion multi-cabeza de 8 cabezas (dimension 32 por cabeza), bloque feed-forward SwiGLU con tamano intermedio 704, RMSNorm con epsilon 1e-5 y RoPE con theta 10,000 para la codificacion posicional. Los embeddings de entrada y salida estan atados, lo que reduce el numero de parametros. La implementacion usada durante el entrenamiento se denomina `SupernovaTinyArcDeveloper`, y el repositorio preve un archivo `modeling_atom.py` para la definicion del modelo.

El entrenamiento se realizo sobre bloques de codigo extraidos del campo `response` del dataset `nampdn-ai/tiny-codes`, sin incluir el texto de los prompts. El dataset contenia 1,183,440 muestras de codigo, con un split 98%/2% de entrenamiento/validacion y semilla 42. Las 13 categorias cubiertas son Rust, TypeScript, Python, JavaScript, Julia, Bash, C#, Ruby, Java, Go, C++, SQL y Cypher. El modelo proceso 311,296,000 tokens a lo largo de 19,000 pasos. No se menciona en la informacion disponible el uso de RLHF, DPO ni ninguna fase de alineacion o instruccion; se trata de un modelo estrictamente base.

No se documentan innovaciones tecnicas destacables como decodificacion especulativa, atencion lineal o modos de razonamiento. La model card unicamente describe el flujo de generacion nativo en PyTorch con muestreo top-p (0.90) y temperatura 0.8 sobre la ventana de contexto de 512 tokens.

## Capacidades

- Prediccion de siguiente token sobre prefijos de codigo en 13 lenguajes: Rust, TypeScript, Python, JavaScript, Julia, Bash, C#, Ruby, Java, Go, C++, SQL y Cypher.
- Continuacion de fragmentos de codigo con sintaxis reconocible y patrones de lenguaje aprendidos.
- Exploracion de patrones sintacticos aprendidos entre los lenguajes incluidos.
- Generacion de texto limitada al dominio de codigo; no es un modelo de proposito general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- No sigue instrucciones en lenguaje natural de forma fiable.
- Capacidades multilingues limitadas al codigo; los idiomas naturales no estan disponibles en la informacion.

## Casos de uso

- Investigacion educativa sobre modelos decoder-only pequenos: el checkpoint permite estudiar el comportamiento de un transformer de 8,9M de parametros entrenado solo con codigo, analizando curvas de perdida y perplejidad en un entorno controlado y reproducible.
- Punto de partida para fine-tuning controlado: al ser un modelo base con vocabulario y configuracion documentados, sirve como inicializacion para experimentos de ajuste supervisado en tareas de codigo acotadas, siempre con validacion posterior.
- Estudio de mezcla de sintaxis entre lenguajes: la model card documenta que el modelo mezcla sintaxis de distintos lenguajes, lo que lo convierte en un caso practico para investigar como un vocabulario compartido de 16,000 tokens afecta a la separacion de lenguajes en modelos pequenos.
- Analisis de generacion de SQL: permite examinar como un modelo pequeno reconoce clausulas SQL (`WHERE`, `JOIN`, `GROUP BY`, `ORDER BY`, `LIMIT`) sin producir consultas correctas, util para estudiar la diferencia entre reconocimiento sintactico y correccion semantica.
- Docencia sobre limitaciones de los modelos base: sirve para demostrar en clase por que un modelo base no equivale a un asistente de codigo, ilustrando fallos como repeticion de alias, condiciones contradictorias y fragmentos incompletos.
- Evaluacion de pipelines de decodificacion: el snippet de la model card (top-p 0.90, temperatura 0.8, ventana de 512 tokens) permite comparar estrategias de muestreo sobre un modelo de muy bajo coste computacional.
- Prototipado de infraestructura de inferencia en PyTorch nativo: util para validar flujos de carga de checkpoint, tokenizer BPE y generacion autoregresiva antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible son la validation loss y la perplejidad, no benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Valor |
|---|---|
| Validation loss (mejor registrada) | 1.5633 |
| Validation loss (evaluacion) | 1.5691 |
| Perplejidad de evaluacion | 4.8023 |
| Ventanas de validacion | 1,000 (512,000 tokens) |

La evaluacion se realizo sobre 1,000 ventanas de validacion (512,000 tokens) y genero continuaciones crudas a partir de un prefijo de codigo por categoria. La propia model card advierte que las muestras de generacion son un diagnostico inicial y que un prefijo por lenguaje es insuficiente para extraer conclusiones robustas. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para los 8,9M de parametros, dado que el checkpoint ocupa aproximadamente 36 MB en fp32; en fp16 o bf16 se reduce a unos 18 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la model card solo documenta inferencia nativa en PyTorch con `torch.load` y el modulo `modeling_atom.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no haberse subido los artefactos de runtime (implementacion, configuracion, tokenizer y checkpoint) el flujo no es ejecutable todavia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. Como referencia estructural, se puede contrastar con otros modelos base de codigo de muy pequeno tamano, aunque sin cifras de rendimiento comparables:

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supernova-Atom-Developer | 8,916M | 512 | Base, solo codigo | No disponible | Pesos no subidos aun |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay informacion suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- Es un modelo base, no un asistente instruido: no sigue instrucciones en lenguaje natural de forma fiable.
- Puede generar sintaxis de codigo verosimil sin logica de programa correcta.
- Tiende a continuar con codigo no relacionado con el prefijo proporcionado.
- Mezcla sintaxis de distintos lenguajes de programacion en una misma generacion.
- Repite alias, clausulas o sentencias.
- Produce SQL invalido o codigo con errores de tipos y variables; la model card cita condiciones contradictorias, alias de tabla duplicados y clausulas `LIMIT` repetidas.
- Puede detenerse con un fragmento de codigo incompleto.
- Contexto maximo de solo 512 tokens, insuficiente para archivos o funciones largas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: alto en el sentido de generar codigo plausible pero incorrecto; la model card insiste en revisar, probar y validar siempre la salida.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede confirmar su permisividad.
- Los artefactos de runtime (implementacion `modeling_atom.py`, configuracion, tokenizer y checkpoint) no se han subido al repositorio, por lo que el snippet de uso es solo una plantilla no ejecutable.
- No se debe ejecutar la salida del modelo contra sistemas de produccion o bases de datos sin inspeccion previa.
- La evaluacion se basa en un unico prefijo por lenguaje, lo que limita la validez de las conclusiones sobre calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Supernova11cfoundation/Supernova-Atom-Developer
- Dataset de entrenamiento: `nampdn-ai/tiny-codes` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
