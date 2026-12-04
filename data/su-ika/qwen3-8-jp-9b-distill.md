# SU-IKA/Qwen3.8-JP-9B-Distill

## Resumen

Qwen3.8-JP-9B-Distill es un ajuste fino del modelo empero-ai/Qwen3.8-9B-Distill (revision 0934f3d), desarrollado por el usuario SU-IKA, orientado especificamente al idioma japones. El trabajo principal consiste en la sustitucion de tokens del tokenizador original poco utilizados en japones por palabras japonesas completas, seleccionadas para maximizar la probabilidad de aparicion consecutiva y minimizar la transicion a caracteres chinos. El resultado es una reduccion de aproximadamente el 9% en el numero de tokens necesarios para representar el mismo texto japones, manteniendo un vocabulario de 248.320 entradas identico en tamano al original.

El modelo se distribuye exclusivamente en formato GGUF, con cinco niveles de cuantizacion (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16), acompanados de dos artefactos auxiliares: un vector de control para reducir repeticiones y una LoRA aplicada solo a la capa de salida. El entrenamiento cubre las 32 capas del transformer, con un total de 8.953.803.264 parametros, y se realizo en cinco etapas que incluyen ajuste de embeddings de tokens nuevos, reentrenamiento completo, correccion de tokens problematicos y ajuste de los artefactos auxiliares.

Es relevante para desarrolladores que necesitan un modelo de ~9B parametros con inferencia eficiente en japones sobre hardware modesto: la model card documenta su funcionamiento en una Tesla P100 de 12 GB con contexto de 32.768 tokens y dos peticiones concurrentes, lo que lo situa en el rango de GPUs de gama media y consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8, 32 capas) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion documentada en llama.cpp) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | japones (ja); otros idiomas no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye vector de control GGUF y LoRA GGUF |

## Arquitectura y entrenamiento

El modelo parte de empero-ai/Qwen3.8-9B-Distill, un transformer de 32 capas con aproximadamente 9B parametros. La innovacion principal es la modificacion del tokenizador: se reemplazaron tokens practicamente inutiles en japones por palabras japonesas completas, eligiendo combinaciones que aparecen seguidamente en frases japonesas y que raramente van seguidas de caracteres no japoneses (como hanzi chinos). El vocabulario se mantiene en 248.320 entradas, y el texto japones requiere un 9% menos de tokens que con el modelo original (6.027 frente a 6.624 tokens en 100 documentos de prueba).

El entrenamiento se estructuro en cinco etapas: (1) ajuste de los embeddings de entrada y salida de los tokens nuevos usando Wikipedia japonesa y LongBlocks traducido al japones con Tencent Hy-MT3; (2) reentrenamiento de las 32 capas mas los embeddings de entrada y salida con los mismos datos, incluyendo un 25% de frases que contienen los tokens nuevos; (3) ajuste de 68 tokens de la capa de salida para reducir la aparicion de tokens que desencadenan repeticiones, usando 109 ejemplos de repeticiones generadas por el propio modelo; (4) calculo de un vector de control a partir de la diferencia entre la representacion interna en la primera aparicion de una frase y la inmediatamente anterior a su repeticion, aplicado en la capa 24; (5) entrenamiento de una LoRA sobre la capa de salida para suprimir repeticiones y corregir la respuesta a preguntas sobre la identidad del modelo. Los embeddings de entrada de los tokens nuevos se inicializaron como la media de los embeddings de los tokens en que se descompone cada palabra, y los de salida ajustando la direccion de desplazamiento de los tokens japoneses existentes durante el ajuste fino.

## Capacidades

