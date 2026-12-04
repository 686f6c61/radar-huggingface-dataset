# tysirai/TPS-ResNet-BiLSTM-Attn-STR

## Resumen

TPS-ResNet-BiLSTM-Attn-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado en Hugging Face por el usuario tysirai bajo el ecosistema TysirAI. Su objetivo es transcribir a texto el contenido de imagenes que contienen texto en entornos no controlados, como fotografias de carteles, senaletica, productos o capturas de pantalla. El modelo no es un LLM generativo, sino un reconocedor de secuencias de caracteres a partir de una imagen recortada de una region de texto.

La arquitectura sigue el diseno TPS-ResNet-BiLSTM-Attn descrito por Baek et al. en el paper "What Is Wrong With Scene Text Recognition Model Comparisons?" (ICCV 2019), que combina una red de prediccion de transformacion de placa (TPS, thin plate spline) para rectificar la imagen, un extractor de caracteristicas ResNet, una capa recurrente BiLSTM y un decodificador con atencion. El modelo tiene 49.655.999 parametros y se distribuye en formato safetensors, con un tamano de repositorio de 0,2 GB.

Es relevante para desarrolladores que necesitan un componente de OCR especializado y ligero, integrable en pipelines de extraccion de informacion, digitalizacion de documentos o procesamiento de imagenes en produccion. Su licencia Apache-2.0 facilita el uso comercial, aunque la procedencia de los datos de entrenamiento queda marcada como desconocida. Los pesos se han convertido desde la publicacion original y se han validado contra la implementacion DeepTextRecognition (DTR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPS-ResNet-BiLSTM-Attention (STR) |
| Parametros totales | 49.655.999 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa el pipeline clasico de reconocimiento de texto en escena en cuatro etapas: una red TPS (thin plate spline) que aprende a rectificar la imagen de entrada para corregir deformaciones geometricas; un backbone ResNet que extrae un mapa de caracteristicas; una red BiLSTM que modela la secuencia de caracteristicas en ambas direcciones; y un decodificador basado en atencion que genera la secuencia de caracteres de salida. Esta combinacion es la variante "TPS-ResNet-BiLSTM-Attn" del benchmark de Baek et al., que sistematizo las comparaciones entre componentes de STR.

El entrenamiento se realizo con los datasets sinteticos MJSynth y SynthText, ambos habituales en la literatura de STR por su gran volumen y variedad de fuentes, estilos y fondos. No se dispone de informacion sobre el numero exacto de tokens de texto, la composicion detallada del dataset ni sobre si se aplicaron etapas de refinamiento como RLHF o DPO (no aplicables a este tipo de modelo). Los pesos publicados se han convertido desde la release original de los autores y se han verificado contra la implementacion DTR. Un detalle tecnico relevante es la normalizacion de entrada: las imagenes se normalizan al rango [-1, 1], tal como en el codigo de entrenamiento original, no al rango [0, 1] de la primera configuracion de DTR.

## Capacidades

- Reconocimiento de texto en escena a partir de imagenes recortadas de regiones de texto.
- Transcripcion de cadenas de caracteres con un decodificador de atencion sobre secuencias.
- Manejo de texto deformado o rotado gracias al modulo TPS de rectificacion.
- Procesamiento por lotes: la interfaz admite un lote de imagenes y devuelve un lote de etiquetas de texto (`text:labels`).
- Integracion via el runtime TysirAI con la llamada `tysirai.load("hf://tysirai/TPS-ResNet-BiLSTM-Attn-STR@v1")`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo discriminativo de vision, no un LLM.
- No dispone de capacidades de audio ni de generacion de texto libre.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo reconoce lineas de texto recortadas de facturas, formularios o tickets, y su modulo TPS corrige ligeras deformaciones por escaneo, lo que lo hace adecuado para pipelines de extraccion de datos estructurados.
- Lectura de senaletica y carteles en fotografias: al estar entrenado con MJSynth y SynthText, que incluyen gran variedad de fuentes y fondos, puede transcribir texto en imagenes no controladas tomadas con movil.
- Extraccion de texto en imagenes de producto: reconocimiento de etiquetas, numeros de serie o codigos impresos en envases, integrable en flujos de inventario o control de calidad.
- Preprocesado para pipelines de OCR mas amplios: el modelo puede actuar como etapa de reconocimiento tras un detector de regiones de texto, formando un sistema OCR completo por composicion de componentes.
- Procesamiento por lotes en servidores: con 49,6 millones de parametros y pesos de 0,2 GB, es viable ejecutar inferencia por lotes en GPU de gama media para grandes volumenes de imagenes.
- Investigacion en reconocimiento de texto: sirve como linea base reproducible del benchmark de Baek et al. para comparar variantes de backbone, secuencia y decodificador.
- Integracion en aplicaciones de accesibilidad: transcripcion de texto presente en imagenes para lectores de pantalla o asistentes de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 49,6 millones de parametros, los pesos en precision completa ocupan aproximadamente 0,2 GB; la VRAM total necesaria depende del tamano de lote y de las activaciones, pero es previsible que quede por debajo de 1-2 GB en configuraciones habituales (estimacion, no dato publicado).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente por el reducido tamano del modelo; GPU de datacenter (A100, H100) solo necesarias para lotes muy grandes o alto throughput.
- Cabe holgadamente en GPU consumer y probablemente en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el runtime TysirAI indicado en la model card; al ser un modelo de vision en safetensors, tambien puede exportarse a otros runtimes, aunque no se documentan conversiones a GGUF, vLLM, llama.cpp, Ollama o TGI (no disponibles para este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TPS-ResNet-BiLSTM-Attn-STR (este) | 49.655.999 | no aplica | STR | Apache-2.0 | Hugging Face (TysirAI) |
| Otras variantes del benchmark de Baek et al. (p. ej. ResNet-BiLSTM-CTC, Rosetta, STAR-Net) | no disponible | no aplica | STR | Apache-2.0 (codigo original) | Repositorio clovaai en GitHub |
| Modelos OCR generativos tipo TrOCR | no disponible | no aplica | OCR/STR | variable | Hugging Face |

La comparacion cuantitativa de rendimiento entre estas alternativas no esta disponible en la informacion proporcionada; el paper de referencia (arXiv:1904.01906) contiene las tablas comparativas originales.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en reconocimiento de texto en escena; no genera texto libre ni mantiene conversaciones.
- La procedencia de los datos de entrenamiento figura como "unknown", lo que introduce incertidumbre sobre sesgos de dominio, cobertura de alfabetos e idiomas y posibles restricciones derivadas de las licencias de MJSynth y SynthText.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas: el decodificador de atencion puede producir caracteres plausibles pero erroneos en imagenes de baja calidad, con fuentes atipicas o texto muy deformado.
- La normalizacion de entrada debe respetarse estrictamente ([-1, 1]); usar [0, 1] degrada la fidelidad de las salidas, segun advierte la model card.
- No se documentan idiomas soportados; el entrenamiento sintetico con MJSynth y SynthText suele estar dominado por caracteres latinos, por lo que el rendimiento en otros alfabetos es incierto.
- Requiere que la imagen de entrada sea un recorte de una region de texto; no incluye deteccion de texto, por lo que debe combinarse con un detector en pipelines completos.
- Aunque la licencia Apache-2.0 permite uso comercial, la incertidumbre sobre los datos de entrenamiento conviene evaluarla en un contexto legal antes de un despliegue en produccion.
- El modelo tiene muy poca traccion en Hugging Face (23 descargas, 0 likes), lo que reduce la evidencia comunitaria sobre su robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-Attn-STR
- Paper de referencia: https://arxiv.org/abs/1904.01906
- Codigo original: https://github.com/clovaai/deep-text-recognition-benchmark
- Pesos originales: https://drive.google.com/open?id=1b59rXuGGmKne1AuHnkgDzoYgKeETNMv9
