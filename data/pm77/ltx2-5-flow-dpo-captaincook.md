# pm77/ltx2.5-flow-dpo-captaincook

## Resumen

LTX-2.5 Flow-DPO Captain Cook es un adaptador LoRA para el transformer de generación de vídeo LTX-2.5 de Lightricks (`Lightricks/LTX-2.5-Diffusers`). Lo publica el usuario pm77 en Hugging Face y aplica Flow-DPO, una variante de optimización por preferencias humanas adaptada a modelos de flujo (Liu et al., arXiv 2501.13918), sobre pares de clips generados por el propio modelo y ordenados con la recompensa VideoReward. El objetivo es alinear la generación de vídeo con preferencias de calidad percibida sin reentrenar el modelo base.

El adaptador es experimental y su autor reconoce explícitamente que no se ha evaluado sobre generaciones finales: solo se reporta la precisión de preferencia en entrenamiento (la política mejora más que la referencia en el clip preferido), que sube de forma modesta hasta aproximadamente 0,57-0,63 en la versión `v3`. El repositorio ocupa 2,4 GB e incluye tres versiones etiquetadas (`v1`, `v2`, `v3`), con 202, 668 y 1200 pares de preferencia respectivamente.

La relevancia actual es doble: por un lado, demuestra un pipeline reproducible de DPO sobre un modelo de vídeo de última generación; por otro, ilustra las restricciones legales de los derivados de LTX-2.x, ya que la licencia comunitaria impone condiciones específicas a entidades comerciales con ingresos anuales iguales o superiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión de vídeo (LTX-2.5, modelo de flujo) |
| Parametros totales | 201,3 M de parámetros del adaptador LoRA (el modelo base no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa 33 fotogramas de contexto + 136-192 fotogramas generados) |
| Tipos de cuantizacion | Entrenado contra base en 4-bit NF4 (QLoRA); el adaptador se distribuye en precisión estándar de LoRA |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement (fecha 11 de agosto de 2026, enmendada el 11 de noviembre de 2026) |
| Formato de pesos | safetensors (adaptador LoRA cargable con `diffusers`) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el transformer destilado de LTX-2.5 congelado en 4-bit NF4. Los módulos adaptados son `to_q`, `to_k`, `to_v` y `to_out.0` de la autoatención de vídeo (`attn1`) y de la atención cruzada de texto (`attn2`) en los 48 bloques del transformer, con rango 64, alpha 128 y dropout 0, lo que suma 201,3 M de parámetros entrenables. El flujo de audio se alimenta con ruido puro durante el entrenamiento.

El algoritmo es Flow-DPO con beta constante (error medio de velocidad por muestra), t muestreado de U(0,1) y ruido compartido por par, siguiendo la ecuación 6 de Liu et al. (arXiv 2501.13918). Los datos son pares de clips best-of-4 generados por el propio LTX-2.5 a partir de un contexto de 33 fotogramas (192 fotogramas nuevos, 960x544, 24 fps), puntuados con VideoReward `overall_normalized`; se conservan todos los pares con una diferencia de puntuación mayor o igual a 0,3. La versión `v3` usa 17 de las 23 grabaciones y reserva 6 como conjunto de test. El entrenamiento emplea Adam con lr 5e-6, 5 actualizaciones de warmup, batch 12 (3x A100-40GB con 4 de acumulación) y 2 épocas. Los fotogramas de contexto se excluyen de la pérdida.

## Capacidades

- Modificación del comportamiento del transformer LTX-2.5 para la generación de vídeo condicionada por texto, orientada a alinear la calidad percibida con preferencias humanas.
- Aplicación sobre el modelo base mediante `load_lora_weights` en `diffusers`, con selección de versión por revisión (`v2`, `v3`).
- Entrenado específicamente contra la variante cuantizada en 4-bit NF4 del transformer, por lo que encaja con ese modo de generación.
- No incorpora capacidades nuevas de texto, código, matemáticas, visión general, tool calling ni agentes: es un adaptador de alineación para vídeo.
- No se documentan capacidades multilingües ni modos especiales (thinking, audio, etc.) más allá del flujo de audio del modelo base, que en este entrenamiento se alimenta con ruido.

## Casos de uso

