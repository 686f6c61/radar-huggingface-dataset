# quantumaikr/Dory-2.0-4B-Hexa-BlockDraft

## Resumen

Dory-2.0-4B-Hexa-BlockDraft es un paquete de despliegue publicado por quantumaikr que combina el modelo NVIDIA Nemotron-Labs Dory 2.0 4B (en cuantizacion NVFP4) con una red drafter de 81,8 millones de parametros para decodificacion especulativa en el motor Hexa. El modelo objetivo no se ha modificado: el drafter propone hasta seis tokens por pasada y el modelo base verifica cada propuesta, de modo que la salida es identica y solo cambia la velocidad de generacion. Es un proyecto de la comunidad y no una distribucion oficial de NVIDIA.

La relevancia practica reside en el rendimiento medido: en una RTX 5070 Ti a 300 W, el paquete pasa de 215 a 287 tokens por segundo en un conjunto de seis preguntas cortas y reduce el tiempo de ejecucion un 1,36x-1,37x en un conjunto de 206 tareas, manteniendo identicas las 206 respuestas. El objetivo declarado es servir modelos de 4B en GPU de consumo (16 GB) con contexto de 65.536 tokens, que ocupa unos 5,1 GiB.

Su principal restriccion es el ecosistema: los ficheros solo funcionan en Hexa (no en transformers, vLLM ni llama.cpp) y requieren una GPU NVIDIA Blackwell de la serie RTX 50 y una compilacion de Hexa posterior al 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo objetivo transformer de 4B en NVFP4 (Dory 2.0 4B) mas drafter especulativo de 4 capas de atencion; empaquetado en formato propietario `.basalt` para Hexa |
| Parametros totales | 4B (modelo objetivo) + 81,8 M (drafter) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion `--max-context 65536`; el drafter consume las ultimas 1.024 filas del objetivo) |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits de NVIDIA) |
| Idiomas soportados | en (ingles); el autor advierte de que las respuestas en coreano pueden mezclar alfabetos y resultar poco naturales |
| Licencia | OpenMDW-1.1 (`license: other`, igual que el modelo original; ver NOTICE) |
| Formato de pesos | `.basalt` (3,5 GB, paquete completo) y directorio `drafter/` (365 MB, safetensors en el repo); no compatible con safetensors estandar, GGUF ni otros formatos de inferencia |

## Arquitectura y entrenamiento

