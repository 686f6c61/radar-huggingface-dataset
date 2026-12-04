# Turnitout/ai-vs-human-text-detector-modernbert

## Resumen

El detector de texto IA vs humano basado en ModernBERT es un clasificador binario de la familia ModernBERT, desarrollado por el usuario Turnitout a partir del modelo base `answerdotai/ModernBERT-base` (149,6 millones de parametros). Su funcion es determinar si un fragmento de texto ha sido generado por un modelo de lenguaje (clase `0`) o escrito por una persona (clase `1`). La particularidad frente a detectores previos, habitualmente limitados a 512 tokens, es que procesa hasta 1.536 tokens en una sola pasada, lo que equivale a unos 1.100-1.200 palabras de texto continuo sin truncar.

El modelo se publica con licencia MIT y un repositorio de 0,7 GB que incluye pesos en safetensors y una exportacion ONNX, lo que facilita su despliegue tanto en entornos Python con Transformers como en runtimes de inferencia sin dependencia de PyTorch. Esta pensado exclusivamente para ingles y para la tarea de clasificacion, no para generacion.

Su relevancia actual radica en que la deteccion de contenido sintetico se ha vuelto un requisito operativo en plataformas editoriales, educativas y de moderacion, y los clasificadores de contexto corto fallan cuando el texto supera las pocas centenas de palabras. Aqui el modelo ofrece una ventana tres veces mayor con un coste computacional contenido, aunque con un recall bajo en la clase IA que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, atencion con rotary embeddings y activacion GeGLU), fine-tuned para clasificacion binaria |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.536 tokens (aprox. 1.100-1.200 palabras) |
| Tipos de cuantizacion | no disponible en la model card; el repo incluye exportacion ONNX, lo que habilita cuantizacion posterior a int8 mediante herramientas ONNX Runtime |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer que moderniza la arquitectura BERT clasica incorporando rotary positional embeddings (RoPE), atencion alterna local/global, activacion GeGLU y un preprocesado que permite contextos largos sin el coste cuadratico de la atencion completa. Sobre esa base se anade una cabeza de clasificacion binaria y se realiza un fine-tuning supervisado con pares texto-etiqueta.

Los datos de entrenamiento derivan del dataset publicado en `Taab-cyber/AI-vs-Human-Text-Detector-RoBERTa` (licencia MIT), orientado a distinguir produccion humana de produccion de modelos de lenguaje. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del corpus, ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un clasificador, el ajuste es puramente supervisado con entropia cruzada. La evaluacion reportada se hizo sobre `Test_data.csv` con 7.973 muestras de hasta 1.302 palabras.

No se documentan innovaciones adicionales como decodificacion especulativa (no aplica a un encoder de clasificacion) ni tecnicas de atencion lineal mas alla de las propias de ModernBERT.

## Capacidades

- Clasificacion binaria de texto: devuelve la etiqueta `0` (generado por IA) o `1` (escrito por humano) con su puntuacion de confianza.
- Procesamiento de contexto largo: hasta 1.536 tokens en una unica pasada, lo que permite clasificar articulos, ensayos o hilos completos sin truncar.
- Inferencia rapida: al ser un encoder de 149,6 millones de parametros, el coste por muestra es muy inferior al de un modelo generativo del mismo tamano.
- Despliegue en ONNX: la exportacion incluida permite ejecutar el modelo en ONNX Runtime, sin PyTorch, y en entornos de produccion con requisitos de latencia estrictos.
- Integracion con el pipeline `text-classification` de Hugging Face Transformers mediante una sola linea de codigo.
- Capacidad multilingue: limitada al ingles; no se declara soporte para otros idiomas.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido en plataformas editoriales: clasificar articulos o comentarios enviados por usuarios para marcar posible contenido sintetico antes de la revision humana, aprovechando la ventana de 1.536 tokens para cubrir textos completos de hasta 1.200 palabras.
- Filtrado en pipelines de datos de entrenamiento: descartar muestras generadas por IA de un corpus destinado a entrenar otros modelos, con un umbral de confianza ajustable segun la clase; el alto recall en la clase humana (1,00) reduce el riesgo de eliminar texto legitimo.
- Verificacion en entornos academicos: detectar posibles entregas generadas por modelos de lenguaje en trabajos de extension media, siempre como senal de alerta y no como prueba definitiva, dado el recall de 0,64 en la clase IA.
- Analisis de resenas y opiniones en comercio electronico: etiquetar resenas sospechosas de ser generadas en masa para priorizar la revision manual de las mas dudosas.
- Monitorizacion de foros y redes: procesar hilos completos (hasta 1.100 palabras) en una sola pasada para detectar campanas de contenido automatizado.
- Investigacion sobre deteccion de texto sintetico: servir como linea base reproducible (licencia MIT, pesos abiertos, exportacion ONNX) para comparar con detectores futuros o para estudiar el sesgo del clasificador por dominio.
- Preprocesado en sistemas de moderacion en tiempo real: al ser un encoder pequeno y exportable a ONNX, puede desplegarse en CPU con latencias de decenas de milisegundos por muestra, adecuado para clasificar en el momento de la publicacion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `Test_data.csv` (7.973 muestras, hasta 1.302 palabras):

