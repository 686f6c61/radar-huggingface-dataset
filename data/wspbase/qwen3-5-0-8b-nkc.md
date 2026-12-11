# wspbase/qwen3.5-0.8b-nkc

## Resumen

Qwen3.5-0.8B-NKC es un modelo derivado de Qwen/Qwen3.5-0.8B, publicado por el autor Michiel (MichielH) y distribuido en un espejo gestionado por wspbase bajo el flujo de trabajo `wspflow`. No se trata de un modelo entrenado desde cero, sino de una edicion quirurgica de pesos (*weight-space programming*) que modifica solo 4 tensores del modelo base sin anadir parametros nuevos, con verificacion de que el resultado es bit-exacto en `bf16` respecto al release original. El objetivo es transferir conocimiento especifico (razonamiento matematico, aritmetica, seguimiento de instrucciones y percepcion fisica/espacial) a un modelo pequeno de 0.8B sin reentrenamiento.

La relevancia de esta ficha es doble: por un lado, demuestra una tecnica de edicion de pesos que mejora drasticamente capacidades concretas de un modelo pequeno (por ejemplo, MATH-500 pasa del 6% al 53% en modo thinking, y GSM8K del 16% al 76%); por otro, el espejo en wspbase distribuye el resultado como un parche `.safetensors` de 6.50 MB en lugar de los 1.75 GB del modelo completo, lo que simplifica su aplicacion sobre el modelo base mediante la libreria `wspflow`.

El modelo conserva la naturaleza multimodal del base (pipeline `image-text-to-text`) e incluye modificaciones en la capa `visual.merger` que afectan a la percepcion de profundidad y a un canal fisico denominado Push-T. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen/Qwen3.5-0.8B); edicion de pesos sobre 4 tensores |
| Parametros totales | 0.8B (heredados del modelo base; 0 parametros anadidos) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el parche se distribuye en `bf16` bit-exacto) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (parche `patch.safetensors` de 6.50 MB; modelo completo reconstruible via `wspflow`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal con torre visual (`model.visual.merger`) y un tronco de lenguaje (`model.language_model.layers`). La intervencion no entrena el modelo: aplica deltas dispersos sobre pesos existentes. Concretamente, se editan 64 columnas (delta disperso) en `layers.15.mlp.down_proj.weight` y `layers.19.mlp.down_proj.weight`, y se reemplazan los tensores `visual.merger.linear_fc2.weight` (`[1024, 3072]`) y `visual.merger.linear_fc2.bias` (`[1024]`) para introducir informacion de profundidad y un canal fisico Push-T.

La verificacion reportada por el autor indica que los 4 tensores editados son 100% bit-exactos en `bf16` (`torch.equal == True`) respecto al release original de MichielH. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO, ya que el proceso es de edicion de pesos y no de entrenamiento convencional. La innovacion tecnica destacable es precisamente el flujo `wspflow` de *weight-space programming*, que permite distribuir mejoras como parches de pocos megabytes en lugar de checkpoints completos.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con mejoras sustanciales en matematicas y aritmetica segun los resultados del autor.
- Razonamiento matematico: MATH-500 en modo thinking pasa del 6% al 53%.
- Aritmetica y problemas de palabras: GSM8K en modo thinking pasa del 16% al 76%.
- Seguimiento de instrucciones estrictas: IFEval strict en modo thinking pasa del 20% al 62%.
- Percepcion visual y espacial: capacidad image-text-to-text heredada del base, con mejoras en tareas de profundidad (NYU Depth) y en el razonamiento fisico Push-T.
- Razonamiento fisico sobre escenas: responde a preguntas del tipo "will the pusher move the block?" con una precision reportada del 88-89% frente al 50% del original.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el modo thinking esta documentado, pero no se detalla orquestacion de agentes).

## Casos de uso

