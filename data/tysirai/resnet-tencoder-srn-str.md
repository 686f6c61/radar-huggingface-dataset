# tysirai/ResNet-TEncoder-SRN-STR

## Resumen

ResNet-TEncoder-SRN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por TysirAI bajo el identificador `tysirai/ResNet-TEncoder-SRN-STR`. Implementa la arquitectura SRN (Semantic Reasoning Networks) descrita por Yu et al. en el articulo "Towards Accurate Scene Text Recognition with Semantic Reasoning Networks" (CVPR 2020, arXiv:2003.12294). El modelo recibe una imagen y devuelve la etiqueta de texto reconocida en ella, lo que lo situa en la categoria de modelos de vision para OCR de texto natural.

El modelo combina un backbone convolucional ResNet con un encoder de transformer (TEncoder) y el modulo de razonamiento semantico propio de SRN, orientado a mejorar la precision en texto curvado, borroso o con oclusiones parciales. Con 57.301.994 parametros (unos 57,3 M) y un repo de 0,2 GB, es un modelo compacto pensado para inferencia eficiente, no para generacion de texto general.

Es relevante porque ofrece pesos convertidos y verificados del release original de SRN en un formato moderno (safetensors) y con una interfaz estandarizada de carga, lo que facilita su uso en pipelines de OCR sin depender del codigo original en PyTorch ni de descargas desde Baidu Pan. La fidelidad declarada frente a la implementacion DeepTextRecognition (DTR) es exacta (atol 0, rtol 0) en la salida `text:labels`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet) + Transformer encoder (TEncoder) + Semantic Reasoning Network (SRN) |
| Parametros totales | 57.301.994 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (entrenado sobre MJSynth y SynthText, que cubren principalmente caracteres latinos) |
| Licencia | unknown (codigo, pesos y datos de entrenamiento sin licencia declarada) |
| Formato de pesos | safetensors |
| Entrada | imagen normalizada a [-1, 1] |
| Salida | `text:labels` (texto reconocido) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SRN: un backbone ResNet extrae caracteristicas visuales de la imagen de entrada, un encoder de transformer (TEncoder) modela dependencias globales sobre esas caracteristicas y un modulo de razonamiento semantico (SRN) refina la secuencia de caracteres combinando informacion visual y semantica antes de la decodificacion. Esta combinacion busca corregir errores en texto con baja calidad visual apoyandose en el contexto linguistico de la propia cadena.

El entrenamiento se realizo sobre MJSynth (train) y SynthText (train), dos datasets sinteticos habituales en reconocimiento de texto en escena. No se especifica en la informacion disponible el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si hubo etapas de ajuste fino supervisado adicionales. Los pesos se convirtieron desde el release original del autor (alojado en Baidu Pan) y se verificaron contra la implementacion DeepTextRecognition, con coincidencia exacta en la salida. La normalizacion de entrada es [-1, 1], siguiendo clovaai/deep-text-recognition-benchmark.

## Capacidades

- Reconocimiento de texto en escena a partir de una imagen (scene text recognition).
- Salida de etiqueta de texto (`text:labels`) para cada imagen de entrada.
- Manejo de texto con distorsiones tipicas de escenas naturales: curvatura, perspectiva, borrosidad y oclusiones parciales, gracias al modulo de razonamiento semantico.
- Procesamiento por lotes (la interfaz declara `Text(B)`, es decir, salida por batch).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.
- Capacidades multilingues: no disponibles; el entrenamiento con MJSynth y SynthText esta orientado a caracteres latinos.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo reconoce lineas de texto en imagenes de documentos y devuelve la cadena correspondiente, adecuado por su tamano compacto y su entrenamiento en texto sintetico diverso.
- Lectura de matriculas y senalizacion: reconocimiento de texto corto en imagenes de camaras, donde la arquitectura SRN corrige errores por desenfoque o angulo.
- Extraccion de texto en capturas de pantalla y fotos de movil: integrable en apps moviles o servicios ligeros gracias a sus 57 M de parametros.
- Preprocesado en pipelines de OCR: uso como etapa de reconocimiento tras un detector de texto, con salida estandarizada por batch.
- Indexado de imagenes con texto: reconocer texto en fotos de archivo para generar metadatos y busqueda.
- Verificacion de calidad en digitalizacion masiva: comparar la salida del modelo con transcripciones de referencia para detectar imagenes mal escaneadas.
- Investigacion en reconocimiento de texto: base reproducible para comparar variantes de SRN frente a otras arquitecturas, dado que los pesos estan verificados contra DTR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de fidelidad declarada es la comparacion contra DeepTextRecognition en el conjunto `fidelity`, con atol 0 y rtol 0 en la salida `text:labels`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para lotes pequenos, dado el tamano de 57,3 M de parametros (unos 229 MB en fp32 y unos 115 MB en fp16).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: el modelo se carga mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/ResNet-TEncoder-SRN-STR@v1")`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-TEncoder-SRN-STR (este) | 57,3 M | no aplica | STR | unknown | Hugging Face (safetensors) |
| SRN original (chenjun2hao/SRN.pytorch) | no disponible | no aplica | STR | sin licencia | Codigo en GitHub, pesos en Baidu Pan |
| DeepTextRecognition (DTR) | no disponible | no aplica | STR | no disponible | Referencia de verificacion citada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia desconocida para codigo, pesos y datos de entrenamiento: no hay autorizacion explicita para uso comercial; el autor indica que los pesos se retiraran a peticion del autor original.
- El repositorio original no tiene licencia, lo que anade incertidumbre legal al uso en produccion.
- Entrenado solo con datos sinteticos (MJSynth y SynthText): puede degradarse en dominios reales muy distintos (manuscrito, alfabetos no latinos, tipografias decorativas).
- Riesgo de alucinacion de caracteres en imagenes con poco texto o muy degradadas, propio de los modelos de reconocimiento.
- Idiomas soportados no declarados; se espera un sesgo hacia caracteres latinos.
- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta herramientas ni agentes.
- La normalizacion de entrada debe ser [-1, 1]; usar [0, 1] produce resultados incorrectos, segun advierte la propia model card.
- Dependencia de la libreria propietaria `tysirai` para la carga estandarizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ResNet-TEncoder-SRN-STR
- Paper SRN (arXiv): https://arxiv.org/abs/2003.12294
- Codigo original SRN: https://github.com/chenjun2hao/SRN.pytorch
- Pesos originales (Baidu Pan): https://pan.baidu.com/s/1E5xeajIl_fvtrGWyrE9CeA
- Implementacion de referencia DTR: no disponible como enlace directo en la informacion proporcionada
