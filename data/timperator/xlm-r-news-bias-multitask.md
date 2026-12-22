# Timperator/xlm-r-news-bias-multitask

## Resumen

xlm-r-news-bias-multitask es un modelo multilingue (ingles y aleman) de clasificacion de sesgo informativo a nivel de frase, desarrollado por el usuario Timperator y publicado en Hugging Face. Se construye sobre el encoder XLM-RoBERTa-base de Facebook AI y anade cuatro cabezas de prediccion paralelas para detectar sesgo binario, clasificar 38 tipos finos de sesgo y tecnicas de propaganda, estimar la intensidad del sesgo en una escala ordinal y predecir el tipo dominante.

El modelo se entreno con 3.668 frases periodisticas anotadas manualmente en aleman e ingles, con 1.917 frases sesgadas y 1.751 no sesgadas. Su relevancia radica en que ofrece una herramienta abierta (licencia Apache-2.0) para el analisis critico de medios a nivel de frase, que puede agregarse para estudiar articulos completos o corpus periodisticos amplios. No es un detector generico de noticias falsas ni un sistema de verificacion de hechos.

La arquitectura combina un encoder compartido con cuatro cabezas personalizadas, lo que exige un procedimiento de carga especifico distinto del flujo estandar de `AutoModelForSequenceClassification`. El repositorio ocupa 1,1 GB e incluye un `model.pt` con el `state_dict` completo de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder XLM-RoBERTa-base con cuatro cabezas de prediccion paralelas |
| Parametros totales | no disponible (modelo base XLM-RoBERTa-base, ~278M; total con cabezas no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (incluyendo tokens especiales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `state_dict` (`model.pt`); no es un checkpoint estandar de `transformers` |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa-base y mantiene un encoder compartido del que salen cuatro cabezas: `binary` (clasificacion binaria de sesgo con umbral por defecto 0,5), `types` (clasificacion multietiqueta sobre 38 tipos finos de sesgo y tecnicas de propaganda, con umbral por defecto 0,35 por tipo), `strength` (regresion ordinal de 0 a 1 mediante 10 niveles acumulativos CORAL) y `primary` (clasificacion multiclase entre 39 clases: 38 tipos de sesgo mas la clase no sesgada).

El entrenamiento se realizo sobre 3.668 frases anotadas manualmente en aleman e ingles. La seleccion de modelo e hiperparametros se hizo mediante validacion cruzada de cinco pliegues sobre un 80% de particion de desarrollo; el 20% restante (n = 733) se reservo para evaluacion tras la seleccion. Los splits se estratificaron por idioma y estado binario de sesgo, sin fuga de datos entre particiones. Tras la evaluacion, el modelo final se reentreno con las 3.668 frases. Hiperparametros: 5 epocas, batch size 32, optimizador AdamW, learning rate 2e-5, weight decay 0,1. La tokenizacion usa el tokenizador de XLM-RoBERTa con longitud maxima de 512 tokens; 11 frases superan los 256 tokens y una (646 tokens) se trunca.

## Capacidades

- Deteccion binaria de sesgo a nivel de frase (probabilidad de que una frase sea sesgada).
- Clasificacion multietiqueta de 38 tipos finos de sesgo informativo y tecnicas de propaganda.
- Estimacion ordinal de la intensidad del sesgo en una escala de 0 (ninguno) a 1 (extremo), con 10 niveles CORAL.
- Prediccion del tipo de sesgo dominante entre 39 clases (38 tipos mas no sesgado).
- Analisis multilingue limitado a ingles y aleman.
- Agregacion de predicciones a nivel de frase para analizar articulos completos, publicaciones o corpus periodisticos.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de sesgo en medios: procesar articulos completos frase a frase y agregar las predicciones para obtener un perfil de sesgo por publicacion o por seccion, aprovechando la escala ordinal de intensidad.
- Investigacion academica en comunicacion: cuantificar la presencia de tecnicas de propaganda en corpus periodisticos en aleman e ingles con etiquetas finas de 38 tipos.
- Monitorizacion de medios en tiempo real: integrar el modelo en un pipeline que clasifique frases de articulos entrantes y marque aquellas con sesgo alto para revision editorial.
- Auditoria de contenido en plataformas: filtrar y priorizar frases potencialmente sesgadas en flujos de moderacion, usando el umbral binario de 0,5 como primera criba.
- Educacion mediatica: generar informes explicativos que senalen que tipo de sesgo o tecnica de propaganda aparece en un texto, apoyandose en la cabeza `types`.
- Sistemas de alerta editorial: comparar el sesgo de un borrador con el estilo historico de una publicacion para detectar desviaciones antes de publicar.
- Analisis comparativo entre idiomas: estudiar diferencias en la cobertura de un mismo tema en medios alemanes e ingleses usando el mismo modelo multilingue.

## Benchmarks y rendimiento

La model card declara metricas de evaluacion (f1, precision, recall, roc_auc, matthews_correlation, mae, spearmanr) pero no publica los valores numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en precision completa (fp32) para un modelo base de ~278M de parametros; alrededor de 0,6 GB en fp16.
- GPU recomendadas para produccion: cualquier GPU con al menos 2 GB de VRAM, como T4, L4, A10G, A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el modelo no es compatible con `AutoModelForSequenceClassification.from_pretrained()`; requiere carga personalizada del `state_dict` desde `model.pt`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlm-r-news-bias-multitask | ~278M (base) + cabezas | 512 tokens | Deteccion de sesgo multietiqueta y ordinal | Apache-2.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | ~278M | 512 tokens | Encoder multilingue general | MIT | Hugging Face |
| Modelos de clasificacion de sesgo en ingles basados en RoBERTa | no disponible | no disponible | Clasificacion binaria de sesgo | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El sesgo informativo es un fenomeno parcialmente subjetivo; las predicciones no deben tratarse como juicios objetivos o definitivos.
- El modelo no esta disenado para deteccion generica de noticias falsas ni para verificacion de hechos.
- El entrenamiento se realizo solo con frases de articulos periodisticos; el rendimiento puede degradarse en otros dominios.
- Solo soporta ingles y aleman; no se garantiza comportamiento en otros idiomas.
- El dataset de entrenamiento es pequeno (3.668 frases), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a los estilos de las fuentes originales.
- Los umbrales por defecto (binario 0,5; tipos 0,35) deberian recalibrarse con datos independientes para uso en produccion.
- La carga requiere un procedimiento personalizado; usar `AutoModelForSequenceClassification.from_pretrained()` fallara.
- La model card no otorga derechos de redistribucion sobre el dataset subyacente ni sobre los textos fuente.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/Timperator/xlm-r-news-bias-multitask
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
