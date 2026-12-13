# St4lex/rukopys-trocr-ukrainian-handwriting

## Resumen

Rukopys TrOCR Ukrainian Handwriting es un modelo de reconocimiento optico de caracteres (OCR) especializado en escritura manuscrita ucraniana. Lo desarrollan Oleh Hutsuliak y Oleksandr Stadnik en el marco de un proyecto de curso en la Ukrainian Catholic University, y se publica en Hugging Face bajo el identificador St4lex/rukopys-trocr-ukrainian-handwriting. El modelo resuelve un problema concreto: leer una linea recortada de texto manuscrito en ucraniano y devolver su transcripcion, algo para lo que los OCR genericos entrenados en texto impreso rinden mal.

Tecnicamente es un modelo vision-encoder-decoder de la familia TrOCR, con 333,9 millones de parametros totales y pesos en safetensors de 1,3 GB. Se obtiene por ajuste fino del modelo base cyrillic-trocr/trocr-ukrainian-handwritten sobre el corpus RUKOPYS, un conjunto de lineas manuscritas anotadas y de paginas revisadas con etiquetado automatico. La arquitectura procesa cada imagen reescalada a 384 x 384 y genera la secuencia de texto con decodificacion por haces.

Su relevancia actual es doble: por un lado, cubre un idioma y una modalidad (manuscrito cirilico) con pocos recursos publicos; por otro, ofrece un punto de partida ligero y con licencia MIT para digitalizar archivos y dictados en ucraniano, a costa de una precision limitada y de requerir un detector de lineas previo para trabajar con paginas completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR) |
| Parametros totales | 333.921.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; genera hasta max_length=130 tokens en la configuracion de referencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema TrOCR: un codificador de vision tipo ViT procesa la imagen de la linea (reescalada a 384 x 384) y un decodificador transformer autoregresivo genera la transcripcion token a token. La generacion de referencia usa busqueda por haces con num_beams=4, no_repeat_ngram_size=0 y max_length=130, ajustes con los que se midieron las puntuaciones publicadas.

El entrenamiento parte de cyrillic-trocr/trocr-ukrainian-handwritten (revision 2f717bb4) y se realiza en dos fases. Primero, ajuste fino sobre lineas humanas de RUKOPYS v2.2. Despues, continuacion durante 2.800 pasos sobre una mezcla de esas lineas humanas y 14.918 lineas etiquetadas automaticamente (silver) procedentes de 1.050 paginas revisadas de la version v3.0, con learning rate 3e-5, batch de 16 y semilla 42. El autor documenta un hallazgo relevante: entrenar solo con lineas silver empeoraba los resultados en dictados, porque esas paginas no contienen dictados; mantener las lineas humanas en la mezcla corrigio el problema. No se documenta uso de RLHF ni DPO, algo esperable en un modelo OCR.

## Capacidades

- Reconocimiento de escritura manuscrita ucraniana sobre una linea recortada de imagen.
- Conversion imagen-texto (pipeline image-to-text) con salida de texto plano.
- Manejo de texto manuscrito procedente de contextos variados (dictados, apuntes, ejercicios), aunque con mayor tasa de error en escritura escolar y universitaria.
- Integracion directa con la libreria transformers mediante TrOCRProcessor y VisionEncoderDecoderModel.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking ni de etiquetas think.
- No procesa vision mas alla de la linea de texto de entrada ni admite audio.
- Capacidad multilingue limitada al ucraniano; no se documentan otros idiomas.

## Casos de uso

- Digitalizacion de archivos manuscritos ucranianos: dado un escaneo, se recorta cada linea con un detector (el autor cita RF-DETR Small 1536) y se pasa al modelo para obtener la transcripcion; encaja por su licencia MIT y su tamano reducido.
- Procesamiento de dictados y apuntes de clase: el modelo se entreno con lineas humanas de RUKOPYS que incluyen dictados, lo que lo hace util para transcribir cuadernos escolares y universitarios, aunque con mas errores en ese dominio.
- Construccion de pipelines OCR por lotes: al ser ligero (333,9 M de parametros) y caber en una GPU de consumo, permite procesar grandes volumenes de lineas en servidores modestos.
- Prototipado e investigacion en OCR cirilico: sirve como linea base reproducible (semilla, pasos y learning rate documentados) para comparar mejoras en reconocimiento de manuscrito ucraniano.
- Digitalizacion de patrimonio documental con presupuesto limitado: la licencia MIT permite uso comercial y modificacion sin restricciones de atribucion mas alla de la propia licencia.
- Preetiquetado para anotacion humana: sus salidas pueden usarse como borrador que revisores corrigen, reduciendo el coste de crear nuevos corpus anotados.
- Aplicaciones educativas de correccion asistida: transcripcion de ejercicios manuscritos para su evaluacion automatica o busqueda, aceptando la tasa de error documentada.

