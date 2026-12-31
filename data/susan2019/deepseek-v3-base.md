# Susan2019/DeepSeek-V3-Base

## Resumen

DeepSeek-V3-Base es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) propiedad de DeepSeek, publicado en este repositorio por un tercero (Susan2019) bajo el identificador `DeepSeek-V3-Base`. Segun los metadatos del Hub y la model card, el modelo suma 671 000 millones de parametros totales, de los que unos 37 000 millones se activan por token, y se distribuye en formato FP8 con un tamano de repositorio de 688,6 GB. La model card, en cambio, solo deja ver el inicio del documento, por lo que los datos de contexto y la tabla completa de descargas no estan disponibles en la informacion proporcionada.

El problema que aborda es el de ofrecer capacidades de razonamiento y generacion de codigo cercanas a los modelos propietarios cerrados con costes de inferencia y entrenamiento mucho menores, mediante la combinacion de Multi-head Latent Attention (MLA) y DeepSeekMoE. Es relevante ahora porque fue preentrenado con 14,8 billones de tokens usando calculo en FP8 y un coste declarado de 2,664 millones de horas de GPU H800, cifras que citan este modelo como referencia de eficiencia.

Esta ficha describe el modelo base en su estado de preentrenamiento. El autor del repositorio no es DeepSeek, no figuran ni licencia ni idiomas en los metadatos y el router de la arquitectura exige codigo personalizado (`custom_code`), lo que condiciona el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (DeepSeekMoE) con Multi-head Latent Attention y objetivo de prediccion multi-token |
| Parametros totales | 671 000 millones (671B); los metadatos del Hub suman 684.489.845.504 |
| Parametros activos | 37 000 millones (37B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos nativos en FP8 mixed precision); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en metadatos del Hub; la model card enlaza una licencia de codigo MIT y un acuerdo de licencia del modelo (Model Agreement) |
| Formato de pesos | safetensors (FP8), repositorio de 688,6 GB |

## Arquitectura y entrenamiento

DeepSeek-V3 es un transformer de tipo MoE que hereda de DeepSeek-V2 el atencion Multi-head Latent Attention (que comprime las claves y los valores en un espacio latente para reducir el coste de la cache KV) y el diseno DeepSeekMoE con expertos compartidos y routers con estrategia de balanceo sin perdida auxiliar (auxiliary-loss-free load balancing), que evita la degradacion de calidad asociada a los terminos de penalizacion clasicos. Sobre esa base, el autor anade un objetivo de entrenamiento de prediccion multi-token (MTP), que mejora el rendimiento del modelo y sirve ademas para decodificacion especulativa en inferencia.

El preentrenamiento consume 14,8 billones de tokens en un framework de precision mixta FP8, con co-diseno de algoritmo, framework y hardware para solapar casi por completo la comunicacion entre nodos. La model card declara 2,664 millones de horas de GPU H800 para el preentrenamiento y 2,788 millones para el entrenamiento completo, sin picos de perdida irrecuperables ni rollbacks. En la fase posterior se aplican un ajuste supervisado y etapas de refuerzo, e incluye destilacion de patrones de verificacion y reflexion desde un modelo de la serie DeepSeek R1 de cadena de pensamiento larga hacia este V3, manteniendo control del estilo y la longitud de la salida. Conviene advertir que el repositorio es una redistribucion de terceros y no se puede verificar que los pesos y el codigo personalizado sean identicos a los oficiales.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion, propio de un modelo base. No se garantiza el seguimiento de instrucciones tipo chat sin ajuste posterior.
- Razonamiento y matematica gracias a la destilacion de patrones de cadena de pensamiento desde la serie R1 en la fase posterior al preentrenamiento.
- Generacion de codigo y capacidad de completar contexto tecnico, por el contenido del propio preentrenamiento.
- Decodificacion especulativa derivada del objetivo de prediccion multi-token, util para acelerar la inferencia con codigo adecuado.
- Soporte multilingue: los idiomas no estan declarados en los metadatos ni en la porcion visible de la model card.
- Tool calling, function calling y comportamiento de agente: no estan declarados para esta version base en la informacion disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito: la ficha no documenta etiquetas think en la porcion visible; los patrones de reflexion provienen de la destilacion de R1.

## Casos de uso