- Generacion de texto conversacional en japones, con soporte multi-turno mediante plantilla Jinja (`--jinja` en llama.cpp).
- Razonamiento con modo thinking opcional; la model card advierte que con thinking activado el modelo puede agotar el limite de 1.024 tokens sin responder en problemas de multiplicacion, y que limitarlo a 128 tokens produce respuestas correctas en 2 de 3 casos.
- Respuesta a preguntas de cultura general japonesa: cocina, keigo (lenguaje honorifico), refranes, historia de Japon y narracion breve.
- Capacidad de generar texto largo dentro de una ventana de 32.768 tokens.
- No se ha evaluado el soporte de tool calling ni function calling.
- No se ha evaluado la entrada de imagenes ni otras modalidades.
- Capacidades multilingues no evaluadas: solo se ha medido el rendimiento en japones.
- Artefactos de control de repeticion integrables en llama.cpp: vector de control (capa 24, multiplicador -1) y LoRA de identidad/repeticion sobre la capa de salida.

## Casos de uso

- Atencion al cliente en japones: el modelo puede mantener conversaciones multi-turno con contexto de hasta 32.768 tokens, adecuado para historiales largos de incidencias o consultas encadenadas. La ventana amplia permite incluir documentacion de producto junto con el dialogo.
- Generacion de contenido editorial en japones: redaccion de articulos, resumenes y parrafos descriptivos con una tokenizacion mas eficiente, lo que reduce coste por token y latencia en pipelines de generacion por lotes.
- Asistente de escritura con keigo: dado que la evaluacion incluye preguntas sobre lenguaje honorifico japones, puede emplearse como apoyo en la redaccion de correos y documentos formales, siempre con revision humana por el riesgo de errores factuales.
- Despliegue en hardware de gama media: con cuantizacion Q4_K_M (5,68 GB) o Q5_K_M (6,49 GB) cabe en GPUs consumer de 8-12 GB, lo que permite prototipos locales y entornos de desarrollo sin infraestructura dedicada.
- Servicio de inferencia concurrente de baja latencia: la configuracion documentada con `-np 2` en una P100 de 12 GB demuestra la viabilidad de servir dos peticiones simultaneas con contexto largo en una sola GPU.
- Generacion de narrativa breve y ejercicios creativos: la model card documenta pruebas con relatos cortos (por ejemplo, una historia ambientada en una biblioteca en un dia de lluvia), aunque con repeticiones residuales que requieren el vector de control activado.
- Traduccion y adaptacion de material japones: aunque no se ha evaluado formalmente como traductor, su tokenizador optimizado y su entrenamiento sobre Wikipedia japonesa y LongBlocks traducido lo hacen utilizable en tareas de parafrasis y reformulacion dentro del idioma.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion del propio autor sobre Q8_0 en una Tesla P100 de 12 GB. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

| Metrica | Modelo original | Qwen3.8-JP-9B-Distill-1125 | Este modelo |
|---|---:|---:|---:|
| Tokens en 100 documentos japoneses | 6.624 | 6.225 | 6.027 |
| Bits per byte (menor es mejor) | 0,93603 | 0,95005 | 0,96248 |
| Aciertos en 27 preguntas japonesas (temperatura 0) | 26 | 24 | 25 |
| Aciertos en 3 preguntas x 3 generaciones | no medido | 8/9 | 8/9 |