## Benchmarks y rendimiento

El autor publica tasas de error de caracter (CER), donde menor es mejor, medidas con la configuracion de decodificacion indicada:

| Conjunto de evaluacion | CER |
|---|---:|
| Validacion, 2.076 lineas anotadas | 10,46% |
| Test de RUKOPYS v3.0, 382 paginas completas (lineas detectadas con RF-DETR Small 1536) | 17,84% |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a esta tarea). El CER de pagina incluye lineas omitidas, sobrantes y mal ordenadas; el autor indica que no evaluo este modelo sobre las lineas anotadas del conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-3 GB en precision completa (fp32/fp16) para 333,9 M de parametros, mas el coste de activaciones del codificador de vision; cifra orientativa, no publicada por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo se justifican por volumen de procesamiento.
- Cabe en GPU de consumo: si, practicamente en cualquier tarjeta moderna (GTX 1650, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: transformers con PyTorch es la via documentada; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo vision-encoder-decoder la compatibilidad con esos motores no esta garantizada.
- Latencia y throughput estimados: no disponibles; dependen del hardware, del tamano del lote y de la decodificacion por haces (num_beams=4 multiplica el coste respecto a decodificacion greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rukopys TrOCR Ukrainian Handwriting (este) | 333,9 M | linea 384 x 384, salida hasta 130 tokens | 10,46% (validacion) / 17,84% (pagina) | MIT | Hugging Face |
| cyrillic-trocr/trocr-ukrainian-handwritten (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Adaptador Qwen3.5-4B del mismo proyecto (TrOCR M frente a adaptador) | ~4 B (Qwen3.5-4B) | no disponible | mas preciso segun el autor, sin cifra publicada | no disponible | GitHub del proyecto |

El autor indica que el adaptador Qwen3.5-4B es mas preciso pero consume mucha mas memoria; no se publican cifras comparativas de CER para ese adaptador en la informacion disponible. No se identifican otros modelos publicos comparables de OCR manuscrito ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con lineas individuales: para paginas completas hace falta un detector de lineas previo; sin el, el modelo no segmenta.
- Cada recorte se comprime a 384 x 384, lo que degrada el reconocimiento de lineas largas.
- La escritura universitaria y escolar es el dominio mas dificil; se espera un CER superior al de validacion en esos casos.
- El CER de pagina (17,84%) incluye lineas omitidas, sobrantes y mal ordenadas, por lo que el error real percibido en produccion puede ser mayor que el CER por linea.
- Riesgo de alucinacion: como modelo generativo autoregresivo, puede producir caracteres o palabras plausibles que no estan en la imagen, especialmente en recortes borrosos o mal segmentados.
- Sesgos conocidos: no documentados por el autor; al entrenarse con un corpus academico ucraniano, puede estar sesgado hacia ese estilo de escritura y vocabulario.
- Limitacion de idioma: solo ucraniano; no se garantiza comportamiento en ruso, otros idiomas cirilicos ni alfabeto latino.
- Restricciones de licencia: los pesos son MIT (uso comercial permitido), pero los datos de entrenamiento RUKOPYS son CC BY 4.0 y exigen atribucion a la Ukrainian Catholic University.
- No se documentan variantes cuantizadas ni soporte en motores de inferencia de alto rendimiento; la integracion en produccion a gran escala requiere validacion propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/St4lex/rukopys-trocr-ukrainian-handwriting
- Codigo y resultados completos: https://github.com/intersect1on/pandemonium-rukopys
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Modelo base: cyrillic-trocr/trocr-ukrainian-handwritten (referencia en Hugging Face, revision 2f717bb4)
