# PotatoForge/minimax-h3-mini-loras-experiments

## Resumen

PotatoForge/minimax-h3-mini-loras-experiments es un repositorio de experimentos publicado por el usuario PotatoForge que recopila versiones de bajo rango (rank 1 y rank 4) de distintos LoRA de turbo/step-reduction para el modelo de generacion de video y audio MiniMax H3. Los LoRA originales proceden de cinco fuentes (lightx2v/Minimax-h3-Turbo, TaoLiveAIGC/TaoMate-H3-FL2VA, ZhengmingYu/DMAD, silveroxides/MiniMax-H3_tests y Pika-Labs/Pika-H3-Flex-Turbo-LoRA) y cada uno pesa entre 1 y 4 GB; las versiones reducidas ocupan entre 10 y 80 MB, con un total de repo de aproximadamente 0,7 GB repartido en 17 ficheros.

La tecnica aplicada es una truncacion SVD directa de los pesos LoRA originales, guardados en BF16, midiendo el porcentaje de actualizacion de pesos retenido (definido como `1 - |W_original - W_small|^2 / |W_original|^2` en norma de Frobenius). La relevancia practica es que permite ejecutar LoRA de aceleracion (4, 8 o 3 pasos) sobre MiniMax H3 con mucho menos espacio en disco y VRAM, especialmente en flujos ComfyUI.

Se trata de un repositorio de adaptadores experimentales, no de un modelo base: no define arquitectura, parametros ni contexto propios, y el autor indica explicitamente que la mayoria de ficheros no han sido renderizados ni validados visualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango, rank 1 y rank 4) sobre modelos MiniMax H3; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (adaptadores de 10 a 101 MB por fichero; modelo base no incluido) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos de LoRA); no se distribuyen cuantizaciones GGUF/INT |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiqueta de Hub: other) |
| Formato de pesos | BF16 en ficheros LoRA compatibles con ComfyUI (formato exacto de contenedor no disponible) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino adaptadores LoRA ya entrenados por terceros (lightx2v, TaoLiveAIGC, ZhengmingYu, silveroxides y Pika) que han sido reducidos de rango mediante truncacion SVD. Las variantes disponibles se agrupan en cinco familias: FL2V 4-step (v1.1 y v1.3), FL2V 8-step (v1.2), ref2v 8-step (v1.1), TaoMate FL2VA 3-step, DMAD 4-step y 8-step full-critic, Silver Dareties 4to8step y Pika H3 Flex Turbo 8-step HD FL2VA. Existen dos variantes de rank: `rank1` y `rank4`; cuando aparece el sufijo `per_qkv`, el rank 1 se aplica por separado a q, k y v dentro de la capa fusionada `qkv_proj` en lugar de una vez sobre la capa completa, lo que retiene mas pesos a cambio de unos 5 MB adicionales.

Los porcentajes de actualizacion de pesos retenidos oscilan entre el 77,4 % (FL2V 4-step v1.1 rank1 per_qkv) y el 99,7 % (FL2V 4-step v1.3 rank4). Los ficheros DMAD retienen menos (87,3 % a 90,6 % con rank 4 per_qkv) porque su actualizacion esta repartida en mas direcciones. Los ficheros de 8-step v1.2 y Silver Dareties contienen capas `adaln_proj` que una base pruned reemplaza; ComfyUI las omite y registra un mensaje por capa. El unico testeado visualmente es el FL2V v1.3 en rank 1 (10 y 15 MB), renderizado por un tercero a 1344x768, 124 fotogramas y 8 pasos con cuatro prompts y una semilla, sin mediciones de latencia.

## Capacidades

