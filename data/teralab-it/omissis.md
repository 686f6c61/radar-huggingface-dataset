# TeraLab-it/Omissis

## Resumen

Omissis es un modelo de clasificación de tokens basado en DistilBERT multilingüe, desarrollado por TeraLab, disenado para detectar y anonimizar datos personales (PII) en texto, con especial enfasis en italiano. El modelo forma parte de una aplicacion de privacidad que sustituye nombres, codigos fiscales, IBAN, tarjetas de credito y otros datos sensibles por marcadores de posicion antes de enviar el texto a un chatbot, y los restaura en la respuesta. Todo el procesamiento ocurre localmente, sin conexion a internet.

Arquitectura DistilBERT de 6 capas y 12 cabezas de atencion, con aproximadamente 135 millones de parametros y una ventana de contexto de 512 tokens. Detecta 49 tipos de PII mediante 99 clases BIO, complementado con una capa determinista de validacion por checksum (codigo fiscal italiano, IBAN, partida IVA, tarjetas y correo electronico). Su relevancia radica en ofrecer una solucion de privacidad ejecutable en CPU (aproximadamente 21 ms por frase) que cumple con requisitos de RGPD para flujos de trabajo con LLM en entornos corporativos o personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBertForTokenClassification (transformer destilado, 6 capas, 12 cabezas) |
| Parametros totales | ~135 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | italiano, ingles, frances, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 539 MB; pendiente de publicacion segun la model card) |

## Arquitectura y entrenamiento

El modelo se basa en `distilbert-base-multilingual-cased`, una version destilada de BERT multilingue con 6 capas y 12 cabezas de atencion. Se ha fine-tuneado como clasificador de tokens con 99 clases BIO que cubren 49 tipos de entidades PII. El entrenamiento se realizo sobre 198.797 ejemplos durante 3 epocas. No se especifica si hubo tecnicas de RLHF o DPO, ni la composicion detallada del dataset.

La innovacion principal es el enfoque hibrido en dos capas: una capa determinista con validacion matematica (digito de control del codice fiscale, ISO 13616 mod 97 para IBAN, digito de control de partida IVA, algoritmo de Luhn para tarjetas) que tiene prioridad, y la capa neuronal que detecta entidades en texto libre. El motor mantiene la consistencia de los marcadores (la misma persona recibe siempre el mismo marcador) y los restaura aunque el chatbot altere espacios o mayusculas.

## Capacidades

- Deteccion de PII en texto libre en italiano, ingles, frances y aleman: nombres, direcciones, contactos, datos bancarios, direcciones de criptomonedas, credenciales, direcciones IP y user agents.
- 49 tipos de PII cubiertos mediante clasificacion de tokens con etiquetado BIO.
- Validacion determinista por checksum para codice fiscale, IBAN, partida IVA, tarjetas de credito y correo electronico.
- Anonimizacion y pseudonimizacion con marcadores consistentes y restauracion posterior.
- Ejecucion en dispositivo (on-device) sin conexion a internet; el servidor escucha solo en `127.0.0.1`.
- Procesamiento en CPU con baja latencia (aproximadamente 21 ms por frase).
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo de clasificacion de tokens, no generativo.

## Casos de uso

- Anonimizacion previa a chatbots: el modelo detecta y sustituye datos personales antes de enviar texto a un LLM externo, y restaura los valores originales en la respuesta. Adecuado por su ejecucion local y baja latencia.
- Cumplimiento RGPD en entornos corporativos: procesamiento de documentos con datos personales para anonimizarlos antes de compartirlos con herramientas de terceros, gracias a la cobertura de 49 tipos de PII y la validacion por checksum.
- Procesamiento de documentos legales italianos: deteccion de codigos fiscales, IBAN y nombres en contratos o escritos, con validacion matematica del digito de control del codice fiscale.
- Atencion al cliente con datos sensibles: anonimizacion de conversaciones que contienen datos bancarios o de contacto antes de su registro o analisis.
- Despliegue en equipos sin GPU: inferencia en CPU a aproximadamente 21 ms por frase, adecuada para portatiles y estaciones de trabajo convencionales.
- Filtrado de datos en pipelines de datos: integracion en flujos de preprocesamiento para eliminar PII de datasets antes de su uso en entrenamiento o analisis.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 italiano | 0.980 (precision 97.42%, recall 98.01% global) |
| F1 frances | 0.980 |
| F1 aleman | 0.976 |
| F1 ingles | 0.970 |
| Latencia por frase (NVIDIA A100) | 6.96 ms |
| Latencia por frase (CPU, Windows, Python 3.11) | 21.6 ms |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 539 MB para los pesos en safetensors (sin cuantizacion disponible); en CPU no requiere VRAM.
- GPU recomendadas: NVIDIA A100 para maxima velocidad (6.96 ms por frase); funciona en cualquier GPU convencional.
- Cabe en GPU consumer: si, dado el tamano de aproximadamente 135 millones de parametros.
- Opciones de despliegue: aplicacion local con Python 3.10-3.13 (`python omissis.py`), instalador Windows (`OmissisSetup.exe`, 82 KB) que abre una pagina web local en `127.0.0.1:8000`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 21.6 ms por frase en CPU (Windows, Python 3.11) y 6.96 ms en NVIDIA A100.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo comparte base con `distilbert-base-multilingual-cased` (Apache 2.0), pero no se ofrecen metricas de alternativas de deteccion de PII.

## Limitaciones y advertencias

- No es un anonimizador perfecto: puede dejar escapar aproximadamente un 2% de los datos personales, y mas en textos inusuales. La model card recomienda releer siempre el texto antes de enviarlo.
- El modelo neuronal debe usarse junto con la capa de checksum (`pii_ibrido.py`), nunca solo, para IBAN, codice fiscale, tarjetas y partida IVA.
- Ventana de contexto limitada a 512 tokens, lo que restringe el procesamiento de documentos largos sin fragmentacion.
- Cobertura linguistica limitada a italiano, ingles, frances y aleman; el enfasis principal es el italiano.
- Los pesos (`model.safetensors`, 539 MB) estan pendientes de publicacion en el repositorio segun la model card; actualmente el repo contiene configuracion, mapa de etiquetas y capa de checksum.
- No es un modelo generativo: no soporta generacion de texto, razonamiento, codigo ni tool calling.
- Riesgo de sesgos y alucinaciones en clasificacion: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, con atribucion a TeraLab y al modelo base DistilBERT multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/TeraLab-it/Omissis
- Web oficial: https://tera-lab.it/omissis
- GitHub y aplicacion: https://github.com/maxpy9/omissis-pii-italiano
- Modelo relacionado: https://huggingface.co/TeraLab-it/Titanium-1.0
- Modelo relacionado: https://huggingface.co/TeraLab-it/Spark-Decide
