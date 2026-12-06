# Sec365/sec365-snn-ocr

## Resumen

Sec365 SNN-OCR es un sistema de reconocimiento óptico de caracteres (OCR) para texto impreso cuyo clasificador de caracteres es una red neuronal de pulsos (Spiking Neural Network, SNN) implementada desde cero en PyTorch puro, sin dependencias de bibliotecas especializadas como snnTorch o Norse. Lo desarrolla Sec365, un estudio de ingeniería de IA y software, y resuelve el problema de clasificar caracteres alfanuméricos (0–9 y A–Z, 36 clases) a partir de imágenes de 28×28 píxeles, integrado en un pipeline completo de OCR que incluye binarización, segmentación y reconstrucción de texto.

El modelo emplea neuronas LIF (Leaky Integrate-and-Fire) con 12 pasos de tiempo, entrenadas mediante gradiente substituto (surrogate gradient) con la derivada de arctan y retropropagación a través del tiempo. La arquitectura es una CNN de pulsos con 415.716 parámetros que procesa la imagen como una corriente constante durante los 12 pasos temporales.

Su relevancia actual reside en su carácter didáctico y de referencia para quienes investigan computación neuromórfica en hardware convencional: demuestra que una SNN puede alcanzar un 94,7% de precisión en 3.600 caracteres sintéticos nuevos con un modelo diminuto y dependencias mínimas (PyTorch, Pillow, NumPy), y ofrece el pipeline completo, incluida una API FastAPI, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de pulsos (Spiking CNN) con neuronas LIF, 12 pasos de tiempo |
| Parametros totales | 415.716 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por carácter, entrada 28×28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués, inglés (etiquetas de idioma); el modelo reconoce caracteres 0–9 y A–Z |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

La red procesa una imagen de carácter de 28×28 píxeles como una corriente constante inyectada durante 12 pasos de tiempo. La arquitectura es: Conv 3×3 (16 canales) + LIF → MaxPool → Conv 3×3 (32 canales) + LIF → MaxPool → FC (256) + LIF → FC (36), donde la capa final no dispara pulsos sino que acumula potencial de membrana, y la clase predicha es la de mayor potencial medio a lo largo del tiempo. Las neuronas LIF usan β = 0,85, umbral 1,0 y reinicio a cero tras el disparo.

El entrenamiento emplea gradiente substituto: en el forward el disparo es una función escalón no derivable, mientras que en el backward se usa la derivada de arctan, con retropropagación a través del tiempo. Los datos de entrenamiento son sintéticos, generados en tiempo de ejecución a partir de fuentes TrueType del sistema, con rotación de ±15°, desenfoque, ruido y desplazamiento aleatorios, de modo que cada época ve caracteres nuevos. También se ofrece la opción de entrenar con EMNIST byclass (0–9 y A–Z). No se especifica el número total de tokens ni de muestras de entrenamiento, ni si hubo RLHF o DPO (no aplicable a esta tarea de clasificación).

## Capacidades

