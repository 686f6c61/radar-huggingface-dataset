# uncharted-intelligence/Nabu-2B

## Resumen

Nabu-2B es un modelo de lenguaje especializado en demostracion formal de teoremas sobre Lean 4, desarrollado por Uncharted Intelligence. Su tarea concreta es la prediccion de la siguiente tactica en una prueba: recibe el estado de prueba tal y como lo muestra Lean (hipotesis y objetivos) y devuelve una tactica o un bloque corto de tacticas. Es el modelo pequeno de la familia Nabu, que incluye tambien Nabu-27B.

Tecnicamente es un finetune del componente de texto de Qwen/Qwen3.5-2B, con 2.390.384.448 parametros almacenados (aproximadamente 2,39 mil millones) y un repositorio de 4,8 GB en formato safetensors. La arquitectura se etiqueta en el Hub como qwen3_5_text y el pipeline es text-generation. El modelo esta orientado a la investigacion en matematicas formales y a la automatizacion de tacticas dentro de entornos de demostracion interactiva.

Su relevancia actual radica en que la demostracion automatica en asistentes formales como Lean 4 exige modelos capaces de emitir tacticas sintacticamente validas y contextualmente coherentes con el estado de prueba, una tarea distinta de la generacion de texto general. Nabu-2B ofrece una alternativa compacta (2B) frente a modelos mucho mayores, con licencia Apache 2.0 y codigo de inferencia publico, lo que facilita su integracion en bucles de busqueda de pruebas y en pipelines de verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (tag qwen3_5_text); finetune del componente de texto de Qwen/Qwen3.5-2B |
| Parametros totales | 2.390.384.448 (aprox. 2,39 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 4,8 GB) |
| Idiomas soportados | No disponible (orientado a tacticas de Lean 4, con sintaxis y simbolos matematicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Nabu-2B se construye mediante post-entrenamiento (finetune) del componente de texto de Qwen/Qwen3.5-2B, segun indica la model card. El modelo base pertenece a la familia Qwen 3.5, y el tag del Hub lo clasifica como qwen3_5_text, es decir, un transformer de generacion de texto. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mecanismos de atencion especificos ni sobre si se aplicaron tecnicas como decodificacion especulativa.

Respecto a los datos de entrenamiento, la informacion disponible no detalla el volumen de tokens, la composicion del dataset ni si se emplearon metodos como RLHF, DPO u otros algoritmos de alineacion. La model card si especifica el protocolo de uso: para uso directo con Transformers se debe anadir `:::` al estado de prueba sin espacios intermedios, tokenizar una sola vez con `add_special_tokens=False`, no aplicar plantilla de chat y detener la generacion en `<|endoftext|>` (ID de token 248044) o en un `:::` generado. La innovacion principal es, por tanto, la especializacion del modelo en la prediccion de tacticas de Lean 4 y el formato de entrada-salida disenado para ello, mas que cambios arquitectonicos novedosos.

## Capacidades

- Prediccion de la siguiente tactica en Lean 4 a partir del estado de prueba (hipotesis y objetivos tal y como los muestra Lean).
- Generacion de bloques cortos de tacticas, no solo tacticas individuales.
- Soporte de muestreo multiple: la API `suggest` acepta parametros como `samples`, `temperature` y `seed`, y existe `suggest_batch` para procesar varios objetivos a la vez.
- Ejecucion en Apple Silicon mediante el flag `--device mps` del cliente oficial.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Capacidades multilingues no documentadas; el dominio funcional es la sintaxis de Lean 4 y notacion matematica.

## Casos de uso

- Automatizacion de tacticas en Lean 4: dada una lista de objetivos generados por Lean, Nabu-2B propone la siguiente tactica; el cliente oficial permite procesar varios objetivos con `suggest_batch`, lo que encaja en bucles de busqueda de pruebas.
- Asistencia en editores e IDE de Lean: el modelo puede sugerir tacticas contextuales mientras el usuario escribe una demostracion, a partir del estado de prueba que el asistente pasa al modelo.
- Generacion de candidatos para busqueda guiada: con `samples=4` y `temperature=1.3`, como muestra el ejemplo de la model card, se pueden producir varias tacticas alternativas por objetivo para que un planificador explore distintas ramas.
- Evaluacion y entrenamiento por refuerzo: el modelo actua como politica de sugerencia de tacticas dentro de entornos que recompensan las pruebas verificadas, gracias a su tamano compacto (2,39 mil millones de parametros).
- Verificacion de demostraciones asistida: para una prueba existente, el modelo puede proponer tacticas que un verificador ejecuta de forma aislada; la model card recomienda tratar las tacticas generadas como codigo no confiable y ejecutarlo en sandbox.
- Educacion en matematicas formales: el modelo sirve para mostrar tacticas posibles en un estado de prueba concreto, lo que ayuda a estudiantes a comparar enfoques de demostracion.
- Integracion en pipelines de formalizacion: para proyectos que traducen enunciados matematicos a Lean 4, Nabu-2B puede proponer los pasos intermedios de la prueba tras generar el enunciado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso de los archivos: la model card indica que se necesitan aproximadamente 4,8 GB para los pesos, mas memoria adicional para la inferencia.
- VRAM estimada para inferencia: no disponible de forma detallada; con pesos en safetensors de 4,8 GB, la memoria de inferencia debe sumar el espacio de activaciones, el cache de contexto y la sobrecarga del runtime. No hay cuantizaciones publicadas que permitan estimar variantes de menor precision.
- GPU recomendadas: no disponible. No se publican recomendaciones especificas de A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el tamano en disco (4,8 GB) es compatible con GPU de consumo de gama alta en precision de almacenamiento, pero no hay cifras verificadas de VRAM.
- Apple Silicon: soporte explicito mediante `--device mps`.
- Opciones de despliegue: el repositorio oficial https://github.com/Uncharted-Intelligence/nabu (cliente `nabu.py` y API Python), Transformers (protocolo de tokenizacion propio), endpoints compatibles segun el tag `endpoints_compatible` del Hub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nabu-2B | 2,39 mil millones | No disponible | Prediccion de tacticas en Lean 4 | Apache 2.0 | Hugging Face y codigo en GitHub |
| Nabu-27B | No disponible en esta ficha | No disponible | Prediccion de tacticas en Lean 4 | No disponible en esta ficha | Hugging Face (enlace en la model card) |
| Qwen/Qwen3.5-2B (modelo base) | No disponible en esta ficha | No disponible | Generacion de texto general | No disponible en esta ficha | Hugging Face |

Ademas de Nabu-27B y del modelo base, no se dispone de datos comparativos de otros modelos especializados en Lean 4 en la informacion proporcionada.

## Limitaciones y advertencias

- Las tacticas generadas no constituyen una prueba verificada: la model card advierte de que hay que comprobar la prueba completa en Lean contra el enunciado original.
- Las tacticas deben tratarse como codigo no confiable; cualquier ejecucion automatizada debe hacerse en sandbox.
- No se documentan sesgos conocidos ni evaluaciones de alucinacion; el riesgo de sugerencias sintacticamente incorrectas o irrelevantes es inherente a la tarea y debe mitigarse con el verificador.
- No hay informacion sobre longitud de contexto ni sobre idiomas soportados, mas alla de la sintaxis y notacion de Lean 4.
- El protocolo de uso directo con Transformers es estricto (anadir `:::` al estado de prueba, `add_special_tokens=False`, sin plantilla de chat, detencion en `<|endoftext|>` o en `:::`); incumplirlo previsiblemente degrada los resultados.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a un archivo NOTICE que debe consultarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.
- No se han publicado benchmarks, por lo que no se puede comparar su rendimiento de forma cuantitativa con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uncharted-intelligence/Nabu-2B
- Licencia: https://huggingface.co/uncharted-intelligence/Nabu-2B/blob/main/LICENSE
- NOTICE: https://huggingface.co/uncharted-intelligence/Nabu-2B/blob/main/NOTICE
- Codigo de inferencia: https://github.com/Uncharted-Intelligence/nabu
- Ejemplos y API: https://github.com/Uncharted-Intelligence/nabu#many-goals-at-once
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Modelo hermano Nabu-27B: https://huggingface.co/uncharted-intelligence/Nabu-27B
- Web de Uncharted Intelligence: https://www.unchartedintelligence.ai/
