# turkishai/ufakzeka-2-GGUF

## Resumen

ufakzeka-2-GGUF es la publicacion en formato GGUF de ufakzeka-2, un modelo de lenguaje de 1.507.483.456 parametros (1,51 mil millones) desarrollado por ufak AI y orientado principalmente al turco. El modelo se construye mediante ajuste fino a partir de Qwen/Qwen3.5-2B-Base, es decir, hereda la arquitectura Qwen3.5, y esta disenado para ejecutarse en llama.cpp tanto en CPU como en GPU y en el navegador, lo que lo sitúa como una opcion de despliegue local para inferencia en turco e ingles.

El repositorio turkishai/ufakzeka-2-GGUF no es un entrenamiento original: conserva los pesos de ufakai/ufakzeka-2-GGUF y anade material divulgativo (tarjetas y ejemplos en turco) elaborado por Turkish AI. Su interes practico ahora es que permite comparar cuantizaciones (Q4_K_M y Q3_K_M) sobre un modelo afiliado a la arquitectura Qwen3.5, con soporte declarado de tool calling y conversacion multi-turno, en un rango de tamano inferior a 1 GB de pesos cuantizados.

La relevancia del lanzamiento radica en la combinacion de un modelo pequeno "Turkish-first" con una metodologia de cuantizacion documentada: matriz de importancia (imatrix) unica, verificacion bloque a bloque contra una simulacion exacta de los cuantizadores de llama.cpp y destilacion consciente de cuantizacion (QAD) para la variante Q3_K_M. El repositorio ocupa 1,8 GB y acumula 449 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (derivada de Qwen/Qwen3.5-2B-Base, ajuste fino); tipo transformer |
| Parametros totales | 1.507.483.456 (1,51 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (969,6 MB) y Q3_K_M (794,7 MB); la variante Q3_K_M publicada usa destilacion consciente de cuantizacion (QAD) |
| Idiomas soportados | Turco (tr) e ingles (en); el tag del Hub menciona tambien arabe (ar), no confirmado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-2B-Base mediante ajuste fino realizado por ufak AI. La model card de la cuantizacion no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; solo indica que el modelo se ha entrenado en siete modos de uso: chat, voz, llamadas a herramientas (tool calls), herramientas ofrecidas pero no necesarias, respuesta a partir de un texto, matematicas y codigo. El modelo base previo al ajuste fino se publica como ufakai/ufakzeka-2-base.

La innovacion tecnica destacable esta en el proceso de cuantizacion. Todos los archivos emplean una unica matriz de importancia (imatrix) calculada a partir del modelo bf16 sobre respuestas generadas por checkpoints del propio modelo en los siete modos entrenados. Cada archivo se valido bloque a bloque contra una simulacion exacta de los cuantizadores de llama.cpp, sin encontrar bloques discrepantes, y se comprobo que la tokenizacion de 280 prompts de prueba (80.526 tokens) coincide exactamente con la del tokenizador de entrenamiento. Ademas, se verifico que llama-server --jinja renderiza seis prompts de control (chat, voz, una llamada a herramienta, herramientas ofrecidas pero no necesarias, respuesta a partir de texto y matematicas) igual que en entrenamiento.

Para la variante Q3_K_M se aplico destilacion consciente de cuantizacion (QAD): el modelo bf16 actua como profesor y los pesos del estudiante pasan por una simulacion exacta de los cuantizadores durante el entrenamiento. La release rule declarada exige que un archivo destilado no caiga por debajo de su equivalente sin destilar en ninguna tarea. Los archivos se construyeron y evaluaron con llama.cpp en el commit 467be7e230bcba3ba9464fd6b3e594b3c6ed1beb y requieren una version de llama.cpp lo bastante reciente como para reconocer la arquitectura Qwen3.5.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con modo de chat y modo de voz.
- Razonamiento matematico, incluyendo resolucion de problemas tipo GSM8K tanto en turco (gsm8k-tr) como en ingles.
- Generacion de codigo, evaluada mediante HumanEval+.
- Tool calling y function calling: la evaluacion incluye exactitud de llamadas y de nombre de funcion, asi como exito en tareas multi-turno con herramientas.
- Seguimiento de instrucciones complejas: evaluado en IFEval e IFEval-tr con condiciones de prompt estrictas, incluyendo prompts con multiples restricciones simultaneas.
- Modo "herramientas ofrecidas pero no necesarias", es decir, decidir no invocar una herramienta cuando no hace falta.
- Respuesta basada en texto suministrado (answering from a text).
- Capacidades multilingues limitadas a turco e ingles segun los idiomas declarados.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama-server --jinja.

## Casos de uso

- Atencion al cliente en turco en despliegue local: el modelo gestiona conversaciones de chat e incluso voz con soporte de tool calling, de modo que puede consultar sistemas internos (pedidos, facturas) mediante llamadas a funciones y responder sin salir del entorno del cliente.
- Asistentes de escritorio o embebidos en aplicaciones de escritorio con CPU: al ocupar 969,6 MB en Q4_K_M y 794,7 MB en Q3_K_M, el modelo se puede integrar en un binario de escritorio o en un navegador mediante llama.cpp, sin depender de una GPU dedicada ni de servicios en la nube.
- Generacion de codigo y explicacion de codigo en entornos con pocos recursos: con HumanEval+ en las metricas de evaluacion y soporte de llamadas a herramientas, resulta adecuado para autocompletar o explicar fragmentos de codigo dentro de editores locales.
- Automatizacion de tareas con herramientas multi-turno: el modelo ha sido entrenado y evaluado en tareas multi-turno con exito declarado, lo que lo hace apto para pipelines de agentes sencillos en los que el modelo encadene varias llamadas a funciones.
- Procesamiento de documentos turcos con preguntas sobre el texto: la capacidad "answering from a text" permite extraer respuestas de fragmentos suministrados en el prompt, util para clasificar o resumir contenido administrativo en turco.
- Evaluacion y benchmarking de cuantizaciones en turco: el repositorio y su tarjeta incluyen reglas de release y una comparativa Q4_K_M frente a Q3_K_M, lo que lo convierte en una referencia practica para estudiar cuanto degrada el formato GGUF el seguimiento de instrucciones en IFEval_tr.
- Educacion y prototipado en turco: para proyectos academicos o de aprendizaje sobre modelos pequenos, ofrece un modelo de 1,51 mil millones de parametros bajo licencia Apache 2.0 con demos publicos (sohbet.ufakzeka.com) para comparar calidad frente al bf16.

## Benchmarks y rendimiento

La model card no publica puntuaciones absolutas por tarea, solo porcentajes relativos frente al modelo bf16, calculados como la suma de once medidas (TurkishMMLU, gsm8k-tr y F1 de XQuAD-tr con prompts de control, exactitud de llamadas a herramienta y nombre de funcion, exito en tareas multi-turno con herramientas, GSM8K en ingles, MMLU en ingles, HumanEval+, IFEval e IFEval-tr en modo estricto).

| Archivo | Tamano | Como se genero | Suma de 11 metricas frente a bf16 |
|---|---:|---|---:|
| ufakzeka-2-Q4_K_M.gguf | 969,6 MB | Cuantizacion directa de los pesos bf16 con matriz de importancia | 98,75 % |
| ufakzeka-2-Q3_K_M.gguf | 794,7 MB | Destilacion consciente de cuantizacion (QAD) desde el modelo bf16 y cuantizacion posterior | 96,47 % |

Detalle adicional: la mayor perdida de Q4_K_M es de 2,2 puntos en gsm8k-tr con la pregunta sola. La release rule exige como minimo el 97 % para un archivo Q4 y el 95 % para Q3_K_M, ademas de no perder mas de 3 puntos frente a bf16 en matematicas en turco y en llamadas a herramienta estrictas. No se han publicado resultados de benchmarks absolutos (MMLU, HumanEval, GSM8K con valores numericos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; como referencia de tamano de archivo, Q4_K_M ocupa 969,6 MB y Q3_K_M 794,7 MB, a los que hay que sumar la memoria para la ventana de contexto (longitud no informada).
- GPU recomendadas: no disponible; el modelo esta disenado para mainline llama.cpp en CPU, GPU y navegador, por lo que se ejecuta en cualquier GPU soportada por llama.cpp.
- Cabida en GPU de consumo: si, por el rango de tamano inferior a 1 GB de pesos, cabe en GPU de consumo con holgura; no se enumeran modelos concretos en la documentacion disponible.
- Opciones de despliegue: llama.cpp (construido y evaluado en el commit 467be7e230bcba3ba9464fd6b3e594b3c6ed1beb), llama-server --jinja, y demos en navegador (sohbet.ufakzeka.com). vLLM, Ollama y TGI no aparecen documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| ufakzeka-2-GGUF (turkishai/ufakai) | 1,51 mil millones | no disponible | GGUF | Apache 2.0 | Objeto de esta ficha; especializado en turco, derivado de Qwen3.5-2B-Base |
| ufakai/ufakzeka-2 (bf16) | 1,51 mil millones | no disponible | safetensors (no confirmado) | Apache 2.0 | Version completa de referencia frente a la que se miden las cuantizaciones |
| ufakai/ufakzeka-2-base | no disponible | no disponible | no disponible | no disponible | Modelo base antes del ajuste fino |
| Qwen/Qwen3.5-2B-Base | ~2 mil millones (segun nombre) | no disponible | no disponible | no disponible | Modelo base usado para el ajuste fino |

No se dispone de datos de rendimiento comparativo frente a otros modelos de la misma categoria en la informacion suministrada.

## Limitaciones y advertencias

- La informacion sobre arquitectura interna, contexto, datos de entrenamiento y sesgos es escasa: no hay documentacion de sesgos conocidos ni de riesgos de alucinacion mas alla de lo implicito en un modelo de 1,51 mil millones de parametros.
- Aunque los tags del Hub incluyen arabe (ar), la model card solo declara turco e ingles; no hay evidencia de evaluacion en arabe.
- La variante Q3_K_M renuncia a mas rendimiento que Q4_K_M (96,47 % frente a 98,75 % de la suma de metricas) y la propia model card recomienda leer su nota antes de elegirla.
- Este repositorio (turkishai/ufakzeka-2-GGUF) es una copia con contenidos divulgativos: los pesos son los de ufakai/ufakzeka-2-GGUF, y el autor pide citar el trabajo original.
- Requiere una version de llama.cpp que reconozca la arquitectura Qwen3.5; versiones antiguas no podran cargar los archivos.
- Licencia Apache 2.0 permite uso comercial, pero igualmente conviene verificar las condiciones del modelo base Qwen3.5-2B-Base, no documentadas en esta ficha.
- Falta informacion sobre longitud de contexto y sobre latencias reales, lo que impide dimensionar despliegues en produccion con los datos disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turkishai/ufakzeka-2-GGUF
- Repositorio original con los pesos: https://huggingface.co/ufakai/ufakzeka-2-GGUF
- Revision concreta citada de los pesos originales: https://huggingface.co/ufakai/ufakzeka-2-GGUF/tree/6dba80032fbb963603eeeed6b2032fa82360192d
- Articulo (paper): https://arxiv.org/abs/2612.39131
- Codigo de destilacion consciente de cuantizacion y reglas de release: https://github.com/ufakai/ufakzeka-2
- Demo en navegador: https://sohbet.ufakzeka.com/en
- Pagina del modelo: https://ufakzeka.com/en/ufakzeka-2
- Tarjeta de prueba en turco: https://turkishai-blog.static.hf.space/kartlar/ufakzeka-2-gguf.html
- Seccion de pruebas de la tarjeta: https://turkishai-blog.static.hf.space/kartlar/ufakzeka-2-gguf.html#dene
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Indice de otros modelos: https://turkishai-blog.static.hf.space/modeller.html
- Dataset de evaluacion IFEval en turco: https://huggingface.co/datasets/bezir/IFEval_tr
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
