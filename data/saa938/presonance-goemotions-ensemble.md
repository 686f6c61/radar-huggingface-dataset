# saa938/presonance-goemotions-ensemble

## Resumen

Presonance GoEmotions ensemble es un artefacto de inferencia publicado por el usuario saa938 en Hugging Face que combina dos clasificadores de emociones ya existentes para etiquetar comentarios de Reddit en inglés. No se trata de un modelo neuronal entrenado desde cero, sino de una receta fija de predicción: un 25% de la probabilidad final proviene de SamLowe/roberta-base-go_emotions y un 75% de cirimus/modernbert-base-go-emotions, ambos sin modificar. El repositorio aporta la mezcla, los umbrales por etiqueta seleccionados sobre el split DEV y un wrapper de inferencia (`predict.py`), pero no redistribuye pesos.

El problema que aborda es la clasificación multi-etiqueta de emociones sobre el corpus GoEmotions de Google, con 28 categorías independientes por comentario. La relevancia de esta ficha es acotada: el modelo tiene cero descargas y cero likes en el momento de la consulta, y sus propios autores reconocen que la ganancia frente a ModernBERT solo (0,549332 de macro-F1) es incierta bajo el intervalo ajustado [-0,006237, 0,021565]. Es, por tanto, un experimento reproducible y auditable más que un modelo listo para producción.

