# TusharPatange/sif-precursor-model-a

## Resumen

SIF precursor engine: Model A (SIF yes/no) es un clasificador binario de texto basado en DistilBERT (`distilbert-base-uncased`) afinado por TusharPatange para detectar precursores de incidentes graves (Serious Injury or Fatality, SIF) en informes de seguridad laboral. Predice la probabilidad de que un informe describa un precursor SIF; el umbral de decisión, ajustado en validación para alcanzar un 95 % de recall de SIF, se publica en `threshold.json` dentro del repositorio.

El modelo forma parte del SIF Precursor Detection Engine, un proyecto presentado a Smart India Hackathon 2026 (SIH26165). Se entrenó con resúmenes públicos de investigaciones de accidentes de OSHA (EE. UU.), etiquetando como SIF los informes en los que alguien falleció u fue hospitalizado, y eliminando previamente las frases que explicitaban el desenlace para evitar que el modelo aprendiera atajos triviales.

Es relevante como ejemplo de aplicación de un transformer encoder pequeño (66,9 millones de parámetros, licencia Apache 2.0) a una tarea de seguridad industrial con desequilibrio extremo de clases y requisito de alto recall. Su uso está restringido a investigación y portafolio: el propio autor advierte de que no debe emplearse para decisiones reales de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (encoder transformer destilado de BERT), fine-tuning para clasificación de texto |
| Parametros totales | 66.955.010 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base distilbert-base-uncased admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors, cuantizables a FP16/INT8/INT4 con herramientas estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline Hub | text-classification |
| Modelo base | distilbert-base-uncased |
| Tamaño del repositorio | 0,3 GB |
| Tarea | Clasificación binaria SIF / no-SIF con umbral en `threshold.json` |

## Arquitectura y entrenamiento

El modelo es un DistilBERT fine-tuneado para clasificación binaria de secuencias. DistilBERT es una versión destilada de BERT que conserva el 97 % del rendimiento de BERT-base con un 40 % menos de parámetros y un 60 % más de velocidad, lo que lo hace adecuado para inferencia de bajo coste en pipeline de clasificación de textos cortos como narrativas de accidentes.

El entrenamiento se realizó sobre resúmenes públicos de investigaciones de accidentes de OSHA (EE. UU.), compuestos por narrativas de accidente y registros de lesiones. La etiqueta SIF se asignó cuando una persona falleció o fue hospitalizada, y las frases que describían el desenlace se eliminaron antes del entrenamiento para forzar al modelo a aprender señales precursoras en lugar de la mención explícita del resultado. No se detalla información sobre tokens de entrenamiento, composición exacta del dataset, ni si se aplicó RLHF/DPO (no disponible, y poco habitual en un clasificador encoder de este tamaño). El autor menciona un conjunto "gold" de 200 informes (50 sintéticos) cuyas etiquetas se redactaron con ayuda de IA y aún requieren revisión por un experto en seguridad.

## Capacidades

- Clasificación binaria de texto: devuelve la probabilidad de que un informe describa un precursor SIF.
- Detección de señales precursoras de lesiones graves en narrativas de accidentes laborales.
- Funcionamiento con umbral configurable para priorizar recall (umbral establecido para 95 % de recall de SIF).
- Inferencia rápida y de bajo coste gracias al tamaño reducido (66,9 M de parámetros) y a la arquitectura encoder.
- Procesamiento en inglés únicamente.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador de secuencia, no un modelo generativo.

## Casos de uso

- Triaje de informes de seguridad laboral: clasificar automáticamente narrativas de incidentes de OSHA para señalar los que contienen indicios de precursor SIF y priorizar su revisión por un especialista, aprovechando el umbral ajustado a alto recall.
- Investigación académica sobre detección de precursores: usar el modelo como línea base en estudios de clasificación de accidentes con desequilibrio de clases extremo (recall SIF 0,948, ROC-AUC 0,861 en el split de test de OSHA).
- Prototipos de sistemas de alerta temprana: integrar el clasificador como primera etapa de filtrado en un pipeline que combine modelos de reglas y modelos de lenguaje para analizar informes de casi-accidentes.
- Benchmarking de técnicas de fine-tuning de encoders pequeños: comparar el comportamiento de DistilBERT frente a otras arquitecturas en un problema de etiquetado ruidoso y dominado por clases negativas.
- Educación y demostración técnica: ilustrar en cursos o portafolios cómo depurar fugas de información (como la señal residual de "fractur...") en datasets de seguridad.
- Evaluación de robustez de dominios: medir la degradación del modelo al pasar de narrativas de OSHA a informes sintéticos de campo petrolífero (el autor reporta que flagó un 80 % de los informes de bajo riesgo en ese dominio).

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de OSHA:

| Metrica | Valor |
|---|---|
| Recall SIF | 0,948 |
| Recall non-SIF | 0,424 |
| ROC-AUC | 0,861 |
| Umbral de decisión | En `threshold.json` (elegido en validación para 95 % de recall de SIF) |

No se han publicado comparativas directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,3 GB en FP32 (268 MB de pesos) y unos 0,15 GB en FP16; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria (GTX 1050 Ti, RTX 3060, RTX 4090, A100, H100); para procesar lotes grandes conviene una GPU con más memoria, pero no es necesario.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo moderno, e incluso en CPU con latencias de milisegundos por secuencia.
- Opciones de despliegue: `transformers` con PyTorch, ONNX Runtime, TorchScript, TGI (Text Generation Inference no aplica a modelos de clasificación; usar Inference Endpoints o `pipeline` de transformers), y cuantización a INT8 con `optimum` o PyTorch quantization. No hay GGUF publicado, pero puede convertirse con herramientas de `llama.cpp` para conversión de encoders si se desea.
- Latencia y throughput: no disponible en la información proporcionada; por el tamaño reducido del modelo se espera del orden de milisegundos por inferencia en GPU y de decenas de milisegundos en CPU por secuencia de hasta 512 tokens.

## Comparativa con modelos similares

No se han identificado alternativas comparables directas en la información proporcionada. Como referencia, este modelo puede compararse con otros clasificadores de seguridad o models de toxicidad basados en encoders como DistilBERT fine-tuneado para detección de toxicidad (`unitary/toxic-bert`), pero no se dispone de datos de rendimiento que permitan una comparativa rigurosa. Todos comparten arquitectura encoder de tamaño reducido, licencias permisivas (Apache 2.0), y disponibilidad en Hugging Face.

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIF precursor-model-a | DistilBERT fine-tuneado | 66,9 M | No disponible (base: 512) | Apache 2.0 | Hugging Face |
| unitary/toxic-bert | BERT fine-tuneado | No disponible | No disponible | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | DistilBERT | 66,9 M | 512 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Cambio de dominio: el modelo se entrenó con narrativas de OSHA (EE. UU.) y no con informes de casi-accidentes de campo petrolífero; en informes sintéticos de campo petrolífero el modelo marcó como SIF el 80 % de los informes de bajo riesgo (falsas alarmas).
- Etiqueta basada en el resultado, no en el potencial: un informe cuenta como SIF si alguien falleció o fue hospitalizado, por lo que algunas "falsas alarmas" confiadas son en realidad precursores reales que acabaron bien.
- Etiquetas ruidosas: el modelo de reglas aprendió de etiquetas "silver" obtenidas por palabras clave; el conjunto gold es pequeño (200 informes, 50 sintéticos) y sus etiquetas se redactaron con ayuda de IA, pendientes de revisión por un experto en seguridad.
- Fuga de información residual: el fragmento "fractur..." aparece en aproximadamente un 9 % de los informes SIF y un 5 % de los no-SIF de entrenamiento, lo que puede sesgar las predicciones.
- No apto para decisiones reales de seguridad: el autor lo declara explícitamente como proyecto de investigación y portafolio.
- Solo inglés: no procesa informes en castellano u otros idiomas sin reentrenamiento.
- No es un modelo generativo: no puede explicar sus decisiones ni generar resúmenes; solo devuelve una probabilidad.
- Sin datos de benchmark comparativos con otros modelos en la información disponible.
- Con 0 descargas y 0 likes en el Hub, el modelo carece de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TusharPatange/sif-precursor-model-a
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Repositorio del proyecto (código y resultados completos): https://github.com/tusharpatange18-beep/sif-precursor-engine
- Contexto del proyecto: Smart India Hackathon 2026, problema SIH26165 (sin URL pública adicional en la información disponible)
