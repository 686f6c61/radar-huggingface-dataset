# reaperdoesntknow/DistilQwen3-1.7B-uncensored

## Resumen

DistilQwen3-1.7B-uncensored es un modelo de generacion de texto de 2.031.739.904 parametros (aproximadamente 2,03 mil millones) desarrollado por el usuario reaperdoesntknow bajo la etiqueta Convergent Intelligence LLC: Research Division. Se trata de un ajuste fino por instrucciones (SFT) sobre el modelo base reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B, que a su vez es un proceso de destilacion de conocimiento desde un modelo mayor de tipo Mixture-of-Experts (30B-A3B) hacia la familia Qwen3 de 1.7B. El modelo se distribuye en formato safetensors y esta pensado para su uso con la libreria transformers.

La propuesta del autor es una cadena de destilacion en dos etapas: primero se destila un MoE grande hacia un denso de 1.7B, y despues se aplica un SFT adicional con caracter "uncensored", es decir, sin el alineamiento de rechazo tipico de los modelos comerciales. El modelo se etiqueta explicitamente como orientado a edge (dispositivos con recursos limitados) y a generacion conversacional, lo que lo situa en la categoria de modelos pequenos desplegables en hardware de consumo.

La relevancia actual del modelo es limitada pero concreta: ofrece una alternativa de 2B parametros con licencia no declarada, sin benchmarks publicados y con una model card generica, por lo que su valor practico depende de la validacion empirica por parte del usuario. La ficha que sigue documenta lo que se puede afirmar con la informacion disponible y marca explicitamente todo lo que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), densa |
| Parametros totales | 2.031.739.904 (aprox. 2,03B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B |
| Tamano del repositorio | 4,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de aproximadamente 2,03 mil millones de parametros, heredado de la familia Qwen3. La model card no documenta la configuracion interna (numero de capas, dimension oculta, cabezas de atencion, tipo de atencion ni ventana de contexto), por lo que estos detalles deben consultarse en el modelo base o en la documentacion oficial de Qwen3. El pipeline declarado es text-generation y la libreria de referencia es transformers, con soporte adicional para text-generation-inference segun las etiquetas del repositorio.

El entrenamiento se articula en dos fases segun los metadatos: una destilacion de conocimiento (knowledge-distillation) desde un profesor de tipo MoE 30B-A3B hacia el modelo denso de 1.7B, y posteriormente un ajuste fino supervisado (SFT) mediante TRL que da lugar a la variante "uncensored". La model card menciona un marco teorico propio denominado Discrepancy Calculus (DISC), descrito como un formalismo de teoria de la medida que descompone la distribucion de salida del profesor en componentes suaves, de salto y de Cantor. No se publican detalles verificables sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el uso de RLHF/DPO ni los hiperparametros concretos del SFT.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La etiqueta "edge" sugiere que el modelo esta pensado para inferencia en dispositivos con poca memoria, pero no se aportan mediciones de latencia ni de throughput.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Generacion de texto general y continuacion de prompts, con el pipeline text-generation.
- Ajuste fino por instrucciones (SFT) mediante TRL, lo que implica cierta capacidad de seguir instrucciones, aunque no se documenta su calidad.
- Orientacion a despliegue en entornos edge por su tamano reducido (aprox. 2B parametros).
- Compatibilidad declarada con text-generation-inference y endpoints compatibles, lo que facilita su integracion en servicios de inferencia.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: con aproximadamente 2B parametros, el modelo se puede cargar en una GPU de consumo y usarse para iterar sobre prompts y flujos conversacionales sin depender de APIs externas.
- Despliegue en dispositivos edge con memoria limitada: su tamano permite ejecutarlo en equipos con 4-8 GB de VRAM en cuantizaciones de 4-8 bits, adecuado para aplicaciones de escritorio o embebidas que requieran privacidad de datos.
- Generacion de texto creativo sin filtros de rechazo: la variante "uncensored" esta pensada para escenarios donde el alineamiento comercial resulta restrictivo (ficcion, role-play, escritura experimental), siempre que el usuario asuma la responsabilidad del contenido.
- Base para ajuste fino posterior: al ser un modelo pequeno y con SFT ya aplicado, sirve como punto de partida para tareas especificas de dominio con coste de entrenamiento bajo.
- Experimentacion en investigacion sobre destilacion: la cadena profesor MoE 30B-A3B a estudiante denso 1.7B es un caso de estudio util para medir la perdida de capacidad en compresion de modelos.
- Servicio de inferencia ligero con TGI: la compatibilidad declarada con text-generation-inference permite montar un endpoint HTTP para pruebas de integracion en pipelines de aplicaciones.
- Filtrado y clasificacion de texto en lote: para tareas de etiquetado simple o resumen corto, un modelo de 2B puede procesar volumenes altos con coste computacional reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion cuantitativa, y tampoco se aportan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 4,1 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 6-8 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,1-2,5 GB para pesos, con overhead adicional.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1,1-1,5 GB para pesos, con overhead adicional.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor concurrencia. Cabe en GPUs de consumo de gama media con 8 GB o mas en FP16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (referencia), text-generation-inference (declarado en etiquetas), y previsiblemente llama.cpp/Ollama si se generan conversiones GGUF, aunque el repositorio solo distribuye safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored | 2,03B | no disponible | no disponible | safetensors | Destilado de un MoE 30B-A3B, SFT sin alineamiento de rechazo |
| Qwen3-1.7B (oficial) | aprox. 1,7B | no disponible en esta ficha | Apache 2.0 (segun publicacion oficial de Qwen) | safetensors, GGUF | Modelo base de referencia de la familia, con alineamiento estandar |
| Llama 3.2 1B Instruct | aprox. 1,2B | 128K (segun publicacion oficial) | Llama 3.2 Community License | safetensors, GGUF | Alternativa pequena con licencia restrictiva para ciertos usos |
| Gemma 2 2B Instruct | aprox. 2,6B | 8K (segun publicacion oficial) | Gemma Terms of Use | safetensors, GGUF | Alternativa de Google con contexto mas corto |

La comparacion cuantitativa de rendimiento no es posible porque el modelo no publica benchmarks. En terminos de licencia, la ausencia de declaracion explicita en este modelo es una desventaja frente a alternativas con licencias conocidas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en tareas estandar, por lo que su rendimiento real es desconocido.
- Model card generica: la mayoria de secciones del README son plantillas sin rellenar, incluyendo datos de entrenamiento, hiperparametros y evaluacion.
- Licencia no declarada: no se especifican terminos de uso comercial, lo que impide asumir permisos de redistribucion o explotacion en produccion.
- Idiomas no declarados: se desconoce la cobertura multilingue y el comportamiento en castellano.
- Contexto no documentado: no se puede planificar su uso en tareas de contexto largo sin verificar experimentalmente la ventana efectiva.
- Riesgo de alucinacion: como todo modelo generativo de 2B parametros, la tasa de alucinacion previsible es alta en tareas de conocimiento factual.
- Variante "uncensored": la ausencia de alineamiento de rechazo implica mayor riesgo de generar contenido inapropiado, ofensivo o inseguro; requiere moderacion externa en cualquier despliegue publico.
- Sesgos: no documentados; al no publicarse la composicion del dataset, no se pueden evaluar sesgos de genero, raza o ideologia.
- Trazabilidad limitada: el autor es un usuario individual y el marco teorico citado (Discrepancy Calculus) no cuenta con publicacion revisada por pares en la informacion disponible.
- Cadena de destilacion opaca: no se detalla el profesor exacto, el volumen de datos de destilacion ni el procedimiento de SFT, lo que dificulta reproducir o auditar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Repositorio TRL: https://github.com/huggingface/trl
- Documentacion de text-generation-inference: https://github.com/huggingface/text-generation-inference
- Familia Qwen3 (referencia del modelo base): https://huggingface.co/Qwen
