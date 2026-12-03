# tysirai/VGG-CTC-STR

## Resumen

VGG-CTC-STR es un modelo de reconocimiento de texto en escenas (scene text recognition, STR) publicado por TysirAI bajo el identificador tysirai/VGG-CTC-STR. Se trata de una conversion de los pesos originales del repositorio Deep Text Recognition Benchmark (DTR) de Clova AI, asociado al articulo de Baek et al. "What Is Wrong With Scene Text Recognition Model Comparisons? Dataset and Model Analysis" (ICCV 2019, arXiv:1904.01906). El modelo resuelve la tarea de transcribir texto contenido en imagenes de escenas naturales a cadenas de caracteres.

La arquitectura sigue el diseno VGG + CTC descrito en el benchmark: un extractor de caracteristicas convolucional basado en VGG, seguido de una cabeza de clasificacion con Connectionist Temporal Classification (CTC) para alinear secuencias sin necesidad de segmentacion explicita por caracter. El modelo cuenta con 5.570.853 parametros totales segun los pesos en safetensors, lo que lo situa en la gama muy ligera, apta para inferencia en CPU o GPU de consumo.

Es relevante ahora por su licencia Apache-2.0 (tanto codigo como pesos), su integracion en el ecosistema TysirAI mediante carga directa con tysirai.load y su fidelidad verificada numericamente contra la implementacion DTR (atol y rtol iguales a 0 en la salida text:labels). El entrenamiento se realizo sobre MJSynth y SynthText, los dos corpus sinteticos de referencia en STR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN VGG + cabeza CTC (Deep Text Recognition Benchmark) |
| Parametros totales | 5.570.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para reconocimiento de texto; no procesa secuencias de texto de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el alfabeto de salida depende de la configuracion de entrenamiento original, no documentada en la model card) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia de arquitecturas evaluadas en el benchmark DTR: un modulo de transformacion opcional, un extractor de caracteristicas VGG, un modulo de secuencia y un modulo de prediccion CTC. La combinacion VGG + CTC es una de las configuraciones mas simples y rapidas del benchmark, sin mecanismo de atencion ni modulo de transformacion espacial en la variante aqui publicada. La salida es una secuencia de etiquetas de texto alineada mediante CTC, lo que permite decodificar cadenas de longitud variable directamente desde el mapa de caracteristicas convolucional.

El entrenamiento se realizo sobre MJSynth (train) y SynthText (train), dos datasets sinteticos generados por composicion de texto sobre imagenes de fondo, estandar en la literatura de STR. No se documenta en la model card el numero de tokens, el numero de iteraciones, la composicion exacta del dataset ni si hubo etapas de ajuste fino supervisado o refinamiento con RLHF/DPO (no aplicable en esta tarea). La model card indica que los pesos se convirtieron desde la release original de Clova AI y que las salidas se verificaron contra la implementacion DTR, con una fidelidad exacta (atol 0, rtol 0) en la salida text:labels.

Una innovacion practica destacable es la normalizacion de entrada: las imagenes se normalizan al rango [-1, 1], tal como en el codigo de entrenamiento original (dataset.py), mientras que la primera configuracion DTR las alimentaba en [0, 1]. Este detalle es critico para reproducir el comportamiento del modelo.

## Capacidades

- Reconocimiento de texto en imagenes de escenas naturales (scene text recognition), devolviendo la cadena transcrita.
- Procesamiento por lotes: la interfaz declara la entrada images de tipo image con dimension de lote B y la salida text:labels como Text(B), lo que permite inferencia batch.
- Decodificacion CTC sin segmentacion explicita por caracter.
- Integracion nativa en el ecosistema TysirAI mediante tysirai.load("hf://tysirai/VGG-CTC-STR@v1").
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del reconocimiento de texto.
- Capacidades multilingues: no documentadas; dependen del alfabeto configurado en el entrenamiento original.

## Casos de uso

