# RockTheBoat/DataDecide-300M-OPRD-D50-v04-cov-200

## Resumen

DataDecide-300M-OPRD-D50-v04-cov-200 es un checkpoint experimental de 371.491.840 parametros derivado de allenai/DataDecide-dolma1_7-300M, entrenado mediante un proceso de destilacion de conocimiento (OPRD) y publicado por el usuario RockTheBoat. No es un modelo de produccion: se trata de un punto intermedio de una campana de investigacion sobre destilacion, correspondiente al paso 200 de un ajuste con batch 64 y LR pico de 2e-05.

El modelo parte del paso 42500 (semilla por defecto) y utiliza como profesor el paso 45787 de la misma semilla. Los pesos se han convertido a la arquitectura Llama para facilitar su carga con las herramientas habituales (transformers, vLLM, llama.cpp). La metrica reportada por el autor es la NLL en el conjunto de validacion Dolma: 2.3599007 frente a 2.3606719 del modelo de partida, una mejora marginal de aproximadamente 0.00077 nats.

Su relevancia actual es metodologica mas que practica: sirve para reproducir y auditar experimentos de destilacion sobre la familia DataDecide, un banco de modelos de distintos tamanos pensado para estudiar el efecto de los datos de entrenamiento en escalas controladas. Al ser un modelo de 300M con licencia no declarada y sin benchmarks publicados, su uso se restringe a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a arquitectura Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizables a posteriori via GGUF/llama.cpp) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia DataDecide de Allen Institute for AI, de escala 300M (371.491.840 parametros en los pesos del Hub), con los pesos convertidos al esquema de arquitectura Llama. El entrenamiento correspondiente a este checkpoint es una fase de destilacion de conocimiento basada en OPRD, ejecutada desde el paso 42500 (semilla por defecto) y usando como profesor el paso 45787 de la misma semilla. Los hiperparametros documentados son batch 64, LR pico 2e-05 y 200 pasos de ajuste, bajo el identificador interno `datadecide_white_v04-cov_head_norm`.

El resultado reportado en la model card es una NLL de validacion Dolma de 2.3599007 frente a 2.3606719 del modelo inicial, es decir, una ganancia de 0.00077 nats tras 200 pasos. No se documentan detalles sobre el dataset de destilacion, la composicion de tokens, la funcion de perdida exacta de OPRD ni si hubo fases de RLHF o DPO; al tratarse de un modelo base experimental, no se espera ningun ajuste de alineamiento.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo base de 300M en ingles, sin ajuste instructivo declarado.
- Modelado de lenguaje y calculo de perplejidad/NLL sobre corpus tipo Dolma.
- Capacidad de investigacion en destilacion: permite comparar la curva de aprendizaje del estudiante frente al profesor.
- Soporte de tool calling: no disponible (no hay evidencia de ajuste para function calling).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo think): no disponibles; el modelo es solo texto.

## Casos de uso

- Reproduccion de experimentos de destilacion: cargar el checkpoint en transformers y comparar la NLL en validacion Dolma frente al modelo base `allenai/DataDecide-dolma1_7-300M` para verificar la mejora de 0.00077 nats reportada por el autor.
- Estudio de la dinamica de la destilacion con profesor fijo: usar el paso 45787 de la misma semilla como referencia para analizar como evoluciona el estudiante en los primeros 200 pasos con LR 2e-05.
- Linea base en benchmarks de escalado: emplear este 300M destilado como punto de comparacion en estudios DataDecide que evaluan el efecto del corpus de entrenamiento a escala pequena.
- Pruebas de conversion de arquitectura: verificar que la conversion a formato Llama produce salidas equivalentes al modelo original y sirve para flujos con llama.cpp o vLLM.
- Analisis de sensibilidad a hiperparametros: variar batch, LR y pasos desde este checkpoint para estudiar que configuraciones mejoran la NLL de validacion.
- Experimentos de cuantizacion a baja precision: al ser un modelo de 0.7 GB en safetensors, permite estudiar la degradacion de perplejidad al cuantizar a 4 u 8 bits en entornos de investigacion academicos.
- Docencia y demostracion de pipelines de destilacion: ilustrar el ciclo completo teacher-student con un modelo lo bastante pequeno para entrenar en una unica GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica documentada es la NLL de validacion Dolma:

| Metrica | Modelo inicial (paso 42500) | Checkpoint publicado (paso 200 de OPRD) | Diferencia |
|---|---|---|---|
| NLL en validacion Dolma | 2.3606719 | 2.3599007 | -0.0007712 |

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 0.75 GB para los pesos, mas activaciones y KV cache (en torno a 1-1.5 GB totales segun longitud de secuencia).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0.4 GB; en 4 bits, alrededor de 0.25 GB.
- GPU recomendadas: cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs de 8 GB o menos; tambien es ejecutable en CPU.
- Opciones de despliegue: transformers (carga directa en safetensors), llama.cpp/GGUF tras conversion, vLLM y TGI para servir en produccion experimental.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D50-v04-cov-200 | 371.491.840 | no disponible | NLL Dolma 2.3599007 | no disponible | Hugging Face (0 descargas) |
| allenai/DataDecide-dolma1_7-300M | ~300M (no verificado) | no disponible | NLL Dolma 2.3606719 en el paso de partida | no disponible en la informacion | Hugging Face |
| Modelos DataDecide de 300M no destilados | ~300M | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas fuera de la familia DataDecide.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion (200 pasos de destilacion), no un modelo listo para produccion.
- No tiene ajuste instructivo ni de alineamiento; no es fiable como asistente conversacional sin un fine-tuning posterior.
- Riesgo de alucinacion alto en generacion abierta, propio de un modelo base de 300M.
- La mejora reportada es muy pequena (0.00077 nats en NLL) y no se ha validado en benchmarks estandar, por lo que su superioridad practica sobre el modelo base no esta demostrada.
- Licencia no declarada: antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base `allenai/DataDecide-dolma1_7-300M` y del repositorio de codigo asociado.
- Idiomas y longitud de contexto no documentados; no asumir capacidades multilingues.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin validacion de la comunidad.
- La metrica de evaluacion se limita a NLL en Dolma; no hay datos de robustez, sesgos ni seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D50-v04-cov-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/5ed524e/olmicro
