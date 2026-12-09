# rakansuliman/arabic-htr-small

## Resumen

Arabic HTR Small es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles) para arabe, desarrollado por rakansuliman en el marco del proyecto Tadween. Se trata de un modelo CNN-Transformer con decodificacion CTC entrenado desde cero para transcribir lineas manuscritas aisladas, no paginas completas. Con 20,34 millones de parametros, es una version pequena y temprana del trabajo del autor, separada de su ajuste fino posterior sobre HAFITH.

El modelo resuelve un problema acotado pero relevante: la transcripcion automatica de lineas de manuscritos arabes, un dominio donde los OCR comerciales rinden de forma irregular por la cursividad de la escritura arabe, la variabilidad caligrafica y el estado material de los documentos historicos. Su arquitectura combina cuatro etapas convolucionales con seis capas de encoder Transformer y una cabeza CTC, lo que permite alinear secuencias de longitud variable sin segmentacion previa a nivel de caracter.

Es relevante para investigadores y desarrolladores que trabajen en digitalizacion de patrimonio documental arabe y necesiten un componente de reconocimiento ligero, ejecutable en CPU o en GPU de gama media, que pueda integrarse en pipelines de procesamiento por lineas. El repositorio es de 0,1 GB, el checkpoint se selecciono en la epoca 19 de su experimento final de learning rate y los pesos se distribuyen en Safetensors sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN-Transformer-CTC (4 etapas CNN + 6 capas de encoder Transformer) |
| Parametros totales | 20.342.025 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: una linea recortada, altura fija de 96 px, ancho variable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (exportacion PyTorch; excluye estado del optimizador) |
| Canales CNN | 32, 64, 128, 256 |
| Anchura del Transformer | 512 |
| Cabezas de atencion | 8 |
| Anchura feed-forward | 2048 |
| Vocabulario de salida | 232 caracteres + blank CTC |
| Decodificacion | CTC greedy |
| Entrada | una linea recortada; requiere segmentador externo para paginas completas |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas completo entrenado desde cero, no un ajuste fino de un modelo preentrenado. La parte visual son cuatro etapas convolucionales con 32, 64, 128 y 256 canales que extraen mapas de caracteristicas de la imagen de entrada; la parte secuencial son seis capas de encoder Transformer con anchura 512, ocho cabezas de atencion y feed-forward de 2048. Sobre la salida del encoder se aplica una cabeza de clasificacion con 232 caracteres mas el token blank, y el entrenamiento se optimiza con perdida CTC. La decodificacion en inferencia es CTC greedy, sin beam search ni modelo de lenguaje externo.

El preprocesado del cargador convierte a escala de grises, redimensiona a altura 96 manteniendo el ancho con un factor de 1,5 y un minimo de 384 px, invierte los pixeles y rellena por la derecha. El checkpoint publicado corresponde a la epoca 19 del experimento final de learning rate, seleccionado tras entrenamiento y adaptacion sobre los conjuntos Omar-al-Saleh, Muharaf, AraMs, KHATT, AHDQ y Makhzan. El autor documenta la identidad del checkpoint en un fichero `provenance.json`. No se especifican en la informacion disponible el numero total de tokens de imagen procesados, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO, algo poco habitual en un modelo CTC de reconocimiento.

## Capacidades

- Reconocimiento de texto manuscrito arabe a nivel de linea, con salida de secuencia de caracteres mediante CTC greedy.
- Vocabulario de 232 caracteres mas blank, orientado a escritura arabe de manuscritos.
- Inferencia en CPU o CUDA mediante el cargador propio del repositorio (`Recognizer(device="cpu")` o `"cuda"`).
- Conversion aproximada de orden visual a orden logico (BiDi inverso) para producir texto legible; se puede desactivar con `logical_order=False` para obtener la prediccion en orden visual.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la lectura de imagenes de lineas.
- No incluye segmentacion de paginas ni correccion mediante LLM en esta release.

## Casos de uso

- Digitalizacion de manuscritos arabes por lineas: el modelo recibe recortes de linea ya segmentados y devuelve la transcripcion; encaja en pipelines donde un segmentador previo separa las lineas de cada pagina y el HTR procesa cada una de forma independiente.
- Creacion de corpus de investigacion: investigadores en humanidades digitales pueden transcribir colecciones de manuscritos y revisar despues las salidas, reduciendo el esfuerzo manual frente a la transcripcion integra.
- Indexacion y busqueda full-text en archivos historicos: las transcripciones generadas permiten construir indices de busqueda sobre documentos que antes solo existian como imagen.
- Prototipado en entornos sin GPU: al ser un modelo de 20 millones de parametros, puede ejecutarse en CPU para pruebas de concepto y validacion de calidad antes de escalar a produccion.
- Preprocesado para correccion posterior con LLM: las transcripciones se pueden pasar a un modelo de lenguaje como etapa de correccion ortografica y normalizacion, aunque esta release no incluye ese componente.
- Evaluacion comparativa de HTR arabe: sirve como linea base ligera para medir mejoras frente a modelos mayores o ajustes finos como HAFITH en el mismo dominio.
- Procesamiento por lotes de colecciones documentales: el reducido tamano del checkpoint (0,1 GB) facilita el despliegue en multiples nodos o en contenedores con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20,34 millones de parametros en precision completa el peso del modelo ronda los 80 MB, por lo que la VRAM necesaria es marginal y dominada por las activaciones de la imagen de entrada.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090 o una GPU consumer de gama media-baja lo ejecutan sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con CUDA; tambien funciona en CPU segun la documentacion del cargador.
- Opciones de despliegue: el modelo es un modulo PyTorch personalizado, no un `AutoModel` de Transformers. El despliegue previsto es descargar el repositorio, instalar `requirements.txt` y usar `inference.Recognizer`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arabic HTR Small (rakansuliman) | 20,34 M | linea de altura 96 px, ancho variable | HTR arabe linea a linea | no disponible | Hugging Face |
| HAFITH fine-tune (mismo autor) | no disponible | no disponible | HTR arabe | no disponible | mencionado en la model card, sin datos tecnicos |
| OCR genericos comerciales | no disponible | pagina completa | OCR multilingue | propietaria | APIs comerciales |

No se dispone de datos publicos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- El modelo predice caracteres en orden visual; la conversion BiDi inversa del cargador es aproximada y puede reordenar incorrectamente puntuacion, numeros y texto con scripts mixtos.
- La calidad del reconocimiento depende de la calidad del recorte y del estilo de escritura; las transcripciones requieren revision humana, especialmente en manuscritos danados o con caligrafias poco representadas.
- Esta release no incluye segmentacion de paginas ni correccion mediante LLM, por lo que solo procesa lineas ya recortadas.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de integrarlo en productos.
- No se documentan sesgos especificos, pero al entrenarse sobre un conjunto acotado de corpus (Omar-al-Saleh, Muharaf, AraMs, KHATT, AHDQ, Makhzan) su generalizacion a otras colecciones o epocas no esta garantizada.
- El riesgo de alucinacion en sentido estricto no aplica a un modelo CTC, pero si existe riesgo de sustituciones y omisiones de caracteres que pueden alterar el contenido historico.
- El modelo no es compatible con la API estandar de Transformers; la integracion requiere el codigo de inferencia propio del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rakansuliman/arabic-htr-small
- Dataset de referencia: https://huggingface.co/datasets/TheSeniorTeam/Arabic_Manuscript_Collection_Dataset
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo adicionales ni demos.
