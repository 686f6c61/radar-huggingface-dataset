# sally77/odir5k-dual-eye-convnext

## Resumen

Dual-Eye ODIR-5K Classifier v2 es un modelo de clasificación de imágenes médicas desarrollado por Sanchita Sunil (usuario sally77 en Hugging Face) para la detección multi-etiqueta de enfermedades oculares a partir de fotografías de fondo de ojo. El modelo procesa conjuntamente las imágenes del ojo izquierdo y del ojo derecho de un mismo paciente, combinando sus representaciones mediante concatenación de características (estrategia de fusión "concat"). Está construido sobre una red ConvNeXt-Small preentrenada y ajustada sobre el conjunto de datos ODIR-5K (Ocular Disease Intelligent Recognition).

El modelo resuelve un problema de clasificación multi-etiqueta sobre ocho categorías diagnósticas: normal (N), diabetes (D), glaucoma (G), catarata (C), degeneración macular asociada a la edad (A), hipertensión (H), miopía patológica (M) y otras enfermedades (O). Es relevante como referencia de investigación para pipelines de cribado oftalmológico automatizado, aunque el propio autor lo etiqueta explícitamente como modelo de investigación y no como dispositivo médico.

Se trata de un modelo pequeño (ConvNeXt-Small, aproximadamente 50 millones de parámetros, con entrada de 384×384 píxeles) publicado bajo licencia MIT, lo que facilita su uso académico y su reproducción. No obstante, no se han publicado datos sobre el número de tokens de entrenamiento ni sobre el proceso de ajuste fino más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small (CNN) con fusión por concatenación de dos ramas (ojo izquierdo y derecho) |
| Parametros totales | no disponible (ConvNeXt-Small estándar ronda los 50 M, pero no se confirma en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384×384 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`model.pth`) con `config.json` asociado |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos ramas: cada ojo se procesa por separado con un backbone ConvNeXt-Small y las representaciones resultantes se concatenan antes de la cabeza de clasificación multi-etiqueta. La entrada consiste en dos fotografías de fondo de ojo en color del mismo paciente, recortadas al círculo del fondo, redimensionadas a 384×384, con el ojo derecho espejado y sometidas a un ciclo de compresión JPEG con calidad 95 (replicando el preprocesamiento de entrenamiento) antes de la normalización ImageNet. El modelo incluye además una comprobación de que la entrada sea efectivamente un fondo de ojo.

El entrenamiento se realizó sobre ODIR-5K con una partición a nivel de paciente 70/15/15. Las etiquetas son por paciente, no por ojo, y los umbrales por clase se ajustaron sobre el conjunto de validación. No se detalla en la información disponible el número de épocas, la composición exacta del dataset ni si se emplearon técnicas de aumento de datos adicionales más allá de las descritas. Tampoco se indica si hubo calibración de probabilidades (de hecho, el autor advierte que las probabilidades no están calibradas).

## Capacidades

- Clasificación multi-etiqueta de ocho enfermedades oculares a partir de pares de imágenes de fondo de ojo (ojo izquierdo y derecho).
- Procesamiento conjunto de ambos ojos para aprovechar información bilateral del paciente.
- Detección de entradas no válidas (comprobación de fondo de ojo frente a imágenes que no lo son).
- Salida de probabilidades por clase con umbrales preajustados para cada una de las ocho etiquetas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades fuera de la clasificación de imágenes de fondo de ojo.

## Casos de uso

- Cribado preliminar de enfermedades oculares en entornos de investigación: el modelo puede procesar pares de retinografías y emitir probabilidades por clase para ocho patologías, sirviendo como herramienta de triaje en estudios epidemiológicos o académicos.
- Reproducción de experimentos de clasificación multi-etiqueta: al ser un modelo pequeño con pesos abiertos y licencia MIT, es adecuado para replicar resultados y comparar estrategias de fusión bilateral (concat frente a otras alternativas).
- Docencia y formación en oftalmología computacional: permite ilustrar cómo se combinan las imágenes de ambos ojos y cómo se ajustan umbrales por clase en problemas multi-etiqueta desbalanceados.
- Desarrollo de prototipos de sistemas de apoyo a la decisión: puede integrarse como componente de un pipeline de investigación que combine la salida del modelo con revisión humana, nunca como diagnóstico autónomo.
- Evaluación de sesgos y generalización: dado que los datos provienen de hospitales chinos y no se han validado externamente, el modelo es útil para estudiar la degradación del rendimiento en cohortes distintas.
- Benchmark de referencia para modelos de visión médica: sus métricas publicadas (F1-micro 0,697, mAP 0,674, macro-AUC 0,889) permiten comparar arquitecturas alternativas sobre ODIR-5K en condiciones controladas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la partición de test de ODIR-5K (519 pacientes, evaluada una sola vez):

| Metrica | Valor |
|---|---|
| F1-micro | 0,697 |
| F1-macro | 0,662 |
| mAP | 0,674 |
| macro-AUC | 0,889 |
| ODIR score | 0,825 |

Rendimiento por clase destacado por el autor: mejor F1 en miopía patológica (0,94) y catarata (0,83); peor F1 en retinopatía hipertensiva (0,19) y degeneración macular asociada a la edad (0,56). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un ConvNeXt-Small a 384×384 en FP32 se estima en torno a 1-2 GB, y en FP16 aproximadamente la mitad, aunque esta cifra no está confirmada en la información proporcionada.
- GPU recomendadas: no disponible; por el tamaño del modelo, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente para inferencia, pero no se confirma.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del backbone, aunque no se aporta una lista concreta.
- Opciones de despliegue: PyTorch nativo con el `inference.py` del repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (clasificación multi-etiqueta de fondo de ojo sobre ODIR-5K) con parámetros, contexto, rendimiento y licencia verificables. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que no es un dispositivo médico y no debe usarse para diagnóstico.
- Probabilidades no calibradas: las salidas no deben interpretarse como probabilidades clínicamente significativas sin un proceso de calibración adicional.
- Etiquetas a nivel de paciente, no de ojo: el modelo no proporciona diagnósticos por ojo individual.
- Datos de entrenamiento procedentes de hospitales chinos y sin validación externa: el rendimiento puede degradarse en poblaciones con características demográficas o de imagen distintas.
- Rendimiento muy desigual por clase: F1 de 0,19 en retinopatía hipertensiva y 0,56 en DMAE, lo que limita su utilidad para esas patologías.
- Sesgos potenciales derivados de la distribución del dataset ODIR-5K, no analizados en la información disponible.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni responsabilidad sobre el uso clínico.
- No se incluyen las imágenes de ODIR-5K en el repositorio, por lo que la reproducibilidad depende de obtener el dataset por otros medios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sally77/odir5k-dual-eye-convnext
- Repositorio GitHub del autor (PAML - Ocular Disease Detection): https://github.com/sanchita-suni/PAML---Ocular-Disease-Detection