- Tutoria de matematicas de nivel escolar y preuniversitario: el salto en GSM8K (16% a 76%) y MATH-500 (6% a 53%) lo hace util para resolver problemas paso a paso en modo thinking, con la ventaja de que el modelo cabe en hardware modesto.
- Correccion automatica de ejercicios aritmeticos y de algebra basica: puede integrarse en pipelines de evaluacion donde se necesita verificar respuestas numericas y explicar el razonamiento, aprovechando el modo thinking.
- Asistentes de vision para robotica ligera o simulacion: la mejora en Push-T y en NYU Depth sugiere uso en tareas de estimacion de profundidad y razonamiento fisico sobre imagenes, por ejemplo para planificar empujes de objetos en entornos simulados.
- Generacion de respuestas con instrucciones estrictas: el incremento en IFEval strict (20% a 62%) lo hace adecuado para tareas de extraccion de datos o formateo de salida donde el cumplimiento de formato es critico.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 0.8B con licencia Apache 2.0, sirve para validar ideas de producto antes de escalar a modelos mayores.
- Investigacion en edicion de pesos: el parche de 6.50 MB y el flujo `wspflow` permiten reproducir y auditar la intervencion, lo que lo convierte en un caso de estudio para tecnicas de *weight-space programming* y transferencia de conocimiento.
- Despliegue de demos multimodales en local: la naturaleza image-text-to-text y el tamano reducido permiten ejecutar demostraciones de vision-lenguaje en una sola GPU consumer, aunque la informacion disponible no detalla requisitos exactos.

## Benchmarks y rendimiento

Resultados reportados por el autor en el release original (modo thinking donde se indica):

| Benchmark | Original (Qwen3.5-0.8B) | Qwen3.5-0.8B-NKC |
|---|---:|---:|
| MATH-500 (thinking) | 6% | 53% |
| GSM8K (thinking) | 16% | 76% |
| IFEval strict (thinking) | 20% | 62% |
| Push-T ("will the pusher move the block?") | 50% | 88-89% |
| NYU Depth ("which point is farther?") | 75.3% | 82.6% |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval) ni comparaciones con modelos de la misma categoria distintas del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de 0.8B en `bf16` requiere aproximadamente 1.6 GB solo para pesos, mas overhead de activaciones y cache KV; la informacion proporcionada no confirma cifras exactas.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es compatible con GPUs consumer, pero no se detallan modelos concretos.
- Cabe en GPU consumer: si, por el tamano de 0.8B, aunque la informacion no especifica modelos ni configuraciones probadas.
- Opciones de despliegue: la model card documenta `wspflow` (`pip install wspflow`) para aplicar el parche sobre el modelo base y reconstruir el checkpoint. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Qwen3.5-0.8B-NKC (este) | 0.8B | no disponible | Apache 2.0 | Hugging Face (espejo wspbase) | Edicion de pesos; mejoras en MATH-500, GSM8K, IFEval strict, Push-T y NYU Depth |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | no disponible | Apache 2.0 | Hugging Face | Modelo original sin editar; referencia de partida de los benchmarks |
| MichielH/Qwen3.5-0.8B-NKC (original) | 0.8B | no disponible | Apache 2.0 | Hugging Face | Release original del que este espejo es copia bit-exacta |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de 0.8B de la misma categoria (por ejemplo variantes de Llama, Gemma o Phi) ni de sus metricas.

## Limitaciones y advertencias

- Modelo derivado de un base de 0.8B: aunque las mejoras en benchmarks son notables, el techo de capacidad general sigue siendo el de un modelo pequeno; no debe asumirse un rendimiento equivalente a modelos de mayor tamano.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es esperable en un modelo de 0.8B, especialmente fuera de los dominios reforzados (matematicas, instrucciones, vision fisica).
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La edicion se limita a 4 tensores; capacidades no cubiertas por esos tensores no se benefician de la mejora y podrian haberse visto afectadas negativamente, aunque el autor no reporta regresiones.
- Dependencia de la herramienta `wspflow`: el uso requiere instalar la libreria y aplicar el parche sobre el modelo base, lo que anade un paso frente a cargar un checkpoint completo.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribucion al autor original (MichielH) y al modelo base (Qwen).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado; no hay evidencia independiente de los resultados reportados.
- El tamano del repo figura como 0.0 GB, coherente con un parche de 6.50 MB, pero no incluye los pesos completos del modelo.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/wspbase/qwen3.5-0.8b-nkc
- Release original: https://huggingface.co/MichielH/Qwen3.5-0.8B-NKC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Libreria `wspflow`: se instala con `pip install wspflow` (no se proporciona URL de repositorio en la informacion disponible)
- Contacto del autor original: michiel@4mlabs.io