- Digitalizacion de matricula de vehiculos en sistemas de control de acceso: el modelo transcribe la placa desde la imagen recortada; su tamano reducido (5,5 M de parametros) permite ejecutarlo en el propio dispositivo de la camara o en un mini-PC junto al lector.
- Lectura de carteles y senalizacion en aplicaciones de navegacion asistida: se alimenta el recorte del cartel detectado por un modulo previo de deteccion de texto y el modelo devuelve la cadena; la licencia Apache-2.0 facilita su integracion en productos comerciales.
- Extraccion de texto de tickets y etiquetas en pipelines de digitalizacion documental: combinado con un detector de regiones de texto, el modelo procesa cada recorte por lotes gracias a la interfaz batch.
- Indexacion de imagenes en archivos y bibliotecas digitales: se transcribe el texto visible en fotografias para generar metadatos de busqueda; el bajo coste computacional permite procesar grandes volumenes en CPU.
- Preprocesado en sistemas OCR de formularios capturados con movil: el modelo reconoce texto impreso en escenas no controladas y la salida se valida contra un OCR de documento para campos estructurados.
- Prototipado e investigacion en STR: al ser una conversion fiel de los pesos DTR con fidelidad exacta verificada, sirve como linea base reproducible para comparar nuevas arquitecturas de reconocimiento de texto.
- Automatizacion de lectura de paneles informativos en robots moviles o drones: el modelo cabe en GPUs de consumo y puede ejecutarse en tiempo real sobre los recortes detectados por el pipeline de percepcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud (por ejemplo, precision por palabra o por caracter sobre ICDAR, SVT, IIIT5K) ni comparaciones numericas con otras variantes del benchmark DTR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB incluso en precision completa, dado el tamano de 5,57 M de parametros; en la practica, el cuello de botella es la memoria de activaciones del extractor VGG, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; tarjetas como RTX 3060, RTX 4060 o superiores son mas que suficientes. Tambien funciona en A100 o H100, aunque no es necesario para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual e incluso en GPUs integradas.
- Inferencia en CPU: viable; el modelo es lo bastante pequeno para ejecutarse en CPU con latencias de decenas de milisegundos por imagen en hardware moderno (estimacion no verificada, no publicada por el autor).
- Opciones de despliegue: la via documentada es el runtime TysirAI (tysirai.load). No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de vision, los runtimes de LLM no aplican.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/VGG-CTC-STR | 5.570.853 | no aplica | STR (VGG + CTC) | Apache-2.0 | Hugging Face (TysirAI) |
| Otras variantes DTR (Rosetta, STAR-Net, CRNN) | no disponible en esta ficha | no aplica | STR | Apache-2.0 (codigo original) | GitHub clovaai/deep-text-recognition-benchmark |
| Tesseract OCR | no disponible | no aplica | OCR clasico | Apache-2.0 | Repositorio upstream |

La comparacion cuantitativa con alternativas no esta disponible: la model card no publica metricas que permitan contrastar exactitud frente a otras variantes del benchmark ni frente a motores OCR clasicos. La principal ventaja diferencial de esta publicacion es la conversion fiel a safetensors con fidelidad exacta verificada y la carga directa en el runtime TysirAI.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento exclusivo con datos sinteticos (MJSynth, SynthText) puede producir una brecha de dominio frente a texto real con iluminacion, perspective, desenfoque o ruido no representados en la sintesis.
- Riesgo de alucinacion: en STR el modelo puede producir transcripciones incorrectas o caracteres espurios en recortes de baja calidad; no hay mecanismo de confianza documentado en la salida.
- Limitaciones de contexto o idioma: no se documenta el alfabeto ni los idiomas soportados; la salida depende de la configuracion del entrenamiento original. No procesa secuencias de texto de entrada.
- Restricciones de licencia: codigo y pesos bajo Apache-2.0 permiten uso comercial, pero la licencia de los datos de entrenamiento figura como desconocida, lo que conviene revisar antes de un despliegue en produccion.
- Caveat de normalizacion: las imagenes deben normalizarse a [-1, 1]; alimentar en [0, 1] altera el comportamiento respecto al entrenamiento original.
- Dependencia del ecosistema TysirAI: la via de carga documentada es el runtime propio; no se garantiza compatibilidad directa con otros frameworks sin conversion adicional.
- Modelo con muy pocas descargas (26) y un solo like en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- No apto para tareas generativas, de razonamiento, codigo o agentes; su alcance es exclusivamente el reconocimiento de texto en imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/VGG-CTC-STR
- Paper: https://arxiv.org/abs/1904.01906
- Codigo original: https://github.com/clovaai/deep-text-recognition-benchmark
- Pesos originales: https://www.dropbox.com/sh/j3xmli4di1zuv3s/AAArdcPgz7UFxIHUuKNOeKv_a?dl=0