El conjunto de 100 documentos contiene 35.973 bytes de texto japones no visto en entrenamiento. La prueba de 27 preguntas cubre cocina, keigo, refranes, historia japonesa y narracion breve, con generacion maxima de 450 tokens y correccion automatica por presencia de palabras clave; el autor advierte que respuestas correctas pueden contener errores factuales. La prueba de 3 preguntas x 3 generaciones usa temperatura 0,6, top_p 0,95 y top_k 20.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB con Q4_K_M, 7-8 GB con Q5_K_M, 8-9 GB con Q6_K, 10-11 GB con Q8_0 y 18-19 GB con BF16, sin contar la cache KV.
- GPU validadas: Tesla P100 de 12 GB, con Q8_0, contexto de 32.768 tokens, dos peticiones concurrentes, `-fa on` y cache KV cuantizada en q8_0.
- GPU consumer: cabe en tarjetas de 8 GB o mas con Q4_K_M o Q5_K_M; en 12 GB o mas puede usarse Q8_0 con contexto largo.
- GPU de datacenter: A100, H100 y L40S pueden ejecutar BF16 o Q8_0 con mayor concurrencia, aunque no hay mediciones publicadas de throughput en estas tarjetas.
- Opciones de despliegue: llama.cpp (version con soporte para Qwen3.5, validada con el build `b54752d`), mediante `llama-server` o `llama-cli`. La model card no menciona soporte para vLLM, TGI ni Ollama.
- Parametros de ejecucion documentados: `-ngl 999 -c 32768 -np 2 -fa on -ctk q8_0 -ctv q8_0 --jinja --reasoning off --temp 0`, con el vector de control aplicado con multiplicador -1 y la LoRA cargada.
- Latencia y throughput: no disponibles; la model card no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---:|---|---|---|---|---|
| Qwen3.8-JP-9B-Distill (este) | ~9B | 32.768 | ja | Apache 2.0 | GGUF | Tokenizador modificado, reduccion del 9% en tokens japoneses |
| empero-ai/Qwen3.8-9B-Distill | ~9B | no disponible | no disponible | no disponible | no disponible | Modelo base; mejor bits per byte (0,93603) pero mas tokens por texto japones |
| Qwen3.8-JP-9B-Distill-1125 | ~9B | no disponible | ja | no disponible | GGUF | Version previa del mismo autor; 6.225 tokens por 100 documentos y 24/27 aciertos |

No se dispone de datos de benchmarks estandar ni de comparaciones con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Errores factuales en historia japonesa: la model card documenta respuestas incorrectas sobre los primeros shogunes del shogunato Muromachi y sobre el shogunato de Kamakura, presentadas con apariencia plausible.
- Sesgo editorial: parte de las salidas refleja puntos de vista del gobierno chino, segun advierte el propio autor.
- Mezcla de caracteres chinos simplificados en respuestas en japones.
- Repeticiones residuales: persisten en descripciones como las de la cadena Lawson o en relatos con escenarios concretos, agotando el limite de generacion. El vector de control y la LoRA reducen pero no eliminan el problema.
- Problemas de identidad: al pedirle una autopresentacion, el modelo se identifica como Qwen 3.8 JP, atribuye su desarrollo a un laboratorio de Alibaba y enumera capacidades de audio y video que no posee, repitiendo frases.
- Modo thinking problematico: en problemas aritmeticos puede no cerrar el razonamiento dentro de 1.024 tokens; limitarlo a 128 tokens mejora la tasa de respuesta pero no la garantiza.
- Rendimiento en otros idiomas no medido: no hay datos sobre calidad en ingles, castellano u otras lenguas.
- Tool calling y vision no evaluados.
- Tokenizacion con huecos: 1.000 IDs (247.320-248.319) reservados para futuros tokens numericos y 8.025 tokens no utilizados; ninguno se genera, pero pueden aparecer en el vocabulario.
- Token reservado `[PAD5092]` en el ID 5092 para inicializacion manual.
- Datos de entrenamiento con condiciones propias: LongBlocks se distribuye bajo CC BY-SA 4.0 y el material de Wikipedia tiene sus propios terminos; la licencia Apache 2.0 del modelo no exime del cumplimiento de esas condiciones.
- Evaluacion limitada a Q8_0: las demas cuantizaciones no han sido medidas, por lo que su calidad puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SU-IKA/Qwen3.8-JP-9B-Distill
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Version previa del autor: https://huggingface.co/ikatrik/Qwen3.8-JP-9B-Distill-1125
- Dataset LongBlocks: https://huggingface.co/datasets/utter-project/LongBlocks
- Wikipedia japonesa (dataset): https://huggingface.co/datasets/wikimedia/wikipedia
- Modelo de traduccion Tencent Hy-MT3: https://huggingface.co/tencent/Hy-MT3-30B-A3B-FP8
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Wikipedia en japones: https://ja.wikipedia.org/
- Apoyo al autor: https://ko-fi.com/su_ika
