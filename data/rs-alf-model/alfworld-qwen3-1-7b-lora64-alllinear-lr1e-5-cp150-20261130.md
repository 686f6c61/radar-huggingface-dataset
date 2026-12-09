# RS-ALF-Model/alfworld-qwen3-1.7b-lora64-alllinear-lr1e-5-cp150-20261130

## Resumen

alfworld-qwen3-1.7b-lora64-alllinear-lr1e-5-cp150-20261130 es un adaptador LoRA de investigación publicado por el usuario RS-ALF-Model sobre el modelo base Qwen/Qwen3-1.7B. El adaptador está entrenado para la tarea ALFWorld, un entorno de agentes embodied basado en texto en el que el modelo debe ejecutar secuencias de acciones (navegar, coger, colocar, examinar objetos) para cumplir instrucciones de alto nivel en escenarios domésticos simulados. No es un modelo de propósito general, sino un artefacto experimental de fine-tuning orientado a evaluar el comportamiento agéntico de modelos pequeños.

El repositorio contiene únicamente los adaptadores LoRA sin fusionar en precisión FP32 de los pasos 130, 140 y 150, y referencia el modelo base oficial de Qwen sin subirlo. El checkpoint de referencia es el paso 150, evaluado sobre las particiones seen (140 tareas) y unseen (134 tareas) de ALFWorld con tres semillas de generación. Los resultados reportados son de éxito del 17,86 % en seen y 17,91 % en unseen, con desviaciones estándar de 0,0124 y 0,0197 respectivamente.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, sin model card extendida ni datos de benchmarks generales. Su interés reside en documentar una receta concreta de LoRA (rango 64, alpha 64, todas las proyecciones lineales, LR 1e-5) aplicada a un modelo de 1,7 mil millones de parámetros para tareas de razonamiento multi-paso en entornos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA sobre todas las proyecciones lineales |
| Parametros totales | 1,7 mil millones (modelo base Qwen/Qwen3-1.7B); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-1.7B soporta contexto nativo largo, pero la cifra exacta no se detalla en la model card) |
| Tipos de cuantizacion | no disponible (los adaptadores se publican en FP32 sin fusionar; el modelo base admite cuantizacion estandar de Qwen3, pero no se documenta aqui) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptadores LoRA sin fusionar en FP32 (safetensors, presumiblemente, aunque el formato exacto no se explicita); el modelo base se referencia, no se incluye |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 con 1,7 mil millones de parametros. La configuracion LoRA utiliza rango 64 y alpha 64 sobre todas las proyecciones lineales del modelo base, con una tasa de aprendizaje de 1e-5. El entrenamiento parte del paso 0 sin dependencia de un checkpoint previo (cp10), segun indica la model card. Se conservan adaptadores de los pasos 130, 140 y 150, siendo el 150 el checkpoint de referencia para evaluacion.

La evaluacion se realizo sobre ALFWorld con 140 tareas de la particion seen y 134 de la particion unseen, usando semillas de generacion 42, 43 y 44, temperatura 0,4, modo thinking, longitudes de prompt/respuesta de 2048/512 tokens, horizonte de 50 pasos, historial de 2 turnos y tensor parallelism 2. Los tests historicos emplearon un modelo fusionado en BF16; el archivo actual preserva el modelo base oficial mas el adaptador FP32 sin fusionar, y no afirma que esa representacion concreta se usara directamente en la evaluacion historica. El script `rebuild.py` permite verificar la representacion exacta sin fusionar, y los hashes de identidad estan en `configs/test_identity.json`.

## Capacidades

