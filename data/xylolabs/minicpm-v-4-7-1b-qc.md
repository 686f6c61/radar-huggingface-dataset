# Xylolabs/MiniCPM-V-4.7-1B-QC

## Resumen

MiniCPM-V-4.7-1B-QC es un paquete de binarios de contexto QNN cuantizados por Xylolabs a partir del modelo multimodal openbmb/MiniCPM-V-4.7-1B, destinado a la NPU Hexagon de Qualcomm. Resuelve un problema muy concreto: ejecutar un modelo de vision-lenguaje de 1B parametros en dispositivos con recursos limitados (clase QCS6490 DragonWing), compilando el grafo a binarios nativos de la NPU con cuantizacion W8A16 en lugar de depender de la GPU o la CPU.

La arquitectura del modelo base es un hibrido de Gated DeltaNet (18 capas) y atencion GQA con Partial-RoPE (6 capas), con un codificador visual de 448x448 que comprime la imagen a 64 tokens visuales. El paquete empaqueta tres piezas: el encoder visual aislado en un dominio de proteccion FastRPC, un decoder particionado en dos binarios de contexto con pesos compartidos (AR=8 y AR=1), y una LM head, todos con ctx_len=1024.

Es relevante ahora porque demuestra que un VLM de 1B puede correr en NPU integradas de gama movil con 1,45 GB de binarios y unos 379 MB de RSS, lo que abre la puerta a inferencia multimodal totalmente local en movil y edge sin depender de la nube. La contrapartida visible es una perdida notable de precision en la evaluacion corta publicada (16 de 32 aciertos frente a 26 de 32 en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion GQA Partial-RoPE (24 capas: 18 DeltaNet + 6 GQA); encoder visual ViT con compresion temprana de tokens |
| Parametros totales | 1B (heredados del modelo base MiniCPM-V-4.7-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en los binarios QNN (ctx_len=1024); valor del modelo base en BF16: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones int16); estado recurrente UINT16, KV cache UINT8; el modelo base ofrece GGUF, BNB, AWQ, GPTQ y FP8 |
| Idiomas soportados | en, zh, ko y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para Qualcomm Hexagon; libreria onnxruntime / onnxruntime-qnn; repo de 5,4 GB |

## Arquitectura y entrenamiento

El decoder combina 24 capas: 18 de Gated DeltaNet (un modelo de estado recurrente lineal con estado recurrente en UINT16) y 6 de atencion GQA con Partial-RoPE, lo que reduce el coste cuadratico de la atencion en secuencias largas. El encoder visual procesa entradas de 448x448 y produce 64 tokens visuales por imagen gracias a la compresion intra-ViT temprana heredada de LLaVA-UHD v4, que recorta el computo en las capas finales del encoder. El paquete QNN aislado ejecuta el encoder en un dominio de proteccion FastRPC separado y particiona el decoder en dos binarios con pesos compartidos, uno con AR=8 (prefill por lotes) y otro con AR=1 (decodificacion autoregresiva).

Sobre el entrenamiento del modelo base, la model card disponible no detalla el numero de tokens, la composicion del dataset ni si se emplearon fases de RLHF o DPO; esa informacion figura como no disponible. Si se menciona que MiniCPM-V 4.7 soporta compresion de tokens visuales mixta 4x/16x para equilibrar detalle visual y coste, y que existe una tecnica de Self-Replay Fine-Tuning (SRFT) publicada por OpenBMB. Xylolabs no documenta en esta card el proceso de cuantizacion W8A16 aplicado ni la calibracion utilizada.

## Capacidades

- Comprension de imagen individual, multi-imagen y video (capacidades heredadas de MiniCPM-V 4.7 segun la model card del base).
- Generacion de texto condicionada a imagen: descripcion, respuesta a preguntas visuales, copia de linea de texto en imagen.
- Razonamiento basico y conocimiento general, con un rendimiento medido en 32 preguntas cortas en ingles y coreano.
- Soporte multilingue en ingles, chino, coreano y multilingue adicional.
- Compresion de tokens visuales configurable (4x/16x) en el modelo base, pensada para tareas de distinta necesidad de detalle.
- Ejecucion en NPU Qualcomm Hexagon via onnxruntime-qnn; el modelo base soporta SGLang, vLLM, llama.cpp y Ollama, ademas de movil iOS, Android y HarmonyOS.
- No se documenta en esta card soporte de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Lectura de documentos en movil: usar el encoder a 448x448 y 64 tokens visuales para transcribir tickets, etiquetas o formularios cortos en un telefono con NPU Qualcomm, sin enviar imagenes a la nube.
- Asistente de accesibilidad en gafas o dispositivos vestibles: descripcion breve de escenas en tiempo real gracias a los 379 MB de RSS y los binarios de 1,45 GB, que dejan margen en memoria en un SoC de gama media.
- Verificacion visual en linea de produccion: integrado en una camara industrial con QCS6490, sirve para comprobar presencia y posicion de piezas mediante preguntas binarias (si/no) con baja latencia, aunque con precision reducida.
- Clasificacion y etiquetado rapido de imagenes en apps de galeria: el modelo describe o etiqueta imagenes localmente con un contexto de 1024 tokens suficiente para captions y preguntas cortas.
- Preguntas frecuentes sobre imagenes en coreano, chino o ingles: el soporte trilingue permite interfaces multilingues en dispositivos vendidos en esos mercados.
- Evaluacion de impacto de cuantizacion: este paquete sirve como referencia para equipos que comparan precision BF16 frente a W8A16 en QNN antes de decidir si desplegar en NPU.
- Prototipado de VLM en edge con ONNX Runtime: la API de ejecucion en Python con onnxruntime-qnn facilita validar el flujo de compilacion QNN y medir throughput (48,33 tok/s de prefill con AR=8 y 9,50 tok/s de decode en QCS6490).

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo burst, vision 448x448 + pp128 / tg32, ctx_len=1024, 2-PD weights compartidos AR=8/AR=1):