La arquitectura subyacente es la de los dos especialistas: RoBERTa-base y ModernBERT-base, ambos transformers encoder-only de aproximadamente 125 y 149 millones de parámetros respectivamente. El contexto efectivo es el de esos encoders (512 tokens en RoBERTa-base; mayor en ModernBERT, aunque no se especifica en la información disponible). La licencia del wrapper es MIT y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos transformers encoder-only (RoBERTa-base + ModernBERT-base) con mezcla fija de probabilidades |
| Parametros totales | No disponible con exactitud; los especialistas suman del orden de 270 M (RoBERTa-base ~125 M, ModernBERT-base ~149 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; heredada de los encoders base (512 tokens en RoBERTa-base) |
| Tipos de cuantizacion | No disponible; el wrapper no publica pesos cuantizados |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (wrapper y configuración); los pesos de los especialistas conservan su licencia MIT original |
| Formato de pesos | No aplica: el repositorio no contiene pesos (0.0 GB); descarga los checkpoints originales en el primer uso |

## Arquitectura y entrenamiento

El ensemble no entrena pesos nuevos. Su lógica es una media ponderada fija: 25% de la salida de SamLowe/roberta-base-go_emotions y 75% de cirimus/modernbert-base-go-emotions, seguida de una selección de etiquetas mediante umbrales por categoría ajustados sobre el split DEV de GoEmotions. Cada comentario recibe 28 probabilidades independientes, una por emoción, y se preservan los conjuntos vacíos y las salidas neutral-plus-other sin fallback inventado. Las revisiones inmutables de ambos especialistas quedan fijadas en `ensemble.json` y se descargan de los proveedores originales en el primer uso.

Los datos de referencia son el corpus GoEmotions de Google, con 43.410 ejemplos de TRAIN, 5.426 de DEV y 5.427 de TEST. El ajuste de la mezcla y de los umbrales se hizo exclusivamente sobre DEV, sin optimización de umbrales sobre TEST. No hay RLHF, DPO ni fine-tuning adicional por parte del autor del ensemble. La innovación técnica es metodológica, no arquitectónica: la calibración de umbrales por etiqueta y la documentación explícita de la incertidumbre del gain frente al mejor especialista individual.

## Capacidades

- Clasificación multi-etiqueta de emociones en texto: 28 categorías independientes por comentario, con probabilidades calibradas por umbral DEV.
- Etiquetado de comentarios de Reddit en inglés, dominio para el que fue calibrado.
- Preservación de conjuntos vacíos de etiquetas y de combinaciones neutral-plus-other, sin categorías de relleno.
- Evaluación de transferencia a un segundo conjunto: EmotionClassification.v2 de MTEB (1.986 ejemplos de Twitter corregidos), usado como 28 características de probabilidad.
- Inferencia en CPU validada aritméticamente; selección de CUDA mediante `device="cuda"`, sin paridad CPU/CUDA garantizada.
- Interfaz de línea de comandos (`python predict.py --text "..."`) y API Python (`EmotionEnsemble().predict(...)`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Moderación y análisis de sentimiento en foros: el ensemble puede etiquetar comentarios de Reddit con 28 emociones para priorizar revisiones humanas, aprovechando que fue calibrado sobre el dominio exacto de GoEmotions.
- Investigación en psicolingüística computacional: sirve como línea base reproducible con umbrales documentados y revisión fija de los especialistas, útil para comparar metodologías de ensemble.
- Enriquecimiento de datasets de opinión: asignar etiquetas emocionales multi-etiqueta a grandes volúmenes de comentarios en inglés antes de un análisis agregado, con la advertencia de que no mide estados mentales individuales.
- Detección de toxicidad indirecta o frustración en comunidades online: las categorías de annoyance, disapproval o anger permiten filtrar hilos candidatos a revisión, siempre con supervisión humana.
- Evaluación de transferencia entre dominios: el informe MTEB incluido permite estudiar cómo un clasificador calibrado en Reddit se comporta sobre Twitter, útil para decidir si reentrenar o reajustar umbrales.
- Prototipado rápido en CPU: al validarse en CPU y requerir aproximadamente 1 GB de pesos, permite montar un servicio de clasificación emocional en entornos sin GPU para pruebas de concepto.
- Docencia y reproducción de experimentos: el repositorio documenta la secuencia completa de validación (VALIDATION.md, evaluation.json), lo que facilita su uso como ejemplo de buenas prácticas de evaluación y reporte de incertidumbre.

## Benchmarks y rendimiento

Datos autodeclarados por el autor (no verificados por un tercero):

| Modelo / configuración | Dataset | Métrica | Valor |
|---|---|---|---|
| Presonance ensemble (25% RoBERTa + 75% ModernBERT) | GoEmotions TEST, 5.427 comentarios | Macro F1 | 0,555733 |
| Presonance ensemble | GoEmotions TEST, 5.427 comentarios | Micro F1 | 0,616475 |
| ModernBERT solo, calibrado en DEV | GoEmotions TEST | Macro F1 | 0,549332 |
| Presonance ensemble (transferencia) | MTEB EmotionClassification.v2, 1.986 ejemplos | Accuracy | 51,5257% |
| ModernBERT solo (transferencia) | MTEB EmotionClassification.v2 | Accuracy | 50,8006% |
| RoBERTa solo (transferencia) | MTEB EmotionClassification.v2 | Accuracy | 47,3917% |

El autor indica que la ganancia del ensemble sobre ModernBERT solo es incierta bajo el intervalo ajustado [-0,006237, 0,021565]. No se declara ningún primer puesto ni badge de evaluación independiente de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que se requieren aproximadamente 1 GB de pesos más memoria de ejecución adicional.
- GPU recomendadas: no especificadas; al ser dos encoders base, caben holgadamente en cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4060, RTX 4090, etc.).
- CPU: condición aritmética validada por el autor; es el entorno de referencia.
- CUDA: seleccionable con `device="cuda"`, pero el release no garantiza paridad exacta CPU/CUDA.
- Opciones de despliegue: wrapper propio `predict.py` con requisitos fijados (`requirements.txt`); no es un checkpoint único de AutoModel ni un endpoint alojado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (GoEmotions TEST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Presonance GoEmotions ensemble | ~270 M (dos encoders) | No disponible | 0,555733 | MIT | Hugging Face, wrapper sin pesos |
| SamLowe/roberta-base-go_emotions | ~125 M | 512 tokens | No disponible en esta ficha | MIT | Hugging Face |
| cirimus/modernbert-base-go-emotions | ~149 M | No disponible | 0,549332 (calibrado en DEV) | MIT | Hugging Face |
| Clasificador GoEmotions de referencia (paper original) | No disponible | No disponible | No disponible en esta ficha | Apache 2.0 (código) / CC BY 4.0 (datos) | GitHub de Google Research |

La comparativa se limita a los especialistas que componen el ensemble y al clasificador del paper original, porque no se dispone de resultados homogéneos de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo único: requiere descargar dos checkpoints externos en el primer uso y ejecutar el wrapper; no funciona como un `AutoModel` estándar.
- La ventaja sobre ModernBERT solo no es estadísticamente concluyente según el propio autor (intervalo ajustado que incluye el cero).
- La secuencia experimental ya había observado resultados de TEST con anterioridad, por lo que la evidencia es de desarrollo y no una confirmación completamente virgen.
- Existen 48 textos normalizados de TEST que también aparecen en TRAIN/DEV; el autor reporta un análisis de sensibilidad que los excluye sin reajustar.
- El modelo está entrenado y calibrado solo para inglés y para el dominio de comentarios de Reddit; el rendimiento en otros dominios o demografías no está garantizado.
- No es una herramienta clínica ni mide emociones individuales reales; no debe inferirse el estado mental de una persona a partir de una etiqueta predicha.
- Riesgo de alucinación de etiquetas: al ser un clasificador, el riesgo se traduce en falsos positivos y negativos por umbral, no en texto inventado.
- El repositorio tiene 0 descargas y 0 likes, sin validación independiente ni badge de evaluación de Hugging Face.
- La licencia MIT cubre el wrapper y la configuración, pero los pesos de los especialistas conservan su atribución y licencia originales; los datos de GoEmotions no se redistribuyen y su acceso sigue la declaración CC BY 4.0 de Google.
- No se documentan cuantizaciones ni soporte para motores de inferencia de alto rendimiento, lo que limita su uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saa938/presonance-goemotions-ensemble
- Modelo base SamLowe: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Modelo base cirimus: https://huggingface.co/cirimus/modernbert-base-go_emotions
- Dataset GoEmotions (Google Research): https://github.com/google-research/google-research/tree/2adf640a14f11025ae5a9d0ec493b78530d276d3/goemotions
- Paper original de GoEmotions: https://aclanthology.org/2020.acl-main.372/