- Generacion de texto y razonamiento multi-paso en el dominio especifico de ALFWorld (planificacion de acciones en entornos domesticos simulados).
- Ejecucion de secuencias de acciones textuales (navegar, coger, colocar, examinar, abrir, etc.) condicionadas a instrucciones de alto nivel.
- Modo thinking: el entrenamiento y la evaluacion se realizaron con etiquetas think activadas, segun la model card.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: si, orientado especificamente a entornos agénticos tipo ALFWorld con horizonte de 50 pasos.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion en agentes embodied textuales: el adaptador sirve como punto de partida reproducible para estudiar como un modelo de 1,7B planifica y ejecuta acciones en ALFWorld, con receta LoRA documentada y checkpoints intermedios.
- Reproduccion de experimentos de fine-tuning: los pasos 130, 140 y 150 permiten analizar la evolucion del entrenamiento y comparar curvas de exito en seen y unseen.
- Baseline para comparativas de eficiencia: al ser un modelo pequeno con LoRA de rango 64 sobre todas las lineales, es util para medir el coste/beneficio de esta configuracion frente a otras (rango menor, solo atencion, etc.).
- Estudio de generalizacion seen vs unseen: la diferencia entre 17,86 % y 17,91 % de exito permite analizar el comportamiento del modelo ante tareas no vistas durante el entrenamiento.
- Verificacion de integridad de artefactos: el script `rebuild.py` y los hashes en `configs/test_identity.json` permiten auditar la correspondencia entre adaptadores sin fusionar y evaluaciones historicas.
- Docencia y formacion: ejemplo practico de como se documenta un checkpoint de investigacion con adaptadores LoRA, seeds, temperatura y horizonte de evaluacion explicitos.

## Benchmarks y rendimiento

| Benchmark | Particion | Resultado (media 3 semillas) | Desviacion estandar |
|---|---|---|---|
| ALFWorld success rate | valid_seen (140 tareas) | 0,1786 | 0,0124 |
| ALFWorld success rate | valid_unseen (134 tareas) | 0,1791 | 0,0197 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en BF16 requiere aproximadamente 3,4 GB solo para pesos; en FP16 similar. Con cuantizacion de 8 bits, en torno a 1,7-2 GB; en 4 bits, en torno a 1-1,5 GB. Los adaptadores LoRA anaden una cantidad marginal. Estas cifras son estimaciones a partir del tamano del modelo base, no datos publicados en la model card.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM puede ejecutar el modelo base en cuantizacion; para BF16 sin cuantizar se recomienda 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090). Para entrenamiento o evaluacion con tensor parallelism 2, como en la model card, se necesitan al menos dos GPUs (por ejemplo, 2x A100 o 2x H100 para el setup original, aunque no se especifica el hardware exacto).
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas en cuantizacion, y en 12-16 GB en BF16.
- Opciones de despliegue: vLLM, llama.cpp, Ollama (para el modelo base fusionado con el adaptador), TGI. El adaptador debe fusionarse previamente con el modelo base para su uso en la mayoria de estos entornos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld-qwen3-1.7b-lora64-alllinear-lr1e-5-cp150-20261130 | 1,7B (base) + LoRA | no disponible | ALFWorld | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | Proposito general | Apache-2.0 | Hugging Face |
| Otros adaptadores ALFWorld sobre modelos pequenos | no disponible | no disponible | ALFWorld | variable | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- El rendimiento en ALFWorld es bajo (en torno al 18 % de exito en ambas particiones), lo que limita su uso practico fuera de investigacion.
- No hay datos de sesgos, alucinacion ni comportamiento fuera del dominio ALFWorld; el adaptador esta especializado y no debe usarse como modelo de proposito general.
- La model card no documenta idiomas soportados, por lo que no se puede garantizar un comportamiento multilingue.
- El repositorio contiene adaptadores sin fusionar en FP32; para desplegar en la mayoria de frameworks es necesario fusionarlos con el modelo base oficial, lo que introduce un paso adicional y posibles discrepancias si no se sigue el script `rebuild.py`.
- La evaluacion historica se realizo con un modelo fusionado en BF16, mientras que el archivo actual preserva el adaptador FP32 sin fusionar; la model card advierte explicitamente que no se reclama que esa representacion se usara directamente en la evaluacion.
- Licencia Apache-2.0 permite uso comercial del adaptador y del modelo base, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- El checkpoint esta fechado en 2026-12-09, lo que sugiere que es un artefacto reciente y sin historial de uso.

## Enlaces

- Hugging Face: https://huggingface.co/RS-ALF-Model/alfworld-qwen3-1.7b-lora64-alllinear-lr1e-5-cp150-20261130
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
