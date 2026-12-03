# pvlabs/Hlupak-2-10M-Base

## Resumen

Hlupak-2-10M-Base es un modelo de lenguaje de tipo base, entrenado desde cero por PingVortex Labs (pvlabs), que constituye el punto de partida preentrenado de Hlupak-2-10M-Instruct. Con 9.985.792 parametros (7,9 millones sin contar los embeddings atados), es un modelo deliberadamente diminuto orientado a experimentacion con fine-tuning y a servir como linea base de investigacion, no a uso en produccion. Su funcion es continuar texto en ingles con estilo enciclopedico o de manual, con una coherencia que se degrada tras unas pocas frases.

La arquitectura sigue el diseno Qwen3: 12 capas, tamano oculto 256, 4 cabezas de atencion con 1 cabeza KV (atencion GQA), dimension de cabeza 64, MLP SwiGLU de 640 y RoPE con theta 500k. Emplea un vocabulario BPE personalizado de 8.256 tokens que incluye tokens especificos para herramientas y para el modo de razonamiento `<|think|>`. La longitud de contexto es de 8.192 tokens, un valor notable para su tamano.

Su relevancia actual es metodologica: demuestra que con una sola RTX 5060 Ti y una hora de entrenamiento (0,56B tokens) se puede obtener un modelo que ya conoce los formatos de tool calling y razonamiento paso a paso, lo que abarata el fine-tuning posterior para esas tareas. Esta publicado bajo licencia Apache 2.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (12 capas, hidden 256, 4 cabezas de atencion, 1 cabeza KV, head dim 64, MLP SwiGLU 640, RoPE theta 500k) |
| Parametros totales | 9.985.792 (7,9M sin embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors en fp16 se puede cuantizar con herramientas externas) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con la configuracion Qwen3 descrita arriba: 12 capas, atencion con 4 cabezas de consulta y una sola cabeza KV (GQA), MLP SwiGLU de dimension 640 y embeddings atados a la capa de salida. El vocabulario es un BPE propio de 8.256 tokens que incorpora tokens especiales para invocacion de herramientas y para el bloque de pensamiento `<|think|>`.

El preentrenamiento consumio 0,56B tokens en una unica RTX 5060 Ti durante una hora: primero 0,54B tokens con contexto de 1k y despues 0,02B tokens con contexto de 8k. La mezcla de datos es "knowledge-first": 40% texto web educativo, 22% articulos enciclopedicos y fichas de datos, 11% texto estilo manual, 9% comprension lectora (documento seguido de pregunta respondida a partir de el), 7% chat, 6% transcripciones sinteticas de pensamiento y busqueda, y 5% matematicas. Aproximadamente el 13% del corpus corresponde a chat, razonamiento paso a paso en etiquetas `<|think|>` y transcripciones sinteticas de busqueda y calculadora. Las preguntas de benchmark fueron eliminadas del conjunto de datos. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con estilo enciclopedico o de manual, con coherencia limitada a unas pocas frases.
- Continuacion de texto plano; no dispone de formato de chat nativo.
- Conocimiento del formato de razonamiento paso a paso mediante etiquetas `<|think|>`, adquirido en el preentrenamiento.
- Conocimiento del formato de tool calling y de transcripciones de busqueda y calculadora, lo que facilita el fine-tuning para agentes.
- Comprension lectora basica de documentos seguidos de preguntas, gracias al 9% de datos de ese tipo.
- Capacidad aritmetica muy limitada (5% de datos de matematicas).
- Capacidades multilingues: ninguna; solo ingles.
- No soporta vision ni audio.

## Casos de uso

- Linea base de investigacion en scaling laws: sirve para comparar curvas de perdida y bits por byte frente a modelos de 13M y 15,7M parametros con el mismo pipeline, aislando el efecto del numero de tokens y de la mezcla de datos.
- Fine-tuning supervisado para formato de chat: al haber visto chat y etiquetas `<|think|>` en el preentrenamiento, un SFT ligero sobre este modelo base produce un asistente conversacional minimo con muy poco coste de computo, como demuestra la existencia de Hlupak-2-10M-Instruct.
- Experimentos de tool calling en entornos academicos: el vocabulario incluye tokens de herramienta y el corpus contiene transcripciones sinteticas de busqueda y calculadora, de modo que un ajuste fino con pocos ejemplos puede ensenar al modelo a emitir llamadas estructuradas.
- Prototipado de pipelines de razonamiento multi-paso: permite validar plantillas de prompting con bloques `<|think|>` antes de escalar a modelos mayores, sin coste de inferencia apreciable.
- Educacion y divulgacion: su tamano permite ejecutarlo en cualquier portatil y mostrar en vivo como un modelo de lenguaje genera texto, alucina y pierde el hilo, lo que lo hace util en clases de introduccion a la IA.
- Pruebas de infraestructura de despliegue: sirve como carga de trabajo trivial para validar integraciones con transformers, text-generation-inference o endpoints compatibles antes de pasar a modelos reales.
- Investigacion sobre contaminacion de benchmarks: al haberse eliminado las preguntas de benchmark del corpus, es un caso de estudio controlado para medir fugas de datos en conjuntos de evaluacion.