| Hardware | Precision | Binarios (vision+shards+head) | Vision (448x448) | Prefill (pp128) | Decode (tg32) | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 1.450,8 MB | 676,0 ms | 11,05 tok/s (AR=1) / 48,33 tok/s (AR=8) | 9,50 tok/s | 379 MB / 48,1 °C |

Precision en 32 preguntas cortas en ingles y coreano (sumas, conocimiento general, copia de una linea), solo texto, decodificacion greedy:

| Modelo | Aciertos |
|---|---:|
| openbmb/MiniCPM-V-4.7-1B, BF16 | 26 de 32 |
| Este paquete, W8A16, QCS6490 DragonWing | 16 de 32 |

## Requisitos de hardware

- Plataforma objetivo: SoC Qualcomm con NPU Hexagon HTP v68 en adelante; el paquete esta verificado en QCS6490 DragonWing.
- Memoria: los binarios ocupan 1.450,8 MB; el proceso en ejecucion pico 379 MB de RSS y 48,1 °C en QCS6490.
- No esta verificado en A100, H100 ni RTX 4090: los binarios QNN no son compatibles con GPU NVIDIA; para esas GPUs habria que usar el modelo base openbmb/MiniCPM-V-4.7-1B en BF16 con vLLM, llama.cpp u Ollama.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn en Python o C++; para el modelo base, vLLM, llama.cpp, Ollama y SGLang.
- Latencia medible en QCS6490: 676,0 ms por imagen a 448x448, 48,33 tok/s de prefill con AR=8, 9,50 tok/s de decode.
- Dependencias declaradas: onnxruntime, onnxruntime-qnn, numpy, pillow, tokenizers<1 y huggingface-hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM-V-4.7-1B-QC (este) | 1B | 1024 (QNN) | W8A16 QNN | Apache 2.0 | NPU Qualcomm Hexagon |
| openbmb/MiniCPM-V-4.7-1B | 1B | no disponible | BF16; GGUF, AWQ, GPTQ, BNB, FP8 | Apache 2.0 | GPU, CPU, movil (iOS, Android, HarmonyOS) |
| Qwen3.5 0.8B | 0,8B | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |

La model card afirma que la variante 1B de MiniCPM-V 4.7 supera a Qwen3.5 0.8B en puntuacion global y eficiencia de inferencia, aunque este paquete cuantizado pierde precision frente al BF16 original en la bateria corta publicada (16/32 frente a 26/32).

## Limitaciones y advertencias

- Perdida de precision: en la evaluacion corta publicada, el paquete W8A16 acierta 16 de 32 preguntas frente a 26 de 32 del BF16, una degradacion sustancial que conviene medir en la tarea concreta antes de produccion.
- Contexto limitado a 1024 tokens en los binarios QNN, insuficiente para dialogos largos o documentos extensos.
- Solo verificado en QCS6490 DragonWing; no hay datos de rendimiento en otras NPU Hexagon ni en GPU.
- La cuantizacion W8A16 y la compresion a 64 tokens visuales pueden degradar tareas de lectura fina de texto o reconocimiento de detalles pequenos.
- Riesgo de alucinacion propio de un modelo de 1B: las descripciones y respuestas factuales pueden ser incorrectas, especialmente tras la cuantizacion.
- No se documentan evaluaciones de sesgos en la informacion disponible.
- Restriccion de despliegue: los binarios QNN no son portables a otras plataformas; para uso comercial en GPU o servidor hay que usar el modelo base.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales conocidas para uso comercial, pero se debe conservar LICENSE y NOTICE.
- El proyecto es independiente y no esta afiliado a Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-1B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/minicpm-v-4-7-1b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub miniCPM-V: https://github.com/openbmb/MiniCPM-V
- Variante DSpark del modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- Suite MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Documentacion de despliegue de MiniCPM: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md#supported-inference-and-training-frameworks-and-api
