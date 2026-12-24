# qualcomm/Cosmos-Reason2-2B

## Resumen

Cosmos-Reason2-2B es un modelo de lenguaje y vision (VLM) orientado al razonamiento en IA física, desarrollado originalmente por NVIDIA sobre la base de Qwen3-VL. El modelo entiende imagenes y video y razona sobre espacio, tiempo y fisica, lo que lo hace adecuado para tareas de robotica e interaccion multimodal. Este repositorio concreto, publicado por Qualcomm, contiene ficheros pre-exportados y optimizados para dispositivos Qualcomm (Snapdragon y Dragonwing).

La version de Qualcomm no es un reentrenamiento, sino una distribucion optimizada para despliegue on-device mediante GenieX y llama.cpp. Con 2.000 millones de parametros y cuantizacion q4_k_m, el modelo cabe en dispositivos moviles y de borde, lo que permite ejecutar razonamiento multimodal sin conexion en telefonos y plataformas embebidas.

Su relevancia actual radica en la combinacion de tres factores: es un VLM de razonamiento fisico (no solo texto), esta empaquetado para hardware movil de Qualcomm y ofrece un GGUF Q4_K_M listo para usar. La model card reporta velocidades de generacion superiores a 70 tokens por segundo en Snapdragon X2 Elite con contexto de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language basado en Qwen3-VL, con Grouped Query Attention (GQA) y activacion SwiGLU |
| Parametros totales | 2.000 millones (segun el identificador del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Evaluado a 512 y 4096 tokens; longitud maxima declarada no disponible |
| Tipos de cuantizacion | q4_k_m (unica precision pre-exportada) |
| Idiomas soportados | Ingles |
| Licencia | other |
| Formato de pesos | PyTorch (libreria declarada) y GGUF Q4_K_M para GENIEX_LLAMACPP |

## Arquitectura y entrenamiento

La model card indica que Cosmos-Reason2-2B se basa en Qwen3-VL, un transformer vision-language con Grouped Query Attention (GQA) y activacion SwiGLU. El modelo procesa imagenes y video y razona sobre espacio, tiempo y fisica, lo que lo situa en la categoria de VLM para IA fisica. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La contribucion especifica de este repositorio es la exportacion optimizada: Qualcomm AI Hub Models compila, perfila y evalua el modelo para dispositivos Snapdragon y Dragonwing. Se ofrece un unico artefacto pre-exportado en GGUF q4_k_m con runtime GENIEX_LLAMACPP, y la libreria `ai-hub-models` permite reexportar con pesos personalizados, formas de entrada a medida y configuraciones de dispositivo. No se documentan innovaciones tecnicas adicionales mas alla de la cadena de exportacion hacia GenieX.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y video.
- Razonamiento espacial, temporal y fisico (orientacion, movimiento, causalidad fisica).
- Comprension de video y de secuencias de imagenes.
- Capacidades de reasoning tipo cadena de pensamiento mediante etiquetas think, segun el linaje Qwen3-VL.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: despliegue on-device en chipsets Qualcomm mediante GenieX y llama.cpp.

## Casos de uso

- Robotica de borde con percepcion visual: el modelo evalua imagenes de camaras embebidas y razona sobre la posicion y el movimiento de objetos, ejecutandose localmente en Snapdragon o Dragonwing sin depender de la nube.
- Inspeccion visual en movil industrial: con 4096 tokens de contexto, se pueden encadenar varias imagenes de una linea de produccion y pedir al modelo que describa anomalias fisicas o desalineaciones.
- Asistente de accesibilidad on-device: un telefono Snapdragon puede describir escenas y secuencias de video a usuarios con discapacidad visual, manteniendo los datos en el dispositivo.
- Analisis de video de vigilancia o seguridad en el borde: deteccion de eventos fisicos (caidas, obstrucciones, movimientos anomalos) con latencia local y sin enviar video a servidores.
- Prototipado rapido de aplicaciones de IA fisica: el GGUF Q4_K_M permite probar en un portatil o en GenieX el comportamiento de un VLM de razonamiento fisico antes de optimizar para hardware especifico.
- Automatizacion de documentacion tecnica visual: dado un conjunto de fotos de un montaje o de un componente, el modelo describe la disposicion espacial y las relaciones entre piezas.
- Integracion en pipelines de Qualcomm AI Hub: exportar el modelo con pesos afinados propios y formas de entrada personalizadas para desplegarlo en el chipset objetivo mediante la libreria `ai-hub-models`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, VideoMME, etc.) en la informacion disponible. La model card solo incluye metricas de rendimiento de inferencia (Response Rate, en tokens por segundo) para el runtime GENIEX_LLAMACPP con cuantizacion q4_k_m:

