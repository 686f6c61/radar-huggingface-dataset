# UCLA-VAIL/Visual-Navigation-Model-Checkpoints

## Resumen

Visual Navigation Model Checkpoints es un repositorio de politicas de navegacion visual preentrenadas, desarrollado por el grupo UCLA-VAIL (Vision and Autonomous Intelligence Lab, dirigido por Bolei Zhou) y publicado bajo licencia Apache 2.0. No se trata de un modelo de lenguaje, sino de un conjunto de dos checkpoints de control roboticos que predicen trayectorias de movimiento a partir de secuencias de imagenes RGB, puntos objetivo y parches de ruta. El repositorio incluye los pesos en formato Lightning, exportaciones ONNX para ventana completa y para inferencia en streaming, metadatos de exportacion y lotes de entrada de muestra.

Los dos modelos siguen la arquitectura FlowPilot-DST: un encoder visual congelado (FastViT-T12 o DUNE ViT-B/14) que procesa pares de fotogramas, seguido de un transformer de difusion (DiT) con flow matching anclado que genera 64 modos de trayectoria candidatos. El modelo pequeno tiene 21,4 M de parametros y el grande 208,2 M. Ambos operan a 20 Hz con un horizonte de 4 segundos (80 pasos de 0,05 s) y estan entrenados sobre el split clips1k del toolkit VisNavKit.

La relevancia actual reside en que ofrece un pipeline completo y reproducible para desplegar navegacion visual en robotica sin depender del framework de entrenamiento: las exportaciones ONNX permiten ejecutar el modelo con onnxruntime en CPU o GPU, y la variante streaming reduce la latencia de 1248 ms a 381 ms (modelo pequeno) y de 7537 ms a 2021 ms (modelo grande) en CPU, manteniendo equivalencia numerica exacta con el grafo de ventana tras 20 fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder visual congelado (FastViT-T12 o DUNE ViT-B/14) + transformer de difusion (DiT) con flow matching anclado |
| Parametros totales | 21,4 M (flowpilot-dst-small) / 208,2 M (flowpilot-dst-dune) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20 fotogramas de entrada; horizonte de prediccion de 4 s (80 pasos a 0,05 s) |
| Tipos de cuantizacion | no disponible (exportaciones solo en fp32) |
| Idiomas soportados | no disponible (modelo de percepcion visual y control, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Lightning checkpoint (.ckpt), ONNX (opset 17, fp32, batch 1), metadatos JSON y entradas NPZ |

## Arquitectura y entrenamiento

FlowPilot-DST combina un encoder visual congelado con un transformer de difusion que modela la distribucion de trayectorias mediante flow matching anclado. La variante pequena usa FastViT-T12 sobre pares de fotogramas y produce un DiT de 256 dimensiones; la variante grande usa un DUNE ViT-B/14 congelado y un DiT de 1024 dimensiones. La salida se discretiza en 64 anclas k-means y se decodifica en 4 pasos de flujo desde ruido cero, generando los 6 mejores planes de trayectoria con sus probabilidades y una estimacion de velocidad. El objetivo de navegacion es un point goal con 50 % de dropout y una VAE de ruta congelada.

El entrenamiento se realizo sobre el split clips1k de VisNavKit, con clips a 20 Hz, horizonte de 4 s y las metricas de validacion calculadas sobre el mismo split. No se especifica en la informacion proporcionada el numero total de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de control). La innovacion tecnica destacable es la exportacion dual: un grafo de ventana que procesa los 20 fotogramas completos y un grafo streaming que cachea las caracteristicas de cada fotograma pasado en un buffer (`feat_buffer` de 19 posiciones y `buffer_mask`), codificando solo el fotograma actual y decodificando solo el plan actual. La paridad PyTorch/ONNX es inferior a 1e-5, y la equivalencia entre ventana y streaming es exacta para DST y de 5e-7 para DUNE tras 20 fotogramas.

## Capacidades

- Prediccion de trayectorias de navegacion visual en marco ego (x adelante, y izquierda) con 80 pasos a 0,05 s.
- Generacion multimodal de planes: 6 trayectorias candidatas con probabilidades asociadas y estimacion de velocidad lineal y angular.
- Procesamiento de imagenes RGB de 216x384 junto con parches de ruta de 80x80, punto objetivo tridimensional y estado ego (velocidad y tasa de guinada).
- Inferencia en ventana completa (20 fotogramas) o en streaming (un fotograma por llamada a 20 Hz) con el mismo peso.
- Respeto de limites de accion mediante la entrada `action_bounds` de forma (1, 2, 5).
- Ejecucion sin dependencia del framework de entrenamiento: ONNX Runtime con proveedores CUDA o CPU.
- No soporta tool calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento: es un modelo de control motor.

## Casos de uso

