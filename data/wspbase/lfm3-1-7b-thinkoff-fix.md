# wspbase/lfm3-1.7b-thinkoff-fix

## Resumen

`wspbase/lfm3-1.7b-thinkoff-fix` es un espejo (mirror) del parche de pesos publicado originalmente por Andrew Zihao Li bajo el identificador `Zikhoo/LFM3-1.7B-thinkoff-fix`. No se trata de un modelo completo, sino de un fichero `.safetensors` de 49,5 KB en `bf16` que contiene unicamente los tensores modificados de tres capas del modelo base `LiquidAI/LFM3-1.7B`. El espejo se distribuye a traves del ecosistema `wspflow`, una herramienta de programacion en espacio de pesos (weight-space programming) que permite aplicar ediciones quirurgicas sobre modelos ya entrenados.

El objetivo del parche es corregir un comportamiento patologico del modelo base: cuando se desactiva el modo de razonamiento (thinking off), LFM3-1.7B tiende a generar respuestas excesivamente largas que agotan el limite de tokens sin producir una respuesta final. La edicion modifica dos neuronas de la capa 23 del MLP (indices 4182 y 6561) para reducir drasticamente la tasa de respuestas truncadas en tareas de codigo, pasando del 73,0 % al 29,1 % con un limite de 1.024 tokens.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de edicion de pesos sin gradientes (calculo en forma cerrada) aplicada a un modelo compacto de 1.700 millones de parametros; por otro, advierte de que el artefacto disponible es solo un parche, no un modelo desplegable por si mismo. El modelo base LFM3-1.7B es un transformer de Liquid AI con licencia LFM 1.0 y requiere `transformers==5.22.1` para su codigo de modelado personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche de pesos sobre LFM3-1.7B (transformer, arquitectura del modelo base no detallada en la informacion disponible) |
| Parametros totales | Modelo base: 1.700 millones (1,7B); parche: 12.278 pesos escalares modificados de 1.728.801.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks usan limite de generacion de 1.024 tokens, no contexto) |
| Tipos de cuantizacion | El parche se distribuye en `bf16`; el modelo base admite las cuantizaciones soportadas por su ecosistema (no detalladas) |
| Idiomas soportados | No disponibles |
| Licencia | LFM 1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | `safetensors` (parche de 49,5 KB, `bf16` bit-exact) |

## Arquitectura y entrenamiento

El artefacto no entrena ningun modelo: es una edicion en espacio de pesos calculada en forma cerrada, sin descenso de gradiente. Concretamente se modifican dos neuronas del MLP de la capa 23 (`model.layers.23.feed_forward.{w1, w2, w3}.weight`), en los indices 4182 y 6561. La edicion afecta a 12.278 de los 1.728.801.536 pesos escalares del modelo base, es decir, aproximadamente un 0,0007 % del total. Los tres tensores editados reproducen bit a bit los pesos `bfloat16` originales del parche fuente (`torch.equal == True` contra `wsp_edit.safetensors`), lo que garantiza que el espejo es fiel al original.

La tecnica subyacente es weight-space programming mediante `wspflow`: se identifica un circuito (en este caso, el comportamiento de generacion excesiva en modo thinking off) y se calcula analiticamente la perturbacion minima de pesos que lo corrige. No hay datos de entrenamiento nuevos, ni RLHF, ni DPO: el modelo base LFM3-1.7B conserva integramente su entrenamiento original, y el parche solo reescribe las neuronas identificadas como responsables del fallo. El modelo base requiere `transformers==5.22.1` por su codigo de modelado personalizado.

## Capacidades

