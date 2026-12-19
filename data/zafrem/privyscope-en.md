# zafrem/privyscope-en

## Resumen

PrivyScope-EN es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion y redaccion de informacion personal identificable (PII) en texto en ingles. Lo desarrolla el usuario de Hugging Face `zafrem` y se distribuye bajo licencia Apache 2.0. El modelo parte de `distilbert/distilbert-base-cased`, una version destilada de BERT con 6 capas, lo que lo convierte en una opcion ligera para tareas de anonimizacion y cumplimiento de privacidad.

Su relevancia practica radica en el despliegue en formato ONNX: al tratarse de un modelo destilado de ~66 millones de parametros y exportado a ONNX, puede ejecutarse en CPU con baja latencia, lo que facilita integrarlo en pipelines de preprocesado de documentos, logs o formularios sin depender de GPU. El repositorio ocupa aproximadamente 0,3 GB.

La model card publicada es minima: solo incluye metadatos YAML (licencia, idioma, modelo base y etiquetas) sin descripcion tecnica, datos de entrenamiento ni resultados de evaluacion. Por tanto, gran parte de las especificaciones se derivan del modelo base y de las etiquetas declaradas, y se marcan como "no disponible" cuando no hay informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, derivado de BERT) |
| Parametros totales | ~66 millones (heredados de distilbert-base-cased; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base DistilBERT soporta hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; no se detallan variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en `distilbert/distilbert-base-cased`, un transformer encoder de 6 capas obtenido mediante destilacion de conocimiento de BERT-base. DistilBERT conserva aproximadamente el 97 % del rendimiento de BERT-base con un 40 % menos de parametros y una velocidad de inferencia superior, lo que lo hace adecuado para tareas de etiquetado de secuencias como NER.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, el proceso de anotacion de entidades PII ni si se aplico algun ajuste fino con tecnicas como DPO o RLHF. La model card no documenta hiperparametros, epocas ni metricas de validacion. La unica innovacion tecnica observable es la exportacion a ONNX, que facilita la portabilidad y el despliegue en entornos sin GPU.

## Capacidades

- Deteccion de entidades nombradas (NER) en texto en ingles, orientada a la identificacion de PII.
- Redaccion o enmascaramiento de informacion sensible (etiqueta `redaction`).
- Procesamiento de texto en ingles exclusivamente (etiqueta `en`).
- Ejecucion en formato ONNX para inferencia en CPU o GPU.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Anonimizacion de documentos legales: el modelo puede etiquetar nombres, direcciones o identificadores en contratos y expedientes antes de compartirlos con terceros, aprovechando su naturaleza ligera para procesar lotes grandes en CPU.
- Limpieza de logs y telemetria: integrado en un pipeline de preprocesado, permite enmascarar PII en registros de aplicaciones antes de almacenarlos o enviarlos a sistemas de analitica.
- Cumplimiento de RGPD en formularios: puede detectar campos con datos personales en texto libre introducido por usuarios y activar mecanismos de redaccion automatica.
- Preprocesado para entrenamiento de modelos: sirve para eliminar PII de corpus en ingles antes de usarlos en el entrenamiento de otros modelos, reduciendo riesgos de memorizacion de datos sensibles.
- Atencion al cliente: permite redactar transcripciones de chats o correos antes de archivarlos o analizarlos con modelos de lenguaje de mayor tamano.
- Moderacion de contenido en foros: puede identificar y ocultar datos personales publicados por usuarios en comentarios, con baja latencia gracias a su tamano reducido y exportacion ONNX.
- Enmascaramiento en pipelines de datos para analitica: util para equipos que necesitan compartir datasets en ingles con equipos de ciencia de datos sin exponer informacion identificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (modelo de ~66 M de parametros); aun menor en ONNX cuantizado.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta consumer moderna (RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), y potencialmente conversion a otros formatos compatibles con el modelo base (por ejemplo, llama.cpp no aplica a encoders BERT; si aplica Transformers con PyTorch o TensorFlow).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrivyScope-EN | ~66 M (DistilBERT) | no disponible (base: 512 tokens) | NER / redaccion PII en ingles | Apache 2.0 | Hugging Face (ONNX) |
| distilbert-base-cased | ~66 M | 512 tokens | Modelo base generalista | Apache 2.0 | Hugging Face |
| BERT-base-cased | ~110 M | 512 tokens | Modelo base generalista | Apache 2.0 | Hugging Face |
| Modelos NER PII genericos (por ejemplo, variantes de spaCy o Transformers) | variable | variable | NER / PII | variable | variable |

No se dispone de datos de rendimiento comparativo entre PrivyScope-EN y alternativas, ya que no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse con textos en otros idiomas.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la deteccion de PII, lo que puede provocar redacciones indebidas o fugas de datos sensibles.
- No se especifican las categorias exactas de PII que detecta ni su granularidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada; no se recomienda su uso en produccion sin evaluacion propia.
- La fecha de creacion y actualizacion indicadas (2026) resultan atipicas y deben verificarse antes de confiar en los metadatos.
- No hay informacion sobre el proceso de anotacion ni sobre la calidad del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/zafrem/privyscope-en
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
