# RockTheBoat/olmicro-810m-OPRD-D39-DiLoCo-H64-320

## Resumen

OlMicro 810M OPRD D39 DiLoCo-H64 320 es un checkpoint intermedio experimental de un modelo de lenguaje de 810.354.816 parámetros derivado de `allenai/olmicro-810m-base` mediante entrenamiento continuado con destilación de conocimiento y sincronización DiLoCo. Lo publica el usuario independiente RockTheBoat en Hugging Face, no un laboratorio institucional, y lo etiqueta explícitamente como experimental.

El propio autor advierte de que se trata de un punto de control de una ejecución interrumpida con modelado de lenguaje degradado: el estudiante original presentaba una pérdida negativa logarítmica (NLL) en WikiText-2 de 3,22285, mientras que en este paso 320 la NLL asciende a 13,59480. Por tanto, no es un modelo destinado a producción, sino un artefacto útil para reproducir o analizar dinámicas de entrenamiento distribuido con regularización de parámetros (OPRD) y agregación tipo DiLoCo.

Su relevancia es metodológica: documenta el procedimiento completo (destilación desde un profesor congelado, mezcla de pérdidas MSE y entropía cruzada, sincronización local AdamW cada 64 pasos) y permite a investigadores estudiar la degradación observada o validar sus propios pipelines con el mismo código de entrenamiento publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | olmicro (modelo causal de lenguaje; detalles internos no disponibles) |
| Parametros totales | 810.354.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1,6 GB, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo parte de `allenai/olmicro-810m-base` y se somete a entrenamiento continuado con destilación de conocimiento. El estudiante se declara en el paso `step1-0004000` y el profesor congelado en `step1-0191000`. La pérdida combina entropía cruzada de siguiente token con error cuadrático medio (MSE) puro sobre 15 salidas de bloque, con una proporción objetivo de normas de gradiente ponderadas antes del recorte de 90% (MSE) y 10% (entropía cruzada).

El entrenamiento usó prefijos fijos del dataset `allenai/dolma3_mix-150B-1025`, tamaño de lote 64, contexto de 2048 tokens, tasa de aprendizaje máxima de 2e-5 y 41.943.040 objetivos de predicción distribuidos en ocho GPUs. La optimización emplea AdamW local con sincronización Nesterov cada 64 pasos (tasa exterior 0,7 y momento 0,9), esquema propio de DiLoCo. El checkpoint corresponde al paso 320 de 64 hilos de sincronización (H64), de ahí la nomenclatura del identificador.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el estado de entrenamiento degradado del checkpoint.
- Modelado de lenguaje con pérdida negativa logarítmica de 13,59480 en WikiText-2 test, según indica el autor.
- Ejecución de código personalizado mediante `trust_remote_code` para cargar el modelo.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni agentes.
- No se documentan capacidades multilingües específicas.
- No se documenta modo de pensamiento ni integración con frameworks de inferencia estándar.

## Casos de uso

- Investigación en el método OPRD: analizar por qué la pérdida combinada MSE/entropía cruzada lleva a degradación de la NLL, comparando la curva del estudiante con el checkpoint original de NLL 3,22285.
- Validación de sincronización DiLoCo: usar el paso 320 como punto reproducible para estudiar el efecto de la tasa exterior 0,7 y el momento 0,9 sobre la convergencia.
- Depuración de pipelines distribuidos: el reparto de 90%/10% de normas de gradiente y el uso de 41.943.040 objetivos sobre 8 GPUs sirven de referencia para comprobar que una ejecución propia reproduce el comportamiento esperado.
- Estudio de destilación con profesor congelado: comparar prefijos fijos de Dolma 3 frente a muestreo aleatorio y medir el impacto en las 15 salidas de bloque supervisadas por MSE.
- Reproducción con los pesos publicados: cargar el checkpoint con `trust_remote_code` para trazar la evolución de la NLL en WikiText-2 en el punto exacto de la interrupción.
- Docencia sobre checkpoints intermedios: ilustrar cómo evaluar un artefacto de entrenamiento parcial antes de dedicar recursos a etapas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta tres valores de pérdida negativa logarítmica en WikiText-2 test:

| Evaluación | Valor |
|---|---|
| NLL WikiText-2 test del estudiante original | 3,22285 |
| NLL WikiText-2 test en el paso 320 | 13,59480 |
| Diferencia | +10,37195 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): alrededor de 3,2 GB solo de pesos, más KV cache para 2048 tokens.
- En fp16/bf16: aproximadamente 1,6 GB de pesos; en cuantizaciones de 8 o 4 bits los requisitos bajarían a menos de 1 GB, aunque no se publican ficheros cuantizados.
- GPU recomendadas: cualquier GPU con 8 GB o más, como RTX 3060, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo actuales; incluso GPUs de 6-8 GB se muestran holgadas en fp16.
- El entrenamiento reportado usó ocho GPUs simultáneamente.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la carga requiere `trust_remote_code` y el código de entrenamiento del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OlMicro 810M OPRD D39 DiLoCo-H64 320 | 810.354.816 | 2048 (entrenamiento) | Checkpoint degradado, experimental | no disponible | Hugging Face |
| allenai/olmicro-810m-base | no disponible | no disponible | Modelo base | no disponible | Hugging Face |
| Otros modelos de ~800M (Pythia-1B, OPT-1.3B) | no disponible en la informacion proporcionada | no disponible | Publicados | no disponible | Hugging Face |

No se dispone de benchmarks comparativos oficiales que permitan ordenar los modelos por rendimiento.

## Limitaciones y advertencias

- El propio autor declara modelado de lenguaje degradado en este paso y una NLL en WikiText-2 de 13,59480 frente a 3,22285 del estudiante original, por lo que no debe usarse en producción.
- Es un checkpoint intermedio de una ejecución interrumpida: no representa el resultado final del entrenamiento.
- Requiere ejecutar código personalizado con `trust_remote_code`; el README insta a revisarlo antes de habilitarlo.
- La licencia no está declarada, así que no puede asumirse permiso de uso comercial.
- No se documentan idiomas soportados dados, sesgos ni tasas de alucinación, pero un modelo en este estado tiene una generación previsiblemente incoherente.
- La ventana de 2048 tokens limita tareas de contexto largo.
- No hay cuantizaciones publicadas ni integración con servidores de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/olmicro-810m-OPRD-D39-DiLoCo-H64-320
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base
- Dataset: https://huggingface.co/datasets/allenai/dolma3_mix-150B-1025
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/5e7ebc4/olmicro
