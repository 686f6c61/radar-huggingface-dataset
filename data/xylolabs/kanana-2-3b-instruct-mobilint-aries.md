# Xylolabs/kanana-2-3b-instruct-Mobilint-ARIES

## Resumen
Kanana-2-3b-instruct-Mobilint-ARIES es un paquete cuantizado del modelo instruccional Kanana-2-3B-Instruct de Kakao Corp., compilado por Xylolabs para su despliegue en la NPU Mobilint ARIES (MLA100). No se trata de un modelo nuevo, sino de una distribucion empaquetada en formato `.mxqpack`, generada con el compilador `mblt-open-compiler` y ejecutable mediante el runtime `mblt-open-runtime` sobre el driver `aries-open-driver`. El modelo base es un transformer denso de aproximadamente 3.000 millones de parametros, con etiquetas que lo vinculan a la familia Qwen3 y especializado en coreano e ingles.

La relevancia de esta ficha radica en que permite ejecutar un modelo de generacion de texto de 3B en hardware NPU dedicado con cuantizacion de pesos a 8 bits sin perder practicamente calidad frente al modelo original en FP32 (KL de WikiText de 0.0036 y 97.66 % de coincidencia top-1). El paquete ocupa 3,89 GB y consume 3,00 GiB de DRAM en la NPU, lo que facilita el despliegue en entornos de borde o dispositivos con acelerador MLA100.

La licencia es un punto critico: los archivos compilados se rigen por la Xylolabs Proprietary License 1.0, mientras que el modelo original de Kakao permite solo desarrollo y servicios propios, por lo que la distribucion comercial embebida en dispositivos de terceros exige una licencia separada de Kakao Corp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Kanana-2-3B-Instruct, etiquetado como arquitectura Qwen3) |
| Parametros totales | Aproximadamente 3.000 millones (3B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible para el paquete ARIES; el modelo base Kanana-2-3B-Instruct declara contexto de hasta 32K tokens |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits), variante Global8; paquete `kanana2_3b_w8a16o16_global8.mxqpack` |
| Idiomas soportados | Coreano (`ko`) e ingles (`en`) |
| Licencia | Xylolabs Proprietary License 1.0 para los archivos compilados; modelo original bajo Kanana Open License Agreement (solo desarrollo y servicios propios; distribucion comercial embebida en dispositivos de terceros requiere licencia de Kakao Corp.) |
| Formato de pesos | `.mxqpack` (formato propio de Mobilint/MXQ para NPU ARIES); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento
El modelo base Kanana-2-3B-Instruct pertenece a la segunda generacion de Small Language Models de Kakao. Fue preentrenado desde cero en closteres TPU y posteriormente refinado con fine-tuning supervisado y aprendizaje por refuerzo para mejorar el seguimiento de instrucciones y el razonamiento. La familia Kanana-2 SLM incluye variantes de 3B, 1,3B y 0,9B; la derivacion de 1,3B se realizo mediante poda en cascada y destilacion, con Sliding Window Attention (SWA) para reducir la memoria del KV-cache. No obstante, no se especifica en la informacion disponible que el paquete ARIES herede SWA ni la longitud de contexto efectiva en la NPU.

El paquete de Xylolabs no modifica los pesos del modelo original en cuanto a conocimiento, sino que los compila para el hardware MLA100. La cuantizacion aplicada es W8A16 con agrupacion Global8 (8 nucleos con prefill batcheado `M=64`). Las mediciones se realizaron en una NPU MLA100 por PCIe 4.0 x8, con firmware 1.2.8, CPU Ryzen 5 9600X y 64 GB de DDR5, frente al modelo en HF FP32 sobre WikiText-2 de 256 tokens y prompts de chat en ingles y coreano.

