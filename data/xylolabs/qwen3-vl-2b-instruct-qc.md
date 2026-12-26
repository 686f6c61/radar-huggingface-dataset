# Xylolabs/Qwen3-VL-2B-Instruct-QC

## Resumen

Qwen3-VL-2B-Instruct-QC es una distribucion cuantizada del modelo multimodal Qwen3-VL-2B-Instruct de Qwen (Alibaba), empaquetada por Xylolabs como binarios de contexto QNN para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime. El modelo procesa entradas de imagen y texto y genera respuestas conversacionales, por lo que encaja en el pipeline image-text-to-text.

El problema que resuelve es la inferencia local de un VLM de 2.000 millones de parametros en hardware embebido con acelerador NPU (familia QCS6490/DragonWing, Hexagon HTP v68), donde no cabe un runtime de GPU convencional. Para ello se proporciona un codificador visual de 384x384 en precision W8A16 (551,7 MB) y un decodificador de texto en W4A16 con KV cache de tipo UINT8 y longitud de contexto de 1024 tokens (1.076,4 MB).

Es relevante ahora porque permite prototipar aplicaciones de vision-lenguaje en dispositivos de borde sin salida a la nube, aunque el autor advierte de un defecto conocido en la build del 23 de diciembre de 2026: las descripciones de fotos en el QCS6490 pueden repetir frases hasta agotar el limite de tokens. El repositorio ocupa 3,0 GB, esta bajo licencia Apache-2.0 y registra 178 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3-VL (vision-language, transformer); distribucion en binarios de contexto QNN para NPU Hexagon via onnxruntime-qnn |
| Parametros totales | No disponible en la informacion proporcionada (modelo base de 2B segun su nombre) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | Codificador visual W8A16 (384x384); decodificador de texto W4A16 con KV cache UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-VL-2B-Instruct) |
| Formato de pesos | Binarios de contexto QNN (ONNX/QNN); tamanos reportados: 551,7 MB (vision) y 1.076,4 MB (texto, AR=1) |

## Arquitectura y entrenamiento

La ficha no documenta el entrenamiento del modelo base: se trata de una cuantizacion de Qwen/Qwen3-VL-2B-Instruct, revisión `89644892e4d8`, y el autor no aporta datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo que si describe es el particionado de inferencia: una torre de vision a 384x384 en W8A16 y un decodificador de texto en W4A16 con KV cache cuantizada a UINT8, ambos compilados como binarios de contexto ejecutables en el Hexagon Tensor Processor (HTP v68) en modo `burst`, con `AR=1` y `ctx_len=1024`.

No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido; la innovacion de esta distribucion es exclusivamente de despliegue (formato QNN + runtime onnxruntime-qnn) y de compresion de precision.

## Capacidades

- Descripcion de imagenes y respuesta a preguntas sobre imagenes (pipeline image-text-to-text; ejemplo oficial: "Describe this image.").
- Generacion de texto conversacional multi-turno limitada a una ventana de 1024 tokens.
- Razonamiento visual de caracter corto: el autor indica que las respuestas factuales breves fueron correctas en sus pruebas.
- Soporte multilingue limitado a ingles, chino y coreano.
- Ejecucion en NPU Qualcomm Hexagon a traves de ONNX Runtime QNN.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento con etiquetas think, audio ni video en la informacion disponible.

## Casos de uso