| Clase | Precision | Recall | F1-Score | Soporte |
|---|---|---|---|---|
| Generado por IA (`0`) | 0,97 | 0,64 | 0,77 | 1.508 |
| Escrito por humano (`1`) | 0,92 | 1,00 | 0,96 | 6.465 |
| Exactitud global | — | — | 0,93 | 7.973 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con detectores alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos (149,6 millones de parametros); en fp16, unos 0,3 GB. Con overhead de activaciones y batch pequeno, cabe holgadamente en 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, T4, L4, A10G o A100 sobran para esta carga.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Opciones de despliegue: Transformers con `pipeline("text-classification")`, ONNX Runtime (aprovechando la exportacion incluida), y servidores de inferencia compatibles con modelos de clasificacion como TGI. No aplica llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Por el tamano del modelo y la naturaleza de encoder, se espera un throughput alto en GPU y latencias de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turnitout/ai-vs-human-text-detector-modernbert | 149,6 M | 1.536 tokens | Deteccion IA vs humano (binaria) | MIT | Hugging Face, ONNX incluido |
| answerdotai/ModernBERT-base | 149,6 M | 8.192 tokens | Encoder base (no clasificador de IA) | Apache 2.0 | Hugging Face |
| Detectores basados en RoBERTa (familia del dataset de origen) | ~125 M | 512 tokens | Deteccion IA vs humano | MIT (dataset) | Hugging Face / GitHub |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Recall bajo en la clase IA (0,64): el modelo deja pasar como humanos aproximadamente un 36% de los textos generados por IA. No debe usarse como unico criterio para sancionar o rechazar contenido.
- Desequilibrio del conjunto de evaluacion: 6.465 muestras humanas frente a 1.508 de IA, lo que puede inflar la exactitud global (0,93) y ocultar el comportamiento real sobre texto sintetico.
- Solo ingles: cualquier texto en otro idioma queda fuera del dominio declarado y los resultados no son fiables.
- Riesgo de falsos positivos y negativos en generos no representados en el entrenamiento (texto tecnico, juridico, poetico, no nativo); no hay analisis de sesgo por dominio ni por variedad dialectal.
- Sensible a la evolucion de los generadores: un detector entrenado con un conjunto fijo de modelos puede degradarse frente a modelos de lenguaje mas recientes o con parafraseo adversarial.
- No es un modelo generativo: no admite tool calling, razonamiento multi-paso ni produccion de texto; su unica salida es la etiqueta y su puntuacion.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; conviene validar el modelo sobre datos propios antes de integrarlo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Turnitout/ai-vs-human-text-detector-modernbert
- Demo web gratuita: https://huggingface.co/spaces/Turnitout/ai-vs-human-text-detector
- Dataset y atribucion (GitHub): https://github.com/Taab-cyber/AI-vs-Human-Text-Detector-RoBERTa
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
