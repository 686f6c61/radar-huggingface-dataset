# Vamitra/keynote-prompter-nli

## Resumen

keynote-prompter-nli es un modelo de inferencia de lenguaje natural (NLI) afinado a partir de MoritzLaurer/deberta-v3-base-zeroshot-v2.0 y convertido a Core ML para su ejecución en dispositivo. Lo desarrolla Vamitra como componente interno de PointCue, una aplicación que marca puntos de un guion a medida que el orador los va mencionando en un discurso. El modelo resuelve una tarea muy concreta: decidir si una frase pronunciada implica realmente un punto del guion o solo lo menciona de pasada.

La arquitectura subyacente es DeBERTa-v3-base, un transformer encoder de 86 millones de parámetros con atención desenredada, adaptado a clasificación zero-shot mediante NLI. La ventana de entrada está fijada en 128 tokens, suficiente para el par premisa-hipótesis que maneja la aplicación. Los pesos se distribuyen en int8 con cómputo en fp16 y el paquete completo ocupa unos 0,4 GB.

Su relevancia es doble: por un lado, demuestra un patrón de despliegue de modelos NLI pequeños en el borde (iOS 18 / macOS 15 o posterior) sin conexión; por otro, ilustra cómo un modelo base multilingüe puede especializarse con datos sintéticos generados y verificados por dos modelos distintos para una única tarea de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer encoder) |
| Parametros totales | 86 millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 tokens (entrada fija `[1, 128]`) |
| Tipos de cuantizacion | int8 lineal simetrica, computo en fp16 |
| Idiomas soportados | ingles, espanol, aleman, frances, portugues, italiano, hindi (segun datos de entrenamiento; el tokenizador esta optimizado para ingles) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlpackage` / `.mlmodelc`), con `manifest.json` que incluye tamanos y SHA-256 |

## Arquitectura y entrenamiento

El modelo es un DeBERTa-v3-base con atención desenredada, tomado en la revisión `8e7e5af5983a0ddb1a5b45a38b129ab69e2258e8` de MoritzLaurer/deberta-v3-base-zeroshot-v2.0, que ya venía ajustado para clasificación zero-shot vía NLI. La entrada es el par estándar `[CLS] premisa [SEP] hipótesis [SEP]` con `input_ids` y `attention_mask` en int32 de forma `[1, 128]`. La salida es la probabilidad softmax de entailment, no los logits crudos.

El afinamiento de la versión 2 se hizo sobre unos 300 discursos sintéticos en siete idiomas, escritos como salida de speech-to-text. DeepSeek V4.1 Flash generó cada discurso con etiquetas y DeepSeek V4 Pro lo reetiquetó de forma independiente; solo se conservaron las líneas en las que ambos coincidían (95 %). No se usaron discursos reales ni datos personales. En la conversión a Core ML se introdujeron varios cambios: pesos redondeados a int8, enmascaramiento de padding solo por clave (el enmascaramiento query × key original produce NaN en fp16 que se propagan a todas las salidas), sustitución de algunos helpers de TorchScript por equivalentes en Python plano y salida softmaxeada. El modelo base original se conserva en la raíz del repositorio como versión 1 (umbral de cobertura 0,5); la versión 2, en `v2/`, es la afinada (umbral 0,9).

## Capacidades

- Clasificación NLI binaria: dada una premisa (las dos últimas frases del orador) y una hipótesis del tipo "The speaker says that <punto del guion>", devuelve la probabilidad de que la premisa implique la hipótesis.
- Detección de cobertura de puntos de un guion en tiempo real, diferenciando mención del tema frente a declaración efectiva del punto.
- Inferencia completamente offline en dispositivo (iOS 18 / macOS 15 o posterior), sin llamadas a servidor.
- Multilingüe en los siete idiomas de entrenamiento, con hindi como el más débil por el tokenizador orientado a inglés.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio; es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Marcado automático de puntos en presentaciones: la app captura las dos últimas frases del orador por speech-to-text, construye la hipótesis "The speaker says that <punto>" y marca el punto como cubierto al superar 0,9 de probabilidad. Es el caso para el que se diseñó.
- Entrenamiento de oradores: permite ensayar un discurso y obtener un informe de qué puntos se cubrieron y cuáles se omitieron, sin enviar audio a la nube.
- Evaluación de entrevistas o ruedas de prensa: comprobar si un portavoz tocó todos los mensajes clave predefinidos en una comparecencia grabada.
- Verificación de cumplimiento en atención al cliente: detectar si un agente mencionó los avisos legales obligatorios durante una llamada transcrita.
- Docencia y evaluación oral: contrastar una exposición transcrita contra una rúbrica de contenidos mínimos, con umbral ajustable.
- Moderación de paneles y mesas redondas: seguir en directo qué temas acordados se han tratado y cuáles quedan pendientes.
- Integración en apps de notas: marcar automáticamente los puntos tratados en una reunión transcrita localmente, manteniendo los datos en el dispositivo.

## Benchmarks y rendimiento

Evaluación sobre 10 discursos sintéticos reservados más los tres conjuntos de test originales (107 puntos, ninguno visto en entrenamiento), según la model card:

| Modelo | Umbral | Puntos encontrados | Falsos positivos |
|---|---|---|---|
| keynote-prompter-nli v2 (int8) | 0,9 | 95 / 107 | 4 |
| Modelo base (v1, sin afinar) | 0,9 | 66 / 107 | 2 |
| Modelo base (v1, sin afinar) | 0,5 | 73 / 107 | 3 |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en dispositivo Apple con Neural Engine o GPU integrada; requisito mínimo iOS 18 / macOS 15.
- Tamaño del paquete: 0,4 GB en el repositorio, con pesos int8 y cómputo fp16.
- No requiere GPU de servidor: está pensado para ejecutarse en iPhone, iPad o Mac sin conexión.
- Despliegue mediante Core ML; no se distribuyen pesos en safetensors ni GGUF, por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables directamente.
- Latencia y throughput no publicados; al tratarse de un encoder de 86 M de parámetros con entrada de 128 tokens, la inferencia es de milisegundos en hardware Apple reciente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| keynote-prompter-nli | 86 M | 128 tokens | NLI zero-shot especializado | MIT | Core ML int8 |
| MoritzLaurer/deberta-v3-base-zeroshot-v2.0 | 86 M | 512 tokens | NLI zero-shot general | MIT | safetensors |
| microsoft/deberta-v3-base | 86 M | 512 tokens | encoder base (fine-tuning) | MIT | safetensors |
| cross-encoder/nli-deberta-v3-base | 86 M | 512 tokens | NLI (MNLI) | MIT | safetensors |

La diferencia clave frente a los modelos base es la especialización: el afinamiento con discursos sintéticos sube la recuperación de puntos de 66 a 95 sobre 107 con el mismo umbral, a costa de perder generalidad y de recortar el contexto a 128 tokens.

## Limitaciones y advertencias

- Modelo de clasificación, no generativo: no produce texto, solo una probabilidad de entailment.
- Contexto limitado a 128 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Entrenado únicamente con datos sintéticos; puede fallar en registros orales reales con ruido, muletillas o speech-to-text imperfecto.
- Hindi es el idioma más débil por el tokenizador orientado a inglés; el rendimiento en el resto de idiomas no está cuantificado por separado.
- Riesgo de falsos positivos (4 sobre 107 en la evaluación) y de falsos negativos (12 sobre 107); el umbral de 0,9 está calibrado para esta tarea concreta y no debe reutilizarse sin recalibrar.
- La conversión a int8 altera las puntuaciones en el segundo o tercer decimal respecto al modelo original.
- Licencia MIT, permite uso comercial; se debe mantener la atribución a Moritz Laurer (modelo base) y a Microsoft (DeBERTa-v3-base).
- Dependencia de la plataforma Apple: no hay pesos portables a otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vamitra/keynote-prompter-nli
- Modelo base: https://huggingface.co/MoritzLaurer/deberta-v3-base-zeroshot-v2.0
- DeBERTa-v3-base original: https://huggingface.co/microsoft/deberta-v3-base
