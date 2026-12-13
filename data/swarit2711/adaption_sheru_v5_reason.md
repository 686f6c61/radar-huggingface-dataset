# Swarit2711/adaption_sheru_v5_reason

## Resumen

`adaption_sheru_v5_reason` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario Swarit2711 en Hugging Face y se ha generado con AutoScientist, la herramienta de ajuste supervisado (SFT) de Adaption Labs. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación de aproximadamente 0,2 GB que debe cargarse junto al modelo base para funcionar.

El adaptador está especializado en el dominio legal: el 97 % de las 8.664 filas de entrenamiento corresponden a esa categoría, mientras que el resto de dominios (historia, ciencia, noticias, gobierno, etc.) apenas representan un 1 % o menos cada uno. El objetivo declarado es mejorar el comportamiento del modelo base en tareas jurídicas mediante ajuste supervisado sobre formato de chat.

Es relevante porque demuestra un flujo de trabajo reproducible de ajuste fino con LoRA (r=32, alpha=64, dropout=0,05, 4 épocas, learning rate 1,5e-4 con scheduler coseno) sobre un modelo de 4.000 millones de parámetros, algo que cabe en hardware de consumo. La ganancia medida frente al modelo base es, sin embargo, muy modesta: un 2 % de win rate en el dominio legal según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador de ~0,2 GB; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B, no especificada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | en, so, cy |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer decoder-only de 4.000 millones de parámetros del que no se detallan en la información disponible ni la composición del dataset de preentrenamiento ni el número de tokens. El ajuste es un SFT con LoRA sobre formato de chat (`data_format: chat`, `train_on_inputs: false`), con rango 32, alpha 64, dropout 0,05 y módulos entrenables `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`. Se entrenaron 4 épocas con batch size máximo, learning rate 1,5e-4, scheduler coseno (0,5 ciclos), warmup ratio 0,05, weight decay 0,01 y max grad norm 1, con 5 evaluaciones intermedias.

El conjunto de datos `sheru_v5_reason` contiene 8.664 filas con una distribución fuertemente sesgada hacia el dominio legal (97 %), seguido de historia, ciencia y noticias (1 % cada uno) y un resto de dominios con presencia marginal (gobierno, académico, derecho, how-to, médico, tecnología, etc., todos por debajo del 1 %). No se documenta si hubo RLHF, DPO ni ninguna innovación técnica adicional más allá del propio pipeline de AutoScientist. La model card incluye gráficas de métricas de entrenamiento y de win rates, pero no se aportan sus valores numéricos salvo el 2 % de win rate en legal.

## Capacidades

- Generación de texto y razonamiento en el dominio legal, heredando las capacidades generales del base Qwen3.5-4B.
- Ajuste específico para respuestas en formato de chat multi-turno.
- Soporte multilingüe limitado a los idiomas declarados: inglés (en), somalí (so) y galés (cy).
- Capacidad de razonamiento reforzada por el sufijo `reason` del dataset de entrenamiento, aunque no se documenta un modo de pensamiento explícito ni etiquetas think.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades especiales más allá de las que herede del modelo base.
- No se documenta ninguna capacidad específica de código o matemáticas más allá de la herencia del base.

## Casos de uso

- Asistencia en redacción de documentos legales: el adaptador se ha entrenado mayoritariamente con datos jurídicos, por lo que puede ayudar a estructurar contratos, cláusulas o escritos, aunque conviene validación humana dado el bajo win rate medido.
- Clasificación y resumen de textos legales: útil para condensar expedientes o resoluciones en inglés, idioma principal del entrenamiento.
- Atención al cliente en el ámbito jurídico: puede gestionar conversaciones multi-turno en formato chat sobre consultas legales básicas, siempre con supervisión.
- Prototipado rápido de asistentes legales: al ser un adaptador LoRA de 0,2 GB, permite experimentar con bajo coste de almacenamiento y despliegue.
- Investigación sobre ajuste fino con LoRA: sirve como ejemplo reproducible de pipeline SFT con AutoScientist y de evaluación con win rates.
- Soporte multilingüe limitado en somalí y galés: para casos muy concretos en esos idiomas, aunque sin garantías de calidad por la escasez de datos.
- Generación de borradores en dominios auxiliares (historia, ciencia, noticias) con un 1 % de representación cada uno, útil solo como punto de partida.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| legal | 2 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica aportada es el win rate del 2 % en el dominio legal frente al modelo base, medido sobre un conjunto de test held-out in-distribution y un conjunto específico de dominio.

## Requisitos de hardware

- El adaptador pesa ~0,2 GB en safetensors; el modelo base Qwen3.5-4B requiere su propio espacio en VRAM.
- VRAM estimada para el base en fp16: ~8 GB; en 8-bit: ~4-5 GB; en 4-bit: ~2,5-3 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU de consumo con cuantización de 4 u 8 bits (por ejemplo, RTX 3060 de 12 GB o superior).
- Opciones de despliegue: transformers + PEFT (como indica la model card), con posibilidad de fusionar el adaptador (`merge_and_unload`) para usar vLLM, TGI o llama.cpp si se convierte a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| adaption_sheru_v5_reason | 4B (base) + LoRA | no disponible | other | safetensors (PEFT) | Adaptador legal, win rate 2 % vs. base |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | safetensors | Modelo base sin ajuste específico |
| Otros adaptadores LoRA legales sobre Qwen | variable | variable | variable | safetensors | No disponible comparación directa |

No se dispone de datos de benchmarks comparables con otros adaptadores o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio severo: el 97 % de los datos de entrenamiento es legal, lo que puede degradar el rendimiento en otras tareas respecto al modelo base.
- Win rate de solo el 2 % frente al base en legal: la mejora es marginal y podría no justificar el uso en producción sin una evaluación adicional.
- Riesgo de alucinación inherente al modelo base, agravado en un dominio de alta responsabilidad como el legal.
- Idiomas limitados a en, so y cy; no se declara soporte de español ni de otros idiomas.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial, ya que no se especifican en la información disponible.
- No se documentan longitudes de contexto, tipos de cuantización ni resultados de benchmarks estándar.
- El adaptador debe combinarse con el modelo base; no es autónomo y su calidad depende de la del base.
- Fecha de creación y actualización en 2026, con 0 descargas y 0 likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Swarit2711/adaption_sheru_v5_reason
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
