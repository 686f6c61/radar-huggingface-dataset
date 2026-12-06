# Zhnivo/spread-classifier

## Resumen

Spread Classifier es un modelo de clasificación de imágenes desarrollado por Zhnivo, un proyecto sin ánimo de lucro dedicado a la preservación del patrimonio archivístico de Bielorrusia. El modelo resuelve un problema muy concreto dentro de los pipelines de digitalización documental: decidir de forma automática si un escaneo corresponde a una doble página (spread) de un libro o registro encuadernado, o a una página o hoja suelta. Esta decisión es el paso previo necesario para poder cortar las dobles páginas en dos imágenes independientes antes del análisis de maquetación y del reconocimiento de texto (OCR/HTR).

Técnicamente es un modelo compacto: una EfficientNet-B0 de torchvision con una cabeza de una sola salida logit, lo que supone 4.050.845 parámetros en formato safetensors. No es un modelo generativo ni un LLM, sino un clasificador binario de imágenes que trabaja con escaneos RGB redimensionados a 512 px en su lado mayor y centrados sobre un cuadrado gris de 512×512.

Su relevancia práctica radica en su eficiencia y en su especialización: funciona en CPU convencional a unas 5 imágenes por segundo (aproximadamente 17.000 por hora en un portátil con AMD Ryzen 7 y 6 hilos), lo que lo hace viable para procesar grandes volúmenes de archivos escaneados sin necesidad de GPU. Está pensado para usarse en pareja con Zhnivo/spread-gutter-locator, que localiza la línea de corte dentro de cada spread detectado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (torchvision) con cabeza de un solo logit |
| Parámetros totales | 4.050.845 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa texto; opera sobre imágenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (junto con config.json e inference.py) |

## Arquitectura y entrenamiento

El modelo parte de EfficientNet-B0, la variante base de la familia EfficientNet de torchvision, y sustituye la cabeza de clasificación original por una única salida logit que representa la probabilidad de que la imagen sea una doble página. La entrada se prepara sin estiramiento: el escaneo RGB se escala de forma que su lado mayor mida 512 px y se centra sobre un cuadrado gris (valor 128) de 512×512, aplicando normalización ImageNet. El umbral recomendado es logit > 4,5 para clasificar como spread; bajarlo permite detectar más dobles páginas a costa de más falsos cortes.

El entrenamiento se realizó con varios miles de escaneos de libros impresos y manuscritos, registros y expedientes de archivo, mayoritariamente de los siglos XIX y XX, incluyendo dobles páginas, páginas sueltas y hojas, así como tablas y formularios grandes. Los escaneos de validación proceden de libros distintos a los de entrenamiento, lo que indica una evaluación con separación por documento. No se especifican en la información disponible el número exacto de tokens (no aplica), la composición detallada del dataset ni si se emplearon técnicas de aumento de datos o ajuste fino adicional.

## Capacidades

- Clasificación binaria de imágenes de documentos: determina si un escaneo es una doble página (spread) o una página u hoja suelta.
- Salida como logit continuo, lo que permite ajustar el umbral según la tolerancia a falsos positivos o falsos negativos.
- Procesamiento de escaneos de libros impresos y manuscritos, registros y expedientes de archivo.
- Manejo de documentos con tablas y formularios grandes dentro de la imagen.
- Ejecución en CPU sin GPU, con un rendimiento aproximado de 5 escaneos por segundo en un portátil.
- Integración en pipelines de digitalización como paso previo al corte de páginas y al OCR/HTR.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto, al no ser un modelo de lenguaje.

## Casos de uso

- Digitalización masiva de archivos históricos: el modelo permite clasificar automáticamente miles de escaneos por hora en CPU, separando las dobles páginas que deben cortarse antes del OCR, lo que reduce la intervención manual en proyectos de preservación documental.
- Preprocesado para pipelines de OCR/HTR: al identificar los spreads, se puede encadenar con spread-gutter-locator para localizar la línea de corte y dividir la imagen en dos páginas, mejorando la precisión del reconocimiento de texto en libros encuadernados.
- Procesamiento de registros y libros de actas: los formularios y tablas grandes de los siglos XIX y XX son un caso contemplado en el entrenamiento, lo que permite gestionar este tipo de documentos con menor tasa de error que un clasificador genérico.
- Automatización en instituciones culturales con recursos limitados: al funcionar en CPU convencional, bibliotecas y archivos sin infraestructura GPU pueden desplegar el modelo en equipos de sobremesa o portátiles para procesar lotes nocturnos.
- Control de calidad en proyectos de digitalización: el logit de salida permite fijar umbrales conservadores o agresivos según la fase del proyecto, revisando manualmente solo los casos cercanos al umbral.
- Investigación en preservación documental: sirve como componente reproducible (licencia MIT, pesos safetensors) para experimentos sobre segmentación de páginas y análisis de maquetación en corpus históricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica el rendimiento operativo en CPU (aproximadamente 5 escaneos por segundo, unas 17.000 por hora, en un AMD Ryzen 7 con 6 hilos, incluyendo la lectura de los escaneos) y un umbral recomendado de logit > 4,5, sin métricas de precisión, recall o F1 sobre conjuntos de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario principal; el modelo está diseñado para ejecutarse en CPU. Con 4 millones de parámetros, la huella en memoria es mínima (del orden de decenas de MB en FP32).
- GPU recomendadas: no son necesarias; cualquier GPU con soporte PyTorch podría acelerar la inferencia, pero no se documentan requisitos ni cifras de throughput en GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: PyTorch con torchvision y safetensors, usando el script inference.py incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de imágenes de este tamaño).
- Latencia y throughput estimados: aproximadamente 5 escaneos por segundo en CPU (AMD Ryzen 7, 6 hilos), incluyendo la lectura de las imágenes.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhnivo/spread-classifier | Clasificador binario de spreads (EfficientNet-B0) | 4.050.845 | no aplica | MIT | Hugging Face |
| Zhnivo/spread-gutter-locator | Localizador de la línea de corte en spreads | no disponible | no aplica | no disponible | Hugging Face |
| EfficientNet-B0 estándar (torchvision) | Clasificador ImageNet de 1000 clases | ~5,3 M | no aplica | BSD-3-Clause | torchvision |

No se dispone de información sobre otros clasificadores especializados de dobles páginas con los que comparar métricas de rendimiento. La comparación con EfficientNet-B0 estándar es arquitectónica, no de rendimiento en la tarea.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para escaneos y fotografías de libros, registros y expedientes de archivo; otras imágenes quedan fuera de su ámbito.
- Las hojas grandes dobladas o con pliegue central (tablas anchas) son la causa más frecuente de falsos positivos (clasificadas como spread cuando no lo son).
- El modelo solo indica si hay que cortar, no dónde; para localizar la línea de corte es necesario usar spread-gutter-locator.
- No se documentan sesgos demográficos o culturales, pero el entrenamiento se centra en materiales de los siglos XIX y XX, mayoritariamente de archivos bielorrusos, lo que puede limitar la generalización a otros tipos de documentos o épocas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea cerca del umbral; se recomienda revisar manualmente los casos con logit próximo a 4,5.
- La licencia MIT permite uso comercial sin restricciones; el autor agradece, sin obligar, un enlace al proyecto zhnivo.com.
- No se especifican limitaciones de idioma porque el modelo no procesa texto; cualquier limitación lingüística provendría del pipeline de OCR/HTR posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zhnivo/spread-classifier
- Modelo complementario (localizador de línea de corte): https://huggingface.co/Zhnivo/spread-gutter-locator
- Proyecto Zhnivo: https://zhnivo.com/en/