- Generacion de texto y razonamiento con el modelo base LFM3-1.7B (capacidades heredadas, no modificadas por el parche).
- Generacion de codigo: el parche mejora especificamente el rendimiento en MBPP pass@1 del 34,9 % al 57,9 % en modo thinking off.
- Razonamiento matematico: GSM8K se mantiene practicamente identico (83,5 % original frente a 83,7 % editado).
- Seguimiento de instrucciones: IFEval estricto sin cambios (72,7 % en ambos casos).
- Modo thinking on/off: el parche actua exclusivamente sobre el modo `enable_thinking=False`; el modo con razonamiento no se ve afectado segun los datos disponibles.
- Tool calling, function calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion con presupuesto de tokens ajustado: el parche reduce la tasa de respuestas truncadas en MBPP del 73,0 % al 29,1 % con limite de 1.024 tokens, lo que lo hace adecuado para pipelines donde cada llamada tiene un tope estricto de salida y se necesita una respuesta final completa.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso de estudio reproducible de weight-space programming, ya que el parche es bit-exact, pequeno (49,5 KB) y viene acompanado de cuaderno de laboratorio y codigo en GitHub.
- Despliegue de asistentes de codigo en entornos con recursos limitados: al aplicarse sobre un modelo de 1,7B, el conjunto cabe en GPU de consumo una vez cuantizado, y la correccion evita respuestas que se cortan a mitad de una funcion.
- Investigacion sobre modos de razonamiento: util para estudiar como desactivar el modo thinking sin degradar la calidad, comparando el modelo base con el parcheado en las mismas condiciones.
- Integracion en pipelines de CI/CD para generacion de tests o parches: el modelo base mas el parche puede invocarse mediante `wspflow.from_pretrained_patched` y producir respuestas completas dentro de un presupuesto fijo de tokens.
- Reproduccion de resultados academicos: el parche permite replicar exactamente los numeros publicados (MBPP, GSM8K, IFEval) sin reentrenar, cargando el modelo base oficial y aplicando el fichero `patch.safetensors`.

## Benchmarks y rendimiento

Datos publicados en la model card del autor original (limite de 1.024 tokens, `enable_thinking=False`):

| Metrica | Original | Editado |
|---|---:|---:|
| MBPP pass@1 (470 tests) | 34,9 % | 57,9 % (58,1 % con bloqueo de etiquetas) |
| Respuestas MBPP que alcanzan el limite de 1.024 | 73,0 % | 29,1 % |
| GSM8K accuracy (1.279 tests) | 83,5 % | 83,7 % |
| IFEval strict (381 tests) | 72,7 % | 72,7 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 1,7B parametros, por lo que en `bf16` requeriria aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion generica, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base (1,7B), aunque no se confirma en la documentacion.
- Opciones de despliegue: mediante `wspflow` (`wspflow.from_pretrained_patched`), que carga el modelo base `LiquidAI/LFM3-1.7B` y aplica el parche. Requiere `transformers==5.22.1`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este parche.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `wspbase/lfm3-1.7b-thinkoff-fix` (parche) | 1,7B (base) | no disponible | LFM 1.0 | HF, requiere modelo base y `wspflow` |
| `Zikhoo/LFM3-1.7B-thinkoff-fix` (original) | 1,7B (base) | no disponible | LFM 1.0 | HF (fuente del espejo) |
| `LiquidAI/LFM3-1.7B` (base) | 1,7B | no disponible | LFM 1.0 | HF |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada para establecer una comparativa de rendimiento mas amplia.

## Limitaciones y advertencias

- El artefacto es un parche de 49,5 KB, no un modelo autonomo: no puede cargarse sin el modelo base `LiquidAI/LFM3-1.7B` y la libreria `wspflow`.
- El parche solo corrige el modo `enable_thinking=False`; el comportamiento en modo thinking on no se documenta y podria no verse afectado.
- La mejora en MBPP viene acompanada de una tasa de truncamiento aun elevada (29,1 % de respuestas que alcanzan el limite de 1.024 tokens), por lo que no elimina por completo el problema.
- Dependencia estricta de `transformers==5.22.1` por el codigo de modelado personalizado del modelo base; otras versiones pueden fallar.
- Licencia LFM 1.0: es necesario revisar `LICENSE` para confirmar las restricciones de uso comercial, ya que la etiqueta `other`/`lfm1.0` no detalla los terminos en la informacion disponible.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es de 0,0 GB (coherente con un parche de 49,5 KB); no hay senales de validacion independiente por parte de la comunidad.
- La fecha de creacion indicada (2026-12-10) es futura respecto a la redaccion habitual de fichas; conviene verificar la integridad y procedencia del espejo antes de usarlo en produccion.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/wspbase/lfm3-1.7b-thinkoff-fix
- Modelo original: https://huggingface.co/Zikhoo/LFM3-1.7B-thinkoff-fix
- Codigo y cuaderno de laboratorio: https://github.com/zliwow/lfm3-thinkoff-fix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Organizacion WSPBase: https://huggingface.co/wspbase
