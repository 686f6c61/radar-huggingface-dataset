# Xylolabs/kanana-2-o-1.3b-QC

## Resumen

kanana-2-o-1.3b-QC es una distribucion cuantizada del modelo multimodal kakaocorp/kanana-2-o-1.3b, publicada por Xylolabs, que empaqueta el modelo base en binarios de contexto QNN para ejecutarse sobre la NPU Hexagon de Qualcomm. El paquete incluye tres componentes separados: un text decoder en W4A16 con KV en UINT8 y longitud de contexto de 1024, una torre de vision de 384x384 en W8A16 y una torre de audio en W8A16. El modelo base es un modelo omni (texto, imagen y audio) de 1,3 mil millones de parametros con soporte de coreano e ingles.

La relevancia de esta ficha es practica: no es un modelo nuevo, sino una ruta de despliegue en hardware movil y de borde con aceleracion NPU, orientada a dispositivos Qualcomm como la plataforma QCS6490 DragonWing (Hexagon HTP v68). Para desarrolladores que necesitan inferencia local de bajo consumo en coreano e ingles con entrada de imagen y audio, el paquete ofrece artefactos listos para `onnxruntime-qnn` con mediciones de latencia y paridad numerica frente al modelo original.

El repositorio ocupa 1,9 GB y se distribuye bajo la Kanana Open License Agreement del modelo base, por lo que las condiciones de uso comercial dependen de esa licencia y no de una licencia permisiva estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (modelo multimodal omni con text decoder, vision tower y audio tower; el paquete usa ONNX Runtime con backend QNN) |
| Parametros totales | 1,3 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en el text decoder) |
| Tipos de cuantizacion | W4A16 para el text decoder con KV en UINT8; W8A16 para las torres de vision y audio |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement, heredada de kakaocorp/kanana-2-o-1.3b) |
| Formato de pesos | binarios de contexto QNN (Qualcomm Hexagon NPU) para onnxruntime-qnn; no se distribuyen safetensors ni GGUF en este repo |
| Tamano del repo | 1,9 GB |
| Resolucion de vision | 384x384 |
| Backend de ejecucion | onnxruntime + onnxruntime-qnn |
| Modelo base | kakaocorp/kanana-2-o-1.3b (commit 5112669c1f03) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si se documenta es la arquitectura de despliegue: el modelo se divide en tres subgrafos ONNX compilados como binarios de contexto QNN, uno por modalidad. El text decoder opera en W4A16 con cache KV cuantizada a UINT8 y una ventana fija de 1024 tokens; las torres de vision y audio se mantienen en W8A16, lo que preserva mayor precision en los encoders perceptivos donde la cuantizacion agresiva suele degradar mas la calidad.