- Investigación en alineación de modelos de vídeo: sirve como referencia reproducible de Flow-DPO aplicado a un transformer de difusión de vídeo, con pares generados por el propio modelo y recompensa automática.
- Experimentación académica en cursos y proyectos: el autor indica que se produjo para un proyecto académico no comercial, lo que encaja con laboratorios que quieran estudiar DPO sobre vídeo sin entrenar desde cero.
- Comparación de versiones de adaptadores: las etiquetas `v1`, `v2` y `v3` permiten evaluar el efecto del volumen de pares (202, 668 y 1200) y de las actualizaciones (32, 110 y 200) sobre la calidad generada.
- Generación de vídeo con preferencias ajustadas: en pipelines de `diffusers` con el transformer cuantizado en 4-bit, el adaptador puede cargarse para probar si mejora la selección de clips en tareas de continuidad de escena.
- Evaluación con conjunto de test reservado: las 6 grabaciones excluidas en `v3` (2_17, 10_16, 15_5, 20_22, 25_9, 27_17) permiten medir generalización sin fuga de datos.
- Estudio de recompensas automáticas: el uso de VideoReward `overall_normalized` con umbral de 0,3 sirve para analizar cómo se traduce la señal de recompensa en mejoras de preferencia durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta precisión de preferencia en entrenamiento:

| Version | Pares | Beta | Actualizaciones | Precision de preferencia (entrenamiento) |
|---|---|---|---|---|
| v1 | 202 | 2500 | 32 | ~0,38 -> 0,5-0,6 |
| v2 | 668 | 1000 | 110 | pasada 1: 0,53; pasada 2: 0,61 |
| v3 (main) | 1200 | 1000 | 200 | pasada 1: 0,57; pasada 2: 0,63 |

No hay métricas de calidad de generación (FVD, CLIP score, evaluaciones humanas) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 2,4 GB en el repositorio; la VRAM real depende del transformer LTX-2.5 base, que no se incluye.
- El entrenamiento se realizó con 3 GPU A100 de 40 GB y batch efectivo de 12, lo que da una referencia del coste de reproducir el pipeline.
- El adaptador está pensado para usarse con el transformer cuantizado en 4-bit NF4, lo que reduce los requisitos frente a la versión en precisión completa; no se especifican cifras exactas de VRAM para inferencia.
- Despliegue mediante `diffusers` (`LTX2ConditionPipeline` y `load_lora_weights`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pm77/ltx2.5-flow-dpo-captaincook | LoRA de alineación para vídeo | 201,3 M (adaptador) | no disponible | ltx-2.x-community-license-agreement | Hugging Face, 182 descargas |
| Lightricks/LTX-2.5-Diffusers | Modelo base de generación de vídeo | no disponible en la información | no disponible | ltx-2.x-community-license-agreement | Hugging Face |
| Alternativas de DPO para vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: el autor indica que no se ha evaluado sobre generaciones; la mejora real de calidad no está medida.
- La precisión de preferencia en entrenamiento es modesta (0,57-0,63 en `v3`), lo que sugiere una alineación limitada.
- Riesgo de sobreajuste a las grabaciones de entrenamiento y a la recompensa VideoReward, con posible sesgo hacia los criterios de esa métrica.
- Sesgos conocidos del modelo base LTX-2.5 y de los datos de entrenamiento: no documentados en la información disponible.
- Restricciones de licencia: es un derivado de LTX-2.x y se distribuye exclusivamente bajo la LTX-2.x Community License Agreement; las entidades con ingresos anuales iguales o superiores a 10 millones de dólares deben obtener una licencia de pago de Lightricks antes de cualquier uso, salvo uso exclusivamente no comercial.
- Prohibido eliminar, desactivar o eludir funciones de seguridad, marca de agua, metadatos o procedencia de LTX-2.x, y obligatorio declarar el contenido como generado por máquina.
- No es una versión oficial de Lightricks ni está respaldada por la empresa.
- Producido para un proyecto académico no comercial; el uso comercial requiere revisar la licencia completa incluida en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/pm77/ltx2.5-flow-dpo-captaincook
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5-Diffusers
- Paper de Flow-DPO: https://arxiv.org/abs/2501.13918
- Licencia incluida en el repositorio: https://huggingface.co/pm77/ltx2.5-flow-dpo-captaincook/blob/main/LICENSE
- Política de uso aceptable: https://huggingface.co/pm77/ltx2.5-flow-dpo-captaincook/blob/main/LTX-Acceptable-Use-Policy.pdf