## Benchmarks y rendimiento

Datos publicados por el autor (precision en %, mismos scripts para todos los modelos; bits per byte medido sobre el texto de validacion de Hlupak-14M, lo que favorece a ese modelo):

| Modelo base | Parametros | Preentrenamiento | Fact quiz | Holdout quiz | ARC-Easy | ARC-Challenge | HellaSwag | Bits per byte |
|---|---|---|---|---|---|---|---|---|
| Hlupak-2-10M-Base | 10,0M | 1 h, 0,56B tokens | 67,5 | 56,6 | 43,0 | 23,7 | 26,8 | 1,086 |
| Hlupak-2-13M-Base | 13,1M | 3,3 h, 1,5B tokens | 65,5 | 62,3 | 45,8 | 20,4 | 26,1 | 0,979 |
| Hlupak-14M base | 15,7M | ~67 min | 72,3 | 73,6 | 42,6 | 22,4 | 26,1 | 0,995 |

Segun el autor, ARC-Challenge y HellaSwag estan en el nivel del azar (25%) para todos los modelos de este tamano. En el holdout quiz, el test de conocimiento mas justo, Hlupak-2-10M-Base queda por debajo del modelo de 13M pese a usar un tercio de los tokens, porque parte de su capacidad se dedico a herramientas, pensamiento y contexto de 8k.

## Requisitos de hardware

- VRAM para inferencia: inferior a 100 MB en fp16 (9.985.792 parametros x 2 bytes ≈ 20 MB de pesos, mas activaciones y cache KV para 8.192 tokens, que es el componente dominante).
- GPU recomendadas: cualquier GPU consumer; el autor lo entreno en una RTX 5060 Ti. Tambien funciona en CPU sin dificultad.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con suficiente memoria compartida, y en Raspberry Pi para inferencia en CPU.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. No se documentan variantes GGUF ni recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, la generacion en GPU consumer deberia ser de miles de tokens por segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Holdout quiz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hlupak-2-10M-Base | 10,0M | 8.192 | 56,6 | Apache 2.0 | Hugging Face (pvlabs) |
| Hlupak-2-13M-Base | 13,1M | no disponible | 62,3 | no disponible | Hugging Face (pvlabs) |
| Hlupak-14M base | 15,7M | no disponible | 73,6 | no disponible | Hugging Face (pvlabs) |
| Hlupak-2-10M-Instruct | 10,0M (misma base) | 8.192 | no disponible | Apache 2.0 | Hugging Face (pvlabs) |

Los unicos comparables directos publicados son los otros modelos de la propia familia Hlupak, evaluados con los mismos scripts. No se dispone de datos de benchmarks frente a modelos tiny de otros autores (por ejemplo, variantes de SmolLM o Qwen) en la informacion proporcionada.

## Limitaciones y advertencias

- Inventa hechos y pierde el hilo del tema tras unas pocas frases; el propio autor advierte de que no se deben confiar los datos que genera.
- No es un modelo de chat: no tiene formato conversacional nativo. Para dialogo hay que usar Hlupak-2-10M-Instruct.
- Solo ingles; no es adecuado para generacion de codigo ni para tareas criticas para la seguridad.
- El conocimiento factual es muy limitado: con 0,56B tokens y 10M de parametros, el holdout quiz se queda en 56,6%, por debajo de modelos ligeramente mayores de la misma familia.
- ARC-Challenge y HellaSwag estan al nivel del azar, por lo que no sirve para tareas de razonamiento o sentido comun.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no es apto para produccion por su tasa de alucinacion y su falta de formato de chat; cualquier uso comercial requeriria fine-tuning y evaluacion propios.
- El repositorio tiene un tamano de 0,0 GB reportado y muy pocas descargas (143) y likes (1), lo que indica ausencia de validacion por parte de la comunidad.
- No se publican variantes cuantizadas ni guias de despliegue en llama.cpp u Ollama, lo que limita su uso fuera del ecosistema transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pvlabs/Hlupak-2-10M-Base
- Version instructiva: https://huggingface.co/pvlabs/Hlupak-2-10M-Instruct
- Organizacion en GitHub: https://github.com/PingVortexLabs
- Sitio web de PingVortex: https://pingvortex.com