- Descripcion automatica de imagenes en dispositivos de borde: integracion del script `run_qwen3_vl_qc.py` en un servicio local de la NPU para generar una descripcion breve de una fotografia a 384x384, util en camaras o terminales con QCS6490. Adecuado porque todo el pipeline cabe en memoria modestas (245 MB RSS para la torre de vision, 265 MB para el decodificador).
- Clasificacion y etiquetado visual de baja latencia: preguntas factuales cortas ("que objeto hay en la imagen") con respuesta en segundos, aprovechando los 710,2 ms de latencia medida del codificador visual en QCS6490.
- Asistente de accesibilidad offline: transcripcion a texto de escenas capturadas por la camara de un dispositivo, sin conexion, con respuestas breves en ingles, chino o coreano.
- Prototipado de VLM para investigacion de cuantizacion: reproducir los benchmarks publicados (`pp128`, `tg32`) y comparar W4A16/W8A16 frente a otras precisiones usando el repositorio npu-benchmarks del autor.
- Verificacion de calidad visual en linea de produccion: inspeccion de piezas o etiquetas con preguntas cerradas de si/no o de conteo, donde la ventana de 1024 tokens y las respuestas atomicas son suficientes.
- Evaluacion comparativa de runtimes en NPU: medir throughput de prompt processing (186,58 tokens/s con `pp128`) y de generacion (7,19 tokens/s con `tg32`) para dimensionar aplicaciones en tiempo real.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 + `ctx_len=1024`). No incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Componente | Hardware | Precision | Binario | Latencia / Throughput | RSS / Temperatura |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 551,7 MB | 710,2 ms | 245 MB / 48,4 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 1.076,4 MB (`AR=1`) | `pp128` 186,58 tokens/s; `tg32` 7,19 tokens/s | 265 MB / 48,4 °C |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, validado en QCS6490 DragonWing con HTP v68 y modo `burst`. No se detalla compatibilidad con otros SoC.
- Memoria reportada por el autor: 245 MB RSS con la torre de vision y 265 MB RSS con el decodificador de texto, ademas de los binarios de 551,7 MB y 1.076,4 MB.
- No aplica el concepto habitual de VRAM de GPU: la ejecucion es sobre NPU mediante QNN; no se documenta soporte en A100, H100 ni RTX 4090.
- No se documenta ruta de despliegue con vLLM, llama.cpp ni Ollama; las opciones citadas son ONNX Runtime con `onnxruntime-qnn` y el script `run_qwen3_vl_qc.py`.
- Dependencias de instalacion: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow` y `huggingface-hub`.
- Throughput medido: 186,58 tokens/s en prefill de 128 tokens y 7,19 tokens/s en generacion de 32 tokens; latencia de vision de 710,2 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-QC | Modelo base de 2B (total exacto no disponible) | 1024 tokens | QNN (Hexagon) / onnxruntime-qnn | Apache-2.0 | Hugging Face, 178 descargas |
| Qwen/Qwen3-VL-2B-Instruct | 2B (segun nombre del base) | No disponible en la informacion proporcionada | Pesos del modelo base (formato exacto no disponible) | Apache-2.0 | Hugging Face (revision `89644892e4d8` citada) |
| Otras distribuciones cuantizadas para NPU Hexagon | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base sin cuantizar del que deriva: la version QC reduce la huella y habilita la ejecucion en NPU, a costa de limitar el contexto a 1024 tokens y de los problemas de generacion descritos.

## Limitaciones y advertencias

- Defecto conocido (23-12-2026): en QCS6490 las descripciones de fotos pueden repetir las mismas frases hasta agotar el limite de tokens; las respuestas de texto mas largas tambien pueden repetirse o degradarse. El autor indica que hay una build corregida en curso.
- Ventana de contexto muy reducida (1024 tokens), lo que descarta conversaciones largas o documentos extensos.
- Idiomas limitados a ingles, chino y coreano; no se declara soporte de castellano.
- Cuantizacion agresiva (W4A16 en el decodificador y KV UINT8), con el consiguiente riesgo de degradacion de calidad frente al modelo base; el autor solo confirma respuestas factuales breves correctas.
- Riesgo de alucinacion en descripciones visuales no acotadas, agravado por el defecto de repeticion documentado.
- Solo funciona sobre NPU Qualcomm Hexagon con `onnxruntime-qnn`; no hay rutas de despliegue documentadas para GPU o CPU con otros runtimes.
- Licencia Apache-2.0 permitida para uso comercial, pero sujeta a las condiciones del proyecto base Qwen/Qwen3-VL-2B-Instruct y a su fichero NOTICE.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
