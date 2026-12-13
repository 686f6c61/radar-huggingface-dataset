# Tayhill1/songbook-finetuned-gtzan

## Resumen

Songbook-finetuned-gtzan es un clasificador de generos musicales en diez categorias construido como ejercicio del curso de audio de Hugging Face (unidad 4). No es un modelo generativo ni un LLM: se trata de una cabeza lineal multinomial de 220.170 parametros que se entrena sobre las representaciones congeladas de dos codificadores acusticos preentrenados, MERT-v1-95M (m-a-p) y larger_clap_music_and_speech (LAION). El autor es Tayhill1 y el repositorio tiene un tamano de 0,7 GB, principalmente por los pesos de ambos encoders.

El modelo resuelve una tarea acotada: dado un fragmento de audio de unos 30 segundos, devuelve una puntuacion de decision para cada uno de los diez generos de GTZAN (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock). Su relevancia es fundamentalmente didactica y de referencia: demuestra un pipeline de extraccion de caracteristicas con dos encoders complementarios (uno orientado a musica, otro a musica y habla) y una combinacion lineal de sus kernels.

La arquitectura subyacente combina un transformer tipo HuBERT (MERT) y el backbone de audio de CLAP, ambos congelados, sobre los que se ajusta unicamente la cabeza lineal. El contexto de audio no es un contexto de tokens de texto: se procesan ventanas de 5 segundos a 24 kHz para MERT y de 10 segundos a 48 kHz para CLAP. La licencia del conjunto no esta declarada de forma unica, pero el componente MERT impone CC BY-NC 4.0, lo que restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos encoders acusticos congelados (MERT-v1-95M tipo HuBERT y backbone de audio de larger_clap_music_and_speech) mas cabeza lineal multinomial de 220.170 parametros |
| Parametros totales | 220.170 parametros entrenables en la cabeza; el total depende de los encoders congelados (MERT-v1-95M ronda los 95 M y CLAP es de mayor tamano, aunque el dato exacto no esta disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica a texto; audio de entrada de unos 30 segundos (6 ventanas de 5 s para MERT, 3 ventanas de 10 s para CLAP) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (clasificacion de audio musical, no de texto) |
| Licencia | no disponible como licencia unica; el componente MERT es CC BY-NC 4.0 y el componente CLAP es Apache 2.0, por lo que la distribucion queda sujeta a la restriccion no comercial |
| Formato de pesos | safetensors (encoders convertidos a safetensors) y PyTorch |

## Arquitectura y entrenamiento

El modelo es un clasificador de audio de dos ramas. La rama MERT procesa el audio a 24 kHz y extrae, para cada una de seis ventanas de cinco segundos, la media de los frames y la desviacion estandar dentro de la ventana. La rama CLAP procesa a 48 kHz y, sobre tres ventanas de diez segundos, recoge la media y la dispersion del estado agrupado. Las caracteristicas se normalizan con estadisticas de entrenamiento y cada bloque se normaliza a norma unitaria. Los kernels lineales medios de ambas ramas se combinan en una proporcion 40/60.

El entrenamiento ajusta solo la cabeza lineal; los encoders permanecen congelados y las etiquetas nunca entran en ellos. Se usa una busqueda de cinco pliegues solo sobre entrenamiento, agrupando por hash exacto de audio, que selecciona una regularizacion ridge de 0,1 y la mezcla 40/60, con 833 aciertos sobre 899 casos. La solucion dual se convierte en pesos lineales para no tener que distribuir los vectores de ejemplo. El split sigue la receta del curso: ordenar los ficheros de GTZAN, descartar la grabacion corrupta jazz.00054 y aplicar un split 90/10 con semilla 42; el primer ejemplo de entrenamiento es pop.00098, la cabeza se ajusta sobre 899 pistas y se reservan 100 grabaciones para evaluacion.

## Capacidades

- Clasificacion de genero musical en diez categorias (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae, rock) a partir de fragmentos de audio de unos 30 segundos.
- Extraccion de caracteristicas acusticas mediante dos encoders complementarios (MERT para musica y CLAP para musica y habla).
- Salida de puntuaciones de decision por clase; no deben interpretarse como probabilidades calibradas de genero.
- Inferencia local sin credenciales, codigo remoto ni descargas adicionales una vez instaladas las dependencias.
- Lectura de audio mediante soundfile, con mezcla a mono y remuestreo por encoder.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision, audio a texto ni texto a audio.

## Casos de uso

- Etiquetado de catalogos musicales: procesar lotes de fragmentos de 30 segundos para asignar un genero preliminar a cada pista y priorizar la revision humana en los casos de baja puntuacion.
- Prototipado docente en cursos de audio: reproducir el ejercicio de la unidad 4 del curso de Hugging Face con un pipeline completo de extraccion de caracteristicas y cabeza lineal.
- Filtrado previo en sistemas de recomendacion: usar la puntuacion de genero como senal auxiliar para agrupar pistas antes de un modelo de ranking mas costoso.
- Deteccion de discrepancias de metadatos: comparar el genero declarado en una base de datos con la prediccion del clasificador para detectar errores de etiquetado.
- Experimentacion con fusion de encoders: servir como referencia para comparar estrategias de combinacion de caracteristicas (media y desviacion por ventana, normalizacion por bloque, mezcla de kernels).
- Analisis de colecciones de investigacion: clasificar subconjuntos de GTZAN o de colecciones similares en estudios de musicologia computacional con fines no comerciales.
- Validacion de pipelines de audio: probar el preprocesado (resampleo, mezcla a mono, troceado en ventanas) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 0,97 | GTZAN, split test, config all |
| Macro F1 | 0,9650 | GTZAN, split test, config all |

El autor detalla que, de las 100 grabaciones de test, cinco coinciden exactamente con audio de entrenamiento bajo otro nombre de fichero; sobre las otras 95 el clasificador acerto 92. Una ejecucion de sensibilidad reajustada sobre 885 grabaciones unicas sin coincidencias exactas con test tambien obtuvo 97 aciertos de 100. Los errores restantes fueron reggae clasificado como rock, disco como pop y country como rock. La comparacion con otros modelos no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,7 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo; una estimacion conservadora es de 1 a 2 GB en FP32 y menos de 1 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para esta tarea.
- Cabe en GPU de consumo: si, incluidas GPUs de gama baja y potencialmente CPU para lotes pequenos.
- Opciones de despliegue: el repositorio incluye `listen.py` y `requirements.txt` para inferencia directa con PyTorch y soundfile; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros clasificadores de genero musical sobre GTZAN ni comparaciones con alternativas como MERT o CLAP sin ajuste, por lo que no es posible establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- El resultado de 0,97 de accuracy es especifico del split proporcionado y no es una estimacion para artistas desconocidos.
- Cinco grabaciones de test coinciden exactamente con audio de entrenamiento bajo otro nombre; el emparejamiento exacto no descarta regrabaciones, casi duplicados, artistas compartidos ni solapamiento con el preentrenamiento.
- Las salidas son puntuaciones de decision, no probabilidades calibradas de genero, y no deben interpretarse como juicios sobre la identidad del musico.
- La licencia del componente MERT es CC BY-NC 4.0, lo que restringe el uso a fines no comerciales; el componente CLAP es Apache 2.0. Hay que revisar los terminos de ambos modelos upstream antes de cualquier distribucion.
- La distribucion no otorga derechos sobre la musica original de GTZAN y no incluye grabaciones.
- El modelo solo se ha evaluado para trabajo de curso no comercial.
- Los fragmentos cortos pueden repetirse en la salida; se recomienda usar clips de unos 30 segundos.
- No hay informacion sobre sesgos por genero, artista o epoca, ni sobre el rendimiento en idiomas o culturas musicales fuera de GTZAN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tayhill1/songbook-finetuned-gtzan
- Ejercicio del curso de audio (unidad 4): https://huggingface.co/learn/audio-course/chapter4/hands_on
- Receta de fine-tuning del curso: https://huggingface.co/learn/audio-course/chapter4/fine-tuning
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan
- MERT v1 95M: https://huggingface.co/m-a-p/MERT-v1-95M/tree/12af15fef9d0ac838c3f475bfbbf26d2060dd4f5
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Larger CLAP music and speech: https://huggingface.co/laion/larger_clap_music_and_speech/tree/195c3a3e68faebb3e2088b9a79e79b43ddbda76b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