El modelo objetivo es NVIDIA Nemotron-Labs Dory 2.0 4B en cuantizacion NVFP4, tomado tal cual de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4` sin cambios en pesos ni en comportamiento. Sobre el se anade un drafter de 81,8 millones de parametros con cuatro capas de atencion que operan sobre las ultimas 1.024 filas del target y un paso pequeño de cada token borrador al siguiente, capaz de proponer hasta seis tokens en una sola pasada. El modelo base valida todas las propuestas, por lo que la decodificacion especulativa afecta unicamente al throughput.

El drafter se entreno para reproducir la propia distribucion de next-token del objetivo sobre 16.885 respuestas (unos 20 millones de tokens) generadas por Dory 2.0 4B. Las preguntas provienen de Llama-Nemotron-Post-Training-Dataset (CC BY 4.0), OpenThoughts3-1.2M (Apache 2.0) y KoAlpaca-v1.1a (sin licencia declarada en su ficha; solo se usaron las preguntas, aproximadamente una quinta parte de las respuestas, y ningun texto de ese dataset esta en el repositorio). No se documenta en la informacion disponible el entrenamiento del modelo base.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento configurable mediante `--reasoning-effort` (los benchmarks usan `low`).
- Decodificacion especulativa integrada: hasta seis tokens borrador por pasada, usada automaticamente por el motor Hexa.
- Contexto largo: ventana configurable de hasta 65.536 tokens.
- Verificabilidad de la salida: al ser especulativa con validacion del objetivo, las respuestas son identicas con y sin drafter (comprobado en 206 tareas a temperatura 0 y 0,3 con la misma semilla).
- Filtro de alfabeto opcional `--script-filter only-ko` para respuestas en coreano, orientado a evitar mezcla de escrituras.
- Razonamiento, herramientas, SQL, correccion de errores, extraccion y documentos largos: presentes en los conjuntos de evaluacion internos citados (conjuntos pequenos, no publicados).
- No se documentan capacidades de vision, audio, tool calling estructurado ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Servicio local de chat en ingles sobre GPU de consumo: el paquete completo ocupa unos 5,1 GiB a 65.536 tokens y funciona en una tarjeta de 16 GB, lo que permite levantar un servidor HTTP local con `bin/basalt serve` en un equipo de escritorio con RTX 50.
- Razonamiento de baja latencia en produccion: con `--reasoning-effort low` y decodificacion especulativa se obtienen 287 tok/s frente a 215 tok/s sin el drafter, adecuado para respuestas cortas interactivas.
- Procesado de documentos largos: los 65.536 tokens de contexto permiten resumir o extraer informacion de informes extensos sin troceado, y las tareas de "long documents" aparecen en los conjuntos de evaluacion del autor.
- Generacion y reparacion de codigo: los resultados de HumanEval (62 de 64 desde la tarea 100 a la 163 con temperatura 0,3, identico con y sin drafter) y la inclusion de tareas de "bug fixes" indican uso viable como asistente de codigo sin degradacion por especulacion.
- Generacion de consultas SQL y extraccion estructurada: el autor incluye tareas de SQL, extraccion y herramientas en su evaluacion de 206 tareas, donde la especulacion reduce el tiempo 1,36x-1,37x sin cambiar las respuestas.
- Evaluacion comparativa de tecnicas de inferencia: los scripts de Hexa (`tools/convert/dory2_draft_attach.py`) permiten anadir o quitar el drafter de un paquete `.basalt` propio, util para medir el impacto de la decodificacion especulativa con un control reproducible.
- Prototipado alineado con pipelines NVIDIA: al estar basado en un modelo NVFP4 de NVIDIA, sirve para experimentar con cuantizacion de 4 bits y contexto de 65.536 en Blackwell antes de llevar la carga a infraestructura mayor.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5070 Ti a 300 W, dos bucles, `--reasoning-effort low`, una peticion simultanea, frente a la decodificacion de Hexa sin esta red:

| Prueba | Sin drafter | Con drafter |
|---|---:|---:|
| Seis preguntas cortas, temperatura 0 | 215 tok/s | 287 tok/s |
| 206 tareas, temperatura 0 | 185 aciertos | 185 aciertos, 1,36x menos tiempo |
| 206 tareas, temperatura 0,3, misma semilla | 184 aciertos | 184 aciertos, 1,37x menos tiempo |
| HumanEval 100 a 163, temperatura 0,3 | 62 de 64 | 62 de 64 |

Todas las respuestas de las 206 tareas fueron textualmente identicas con y sin drafter en ambas temperaturas. Los conjuntos de 206 tareas son propios del autor (herramientas, SQL, correccion de errores, extraccion, razonamiento y documentos largos) y comparan dos formas de ejecutar un mismo modelo, no modelos entre si. Humano: no se publican MMLU, GSM8K ni otros benchmarks estandar del modelo base en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria (serie RTX 50); el autor solo lo probo en una tarjeta de 16 GB.
- VRAM estimada: unos 5,1 GiB de estado de tarjeta con contexto de 65.536 tokens; el repositorio pesa 3,9 GB (paquete `.basalt` de 3,5 GB + 365 MB del drafter).
- GPU recomendada segun el autor: RTX 5070 Ti (medicion de referencia a 300 W); compatible con cualquier RTX 50 de >= 16 GB. No hay datos para A100, H100 ni RTX 4090, que ademas no son Blackwell.
- Despliegue: exclusivamente mediante el motor Hexa (`bin/basalt serve`), compilacion de main posterior al 27 de diciembre de 2026 (PR 32). No funciona en transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 215 -> 287 tok/s en preguntas cortas a temperatura 0; 1,36x-1,37x menos tiempo total en 206 tareas, con una unica peticion en curso.

## Comparativa con modelos similares

| Modelo / variante | Parametros | Contexto | Especulacion | Licencia | Disponible en |
|---|---|---:|---|---|---|
| Dory-2.0-4B-Hexa-BlockDraft | 4B + 81,8 M drafter | 65.536 | Si, hasta 6 tokens/pasada | OpenMDW-1.1 | Solo Hexa (GPU RTX 50) |
| Dory-2.0-4B sin drafter (Hexa) | 4B | 65.536 | Decodificacion propia de Hexa | OpenMDW-1.1 | Solo Hexa |
| `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4` | 4B | no disponible | no disponible | OpenMDW-1.1 | Ecosistema NVIDIA / NVFP4 |
| Otros modelos de 4B con drafter (EAGLE, Medusa y similares) | ~4B | variable | Si | variable | vLLM, llama.cpp |

No se dispone de resultados comparativos del modelo base frente a otros modelos de 4B en la informacion disponible; las unicas metricas publicadas confrontan el mismo modelo con y sin drafter.

## Limitaciones y advertencias

- Dependencia fuerte de un solo motor: los pesos `.basalt` no se pueden cargar en transformers, vLLM ni llama.cpp, y el script `tools/convert/dory2_draft_attach.py` es exclusivo de Hexa.
- Requiere GPU NVIDIA Blackwell (RTX 50) y una version concreta de Hexa (main posterior al 27 de diciembre de 2026, PR 32); las RTX 4090 y las GPU de datacenter A100/H100 no estan soportadas segun la documentacion del autor.
- Modelo base no oficial: es un empaquetado de la comunidad sobre un checkpoint de NVIDIA, sin soporte ni garantia de NVIDIA; revisar `NOTICE` y la ficha original de NVIDIA para datos, seguridad y limites.
- Idioma: solo se declara ingles. El autor advierte de que las respuestas en coreano pueden contener otros alfabetos y redaccion poco natural, y recomienda `--script-filter only-ko` para ese caso.
- Datos de entrenamiento con licencia incierta: una quinta parte de las respuestas del drafter partio de preguntas de KoAlpaca-v1.1a, cuyo dataset card no declara licencia; aunque solo se usaron preguntas, conviene evaluar este punto en un uso comercial.
- Riesgo de alucinacion del modelo base no cuantificado en la informacion disponible; el drafter no altera las respuestas, pero tampoco las mejora.
- Metricas limitadas: los 206 conjuntos de tareas son propios del autor, no publicos, y no constituyen una comparacion entre modelos; un unico usuario simultaneo y una sola GPU.
- Uso comercial: permitido bajo OpenMDW-1.1 segun la ficha, con las condiciones de la licencia y del modelo base; no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantumaikr/Dory-2.0-4B-Hexa-BlockDraft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Motor Hexa: https://github.com/ailab-kr/hexa
- Pull request 32 de Hexa: https://github.com/ailab-kr/hexa/pull/32
- Dataset Llama-Nemotron-Post-Training-Dataset: https://huggingface.co/datasets/nvidia/Llama-Nemotron-Post-Training-Dataset
- Dataset OpenThoughts3-1.2M: https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M
- Dataset KoAlpaca-v1.1a: https://huggingface.co/datasets/beomi/KoAlpaca-v1.1a