La innovacion tecnica del paquete es la especializacion para la NPU Hexagon: los binarios estan compilados para el HTP v68 en modo `burst`, con el objetivo de maximizar el rendimiento en el acelerador neural en lugar de ejecutar en CPU o GPU. El repositorio incluye un script de inferencia (`run_kanana_omni.py`) que orquesta la carga de los tres componentes y la generacion, y el modelo base dispone de codigo personalizado (`custom_code`) en su definicion original.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagen: el pipeline declarado es `image-text-to-text`, con torre de vision a 384x384.
- Comprension de audio: el paquete incluye una torre de audio W8A16, por lo que el modelo base es omni (texto, imagen y audio).
- Razonamiento multimodal de un solo turno o multi-turno dentro de la ventana de 1024 tokens.
- Ejecucion en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`, sin necesidad de GPU dedicada.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.
- No se documenta capacidad de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistentes de voz o audio en dispositivos de borde: la torre de audio W8A16 (121,8 MB, 63,9 ms en QCS6490) permite transcribir o interpretar audio localmente y pasar el resultado al text decoder sin salir del dispositivo, util en entornos sin conectividad o con requisitos de privacidad.
- Descripcion de imagenes en aplicaciones moviles: con el pipeline image-text-to-text y la torre de vision a 384x384 (129,2 MB, 748,3 ms), el modelo puede generar descripciones o respuestas sobre fotos capturadas por la camara del dispositivo, por ejemplo para accesibilidad o etiquetado rapido.
- Asistente conversacional coreano-ingles en hardware embebido: la ventana de 1024 tokens es suficiente para dialogos cortos de atencion al cliente o comandos por voz en coreano e ingles, con la ventaja de ejecutarse en NPU de bajo consumo.
- Clasificacion y extraccion de informacion sobre documentos escaneados: la combinacion de vision y texto permite leer una imagen de un formulario o recibo y devolver campos estructurados en texto, dentro de los 1024 tokens de contexto.
- Automatizacion de terminales industriales o IoT con Qualcomm: el paquete QNN encaja en equipos con SoC QCS6490 o similares, donde no hay GPU pero si NPU Hexagon, para tareas de inspeccion visual o resumen de lecturas de sensores.
- Prototipado de pipelines multimodales en local: el script `run_kanana_omni.py` y las dependencias minimas (`onnxruntime`, `onnxruntime-qnn`, `tokenizers`, `pillow`, `soundfile`) permiten validar un flujo imagen/audio-texto en un portatil o placa de desarrollo antes de portarlo a produccion.
- Evaluacion de cuantizacion para investigacion: los datos de paridad (coseno 0,9860 en vision, 0,9907 en audio, paridad exacta KO/EN en texto) sirven como referencia para estudiar el impacto de W4A16 y W8A16 en modelos omni pequenos.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | Paridad |
|---|---|---|---|---|---|
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 740 MB (AR=1) | pp128 130,54 / tg32 6,95 | exacta KO/EN |
| Vision tower | QCS6490 DragonWing | W8A16 | 129,2 MB | 748,3 ms | 0,9860 cos |
| Audio tower | QCS6490 DragonWing | W8A16 | 121,8 MB | 63,9 ms | 0,9907 cos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden rendimiento y fidelidad numerica de la cuantizacion, no calidad de tarea.

## Requisitos de hardware

- VRAM/RAM: el text decoder ocupa 740 MB, la torre de vision 129,2 MB y la torre de audio 121,8 MB; el repo completo son 1,9 GB. No se indica huella de memoria en ejecucion mas alla del tamano de los binarios.
- GPU recomendadas: no aplica; el paquete esta compilado para NPU Qualcomm Hexagon (HTP v68). No se documenta ejecucion en GPU NVIDIA o AMD.
- Compatibilidad consumer: no esta pensado para GPU de consumo; el objetivo son SoC Qualcomm con Hexagon, como QCS6490 DragonWing.
- Opciones de despliegue: `onnxruntime` con el proveedor `onnxruntime-qnn`; el script incluido `run_kanana_omni.py` gestiona la inferencia. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos binarios.
- Latencia y throughput: en QCS6490, pp128 de 130,54 y tg32 de 6,95 para el text decoder (unidades segun la model card, sin aclarar si son tokens/s o tiempo); vision 748,3 ms; audio 63,9 ms.
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `pillow`, `soundfile`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Formato / backend | Licencia |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-QC (este) | 1,3B | 1024 | texto, imagen, audio | QNN / onnxruntime-qnn (NPU Hexagon) | kanana-open-license |
| kakaocorp/kanana-2-o-1.3b (base) | 1,3B | no disponible en la informacion | texto, imagen, audio | pesos originales (custom_code) | kanana-open-license |
| Alternativas de ~1-3B omni en NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; la comparativa relevante es frente al modelo base, del que este paquete es una version cuantizada para NPU con perdida de contexto (1024 tokens) y cuantizacion W4A16/W8A16.

## Limitaciones y advertencias

- La ventana de contexto esta fijada en 1024 tokens, muy por debajo de modelos contemporaneos; los dialogos largos o documentos extensos no caben y requieren truncado o troceado.
- La cuantizacion W4A16 del text decoder introduce perdida de precision; el autor reporta paridad exacta en KO/EN, pero no se han publicado evaluaciones de calidad de tarea tras cuantizar.
- Solo se soportan coreano e ingles; no hay soporte documentado de castellano.
- La licencia es la Kanana Open License Agreement, no una licencia permisiva estandar; hay que revisar sus terminos antes de uso comercial y cumplir el NOTICE.
- El paquete esta compilado para Hexagon HTP v68 (QCS6490 DragonWing); no hay garantia de funcionamiento en otras versiones de HTP ni en CPU/GPU sin recompilacion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines automatizados complejos.
- Riesgo de alucinacion inherente a un modelo de 1,3B; no hay datos de evaluacion de fiabilidad en la informacion disponible.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- El repositorio tiene 65 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Commit del modelo base referenciado: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE (Kanana Open License Agreement, en el repositorio)
- Aviso de marcas: NOTICE (en el repositorio)
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