## Capacidades
- Generacion de texto en coreano e ingles.
- Seguimiento de instrucciones (modelo instruct).
- Razonamiento y resolucion de tareas de lenguaje natural.
- Capacidad de conversacion mediante el modo `--chat` del runtime `aries-rt`.
- Inferencia en NPU Mobilint ARIES (MLA100) con el formato `.mxqpack`.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso
- Despliegue de asistente conversacional en coreano: el modelo puede mantener turnos de chat en dispositivos con NPU MLA100 gracias al modo `--chat` de `aries-rt`, con un TTFT de 190,3 ms para prompts de 13 tokens.
- Generacion de texto en ingles con baja latencia: adecuado para completar respuestas breves o resumenes en entornos donde la NPU ofrece 17,22 tok/s en la prueba `tg128`, suficiente para aplicaciones interactivas.
- Prototipado de IA en borde: el paquete de 3,89 GB y 3,00 GiB de DRAM permite ejecutar un modelo de 3B en hardware dedicado sin GPU NVIDIA, util para laboratorios y pruebas de concepto con NPU.
- Evaluacion de cuantizacion W8A16: sirve como referencia para medir la perdida de calidad (KL de WikiText de 0.0036 y 97,66 % de coincidencia top-1) frente al FP32 en tareas de chat coreano/ingles.
- Generacion de contenido en coreano para servicios propios: al pertenecer al modelo base de Kakao con licencia para desarrollo y servicios propios, puede integrarse en aplicaciones internas de una organizacion, siempre que se cumplan los terminos del acuerdo original.
- Investigacion sobre eficiencia energetica en inferencia: las mediciones de 24,65 W y 1,432 J/token permiten estudiar el consumo de modelos SLM en aceleradores NPU.

## Benchmarks y rendimiento
La model card proporciona metricas de calidad y rendimiento del paquete cuantizado frente al modelo en HF FP32:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 en WikiText-2 (256 tokens) | 97,66 % |
| KL en WikiText-2 | 0,0036 |
| Coincidencia top-1 en chat EN+KO | 96,48 % |
| KL en chat EN+KO | 0,0046 |
| Throughput (`tg128`) | 17,22 tok/s |
| TTFT @13 tokens | 190,3 ms |
| Consumo | 24,65 W |
| Energia por token | 1,432 J/tok |
| Tamano del paquete | 3,89 GB |
| DRAM en NPU | 3,00 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Hardware obligatorio: NPU Mobilint ARIES (MLA100) con conexion PCIe 4.0 x8 y firmware 1.2.8 (segun las pruebas del autor).
- Memoria: 3,00 GiB de DRAM en la NPU para el paquete W8A16 Global8.
- Software: `aries-open-driver` y `aries-rt` (runtime `mblt-open-runtime` v0.1.5 o superior), `mblt-open-compiler` v0.1.1 para compilacion.
- No cabe en consumer GPU convencionales porque el formato `.mxqpack` es especifico de la NPU ARIES; no se documenta compatibilidad con CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 17,22 tok/s en `tg128` y TTFT de 190,3 ms para 13 tokens, con 24,65 W de consumo y 1,432 J por token.
- Entorno de pruebas: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy.

## Comparativa con modelos similares
Dentro de la misma familia Kanana-2 de Kakao:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Mobilint-ARIES | ~3B | No disponible en ARIES (base 32K) | 17,22 tok/s en MLA100; KL WikiText 0,0036 | Xylolabs Proprietary 1.0 + Kanana Open License | Hugging Face (Xylolabs) |
| kakaocorp/kanana-2-3b-instruct | ~3B | Hasta 32K | No disponible | Kanana Open License Agreement | Hugging Face (Kakao) |
| Kanana-2-1.3B-Instruct | ~1,3B | Hasta 32K (SWA) | No disponible | Kanana Open License Agreement | Hugging Face (Kakao) |

No se dispone de datos comparativos con otros modelos de 3B en la informacion proporcionada.

## Limitaciones y advertencias
- El paquete esta compilado exclusivamente para la NPU Mobilint ARIES (MLA100); no es ejecutable en GPU o CPU convencionales.
- La licencia Xylolabs Proprietary License 1.0 restringe el uso de los archivos compilados; el modelo original Kanana solo permite desarrollo y servicios propios, y la distribucion comercial embebida en dispositivos de terceros requiere una licencia adicional de Kakao Corp.
- El uso debe cumplir las leyes aplicables y las Guidelines for Responsible AI de Kakao, obligacion que se traslada a cualquier tercero que reciba los archivos.
- Solo se soportan coreano e ingles; no hay soporte documentado para otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 3B; no se han publicado evaluaciones de seguridad o sesgos en la informacion disponible.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- El paquete fue reconstruido el 2026-12-28 sin cambios en pesos, tamano ni resultados; las descargas anteriores siguen funcionando.
- No se documentan capacidades de tool calling, agentes, vision ni audio en el paquete.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-Mobilint-ARIES
- Modelo base Kanana-2-3B-Instruct: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/kanana-2-3b-instruct-mobilint-aries/
- Compilador mblt-open-compiler: https://github.com/XylolabsInc/mblt-open-compiler
- Runtime mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao: https://tech.kakao.com/posts/826
- Guias de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