- Generacion de video con audio sincronizado (tarea FL2VA: first-last frame to video and audio) a traves de los adaptadores y del modelo base MiniMax H3.
- Aceleracion de inferencia: LoRA de 3, 4 y 8 pasos segun la familia (TaoMate 3-step, FL2V 4-step, DMAD 4/8-step, Pika Flex 8-step).
- Variante ref2v (reference to video) para tareas de video por referencia, que requiere una base MiniMax H3 ref2va distinta de la FL2VA.
- Integracion con ComfyUI: los ficheros DMAD y TaoMate estan en conversion/formato ComfyUI BF16.
- Compatibilidad con bases pruned (se omite automaticamente `adaln_proj`).
- Capacidades de texto, vision estatica, tool calling, razonamiento multi-paso o agentes: no disponibles/no aplicables, ya que se trata de LoRA de generacion de video y audio.

## Casos de uso

- ComfyUI en GPU de gama media: los LoRA de 4-step y 8-step permiten generar video MiniMax H3 en 4 a 8 pasos de muestreo sin necesidad de cargar adaptadores de 1 a 4 GB, gracias a ficheros de 10 a 80 MB que caben en VRAM de 12-16 GB junto al modelo base.
- Pipelines de generacion de video en lote: con el FL2V 4-step v1.3 rank1 per_qkv (15 MB, 97,5 % de actualizacion retenida) se puede desplegar un pipeline de 4 pasos con menor footprint en disco que el LoRA original de 4 GB.
- Creacion de clips cortos con audio sincronizado: usar FL2VA o Pika Flex 8-step HD para generar video con pista de audio asociada en 8 pasos y CFG 1 (euler, simple, video shift 6, audio shift 3, strength 1.0 segun la configuracion de Pika).
- Experimentos de reduccion de rango: el repositorio sirve como referencia tecnica para evaluar SVD truncation sobre LoRA de difusion de video y su impacto en la calidad percibida.
- Investigacion de merges DARE (Silver Dareties 4to8step): permite reproducir el efecto de un merge de 4 LoRA comprimido a un fichero de 25-101 MB.
- Prototipado de video por referencia (ref2v): sobre una base MiniMax H3 ref2va, aplicar el LoRA ref2v 8-step v1.1 de 15 o 39 MB para experimentar con generacion condicionada por referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u equivalentes) en la informacion disponible. La unica evaluacion reportada es cualitativa: el fichero FL2V 4-step v1.3 rank1 (10 y 15 MB) se comparo contra el LoRA original a 1344x768, 124 fotogramas, 8 pasos, con 1 semilla y 4 prompts; segun el autor, la calidad visual y las mediciones de audio permanecieron cercanas al LoRA completo y la variante `per_qkv` fue habitualmente mas cercana en audio. Se trata de una prueba muy limitada (una semilla, sin revision auditiva de las palabras habladas y sin tiempos de generacion registrados). El resto de ficheros no ha sido renderizado.

## Requisitos de hardware

