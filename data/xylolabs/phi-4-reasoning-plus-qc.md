# Xylolabs/Phi-4-reasoning-plus-QC

## Resumen

Phi-4-reasoning-plus-QC es una version cuantizada del modelo de razonamiento Phi-4-reasoning-plus de Microsoft, distribuida por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para su ejecucion sobre la NPU Hexagon de Qualcomm. Se trata de un decoder GQA de 40 capas y 14.7B parametros orientado a generacion de texto con capacidades de razonamiento, empaquetado en formato ONNX Runtime para el backend QNN. El modelo base, Phi-4-reasoning-plus, es un modelo de la familia Phi-4 especializado en tareas de razonamiento multi-paso.

La relevancia de esta publicacion radica en que permite desplegar un modelo de razonamiento de 14.7B parametros en hardware edge de Qualcomm (como el QCS6490 DragonWing con Hexagon HTP v68), algo que no es viable con los pesos originales en precision completa. La cuantizacion aplicada es W4A16 con KV cache en UINT8 y una longitud de contexto fijada en 1024 tokens, lo que reduce el peso del binario a aproximadamente 7 GB.

El modelo esta etiquetado con licencia MIT heredada del modelo base de Microsoft y declara soporte para ingles y coreano. Es un proyecto comunitario independiente, sin afiliacion con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer GQA de 40 capas (base: Phi-4-reasoning-plus) |
| Parametros totales | 14.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | MIT |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-4-reasoning-plus de Microsoft, un transformer decoder con atencion de consultas agrupadas (GQA) de 40 capas y 14.7B parametros, disenado para tareas de razonamiento. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La contribucion de esta version (Phi-4-reasoning-plus-QC) es la conversion y cuantizacion para el runtime QNN de Qualcomm: pesos en W4A16, KV cache en UINT8 y empaquetado en 6 particiones Multi-PD (multi-program descriptor) para ejecucion en la NPU Hexagon. El binario resultante ocupa 7.45 GB con `AR=1` y 6.96 GB con `AR=64`.

## Capacidades

- Generacion de texto y razonamiento multi-paso (heredadas de Phi-4-reasoning-plus).
- Razonamiento matematico y resolucion de problemas (el ejemplo de uso de la model card es "What is 23 * 17?").
- Generacion de codigo (capacidad del modelo base, no verificada de forma especifica en esta cuantizacion).
- Soporte multilingue limitado a ingles y coreano segun las etiquetas declaradas.
- Ejecucion en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia en dispositivos edge con NPU Qualcomm: el modelo esta empaquetado como binarios QNN para el Hexagon HTP v68, por lo que su uso principal es ejecutar razonamiento de 14.7B parametros en hardware como el QCS6490 DragonWing sin necesidad de GPU dedicada.
- Asistentes locales sin conexion: con 7 GB de binario y 668 MB de RSS medidos, puede integrarse en dispositivos embebidos para tareas de pregunta-respuesta y calculo sencillo con contexto de hasta 1024 tokens.
- Automatizacion industrial o IoT con requisitos de privacidad: al ejecutarse localmente en la NPU, los datos no salen del dispositivo, adecuado para entornos donde no se permite enviar informacion a la nube.
- Prototipado de pipelines de razonamiento en hardware Qualcomm: util para desarrolladores que quieran evaluar el rendimiento de un modelo de razonamiento de 14.7B en plataformas Dragonwing antes de pasar a produccion.
- Evaluacion de cuantizacion W4A16 en NPU: sirve como referencia para medir el impacto de la cuantizacion de 4 bits en tareas de razonamiento sobre Hexagon.
- Procesamiento de texto en ingles y coreano en dispositivos empotrados: para aplicaciones de traduccion o asistencia limitada a esos dos idiomas con ventanas cortas de contexto.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 7.45 GB / 6.96 GB | 37.08 | 1.40 | 668 MB / 51.2 °C |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion.

## Requisitos de hardware

- VRAM/RAM estimada: binario de 7.45 GB (AR=1) o 6.96 GB (AR=64); RSS medido de 668 MB en ejecucion sobre QCS6490.
- GPU recomendadas: no aplica; el modelo esta orientado a NPU Hexagon de Qualcomm (HTP v68 en QCS6490 DragonWing).
- Compatibilidad con GPU consumer: no disponible; el formato QNN no esta pensado para GPUs NVIDIA/AMD.
- Opciones de despliegue: onnxruntime con backend onnxruntime-qnn; script `run_qnn_llm.py` incluido en el repositorio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37.08 tokens/s en prefill (pp128) y 1.40 tokens/s en generacion (tg32) sobre QCS6490 DragonWing en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-QC | 14.7B | 1024 tokens | ONNX/QNN (W4A16) | MIT | Hugging Face (Xylolabs) |
| microsoft/Phi-4-reasoning-plus | 14.7B | no disponible en esta ficha | safetensors (modelo base) | MIT | Hugging Face (Microsoft) |
| Otras cuantizaciones QNN de modelos de razonamiento | no disponible | no disponible | ONNX/QNN | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otras cuantizaciones QNN en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: `ctx_len=1024` tokens, insuficiente para tareas que requieran ventanas largas.
- Throughput de generacion bajo: 1.40 tokens/s en tg32 sobre QCS6490, lo que limita su uso interactivo.
- Idiomas restringidos a ingles y coreano; no se declara soporte de castellano.
- La cuantizacion W4A16 puede degradar la precision en tareas de razonamiento respecto al modelo base en precision completa; no se aportan metricas de degradacion.
- El formato QNN/Hexagon limita el despliegue a hardware Qualcomm; no es portable a GPU o CPU generica sin reconversion.
- Proyecto comunitario independiente, sin afiliacion con Qualcomm ni con Microsoft; el soporte y mantenimiento dependen de Xylolabs.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La licencia MIT se hereda del modelo base; conviene revisar el NOTICE del repositorio para condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-QC
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de codigo relacionado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face (sin URL directa disponible)
