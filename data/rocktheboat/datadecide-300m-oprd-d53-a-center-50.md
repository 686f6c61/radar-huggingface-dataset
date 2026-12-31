# RockTheBoat/DataDecide-300M-OPRD-D53-A-center-50

## Resumen

DataDecide-300M-OPRD-D53-A-center-50 es un punto de control experimental publicado por el usuario RockTheBoat, derivado del modelo base allenai/DataDecide-dolma1_7-300M de AI2. Se trata de un experimento de destilacion de conocimiento (knowledge distillation) con la tecnica OPRD, ejecutado como ablacion sobre el punto de control step42500-seed-default y usando como profesor el modelo step45787-seed-default.

El modelo tiene 371.491.840 parametros en pesos completos y un repositorio de 0,7 GB en formato safetensors, con pesos convertidos a la arquitectura Llama. El entrenamiento se realizo con batch 64 y un pico de learning rate de 2e-05, y la model card reporta una NLL final en el conjunto retenido de Dolma de 2,3581614, frente a 2,3606719 del modelo de partida, lo que supone una mejora marginal de 0,00251 en esa metrica.

Su relevancia es acotada: no es un modelo de produccion sino una pieza de investigacion para estudiar el efecto de la destilacion OPRD en modelos pequenos de ~300M de parametros. No hay informacion publicada sobre licencia, idiomas, contexto ni benchmarks, por lo que cualquier evaluacion practica exige consultar el repositorio de codigo de entrenamiento enlazado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 0,7 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Llama, segun la model card, aunque el modelo de partida (allenai/DataDecide-dolma1_7-300M) pertenece a la familia DataDecide de AI2, por lo que el punto de control ha sido convertido al esquema de pesos Llama. No se detalla el numero de capas, dimensiones de atencion ni mecanismos de atencion especificos mas alla de esa conversion.

El entrenamiento corresponde a una ablacion etiquetada como d53_ablation_center, lanzada desde el punto de control step42500-seed-default con el modelo step45787-seed-default como profesor. Se aplico destilacion de conocimiento con la tecnica OPRD, con batch de 64 y pico de learning rate de 2e-05. La model card no indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El resultado reportado es una NLL de 2,3581614 en el conjunto retenido de Dolma, frente a 2,3606719 del modelo inicial.

## Capacidades

- Generacion de texto en el marco de un modelo base: no tiene fine-tuning instructivo ni de chat documentado, por lo que no se espera seguimiento fiable de instrucciones.
- El entrenamiento es de imitacion de distribucion (destilacion), de modo que el modelo reproduce sesgos y estilo del profesor step45787-seed-default.
- No hay evidencia publicada de tool calling, function calling ni uso como agente.
- No hay evidencia publicada de capacidades de codigo, matematicas o vision.
- No hay informacion sobre capacidades multilingues; los idiomas no estan declarados.
- No hay modo de razonamiento explicito, voz, audio ni multimodalidad documentados.
- Ventana de contexto: no disponible en la informacion proporcionada.

## Casos de uso

- Estudio de ablaciones de destilacion: el modelo sirve como punto de comparacion frente al step42500-seed-default para medir el impacto de OPRD en NLL de Dolma.
- Reproduccion de experimentos academicos: con el codigo enlazado en oprd-link/olmicro se puede reentrenar la configuracion batch 64 y LR 2e-05 y verificar la mejora reportada de 0,00251 en NLL.
- Investigacion de proxy models: por su tamano de ~371M parametros, encaja como proxy economico para estudiar tecnicas de destilacion antes de escalarlas a modelos mayores.
- Pruebas de pipelines de evaluacion de model cards: util para validar utilidades de evaluacion de NLL sobre subsets de Dolma con pesos en safetensors.
- Analisis de la influencia del profesor: permite tratar el efecto de usar step45787-seed-default como profesor en lugar de otro punto de control de la misma familia DataDecide.
- Experimentos de conversion de arquitectura: sirve como caso de prueba de la conversion de pesos de la familia DataDecide al formato Llama y de su carga posterior en frameworks de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

La unica metrica publicada es la NLL en el conjunto retenido de Dolma:

| Metrica | DataDecide-300M-OPRD-D53-A-center-50 | Modelo de partida (step42500-seed-default) |
|---|---|---|
| Held-out Dolma NLL | 2,3581614 | 2,3606719 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,75-1 GB para 371M parametros, mas memoria de activaciones y cache KV.
- VRAM estimada con cuantizacion 8 bits: aproximadamente 0,4-0,6 GB; en 4 bits, alrededor de 0,25-0,4 GB (estimacion por tamano, no publicada por el autor).
- Cabe con holgura en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y tarjetas similares; tambien deberia caber en CPU con llama.cpp si se convierte a GGUF (conversion no publicada).
- GPU de datacenter recomendadas para lotes large: A100, H100, L40S.
- Opciones de despliegue: al estar en safetensors y con arquitectura Llama, deberia ser cargable en transformers, vLLM y TGI; no hay confirmacion publicada de compatibilidad con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D53-A-center-50 | 371.491.840 | no disponible | NLL Dolma 2,3581614 | no disponible | safetensors en Hub |
| allenai/DataDecide-dolma1_7-300M | ~300M (segun nombre) | no disponible | no disponible en esta ficha | no disponible | safetensors en Hub |
| Punto de partida del run (step42500-seed-default) | no disponible | no disponible | NLL Dolma 2,3606719 | no disponible | no disponible |
| Profesor (step45787-seed-default) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental de investigacion: el propio autor lo etiqueta como experimental; no hay validacion en tareas aguas abajo.
- No es un modelo instructivo: no dispone de plantilla de chat ni fine-tuning de instrucciones documentado.
- No se declara licencia, lo que impide asumir permiso de uso comercial o distribucion derivada.
- No hay informacion sobre idiomas soportados; el dataset Dolma es mayoritariamente multilingue pero la cobertura efectiva del modelo no esta medida.
- Riesgo de alucinacion y sesgos: heredados del modelo base allenai/DataDecide-dolma1_7-300M y del profesor; no se han auditado.
- La mejora reportada es muy pequena (0,00251 de reduccion en NLL), por lo que su significancia practica no esta establecida en la informacion disponible.
- No hay datos de longitud de contexto, lo que impide planificar escenarios de contexto largo.
- Descargas y likes en el Hub: 0, sin comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D53-A-center-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
