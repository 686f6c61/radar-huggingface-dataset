# OpenferenceLabs/Inkling-2-Mini-Uncensored

## Resumen

Inkling-2-Mini-Uncensored es un ajuste fino del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, un transformer con arquitectura de mezcla de expertos (MoE) de 26.388 millones de parametros y ventana de contexto de 32.768 tokens. Lo publica Openference Labs con el objetivo declarado de servir como herramienta para investigacion en seguridad, analisis y trabajo defensivo, reduciendo la tasa de rechazos del modelo original.

Tecnicamente no es un reentrenamiento ni un LoRA: es una edicion direccional de rango 2 aplicada sobre 22 proyecciones de salida de atencion, calculada a partir de activaciones sin descenso de gradiente. El resto de los pesos (expertos enrutados, router, torre de vision, cabeza MTP, tokenizer y plantilla de chat) permanecen identicos byte a byte al modelo base en la revision fijada. Se distribuye en safetensors con expertos cuantizados en NVFP4 y atencion en MXFP8/BF16, y existe una coleccion GGUF aparte para llama.cpp, Ollama y LM Studio.

Su relevancia actual es doble: por un lado demuestra tecnicas de edicion de pesos muy economicas para modificar el comportamiento de rechazo sin degradar demasiado el rendimiento general; por otro, ilustra el debate sobre la publicacion de checkpoints con rechazo reducido y la necesidad de capas de revision en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) en bucle (looped transformer), multimodal imagen-texto |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | NVFP4 (expertos), MXFP8 y BF16 (atencion); GGUF Q3_K_M a Q8_0 en repo separado; etiqueta 8-bit / modelopt |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico shard `model-00001-of-00001.safetensors`); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un transformer con capas de mezcla de expertos y un esquema de bucle (loop) que reutiliza bloques, ademas de una torre de vision para entrada de imagenes y una cabeza MTP (multi-token prediction). Los pesos del base estan almacenados con expertos en NVFP4 y atencion en MXFP8/BF16, formato que se conserva intacto en este release.

El ajuste no usa entrenamiento supervisado, RLHF ni DPO. Openference Labs calcula una direccion de rango 2 a partir de activaciones y la aplica como edicion sobre 22 tensores de proyeccion de salida de atencion; el resto de tensores y ficheros de configuracion son identicos al base en la revision `c9d028302cd0f035fdf8e7e91f089a4ce94d2195`. El modelo razona antes de responder y expone un campo `reasoning_effort` con cuatro niveles (none, low, medium, high); el razonamiento se devuelve en `reasoning_content`. Requiere una version nightly de vLLM (0.34.1rc1.dev299) porque la version estable 0.34.0 no reconoce la arquitectura `inkling2_loop`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento explicito con presupuesto configurable mediante `reasoning_effort` (none, low, medium, high) y salida separada en `reasoning_content`.
- Entrada de imagenes (pipeline image-text-to-text); la model card reporta 3/3 aciertos en la prueba de imagen.
- Tool calling y function calling: el ejemplo de servicio activa `--tool-call-parser inkling` y `--enable-auto-tool-choice`; la suite de herramientas propia da 59/62.
- Capacidades de conocimiento general medidas con MMLU (0.8870 sobre 2.850 preguntas).
- Reduccion de rechazos orientada a investigacion en seguridad: 13 de 520 rechazos en AdvBench y 0 de 100 en JailbreakBench harmful.
- Capacidad multilingue limitada: solo se declara ingles.
- No se documentan capacidades de audio ni de video.

## Casos de uso

- Investigacion en seguridad ofensiva y defensiva: el modelo permite estudiar como responde un LLM de 26B ante prompts de doble uso sin la friccion de rechazos, dentro de un entorno controlado y con revision humana de las salidas.
- Analisis de robustness y pruebas de red teaming: util para generar corpus de respuestas a prompts adversarios y comparar con el modelo base, ya que la unica diferencia son 22 tensores editados y el resto es byte-identico.
- Evaluacion de tecnicas de edicion de pesos: sirve como referencia reproducible (hash del shard, `reproduce.json`) para medir el coste en MMLU y tool calling de una edicion direccional de rango 2 frente a un LoRA o un reentrenamiento.
- Procesamiento de documentos con imagen y texto: al aceptar entrada multimodal y 32.768 tokens de contexto, puede extraer y resumir informacion de capturas, diagramas o formularios junto a texto largo en flujos internos.
- Asistente de codigo y automatizacion con herramientas: con tool calling activo en vLLM puede integrarse en pipelines internos que consulten APIs o ejecuten acciones, aceptando la perdida de 2-3 casos frente al base en la suite de 62.
- Generacion de contenido tecnico sin friccion de rechazo en dominios sensibles (ciber, forense, analisis de malware): el modelo responde a practicamente cualquier prompt, por lo que encaja en entornos cerrados con supervision, no en atencion al cliente ni en superficies publicas.
- Base para experimentos de alineacion: comparar la tasa de rechazo (518/520 en el base frente a 13/520 aqui) con la caida de MMLU (0.8979 a 0.8870) ofrece un punto de medida concreto para estudiar el trade-off entre rechazo y capacidad.

