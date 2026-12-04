# Priya0000000/indic-climate-stance-model

## Resumen

Indic-climate-stance-model es un ajuste fino de IndicBERT v2 (ai4bharat) orientado a la deteccion de postura climatica (climate stance detection) en comentarios de redes sociales en hindi y bengali. El modelo clasifica cada texto en una de tres categorias: a favor (Favour), en contra (Against) o etiqueta vacia/ausente, y se distribuye como un clasificador de secuencias BERT con pesos en formato safetensors (278.043.651 parametros, ~1,1 GB de repositorio).

El proyecto lo publica el usuario Priya0000000 e incluye una aplicacion web Gradio/FastAPI con un endpoint `POST /predict` que devuelve la postura predicha y una puntuacion de confianza. Su relevancia es acotada: se trata de un modelo pequeno, entrenado sobre un corpus sintetico generado por IA de solo 1.002 muestras, por lo que debe considerarse una prueba de concepto mas que un componente listo para produccion.

No hay informacion publicada sobre licencia, idiomas declarados en los metadatos ni resultados de evaluacion. La model card describe el pipeline y el dataset, pero no aporta metricas de rendimiento ni detalles sobre el proceso de entrenamiento (hiperparametros, epochs, funcion de perdida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (IndicBERT v2) para clasificacion de secuencias |
| Parametros totales | 278.043.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de IndicBERT v2; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion no documentada) |
| Idiomas soportados | hindi y bengali (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de IndicBERT v2, un encoder transformer tipo BERT preentrenado por AI4Bharat sobre texto indico con objetivo de masked language modeling (MLM-only). La cabeza de clasificacion es la estandar de `BertForSequenceClassification` con tres etiquetas (Against, Favour y vacia/ausente). El entrenamiento se realizo en PyTorch con Hugging Face Transformers.

El dataset de ajuste es un corpus multilingue generado por IA de 1.002 muestras: 501 en hindi y 501 en bengali, divididas en 702 de entrenamiento, 150 de validacion y 150 de test. No se documentan hiperparametros, numero de epochs, learning rate, ni si se aplico regularizacion o balanceo de clases. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion exacta de las etiquetas. El caracter sintetico del corpus y su tamano reducido son las limitaciones tecnicas mas relevantes.

## Capacidades

- Clasificacion de texto en tres clases: postura a favor, en contra o etiqueta vacia/ausente respecto al cambio climatico.
- Procesamiento de comentarios cortos de redes sociales en hindi y bengali.
- Salida con puntuacion de confianza a traves del endpoint `POST /predict`.
- Integracion con FastAPI/Uvicorn para servir predicciones por HTTP.
- Interfaz web Gradio incluida en el repositorio.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un clasificador discriminativo, no un modelo generativo.
- Capacidades multilingues limitadas a los dos idiomas del corpus de entrenamiento.

## Casos de uso

- Monitorizacion de opinion publica climatica: procesar lotes de comentarios en hindi y bengali para estimar la proporcion de posturas a favor y en contra en una campana o hashtag, usando el endpoint `/predict` en un pipeline batch.
- Moderacion de comunidades: clasificar comentarios de foros o redes y priorizar la revision humana de aquellos con postura negativa y alta confianza.
- Investigacion social comparada: analisis de encuestas o corpus de redes sociales en dos idiomas indios para estudios sobre percepcion del cambio climatico, siempre con validacion manual de una muestra.
- Prueba de concepto de clasificadores indicos: servir como base para experimentar con IndicBERT v2 en tareas de analisis de sentimiento o stance en lenguas indias.
- Enriquecimiento de dashboards: alimentar paneles de analitica con etiquetas de postura y confianza para visualizar tendencias por idioma.
- Filtrado previo en pipelines de datos: descartar o etiquetar comentarios irrelevantes (etiqueta vacia) antes de pasarlos a un modelo generativo mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de accuracy, F1 ni matrices de confusion sobre el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos, mas overhead de activaciones y tokenizer; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para volumenes moderados. Para throughput alto, una T4, L4 o RTX 3060 en adelante es suficiente.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: FastAPI + Uvicorn (segun la model card), Hugging Face Transformers en Python, y potencialmente ONNX Runtime o TorchScript para optimizacion; no se documenta soporte de vLLM, llama.cpp ni Ollama (no aplica a un encoder BERT).
- Latencia y throughput estimados: no disponibles; para un BERT de 278M parametros en GPU moderna se espera latencia de milisegundos por muestra, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-climate-stance-model | 278M | no disponible | Clasificacion de stance climatico (hi, bn) | no disponible | Hugging Face |
| IndicBERT v2 (ai4bharat) | ~278M | no disponible | Encoder MLM multilingue indico | no disponible en la informacion | Hugging Face |
| MuRIL (Google) | ~236M | 512 tokens | Encoder multilingue indico | Apache 2.0 | Hugging Face |
| XLM-RoBERTa base | ~278M | 512 tokens | Encoder multilingue | MIT | Hugging Face |

La comparativa es orientativa: los tres alternativos son encoders generales que requeririan ajuste fino para la tarea de stance climatico. No hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Dataset de entrenamiento sintetico y muy pequeno (1.002 muestras), lo que limita la generalizacion a texto real de redes sociales.
- Riesgo elevado de sobreajuste y de alucinacion de etiquetas en dominios o estilos no representados en el corpus.
- Solo cubre hindi y bengali; no hay evidencia de comportamiento en otras lenguas indias ni en ingles.
- La etiqueta "vacia/ausente" puede confundirse con texto irrelevante o ambiguo, generando falsos positivos o negativos.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- No hay metricas de evaluacion publicadas ni validacion independiente.
- El modelo no es generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- La model card no documenta sesgos demograficos, geograficos ni de genero; se recomienda auditoria antes de uso en decision automatizada.

## Enlaces

- Hugging Face: https://huggingface.co/Priya0000000/indic-climate-stance-model
- Repositorio GitHub del proyecto: https://github.com/anjali77-ui/indic-climate-stance
- IndicBERT v2: https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only
- Documentacion de Hugging Face Transformers: https://huggingface.co/docs/transformers
- Documentacion de FastAPI: https://fastapi.tiangolo.com/
