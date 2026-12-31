# RockTheBoat/DataDecide-300M-OPRD-D56-B-200

## Resumen

DataDecide-300M-OPRD-D56-B-200 es un checkpoint experimental de destilación de conocimiento (knowledge distillation) publicado por el usuario RockTheBoat sobre el modelo base allenai/DataDecide-dolma1_7-300M de AI2. Se trata de un ajuste fino derivado de un experimento de destilación en línea con profesor (el checkpoint teacher corresponde a step45787-seed-default), partiendo del modelo inicial en step42500-seed-default y deteniéndose en el step 200 del nuevo entrenamiento.

El modelo mantiene la arquitectura Llama del modelo base, con 371.491.840 parámetros en pesos y un tamaño de repositorio de 0,7 GB, lo que lo sitúa en la categoría de modelos pequeños orientados a investigación sobre metodologías de destilación y selección de datos. La mejora declarada por el autor es una reducción de la pérdida NLL en el conjunto de validación Dolma, de 2,3606719 en el modelo de partida a 2,3527250 tras el ajuste.

Su relevancia es estrictamente metodológica: forma parte de la familia de experimentos "link06_d56-b" del proyecto OPRD-Link, que investiga cómo aprovechar checkpoints intermedios de un modelo profesor para mejorar checkpoints intermedios de un estudiante. No está pensado para despliegue en producción ni para uso general, y no se proporciona licencia, idiomas ni pipeline declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), pesos convertidos a la arquitectura Llama |
| Parametros totales | 371.491.840 (~371,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repo: 0,7 GB) |
| Modelo base | allenai/DataDecide-dolma1_7-300M |
| Metodo de entrenamiento | Destilacion de conocimiento (OPRD / online policy-based distillation), checkpoint link06_d56-b, step 200 |
| Batch y LR | Batch 64, peak LR 2e-05 |
| Perdida final (Dolma NLL) | 2,3527250 (vs. 2,3606719 del modelo de partida) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama del checkpoint base allenai/DataDecide-dolma1_7-300M, un transformer decoder-only de aproximadamente 371 millones de parámetros. El autor indica que los pesos se convirtieron a la arquitectura Llama, lo que facilita su carga con implementaciones estándar (transformers, vLLM, llama.cpp si se generan pesos GGUF).

El entrenamiento corresponde a una ejecución experimental de destilación de conocimiento con profesor ("teacher") tomada del checkpoint step45787-seed-default del mismo linaje, aplicada sobre el checkpoint inicial step42500-seed-default, denominada link06_d56-b, y detenida en el step 200 con batch 64 y peak LR 2e-05. No se documentan la composición exacta del dataset de destilación, el número de tokens procesados, ni si hubo fases de RLHF, DPO o ajuste por instrucciones; el checkpoint es de tipo "base" y experimental. La única métrica de entrenamiento reportada es la pérdida NLL en held-out del corpus Dolma (2,3527250 frente a 2,3606719 del punto de partida), una mejora marginal coherente con un ajuste corto (200 pasos) de destilación parcial.

## Capacidades

- Generacion de texto autoregresiva de tipo modelo base (no ajustado por instrucciones).
- Capacidad de modelado de lenguaje sobre dominios cubiertos por el corpus Dolma 1.7.
- Uso como objeto de estudio en experimentos de destilacion de conocimiento y aprovechamiento de checkpoints intermedios (linea de investigacion OPRD-Link).
- Compatible con utilidades de checkpoints intermedios (pesos en safetensors, arquitectura Llama), apto para evaluar perdida NLL y capacidad de transferencia entre checkpoints.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, thinking mode, ni capacidades multilingues especificas (idiomas "no disponibles" en el Hub).

## Casos de uso

