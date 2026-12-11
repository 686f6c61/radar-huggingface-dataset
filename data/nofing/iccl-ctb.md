# Nofing/iccl-ctb

## Resumen

ICCL on Causal-TimeBank es un conjunto de pesos y artefactos de reproducción independiente del método ICCL (In-Context Causal Learning), presentado en EMNLP 2024, aplicado a la identificación de causalidad entre eventos sobre el corpus Causal-TimeBank. El autor de este repositorio, Nofing, no es el autor original del método: se trata de una rerun independiente con 10 particiones documentales, publicada con fines de reproducibilidad. El modelo subyacente es un RoBERTa-base afinado para una tarea de clasificación de pares de eventos (causal / no causal).

El problema que aborda es la identificación de relaciones causales entre menciones de eventos en texto en inglés, una tarea central en extracción de información y construcción de grafos de conocimiento. La relevancia de esta ficha es acotada: no es un modelo generativo de propósito general, sino un artefacto de investigación con resultados que difieren sustancialmente de los reportados en el paper original (F1 medio por fold de 37,2 frente a 65,4 del artículo), lo que lo convierte en material útil para estudiar variabilidad y reproducibilidad, no para despliegue en producción.

El repositorio ocupa 4,0 GB e incluye los state dicts de PyTorch por fold, el tokenizador con tokens añadidos, predicciones de test y registros de entrenamiento. La información disponible no detalla la licencia ni el pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con cabeza MLP para clasificación de pares |
| Parametros totales | no disponible (RoBERTa-base, aproximadamente 125 M según el modelo base; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-base admite hasta 512 tokens; no confirmado para esta configuración) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state dict, no se ofrecen variantes cuantizadas) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dict (`.pth`) y tokenizador propio en carpeta `tokenizer/` |

## Arquitectura y entrenamiento

El método ICCL emplea RoBERTa-base como encoder y una cabeza MLP que clasifica pares de menciones de eventos como causales o no causales, con aprendizaje en contexto (demostraciones incluidas en la entrada). La rerun usa los hiperparámetros por defecto del código original en el commit a7e3b34: semilla 209, learning rate 1e-5, batch de 16, máximo de 15 épocas y parada temprana tras 3 épocas sin mejora en dev.

Los datos provienen de Causal-TimeBank: 183 documentos y 9.721 pares de eventos en la misma frase, de los cuales 298 son causales. La preparación de datos es propia del autor de la rerun, ya que el equipo original no publicó código para Causal-TimeBank. Se usan 10 folds documentales asignados por `doc_idx % 10`; en cada fold uno es test, el siguiente dev y los ocho restantes entrenamiento. Cada par se ordena con la mención más temprana primero. No se documenta uso de RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Clasificación binaria de causalidad entre pares de menciones de eventos en inglés.
- Procesamiento de pares en orden textual (mención anterior primero), tal como se prepararon los datos.
- Uso de demostraciones en contexto (in-context learning) según el diseño de ICCL.
- Tokenizador específico con tokens añadidos por ICCL, idéntico para todos los folds.
- Salida con logits y etiqueta predicha por par, registrada en los JSON de predicciones.
- No soporta generación de texto libre, tool calling, agentes, visión ni audio.
- Cobertura multilingüe limitada al inglés.

## Casos de uso

- Reproducibilidad de investigación: comparar la rerun con los resultados del paper original (F1 37,2 frente a 65,4) para analizar sensibilidad a la preparación de datos y a la partición.
- Estudio de variabilidad entre folds: los F1 por fold van de 0 a 62,9, lo que permite analizar inestabilidad del entrenamiento con parada temprana.
- Extracción de relaciones causales en corpus clínicos o de noticias en inglés, siempre con revisión humana y asumiendo un recall moderado (39,6 agrupado).
- Construcción de grafos de eventos causales: usar las predicciones por par como aristas candidatas en pipelines de extracción de información.
- Docencia y experimentación con RoBERTa-base afinado: los state dicts y logs permiten estudiar el efecto de hiperparámetros y semillas.
- Análisis de errores: los ficheros `test_predictions_foldK.json` incluyen etiqueta gold, predicción, logits y demostraciones, útiles para auditar fallos del modelo.
- Baseline interno para comparar nuevos métodos de identificación de causalidad sobre Causal-TimeBank.

## Benchmarks y rendimiento

| Fold | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Media |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 test | 0 | 30,8 | 0 | 45,8 | 59,7 | 46,4 | 28,6 | 41,2 | 62,9 | 56,4 | 37,2 |

Métricas agrupadas sobre todos los pares de test: precisión 49,2, recall 39,6, F1 43,9. El paper original reporta 65,4 de F1. Los folds 1 y 3 se detuvieron tras 3 épocas con F1 de dev igual a 0 y no guardaron pesos ni predicciones, por lo que cuentan como 0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un encoder de tipo RoBERTa-base, la inferencia cabe holgadamente en GPU de consumo, pero no se publican mediciones.
- GPU recomendadas: no disponible; cualquier GPU con suficiente memoria para RoBERTa-base debería bastar.
- Cabe en GPU de consumo: previsiblemente sí (modelo base de ~125 M de parámetros), aunque no se confirma en la información.
- Opciones de despliegue: carga manual de los state dicts `.pth` con PyTorch y el código de `model.py` de ICCL; no se ofrecen integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICCL on Causal-TimeBank (esta rerun) | RoBERTa-base | no disponible | Clasificación de causalidad entre eventos | no disponible | Pesos `.pth` en HF |
| ICCL original (EMNLP 2024) | RoBERTa-base | no disponible | Clasificación de causalidad entre eventos | no disponible | Código en GitHub; sin release de pesos para Causal-TimeBank |
| RoBERTa-base sin afinar | ~125 M | 512 tokens | Representaciones generales en inglés | no disponible en esta ficha | Ampliamente disponible |

No se dispone de datos comparativos de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es la release oficial del método ICCL; es una rerun independiente con preparación de datos propia.
- El rendimiento es muy inferior al del paper (F1 37,2 frente a 65,4), con dos folds sin pesos por parada temprana con dev F1 de 0.
- Alta varianza entre folds (de 0 a 62,9 de F1), lo que desaconseja su uso directo en producción.
- Solo inglés y solo pares de eventos dentro de la misma frase.
- Desbalanceo severo del corpus: 298 pares causales de 9.721, lo que favorece predicciones conservadoras.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación causal.
- Sin información sobre sesgos demográficos o de dominio del corpus Causal-TimeBank.

## Enlaces

- Hugging Face: https://huggingface.co/Nofing/iccl-ctb
- Código ICCL (commit a7e3b34): https://github.com/ChaoLiang-HUST/ICCL
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
