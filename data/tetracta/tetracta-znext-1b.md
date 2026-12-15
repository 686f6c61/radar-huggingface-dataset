# tetracta/tetracta-znext-1b

## Resumen

Tetracta Z-Next 1B (v4.3) es un modelo de lenguaje autoregresivo decoder-only desarrollado por Tetracta que prescinde por completo de capas de atencion y de KV cache. En su lugar, mantiene un estado de sesion de tamano fijo de aproximadamente 5,2 MiB por conversacion, que segun las mediciones del autor se mantuvo identico byte a byte para entradas de entre 952 y 31.926 tokens. El modelo tiene 947.153.897 parametros y fue preentrenado con un presupuesto de 10.000 millones de tokens en 29,97 horas sobre 4 GPU H200.

La relevancia del modelo es fundamentalmente metodologica: el autor publica un gemelo transformer entrenado sobre el mismo corpus, tokenizador y presupuesto como control, y reporta que Z-Next obtiene 45,24 de media macro en diez benchmarks zero-shot estandar, estadisticamente a la par con dicho transformer (+0,62, IC 95% [−0,06, +1,28]). No se reclama superioridad de calidad, sino un perfil medido de coste y comportamiento en memoria constante a presupuesto de entrenamiento igualado.

Es importante senalar que este repositorio de Hugging Face no contiene pesos: es una tarjeta de documentacion y benchmarks. El acceso al modelo se ofrece mediante una demo publica y mediante acuerdos directos con socios de investigacion o comerciales, bajo licencia de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only autoregresiva sin atencion (attention-free), con estado de sesion fijo |
| Parametros totales | 947.153.897 (aproximadamente 0,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como cifra oficial; se reportan mediciones con entradas de 952 a 31.926 tokens |
| Tipos de cuantizacion | No disponible (pesos no publicados) |
| Idiomas soportados | Ingles |
| Licencia | tetracta-evaluation-only (licencia personalizada, enlace en tetracta.ai) |
| Formato de pesos | No disponible (los pesos no se distribuyen en el repositorio) |

Datos adicionales de entrenamiento: presupuesto de preentrenamiento de 10,00B tokens, 29,97 horas de reloj en 4xH200 en un unico nodo y una unica ejecucion continua, con un rendimiento agregado de aproximadamente 92,7k tokens/s estable durante toda la ejecucion. Conjuntos de datos declarados: HuggingFaceFW/fineweb-edu y wikimedia/wikipedia.

## Arquitectura y entrenamiento

Z-Next es un modelo de lenguaje autoregresivo decoder-only sin capa de atencion y sin KV cache. Cada conversacion se transporta en un estado de sesion de tamano fijo (aproximadamente 5,2 MiB), de modo que la memoria ocupada por una sesion no crece con la longitud de la conversacion ni con la longitud de la entrada. El autor indica que comparte con Mamba y RWKV la propiedad de mantener un estado fijo, pero que no es una variante de ninguno de los dos: no tiene capa de atencion y tanto el mecanismo de escritura en el estado como el procedimiento de aprendizaje son de diseno propio y se explican bajo NDA.

El entrenamiento se realizo sobre 10,00B tokens en 29,97 horas sobre 4xH200, con un rendimiento agregado de unos 92,7k tokens/s estable. El autor declara haber entrenado un transformer deliberadamente convencional sobre el mismo corpus, mismo tokenizador, presupuesto equiparado y mismo harness de evaluacion, como control, y publica tambien las filas en las que el transformer supera a Z-Next. Se describen varios checkpoints: base preentrenado, instruction-tuned, una version chat-tuned del 20 de agosto (sobre la que se ejecutaron las mediciones de chat y herramientas), una version chat-tuned mas nueva del 21 de agosto (con gates de aceptacion medidos y reportados en limitaciones) y una variante de producto que ejecuta la demo en vivo y Z-Town (45,34 macro en la suite clasica). No se detalla la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con arquitectura decoder-only autoregresiva.
- Razonamiento y evaluacion zero-shot en diez benchmarks estandar (puntuacion media macro de 45,24).
- Inferencia con memoria constante: el estado de sesion no crece con la longitud de entrada ni de conversacion, lo que habilita contextos largos sin incremento de memoria.
- Conversacion multi-turno mediante demo publica (Z-Chat) y variante de producto (Z-Town).
- Mediciones de chat y tool calling reportadas por el autor sobre la version chat-tuned del 20 de agosto.
- Soporte multilingue: limitado a ingles.
- Capacidades de vision, audio o modo de pensamiento: no disponibles.

## Casos de uso

- Investigacion en modelos de secuencia sin atencion y con memoria constante: Z-Next sirve como punto de referencia a escala 1B para estudiar el equilibrio entre calidad y coste de memoria frente a transformers de presupuesto equiparado.
- Evaluacion tecnica y due diligence: el autor ofrece acceso bajo NDA a las propiedades de la arquitectura para evaluaciones tecnicas por parte de socios potenciales de investigacion o comerciales.
- Servicios de chat de larga duracion: al mantener un estado de sesion fijo de unos 5,2 MiB independientemente de la longitud de la entrada, el modelo es adecuado para conversaciones extensas en las que el coste de memoria por sesion debe ser predecible.
- Despliegue con alta concurrencia: la ausencia de KV cache elimina el crecimiento de memoria por sesion, lo que simplifica la planificacion de capacidad en servidores que atienden muchas sesiones simultaneas.
- Experimentacion con instruction tuning y robustez arquitectonica: el autor reporta que una misma receta de instruction tuning movio a Z-Next +0,51 pp (IC 95% [+0,04, +0,98]) y al transformer gemelo −1,39 ([−1,97, −0,79]), lo que convierte al modelo en objeto de estudio para analizar como la arquitectura afecta a la robustez frente al ajuste de instrucciones.
- Comparacion controlada de recetas de entrenamiento: el gemelo transformer entrenado con el mismo corpus, tokenizador y presupuesto permite aislar el efecto de la arquitectura en experimentos reproducibles.
- Evaluacion de tool calling en produccion: las mediciones de chat y herramientas del autor, aunque con gates de aceptacion reportados en limitaciones, permiten valorar el modelo para flujos con llamadas a funciones.

## Benchmarks y rendimiento

| Metrica | Z-Next 1B (v4.3) | Transformer gemelo (mismo corpus) | Mamba 1.4B (state-spaces/mamba-1.4b-hf) |
|---|---|---|---|
| Media macro en 10 benchmarks zero-shot | 45,24 | Diferencia de +0,62 a favor de Z-Next, IC 95% [−0,06, +1,28] | 56,40 |
| Parametros | 947.153.897 | No disponible | 1,37B |
| Tokens de entrenamiento | 10,00B | Presupuesto equiparado | Mas de 10B |
| Efecto de instruction tuning (misma receta) | +0,51 pp, IC 95% [+0,04, +0,98] | −1,39 pp, IC 95% [−1,97, −0,79] | No disponible |
| Variante de producto (suite clasica) | 45,34 macro | No disponible | No disponible |

Notas del autor: la comparacion con Mamba no es como para como, ya que el modelo de Mamba es mas grande (1,37B frente a 0,95B) y se entreno con muchos mas de 10.000 millones de tokens. El resultado de instruction tuning proviene de una ejecucion por arquitectura, una receta y sin repeticiones de semilla, por lo que el autor no sabe si generaliza. La medicion de memoria por sesion se realizo en una tarjeta de consumo ejecutando un servicio de chat publico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision porque los pesos no se publican; el estado de sesion ocupa aproximadamente 5,2 MiB por conversacion, independientemente de la longitud de entrada.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en 4xH200.
- Cabe en GPU de consumo: el autor midio el estado por sesion en una tarjeta de consumo ejecutando un servicio de chat publico, pero no se especifica el modelo de GPU ni la VRAM total requerida.
- Opciones de despliegue: no disponible; el acceso es mediante la demo publica en tetracta.ai/zchat y mediante acuerdos directos, no mediante pesos descargables para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: durante el entrenamiento se registro un rendimiento agregado de aproximadamente 92,7k tokens/s en 4xH200; no se reportan cifras de latencia o throughput en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tetracta Z-Next 1B (v4.3) | 947.153.897 | Mediciones hasta 31.926 tokens; sin cifra oficial | 45,24 macro en 10 benchmarks zero-shot | tetracta-evaluation-only | Pesos no publicados; demo y acceso bajo acuerdo |
| Transformer gemelo de Tetracta | No disponible | No disponible | Diferencia de −0,62 frente a Z-Next, IC 95% [−1,28, +0,06] | No disponible | No disponible |
| state-spaces/mamba-1.4b-hf | 1,37B | No disponible | 56,40 macro en el harness del autor | No disponible en la informacion proporcionada | Checkpoint publico en Hugging Face |
| RWKV | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con Mamba no es equiparable en presupuesto de entrenamiento ni en tamano, segun el propio autor. No se han publicado comparaciones equiparadas en presupuesto frente a Mamba o RWKV.

## Limitaciones y advertencias

- Los pesos no estan publicados: el repositorio es solo una tarjeta de informacion y benchmarks; no es posible ejecutar el modelo localmente sin un acuerdo con Tetracta.
- La licencia tetracta-evaluation-only restringe el uso; no se detallan en la informacion disponible los terminos exactos para uso comercial.
- El mecanismo de arquitectura no se divulga publicamente: se explica bajo NDA, lo que impide verificar de forma independiente las afirmaciones tecnicas.
- El resultado de instruction tuning (+0,51 pp frente a −1,39 pp del gemelo) proviene de una unica ejecucion por arquitectura, una receta y sin repeticiones de semilla; el autor declara no saber si generaliza.
- La comparacion con Mamba no es como para como: Mamba es mas grande (1,37B frente a 0,95B) y se entreno con muchos mas de 10.000 millones de tokens.
- El modelo solo soporta ingles.
- No hay datos publicados de sesgos, riesgo de alucinacion ni comportamiento en produccion fuera de las mediciones del autor.
- La demo publica es un entorno de investigacion activado manualmente, por lo que a veces esta desactivada.
- Los gates de aceptacion de chat y herramientas de la version chat-tuned del 21 de agosto se reportan como medidos, pero sus resultados se remiten a la seccion de limitaciones de la tarjeta completa.
- El autor publica una correccion fechada (6 de septiembre de 2026) y notas de alcance y estado del servicio al final de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/tetracta/tetracta-znext-1b
- Pagina completa de resultados: https://www.tetracta.ai/models/z-next-1b.html
- Demo publica (Z-Chat): https://www.tetracta.ai/zchat
- Sitio del desarrollador: https://www.tetracta.ai
- Contacto para evaluacion, modelos personalizados y colaboraciones: hello@tetracta.ai
- Checkpoint de Mamba citado en la comparacion: state-spaces/mamba-1.4b-hf
- Datasets declarados: HuggingFaceFW/fineweb-edu y wikimedia/wikipedia