- Investigacion sobre destilacion en linea con profesor: el checkpoint sirve para comparar la evolucion de la perdida NLL sobre Dolma (2,3527250 frente a 2,3606719 en el paso 0) y validar el efecto de 200 pasos de destilacion desde un checkpoint intermedio del profesor.
- Estudio de estrategias de seleccion de datos: al partir del linaje DataDecide, permite replicar y contrastar resultados con otros checkpoints de la misma familia y mezcla de datos bajo condiciones idénticas de batch (64) y LR (2e-05).
- Reconstruccion de experimentos de aprendizaje temprano: util para medir si mejoras en pasos cortos (step 200) son estables o transitorias, como paso previo a entrenamientos mas largos.
- Evaluacion de transferencia de profesor a estudiante en modelos de 300 M: permite cuantificar la ganancia de NLL atribuible al profesor step45787-seed-default frente a otros checkpoints candidatos.
- Base para ablaciones de metodologia (OPRD vs. destilacion clasica): al compartir arquitectura Llama y tamano de 371,5 M, es adecuado para comparaciones controladas sin restricciones de memoria (0,7 GB de pesos caben en cualquier GPU).
- Analisis de la madurez de checkpoints intermedios: util para estudiar en que punto el estudiante hereda mas informacion del profesor y como afecta a la perplejidad en Dolma.
- Catalyst para cuantizacion y portabilidad de pesos en pipelines de investigacion: su tamano reducido permite generar variantes GGUF o cuantizadas y evaluar perdida de calidad sin coste elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica proporcionada por el autor es la perdida NLL en held-out de Dolma: 2,3527250 en el checkpoint final (D56-B, step 200) frente a 2,3606719 en el modelo de partida (step42500-seed-default). No hay comparaciones publicadas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~1,5 GB solo de pesos (371,5 M x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en BF16/FP16: ~0,75 GB solo de pesos; factible en cualquier GPU consumer de 4 GB o mas (RTX 3050, RTX 4060, GTX 1650 con 4 GB en FP16).
- GPUs recomendadas: no requiere aceleradores de datacenter; funciona en RTX 3090, RTX 4090, A10G o A100 sin restricciones de memoria relevantes. Su tamano es compatible incluso con inferencia en CPU (con llama.cpp o similar), aunque no hay cifras oficiales de latencia.
- Opciones de despliegue: transformers (carga estandar de arquitectura Llama), llama.cpp u Ollama generando un GGUF a partir de los safetensors, vLLM o TGI para servidores de investigacion.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D56-B-200 | 371,5 M | no disponible | NLL Dolma held-out 2,3527250 | no disponible | Hugging Face (repo 0,7 GB, 0 descargas, 0 likes) |
| allenai/DataDecide-dolma1_7-300M (modelo base de partida) | ~300 M (según nombre y linaje) | no disponible | NLL Dolma held-out 2,3606719 en step42500-seed-default | no disponible en la informacion proporcionada | Hugging Face (AI2) |
| Otros checkpoints de la linea DataDecide / OPRD-Link | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No hay informacion suficiente para comparar contra modelos externos como Pythia-410M, SmolLM o Qwen2-0.5B con datos verificables de esta ficha; se recomienda no inferir cifras.

## Limitaciones y advertencias

- Checkpoint experimental: no hay modelo card detallada, licencia declarada, ni resultados de benchmarks; no debe usarse en produccion ni para aplicaciones de usuario final.
- Tamano y tipo: al ser un modelo base de 371,5 M entrenado con destilacion corta (200 pasos), es esperable un rendimiento muy inferior a modelos de mayor tamano o ajustados por instrucciones; no admite, por diseno, uso conversacional fiable sin ajuste posterior.
- Sesgos: no se documentan analisis de sesgo ni de toxicidad; el corpus Dolma 1.7 puede contener sesgos propios de fuentes web.
- Riesgo de alucinacion: no se evalua; en modelos base de este tamano la generacion factible tiende a ser incoherente en hechos complejos.
- Idiomas y contexto: "no disponibles"; no hay datos sobre idiomas soportados ni longitud de contexto, aunque se infiere que hereda las limitaciones del modelo base.
- Restricciones de licencia: no hay licencia declarada por el autor en el Hub; debe contactarse al autor o consultar el modelo base allenai/DataDecide-dolma1_7-300M para cualquier uso, especialmente comercial.
- Reproducibilidad: se enlaza codigo de entrenamiento, pero sin semillas, dataset de destilacion ni hiperparametros completos publicados en la model card.
- Etiquetas think: el modelo no documenta ni utiliza etiquetas think; no se ha ajustado para modo razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D56-B-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento (OPRD-Link, rama dca9246, directorio olmicro): https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
- No se han encontrado en la busqueda web paper, blog ni demo adicionales asociados a este checkpoint.