- Clasificación de caracteres impresos: dígitos 0–9 y letras mayúsculas A–Z (36 clases).
- Pipeline OCR completo: binarización de Otsu con inversión automática para fondos claros, segmentación por proyección vertical, normalización a 28×28 preservando el aspecto y reconstrucción de texto con detección de espacios por distancia entre letras.
- Inferencia sobre imágenes de una línea de texto impreso.
- Generación de imágenes de prueba con texto personalizado (script de demo).
- Entrenamiento desde cero con datos sintéticos o con EMNIST byclass.
- Visualización animada de los pulsos por capa y del potencial de membrana.
- Servicio HTTP mediante API FastAPI (endpoint POST /ocr).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Digitalización de etiquetas y códigos alfanuméricos: el modelo reconoce secuencias de dígitos y mayúsculas en una sola línea, adecuado para leer referencias, matrículas o códigos de producto en imágenes controladas.
- Validación de formularios impresos: con la segmentación por proyección vertical incluida, se puede extraer texto de campos de una línea en documentos escaneados con fondo uniforme.
- Prototipado de sistemas neuromórficos: sirve como referencia funcional para investigadores que quieran comparar una SNN con modelos ANN equivalentes en una tarea de clasificación real.
- Docencia y experimentación: el código completo en PyTorch puro (LIF, gradiente substituto, BPTT) permite estudiar el entrenamiento de SNN sin capas de abstracción externas.
- Despliegue ligero en entornos con recursos limitados: con 415.716 parámetros y dependencias mínimas, puede ejecutarse en CPU para volúmenes moderados de imágenes.
- Integración en microservicios: la API FastAPI permite exponer el OCR como servicio HTTP para pipelines de procesamiento documental.
- Generación de datasets de OCR: el generador sintético con fuentes TrueType y aumentación (rotación, ruido, desenfoque) puede usarse para producir datos de entrenamiento de otros modelos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acurácia general (3.600 caracteres sintéticos nuevos, 100 por clase, semilla fija) | 94,7% |
| Clase O | 85% |
| Clase 0 | 87% |
| Clase B | 89% |
| Clase S | 90% |
| Clase 6 | 91% |
| Clase I | 91% |
| Ejemplo de demo (demo/hello.png) | 'HELLO2028' (confianza 0,86) |

No se han publicado resultados de benchmarks en la información disponible para comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 415.716 parámetros el modelo ocupa del orden de 1,7 MB en fp32, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o CPU es suficiente para inferencia.
- Cabe en GPU consumer: sí, en todas (incluidas GTX 1050, RTX 3050, etc.).
- Opciones de despliegue: PyTorch nativo, API FastAPI incluida (uvicorn); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 SNN-OCR | 415.716 | 28×28 por carácter | 94,7% (sintético) | Apache-2.0 | Hugging Face |
| Tesseract OCR | no disponible | imagen de página completa | no disponible | Apache-2.0 | open source |
| CRNN clásicos (ANN) | variable | imagen de línea | no disponible | variable | múltiples repositorios |
| SNN con snnTorch/Norse | variable | variable | no disponible | variable | múltiples repositorios |

No se dispone de datos de benchmarks comparativos en la información proporcionada; las alternativas se citan por categoría y no por resultados medidos.

## Limitaciones y advertencias

- Solo reconoce 0–9 y A–Z mayúsculas; no admite acentos, minúsculas ni otros alfabetos.
- La segmentación por proyección vertical exige texto impreso, en una sola línea y con letras separadas; la escritura manuscrita o letras pegadas rompen la segmentación.
- Entrenado con datos sintéticos: en fotografías reales con sombras, perspectiva o baja resolución requiere ajuste fino con imágenes del dominio objetivo.
- No incorpora modelo de lenguaje, por lo que no corrige confusiones como 0/O o 1/I mediante contexto de palabra.
- Riesgo de alucinación: al ser un clasificador cerrado de 36 clases, no genera texto libre, pero puede producir clasificaciones erróneas con alta confianza en caracteres ambiguos.
- Sesgos conocidos: no documentados explícitamente; el entrenamiento sintético con fuentes del sistema puede introducir sesgo hacia tipografías concretas.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/Sec365-snn-ocr
- Modelos abiertos de Sec365: https://Sec365.ia.br/modelos/
- SNN-Tracker: https://huggingface.co/Sec365/Sec365-snn-tracker
- SNN-Forecast: https://huggingface.co/Sec365/Sec365-snn-forecast
- Match-Analytics: https://huggingface.co/Sec365/Sec365-match-analytics
- SNN-Pistas: https://huggingface.co/Sec365/Sec365-snn-pistas
- Colección en Hugging Face: https://huggingface.co/collections/Sec365/Sec365-modelos-abertos-6b0b97b74d46769c4e036f25