- Generacion de codigo en produccion: el modelo base puede servir como motor de autocompletado y completado de funciones mediante la API de transformers con `trust_remote_code=True`; su calidad de codigo depende de la afinacion posterior y del contexto util, que no esta documentado aqui.
- Asistente de razonamiento tecnico interno: con un ajuste de instrucciones sobre el checkpoint base, es viable como motor de analisis de problemas complejos y verificacion de pasos, apoyandose en los patrones de reflexion destilados.
- Investigacion en eficiencia de inferencia: el modelo con FP8 nativo, MLA y prediccion multi-token es un objeto de estudio directo para experimentar con decodificacion especulativa y optimizacion de cache KV.
- Plataforma de experimentacion MoE: permite estudiar routers aux-loss-free y el equilibrio de expertos en modelos de 671B con 37B activos, un caso de estudio dificil de reproducir con recursos academicos.
- Sintesis y ampliacion de corpus: como modelo base puede generar datos sinteticos o continuaciones para pipelines de destilacion, siempre bajo revision humana por el riesgo de alucinacion.
- Servicio de generacion larga con coste contenido: el reducido numero de parametros activos (37B de 671B) permite servir el modelo en clusteres con GPU de memoria alta en FP8, con un coste por token sensiblemente inferior al de un modelo denso equivalente.
- Base para despliegues privados regulados: el repositorio de pesos abiertos y safetensors facilita la auditoria y la ejecucion en infraestructura propia, aunque las condiciones finales dependen del acuerdo de licencia del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una figura de evaluaciones (`figures/benchmark.png`) y afirma que el modelo supera a otros modelos abiertos y se acerca a los cerrados, pero la imagen y la tabla de resultados no estan presentes en el material proporcionado. No hay cifras de MMLU, HumanEval, GSM8K u otras que se puedan reproducir sin inventar datos.

## Requisitos de hardware

- VRAM para inferencia: los 688,6 GB del repositorio indican pesos FP8; en torno a 700 GB de memoria agregada es el minimo practico para cargar el checkpoint completo en FP8.
- GPUs recomendadas: el entrenamiento declarado uso H800; para inferencia son necesarios nodos con GPU de 80 GB (H100, H200, A100 80 GB) repartidas por tensor parallelism.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 o similares). Con cuantizaciones agresivas no documentadas no se pueden dar cifras fiables; no disponible.
- Opciones de despliegue: vLLM o SGLang para servir en FP8 con paralelismo de tensores; llama.cpp y Ollama no tienen soporte documentado aqui para una arquitectura MoE de este tamano con `deepseek_v3`; el uso de `transformers` exige `trust_remote_code=True`.
- Latencia y throughput: no disponibles. La model card solo declara aceleracion por decodificacion especulativa, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V3-Base (este repo) | 671B / 37B | no disponible | no disponible en el Hub; acuerdo de licencia citado | abierto, safetensors FP8 |
| DeepSeek-V2 | no disponible en la informacion | no disponible | no disponible | citado por la model card como base arquitectonica |
| Modelos densos de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No hay en el material proporcionado datos suficientes para comparar parametros, contexto o rendimiento con alternativas concretas. La unica referencia explicita es DeepSeek-V2, del que este modelo hereda MLA y DeepSeekMoE, y la serie DeepSeek R1, usada como fuente de destilacion; no se dispone de sus cifras.

## Limitaciones y advertencias

- Alucinacion: es un modelo base; sin ajuste posterior tiende a continuar texto plausible, no a responder con veracidad, y puede inventar hechos, APIs o citas.
- Sesgos: el corpus de 14,8 billones de tokens no esta descrito en la informacion disponible; pueden aparecer sesgos de idioma y de dominio no cuantificados.
- Idiomas no documentados en los metadatos: en este repositorio no figura ningun idioma declarado, aunque la model card no los excluye.
- Licencia: los metadatos del Hub no incluyen licencia. La model card enlaza una licencia de codigo MIT y un acuerdo de licencia del modelo (Model Agreement), cuyas condiciones de uso comercial no se detallan en el material proporcionado y hay que revisar antes de productivizar.
- Cadena de custodia: el repositorio pertenece a un tercero (Susan2019), no a DeepSeek, y no se puede confirmar que los pesos correspondan al release oficial; conviene verificar hashes antes de usar en produccion.
- Codigo personalizado: requiere `trust_remote_code=True` o vLLM/SGLang con soporte `deepseek_v3`; la ejecucion de codigo remoto supone un riesgo adicional de seguridad.
- Dependencia de hardware: su tamano impide el despliegue en equipos individuales y la latencia real no esta documentada.
- Ventana de contexto: no disponible, por lo que no se puede asumir un maximo concreto para conversaciones o documentos largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Susan2019/DeepSeek-V3-Base
- Organizacion oficial DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Paper DeepSeek-V3 (PDF en el repositorio de GitHub): https://github.com/deepseek-ai/DeepSeek-V3/blob/main/DeepSeek_V3.pdf
- Repositorio GitHub de DeepSeek-V3: https://github.com/deepseek-ai/DeepSeek-V3
- Licencia de codigo (MIT): https://github.com/deepseek-ai/DeepSeek-V3/blob/main/LICENSE-CODE
- Acuerdo de licencia del modelo: https://github.com/deepseek-ai/DeepSeek-V3/blob/main/LICENSE-MODEL
- Repositorio GitHub de DeepSeek-V2 (recursos graficos citados): https://github.com/deepseek-ai/DeepSeek-V2
- Discord de DeepSeek AI: https://discord.gg/Tc7c45Zzu5
- Twitter/X de DeepSeek AI: https://twitter.com/deepseek_ai
