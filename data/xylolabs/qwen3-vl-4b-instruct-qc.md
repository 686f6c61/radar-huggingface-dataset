# Xylolabs/Qwen3-VL-4B-Instruct-QC

## Resumen

Xylolabs/Qwen3-VL-4B-Instruct-QC es una cuantizacion del modelo multimodal Qwen/Qwen3-VL-4B-Instruct de Qwen, empaquetada en forma de context binaries de QNN para la NPU Qualcomm Hexagon. El artefacto combina un codificador de vision en precision W8A16 con resolucion de entrada 384x384 y un decodificador de texto en W4A16 con memoria KV en UINT8 y una longitud de contexto fija de 1024 tokens. El pipeline declarado es image-text-to-text y la libreria de inferencia es onnxruntime, concretamente el backend onnxruntime-qnn.

El interes del repositorio no esta en un entrenamiento propio, sino en la distribucion: permite ejecutar un modelo vision-lenguaje de 4B parametros sobre SoCs Qualcomm de gama baja, con binarios precompilados para HTP v68 y un script de ejecucion listo para usar. El tamano total del repositorio es de 5.5 GB, correspondiente a los distintos componentes cuantizados.

El proyecto se presenta como una iniciativa comunitaria independiente, no afiliada ni patrocinada por Qualcomm, y se publica bajo licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + decodificador de texto); arquitectura interna exacta no disponible en la informacion |
| Parametros totales | 4B (segun el modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W8A16 en vision (384x384), W4A16 en texto, KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | context binaries de QNN para onnxruntime-qnn (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-4B-Instruct, un modelo vision-lenguaje de 4B parametros. Xylolabs no reentrena el modelo: genera context binaries de QNN listos para ejecutarse en la NPU Hexagon de Qualcomm. La torre de vision procesa imagenes de 384x384 y se compila en W8A16, con un binario de 560.7 MB. El decodificador de texto se compila en W4A16 con la cache KV en UINT8 y un binario de 2,272.3 MB con factor de autoregresion AR=1.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; corresponden al modelo base publicado por Qwen, no a esta receta de cuantizacion. La innovacion tecnica principal de este repositorio es el empaquetado para onnxruntime-qnn con el modo `burst` de la NPU Hexagon y la separacion en dos componentes (vision y texto) con precisiones distintas.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos sobre contenido visual.
- Comprension de imagenes en resolucion 384x384, suficiente para escenas, objetos y texto legible de tamano medio.
- Razonamiento y generacion de texto multilingue en ingles, chino y coreano.
- Ejecucion en NPU Qualcomm Hexagon (HTP v68) mediante onnxruntime-qnn, con bajo consumo de memoria residente (462 MB en vision y 439 MB en texto segun las mediciones del autor).
- Soporte de conversaciones de un solo turno o multi-turno dentro del limite de 1024 tokens de contexto.
- Capacidades de tool calling, agentes y vision de alta resolucion del modelo base no se documentan para esta build cuantizada.

## Casos de uso

- Descripcion automatica de imagenes en dispositivos empotrados: el binario de vision ocupa 560.7 MB y el de texto 2,272.3 MB, lo que permite integrar un modelo VL de 4B en placas Qualcomm QCS6490 sin GPU dedicada.
- Asistentes locales para personas con discapacidad visual: el modelo responde a preguntas sobre la camara de un dispositivo portatil con peticiones en ingles, chino o coreano dentro del limite de 1024 tokens.
- Moderacion visual en el borde: clasificacion y descripcion de imagenes en tiempo de captura, con latencia de imagen de 704.7 ms en QCS6490, suficiente para filtrado en dispositivos de camara IP o IoT.
- Etiquetado asistido en inventario y logistica: el modelo toma una foto de un producto y genera descripcion textual; la resolucion 384x384 cubre codigos y etiquetas legibles de tamano medio.
- Documentacion accesible en quioscos y terminales industriales: generacion de descripciones de pantallas o paneles usando el contexto de 1024 tokens para incluir una breve instruccion y la imagen.
- Prototipado de pipelines VLM en NPU: uso del script `run_qwen3_vl_qc.py` y de los binarios para validar la viabilidad de despliegues en Hexagon antes de comprar hardware con GPU o NPU de mayor capacidad.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 + texto ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 560.7 MB | 704.7 ms | 462 MB / 50.0 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + UINT8 KV | 2,272.3 MB (AR=1) | pp128 85.06 tokens/s; tg32 4.28 tokens/s | 439 MB / 50.0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de rendimiento y consumo, no de exactitud.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68, probado en QCS6490 DragonWing. No se documenta soporte para otras generaciones de Hexagon en la informacion disponible.
- Memoria residente (RSS) medida: 462 MB para la torre de vision y 439 MB para el decodificador de texto; los binarios ocupan 560.7 MB y 2,272.3 MB respectivamente.
- No cabe en GPU consumer por diseno: la build es especifica de QNN y no incluye pesos GGUF ni safetensors para llama.cpp o vLLM.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn sobre SoCs Qualcomm. No se documentan opciones para vLLM, TGI, llama.cpp ni Ollama.
- Velocidad medida: 704.7 ms por imagen en vision y, en texto, 85.06 tokens/s en prefill con 128 tokens y 4.28 tokens/s en decodificacion con 32 tokens generados.
- Consumo: temperatura de 50.0 °C reportada por el autor en ambos componentes sobre la placa de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-QC | 4B | 1024 | QNN context binaries | Apache-2.0 | 704.7 ms vision; 4.28 tokens/s tg32 |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | no disponible en la informacion | safetensors (modelo original) | Apache-2.0 | no disponible |
| Otros modelos VL de ~4B en NPU Hexagon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada otros modelos comparables cuantizados para NPU Hexagon de Qualcomm. La comparacion mas directa es con el modelo base sin cuantizar, cuyos benchmarks de calidad y contexto no figuran en la informacion disponible.

## Limitaciones y advertencias

- La longitud de contexto de los binarios esta limitada a 1024 tokens, muy por debajo de lo que ofrece el modelo base sin cuantizar.
- La resolucion de vision esta fijada en 384x384, lo que penaliza imagenes con texto pequeno, diagramas densos o detalles finos.
- Solo se declaran idiomas en, zh y ko; no hay soporte documentado para castellano.
- La cuantizacion W4A16 en texto y W8A16 en vision introduce perdida de exactitud respecto al modelo base, aunque no se publican evaluaciones que la cuantifiquen.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, por lo que el riesgo de alucinacion y la regresion de capacidades no estan medidos.
- La build es especifica de QNN y Hexagon: no es portable a GPU o CPU sin reprocesar los pesos.
- El changelog del 2026-12-28 advierte de que las versiones anteriores de `run_qwen3_vl_qc.py` y `qnn_multipd.py` podian colgar la placa con prompts encadenados; es necesario usar los scripts actualizados.
- El proyecto no esta afiliado ni patrocinado por Qualcomm; el soporte depende de la comunidad Xylolabs.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar el fichero NOTICE del repositorio por las condiciones heredadas del modelo base.
- No se documentan capacidades de tool calling ni de agente para esta build cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-qc/
- NPU benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: incluidos en el repositorio de Hugging Face