- VRAM para los LoRA reducidos: 10 a 101 MB por fichero, negligible respecto al modelo base; el peso dominante es la base MiniMax H3 (VRAM de la base no disponible en el repositorio).
- El LoRA original de referencia pesa 1-4 GB por adaptador, frente a los 10-80 MB de estas versiones, lo que reduce el pico de VRAM en carga de adaptadores.
- GPU recomendadas: no disponibles; por la naturaleza de MiniMax H3 (video + audio, 768p/1344x768, 124 fotogramas) se espera un entorno de investigacion con GPU de 16-24 GB o superior, pero el repositorio no documenta configuracion de hardware.
- Cabe en GPU consumer: si suelen poder cargar adaptadores de 10-101 MB en cualquier GPU de 8-12 GB; el modelo base lo condiciona, pero no hay datos publicados.
- Opciones de despliegue: ComfyUI (soporte explicito en los ficheros convertidos a formato ComfyUI y en las notas sobre `adaln_proj`), con base MiniMax H3 FL2VA o ref2va; vLLM, llama.cpp, Ollama o TGI no son aplicables a un modelo de difusion de video.
- Latencia y throughput: no disponibles (el autor no registro tiempos de generacion).
- Ajustes de muestreo reportados: DMAD con sampler lcm, scheduler simple, video shift 12, audio shift 2, strength 1.0, CFG 1.0; Pika con 8 pasos, CFG 1, `euler`, `simple`, video shift 6, audio shift 3, strength 1.0.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del fichero | Licencia | Estado |
|---|---|---|---|---|
| lightx2v/Minimax-h3-Turbo (original) | LoRA turbo FL2V 4-step u 8-step | 1-4 GB por LoRA | MiniMax H3 community | Publicado por lightx2v |
| TaoLiveAIGC/TaoMate-H3-FL2VA | LoRA FL2VA 3-step | ~1-4 GB (original) | MiniMax H3 community | Publicado por TaoLiveAIGC |
| ZhengmingYu/DMAD (4-step y 8-step full-critic, ComfyUI) | LoRA critic | ~1-4 GB (original) | MiniMax H3 community | Publicado por ZhengmingYu |
| silveroxides/MiniMax-H3_tests (Dareties 4to8step) | Merge DARE de 4 LoRA | ~1-4 GB (original) | MiniMax H3 community | Publicado por silveroxides |
| Pika-Labs/Pika-H3-Flex-Turbo-LoRA | LoRA 8-step HD FL2VA | ~1-4 GB (original) | no disponible | Publicado por Pika Labs |
| **Este repo** (versiones reducidas de los cinco anteriores) | Rank 1 / rank 4, BF16 | 10-101 MB por fichero | MiniMax H3 community | No testeado salvo FL2V v1.3 rank1 |

En todos los casos la diferencia clave es el tamano (aproximadamente 50x menor en los ficheros mas comprimidos), a costa de retener entre 77 y 99,7 % de la actualizacion de pesos original segun fichero.

## Limitaciones y advertencias

- El autor las califica de "experimentales, apenas testeadas": 16 de 17 ficheros no han sido renderizados.
- La retencion del 100 % de la actualizacion de pesos no garantiza calidad visual: el autor recalca que el porcentaje describe los pesos, no como se ve el video.
- FL2V 4-step v1.1 comprime mucho peor (77,4 % rank1 per_qkv, 85,8 % rank4) y su similitud visual con el original esta sin comprobar; el autor recomienda empezar por rank 4.
- Los ficheros DMAD retienen menos actualizacion (87-91 %) y su efecto en video tampoco esta probado.
- Los ficheros con `adaln_proj` requeriran una base que no sea pruned; con una base pruned esas capas se omitiran y ComfyUI emitira un aviso por capa.
- La licencia `minimax-h3-community-license-agreement` puede imponer restricciones adicionales al uso comercial; hay que consultar el archivo LICENSE del repositorio antes de produccion.
- Los LoRA ref2v no funcionan sobre bases FL2VA: requieren una base MiniMax H3 ref2va.
- La unica prueba reportada se hizo con una sola semilla, 4 prompts, sin escucha de las palabras generadas y sin tiempos de generacion.
- Sesgos y alucinaciones del modelo base no estan documentados en el repositorio; por la naturaleza generativa de video y audio, cabe esperar artefactos propios del modelo de difusion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PotatoForge/minimax-h3-mini-loras-experiments
- LoRA original FL2V turbo (lightx2v): https://huggingface.co/lightx2v/Minimax-h3-Turbo
- LoRA original TaoMate FL2VA 3-step (TaoLiveAIGC): https://huggingface.co/TaoLiveAIGC/TaoMate-H3-FL2VA
- LoRA original DMAD (ZhengmingYu): https://huggingface.co/ZhengmingYu/DMAD
- Pruebas y merge DARE (silveroxides): https://huggingface.co/silveroxides/MiniMax-H3_tests
- LoRA original Pika Flex Turbo 8-step HD: https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA
- Muestra de video generado (rank1 per_qkv, 864x480, 4 pasos): samples/rank1_per_qkv_864x480_4step.mp4 (relativo al repo)
- Licenza: LICENSE (archivo del repositorio)
