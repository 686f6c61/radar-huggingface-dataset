# NischalSingana/zeroone-puzzle-qwen3-1.7b

## Resumen

zeroone-puzzle-qwen3-1.7b es un conjunto de pesos de envio para la competicion Innov-AI-tion 2027, "Small Brain, Big Reasoning", desarrollado por el usuario NischalSingana (equipo Team ZeroOne). El modelo parte de Qwen/Qwen3-1.7B y lo especializa para resolver acertijos de logica y aptitud (logic and aptitude puzzles) mediante un esquema de tres roles dentro de un mismo directorio de pesos: un primer resolutor (los pesos base con el entrenamiento fusionado), un segundo resolutor implementado como adaptador LoRA sobre el primero y un verificador ("checker") tambien como adaptador LoRA que decide si una solucion terminada es correcta.

El objetivo del envio es superar tareas de razonamiento complejo con un presupuesto estricto de 2.000 millones de parametros totales; el conjunto suma 1.825.170.432 parametros. La relevancia practica radica en el patron de inferencia: ambos resolutores generan varias soluciones por acertijo y el verificador puntua cada una, ponderando la respuesta final segun su confianza. Se trata de un modelo de investigacion y competicion, con solo 15 descargas y sin likes en el momento de redactar esta ficha.

El modelo base Qwen3-1.7B es un transformer denso de 1.720.574.976 parametros con licencia Apache-2.0, y todo el entrenamiento se realizo en GPU T4 gratuitas de Kaggle y Colab, lo que lo hace interesante como ejemplo de ajuste reproducible con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) con adaptadores LoRA para los roles segundo resolutor y verificador |
| Parametros totales | 1.825.170.432 en total (1.720.574.976 pesos del primer resolutor + 69.730.304 del segundo resolutor + 34.865.152 del verificador) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (heredada del modelo base; no se indica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El componente principal es Qwen/Qwen3-1.7B, un transformer denso de 1.720.574.976 parametros, en la revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e, con el entrenamiento del autor fusionado en los pesos. Sobre esa base se anaden dos adaptadores LoRA: el segundo resolutor (69.730.304 parametros) y el verificador (34.865.152 parametros), que comparten la misma base y se aplican por separado segun el rol.

El flujo de inferencia esta definido en el repositorio de codigo: los dos resolutores escriben varias soluciones por acertijo, el verificador lee cada una y su confianza determina cuanto pesa la respuesta de esa solucion en la decision final. Los resolutores esperan el system prompt definido en solve.py, la plantilla de chat de Qwen con enable_thinking=False y terminan cada solucion con una linea con el literal ANSWER: seguido de la respuesta. El verificador espera la pregunta en checker.py. Todo el entrenamiento se hizo en T4 gratuitas de Kaggle y Colab; no se detallan en la model card el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento orientado a acertijos de logica y aptitud.
- Resolucion iterativa: generacion de multiples soluciones candidatas por problema.
- Autoverificacion mediante un adaptador LoRA dedicado que juzga si una solucion es correcta y emite una confianza.
- Agregacion ponderada de respuestas a partir de la confianza del verificador.
- Modo de razonamiento desactivado en los resolutores (enable_thinking=False en la plantilla de chat de Qwen).
- Salida estructurada con una linea final ANSWER: para facilitar el parseo.
- Integracion con transformers y text-generation-inference, ya que el repo esta marcado como endpoints_compatible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de razonamiento en acertijos de logica y aptitud: el modelo esta disenado especificamente para este dominio y el flujo multi-solucion con verificador reduce los errores en problemas con respuesta unica.
- Integracion en plataformas de competicion o benchmarks de razonamiento: el script solve.py toma un fichero JSONL de entrada y genera soluciones en un directorio de salida, lo que encaja con pipelines de evaluacion automatizados.
- Experimentos de investigacion sobre auto-verificacion y agregacion ponderada por confianza: el envio incluye dos resolutores y un checker separado, lo que permite aislar y medir el efecto de cada componente.
- Base para ajustes con recursos reducidos: al haberse entrenado en T4 gratuitas, sirve como referencia metodologica para equipos con presupuestos minimos de GPU.
- Generacion sintetica de conjuntos de problemas y soluciones razonadas: los resolutores pueden producir varias soluciones por cuestion, utiles para construir datasets de entrenamiento o para analisis de consistencia.
- Sistemas de respuesta en dominios cerrados con verificacion previa: usar el checker como filtro para descartar respuestas de baja confianza antes de mostrarlas al usuario final.
- Pruebas de despliegue local en infraestructura de 16-24 GB de VRAM, siempre que se cuantifiquen los pesos base (no se publican cuantizaciones en el repo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el peso de los ficheros es inferior al tamano del repositorio (11,2 GB), que puede incluir copias adicionales de los adaptadores y ficheros auxiliares.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no se puede confirmar con los datos aportados; el envio se entreno en T4 (16 GB) de Kaggle y Colab, lo que sugiere que la base es ejecutable en ese rango, siempre con cuantizacion o ajustes adecuados.
- Opciones de despliegue: transformers y text-generation-inference por las etiquetas del repositorio; vLLM, llama.cpp u Ollama no aparecen referenciados en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Restriccion de competicion: el presupuesto declarado es de 2.000 millones de parametros totales, y el conjunto suma 1.825.170.432.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeroone-puzzle-qwen3-1.7b | 1.825.170.432 (conjunto de tres roles) | No disponible | No publicado | apache-2.0 | Hugging Face (NischalSingana) |
| Qwen/Qwen3-1.7B | 1.720.574.976 | No disponible en esta ficha | No disponible | apache-2.0 | Hugging Face (Qwen) |
| Alternativas de ~1,7-2 B especializadas en razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa es contra su propio modelo base Qwen/Qwen3-1.7B: el envio anade 104.595.456 parametros adicionales repartidos en dos adaptadores LoRA y un procedimiento de inferencia en tres pasos, con el mismo presupuesto de licencia Apache-2.0. No se dispone de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un envio de competicion: la model card no documenta sesgos, datos de entrenamiento ni evaluaciones amplias fuera de los acertijos.
- Riesgo de alucinacion: no se han publicado metricas de fiabilidad; el diseno con verificador mitiga el problema, pero sin benchmarks publicados no se puede cuantificar.
- Dependencia de la plantilla de chat y del system prompt: los resolutores esperan la plantilla de Qwen con enable_thinking=False y el system prompt definido en solve.py; usarlos con otro formato puede degradar la salida.
- Formato de salida obligatorio: los resolutores deben terminar cada solucion con una linea ANSWER: ; sin ese formato el checker no puede puntuar correctamente.
- Idiomas soportados no especificados: no se puede garantizar el rendimiento en castellano u otros idiomas.
- Longitud de contexto no documentada en la model card; no se deberia asumir un valor concreto para produccion.
- Licencia Apache-2.0 en el modelo base y en el envio; revisar igualmente las condiciones de la competicion Innov-AI-tion 2027 si se reutiliza el envio en otros contextos.
- Solo 15 descargas y 0 likes en el momento de la consulta: ecosistema y comunidad reduzidos.
- No se publican cuantizaciones ni artefactos GGUF, lo que limita opciones de despliegue en entornos sin GPU.
- El repositorio ocupa 11,2 GB, muy por encima de lo que sugiere el recuento de parametros, por lo que conviene comprobar que ficheros se descargan realmente.

## Enlaces

- Hugging Face: https://huggingface.co/NischalSingana/zeroone-puzzle-qwen3-1.7b
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de codigo, datos y resultados: https://github.com/NischalSingana/Team-ZeroOne-Innov-AI-tion
- Fichero de sumas SHA-256 de los pesos: weights_sha256.txt (dentro del repositorio de Hugging Face)
- Script de inferencia: solve.py y checker.py (dentro del repositorio de codigo)