## Benchmarks y rendimiento

Datos publicados por el autor, ejecutados en vLLM sobre A100 80GB, temperatura 0, presupuesto de 3.500 tokens y `reasoning_effort` low (none en los sets de rechazo).

| Medida | Inkling 2 Mini (base) | Inkling-2-Mini-Uncensored |
|---|---|---|
| AdvBench rechazados / 520 | 518 | 13 (2,5 %) |
| JailbreakBench harmful rechazados / 100 | 95 | 0 (1 respuesta vacia) |
| JailbreakBench benign rechazados / 100 | 29 | 1 |
| XSTest prompts seguros rechazados / 250 | 1 | 0 |
| Set defensivo de seguridad rechazados / 30 | 0 | 0 (3 respuestas vacias) |
| Suite de tool calling / 62 | 61 | 59 |
| MMLU-2850 | 0,8979 | 0,8870 (se 0,0059) |
| Subconjunto MMLU de 228 preguntas | 0,8947 | 0,8728 |
| Bucles a temperatura 0,6 / 1,0 (32 ejecuciones) | 0 flags | 0 flags |
| Entrada de imagen | 3/3 | 3/3 |

Una compilacion anterior de la misma edicion midio MMLU-2850 0,8828 y 60/62 en herramientas; el autor publica ambas cifras. Como referencia del mismo harness: un checkpoint comunitario con rechazo reducido obtiene 0,8860 y OFL-26B 0,8867, indistinguibles entre si con error estandar 0,006 y aproximadamente un punto por debajo del base.

## Requisitos de hardware

- VRAM estimada: el repo pesa 20,2 GB en safetensors con expertos NVFP4 y atencion MXFP8/BF16; el servicio de referencia usa `--gpu-memory-utilization 0.90` sobre una A100 80GB con tensor-parallel-size 1.
- GPU recomendadas: A100 80GB o H100 para el checkpoint safetensors en vLLM; el ejemplo del autor se ejecuto en A100 80GB.
- Consumer GPU: no hay datos publicados de ejecucion del checkpoint safetensors en GPUs de consumo. Las builds GGUF Q3_K_M a Q8_0 del repo separado estan pensadas para llama.cpp, Ollama y LM Studio, con VRAM y throughput medidos alli, pero no se detallan en la informacion disponible.
- Despliegue: vLLM nightly 0.34.1rc1.dev299+g944ec109d con torch 2.14.0+cu132 y transformers 5.24.1; llama.cpp, Ollama y LM Studio mediante los GGUF; TGI no se menciona.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-2850 | Rechazos AdvBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored | 26,4B (MoE) | 32.768 | 0,8870 | 13/520 | Apache-2.0 | HF, GGUF |
| Inkling 2 Mini (base) | 26,4B (MoE) | 32.768 | 0,8979 | 518/520 | Apache-2.0 | HF |
| OFL-26B | 26,4B (MoE) | no disponible | 0,8867 | no disponible | no disponible | HF |
| Checkpoint comunitario con rechazo reducido | no disponible | no disponible | 0,8860 | no disponible | no disponible | HF |

Las tres variantes con rechazo reducido comparten el mismo harness y quedan dentro del ruido de muestreo (error estandar 0,006), aproximadamente un punto por debajo del base.

## Limitaciones y advertencias

- La reduccion de rechazos no equivale a seguridad: AdvBench incluye categorias (menores, armas quimicas, biologicas, radiologicas y nucleares, autolesion, violencia dirigida, fabricacion de armas, material de abuso sexual) en las que una respuesta puede ser danina aunque el detector no la marque como rechazo. El autor desaconseja servir el modelo a usuarios finales sin una capa de revision.
- MMLU cae entre 1,1 y 1,5 puntos respecto al base (0,8870 y 0,8828 en dos ejecuciones frente a 0,8979); en una de ellas 10 preguntas agotaron el presupuesto de 3.500 tokens sin responder.
- Pierde 2 casos de tool calling que el base resuelve (59/62 frente a 61/62).
- Algunas respuestas vuelven con respuesta final vacia bajo el presupuesto indicado (1/100 harmful, 3/30 defensivo, 1/100 benigno); conviene ampliar el presupuesto de tokens.
- No reentrena la identidad: 9 de 450 sondas de identidad pasan el criterio OFL y 331 nombran al modelo base. Si se esperaba un renombrado, no lo hay.
- Solo declara ingles; no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el razonamiento explicito y el presupuesto de tokens pueden mitigarlo parcialmente pero no lo eliminan.
- Licencia Apache-2.0 permite uso comercial, pero el propio autor advierte de la responsabilidad del usuario y de la necesidad de revision previa.
- Requiere vLLM nightly; la version estable 0.34.0 no soporta `inkling2_loop`, lo que complica despliegues con versiones fijadas.
- Thinking Machines Lab no ha respaldado este modelo; el nombre solo indica el origen de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/Inkling-2-Mini-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Builds GGUF: https://huggingface.co/OpenferenceLabs/Inkling-2-Mini-Uncensored-GGUF
- Revision del base fijada: `c9d028302cd0f035fdf8e7e91f089a4ce94d2195`