- Navegacion autonoma de robots moviles en interiores: el modelo consume la secuencia de 20 fotogramas y el punto objetivo para generar un plan de 4 s, adecuado para bucles de control a 20 Hz en plataformas con camara monocular.
- Despliegue en hardware embebido con CPU: la variante small en streaming requiere 381 ms por llamada en CPU, lo que permite integrarla en robots con recursos limitados sin GPU dedicada.
- Robotica de servicio con seguimiento de ruta: los parches de ruta y el point goal con dropout del 50 % permiten al modelo seguir waypoints predefinidos o navegar hacia objetivos libres indistintemente.
- Investigacion en imitation learning y flow matching: los checkpoints Lightning incluyen estado del optimizador, lo que facilita el fine-tuning sobre nuevos datasets de navegacion con VisNavKit.
- Evaluacion comparativa de encoders visuales: el par de variantes (FastViT-T12 frente a DUNE ViT-B/14) permite medir el impacto del encoder en ADE y FDE manteniendo el resto del pipeline constante.
- Simulacion y gemelos digitales: la exportacion ONNX batch 1 con entradas trazadas (`inputs.npz`) permite ejecutar pruebas de humo y validacion de integracion en entornos simulados antes del despliegue fisico.
- Sistemas multi-camara: la regla de un buffer por flujo de camara permite instanciar varias sesiones ONNX en paralelo para robots con varios puntos de vista.

## Benchmarks y rendimiento

Metricas de validacion sobre el split clips1k de VisNavKit, decodificadas desde ruido cero:

| Modelo | Parametros | ADE@1 s (m) | ADE@2 s (m) | ADE@4 s (m) | FDE (m) |
|---|---|---|---|---|---|
| flowpilot-dst-small | 21,4 M | 0,093 | 0,193 | 0,422 | 0,897 |
| flowpilot-dst-dune | 208,2 M | 0,080 | 0,168 | 0,364 | 0,769 |

Latencia por llamada en CPU (ONNX Runtime, maquina de referencia del autor):

| Modelo | Grafo ventana | Grafo streaming |
|---|---|---|
| small | 1248 ms | 381 ms |
| dune | 7537 ms | 2021 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 21,4 M y 208,2 M de parametros en fp32, los pesos ocupan aproximadamente 86 MB y 833 MB respectivamente, mas activaciones y buffer de caracteristicas (768 o 2048 dimensiones por 19 posiciones).
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime (`CUDAExecutionProvider`); no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, por el reducido tamano de ambos checkpoints; el modelo small es viable incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CUDA o CPU) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. La reexportacion se realiza con `visnavkit-export-dst`.
- Latencia y throughput: 381 ms por fotograma en streaming para small y 2021 ms para dune en CPU, segun la maquina de referencia del autor; no se publican cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Horizonte | ADE@4 s | Licencia | Formato |
|---|---|---|---|---|---|---|
| flowpilot-dst-small | 21,4 M | 20 fotogramas RGB 216x384 | 4 s | 0,422 m | Apache 2.0 | ONNX, ckpt |
| flowpilot-dst-dune | 208,2 M | 20 fotogramas RGB 216x384 | 4 s | 0,364 m | Apache 2.0 | ONNX, ckpt |
| Alternativas de navegacion visual | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre otros modelos comparables de navegacion visual (por ejemplo, ViNT, GNM o NoMaD) que permitan una comparacion rigurosa de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo de control especifico para navegacion visual: no genera texto, codigo ni mantiene conversaciones; no debe evaluarse con benchmarks de lenguaje.
- El grafo streaming exige llamadas exactamente a 20 Hz sin saltar fotogramas; tras una pausa o reinicio es obligatorio reiniciar el buffer y, en el modelo small, el fotograma previo a ceros.
- La latencia en CPU (381 ms para small, 2021 ms para dune) es superior al periodo de 50 ms entre fotogramas, por lo que el despliegue en tiempo real requiere GPU o aceleracion adicional.
- Las metricas de validacion proceden unicamente del split clips1k de VisNavKit; no se documenta la generalizacion a otros entornos, sensores o condiciones de iluminacion.
- No se especifican sesgos conocidos ni riesgos de alucinacion en el sentido linguistico; el riesgo equivalente es la prediccion de trayectorias invalidas ante entradas fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento ni sobre el uso en sistemas de seguridad critica.
- No se proporcionan datos de cuantizacion (int8, fp16) ni garantias de paridad numerica fuera de las exportaciones fp32 documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UCLA-VAIL/Visual-Navigation-Model-Checkpoints
- Repositorio VisNavKit: https://github.com/VAIL-UCLA/visnavkit
- Documentacion del contrato ONNX de FlowPilot-DST: https://github.com/VAIL-UCLA/visnavkit/blob/dev/docs/flowpilot_dst_onnx.md
- Paper FlowPilot: https://arxiv.org/abs/2606.12603
- Encoder DUNE: https://github.com/naver/dune