| Chipset | Contexto | Response Rate (tokens/s) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | 512 | 42,0 - 49,1 |
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | 4096 | 12,6 - 27,1 |
| Snapdragon 8 Elite for Galaxy Mobile | 512 | 40,6 - 43,0 |
| Snapdragon 8 Elite for Galaxy Mobile | 4096 | 11,7 - 26,6 |
| Snapdragon X2 Elite | 512 | 61,2 - 77,0 |
| Snapdragon X2 Elite | 4096 | 35,1 - 40,6 |
| Snapdragon X Elite | 512 | 32,3 - 51,6 |
| Snapdragon X Elite | 4096 | 17,1 - 26,4 |
| Qualcomm Dragonwing IQ-8275 | 512 | 4,8 - 28,2 |
| Qualcomm Dragonwing IQ-8275 | 4096 | 2,4 - 3,3 |

Los rangos recogen las distintas ejecuciones reportadas para cada chipset y contexto. La caida de velocidad al pasar de 512 a 4096 tokens es de aproximadamente un 40-50 % en Snapdragon X2 Elite y mucho mas pronunciada en Dragonwing IQ-8275.

## Requisitos de hardware

- VRAM estimada en q4_k_m: aproximadamente 1,5-2 GB de pesos, mas el coste de KV cache, que crece con el contexto. Con 2.000 millones de parametros en 4 bits, el modelo es viable en menos de 4 GB de memoria total.
- Hardware objetivo declarado: chipsets Qualcomm Snapdragon 8 Elite, Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon X Elite, Snapdragon X2 Elite y Qualcomm Dragonwing IQ-8275.
- Escritorio y portatil: un GGUF Q4_K_M de 2B deberia caber en cualquier GPU consumer (RTX 3060, RTX 4070, RTX 4090) y ejecutarse en CPU via llama.cpp; no se publican cifras especificas para GPUs NVIDIA o AMD.
- GPU de servidor: no disponible (el repositorio no aporta datos para A100, H100 ni equivalentes).
- Opciones de despliegue: GenieX con runtime GENIEX_LLAMACPP (flujo oficial documentado), llama.cpp (compatible con el GGUF), y exportacion mediante la libreria `ai-hub-models` de Qualcomm. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: consultar la tabla anterior; el mejor caso reportado es 77,0 tokens/s en Snapdragon X2 Elite con contexto de 512, y el peor es 2,4 tokens/s en Dragonwing IQ-8275 con 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos-Reason2-2B (Qualcomm) | 2.000 M | 512/4096 evaluados | Si (imagen y video) | other | GGUF Q4_K_M + exportador AI Hub |
| nvidia/Cosmos-Reason2-2B | 2.000 M | no disponible en la informacion | Si | no disponible | Hugging Face (NVIDIA) |
| Qwen3-VL (base) | no disponible | no disponible | Si | no disponible | no disponible en la informacion |

La comparativa se limita a estos tres por falta de datos verificables en la informacion proporcionada. Frente al checkpoints original de NVIDIA, la version de Qualcomm anade el empaquetado GGUF q4_k_m y el perfilado por chipset, a cambio de fijar una precision y un runtime concretos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse sobre datos web, previsiblemente hereda sesgos de esa fuente, pero no hay analisis publicado.
- Riesgo de alucinacion: como VLM de 2B, la precision factual y la fidelidad visual frente a imagenes complejas o videos largos no esta cuantificada; conviene validar en el dominio de despliegue.
- Idioma: soporte limitado al ingles segun la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: las metricas se publican a 512 y 4096 tokens; la longitud maxima real no se declara y el rendimiento cae de forma significativa a 4096.
- Licencia: la licencia es "other"; no se identifican los terminos concretos de uso comercial en la informacion disponible, por lo que hay que revisar el fichero de licencia del repositorio antes de llevar el modelo a produccion.
- Restricciones de despliegue: los artefactos pre-exportados estan orientados a chipsets Qualcomm; fuera de ese ecosistema hay que reexportar o usar el GGUF con llama.cpp, y no hay datos de rendimiento para GPU discretas.
- Cobertura de evaluacion: no hay benchmarks academicos publicados en la informacion proporcionada, solo metricas de throughput.
- Algunas entradas de la tabla de rendimiento aparecen truncadas en la model card pero de Qualcomm Dragonwing.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Cosmos-Reason2-2B
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Articulo citado (arXiv): https://arxiv.org/abs/2503.15558
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/cosmos_reason2_2b
- Ficha en Qualcomm AI Hub: https://aihub.qualcomm.com/models/cosmos_reason2_2b
- Guia de inicio de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- GGUF Q4_K_M en Hugging Face: https://huggingface.co/apolo13x/Cosmos-Reason2-2B-GGUF/resolve/main/Cosmos-Reason2-2B-Q4_K_M.gguf
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
