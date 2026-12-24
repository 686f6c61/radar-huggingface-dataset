# Xylolabs/kanana-2-1.3b-instruct-Mobilint-ARIES

## Resumen

Kanana-2-1.3b-instruct-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo kakaocorp/kanana-2-1.3b-instruct, preparado por Xylolabs Inc. (autor de la cuenta `Xylolabs`) para ejecutarse en aceleradores NPU Mobilint ARIES (MLA100). Se distribuye como un único conjunto de pesos en precisión W8A16 (variante `global8`) de 1,66 GB, pensado para despliegue en dispositivo o en servidor con una NPU MLA100 en lugar de una GPU convencional.

Kanana-2-1.3B pertenece a la segunda serie de Small Language Models de Kakao, derivada de Kanana-2-3B mediante un proceso de poda en cascada y destilación (3B → 2B → 1.3B → 0.9B). Adopta atención de ventana deslizante en un esquema híbrido 3:1 (capas SWA y capas de atención completa), con ventana de 1024 tokens, y soporta de forma nativa contextos de hasta 32 768 tokens, lo que reduce el uso de caché KV en torno a un 72,7 % a 32K según la documentación del modelo base.

La ficha resulta relevante para desarrolladores que evaluan alternativas de inferencia fuera de GPU: el paquete incluye artefactos de compilación y runtime específicos (aries-open-compiler, aries-open-runtime, aries-open-driver) y métricas medidas en hardware real (35,80 tok/s en generación y 67,9 ms de TTFT con `M=64` de prefill). La licencia es la Kanana Open License, con restricciones para distribución comercial embebida en dispositivos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida: 3:1 entre capas de atención de ventana deslizante (ventana 1024, RoPE) y capas de atención completa (YaRN) |
| Parametros totales | 1,3 mil millones (modelo base); cuantizado a W8A16 en este paquete |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | hasta 32 768 tokens (soporte nativo del modelo base) |
| Tipos de cuantizacion | W8A16 (variante `global8`, bundle `mxqpack`); pesos en 8 bits y activaciones en 16 bits |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | `.mxqpack` para NPU Mobilint ARIES (MLA100); el modelo base original usa safetensors |
| Tamano del paquete | 1,66 GB en disco; 1,23 GiB de DRAM en la NPU |
| Libreria | `mobilint` (runtime `aries-rt` / `aries-open-runtime`) |
| Modelo base | `kakaocorp/kanana-2-1.3b-instruct` (revision `bf4786aa2a`) |
| Fecha de publicacion | 20 de diciembre de 2026 (actualizado el 22 de diciembre de 2026) |

## Arquitectura y entrenamiento

El modelo base, Kanana-2-3B, se preentrenó desde cero en clústeres de TPU y se refinó con un enfoque de posentrenamiento que combina ajuste supervisado (SFT) y aprendizaje por refuerzo (RL). La versión de 1,3 mil millones de parámetros se obtiene mediante poda en cascada y destilación progresiva desde el 3B (3B → 2B → 1,3B → 0,9B), lo que reduce el coste computacional manteniendo el comportamiento del modelo mayor. Kakao indica que no se utilizaron datos de usuarios de la compañía durante el preentrenamiento ni el posentrenamiento.

La innovación arquitectónica principal es el esquema de atención híbrido 3:1: tres capas de atención de ventana deslizante por cada capa de atención completa. La ventana mide 1024 tokens y reduce las lecturas de caché KV por token, lo que según la model card supone una disminución de hasta ~72,7 % del uso de caché KV a 32K de contexto frente a un modelo de atención completo. Las capas de ventana deslizante conservan RoPE mientras que las capas de atención completa aplican YaRN para preservar el alcance de contexto. Además, el tokenizer de Kanana-2 mejora la eficiencia de tokenización del coreano más de un 30 % respecto a la generación anterior.

Sobre el bundle ARIES: este repositorio no contiene el entrenamiento original, sino la cuantización y empaquetado del modelo base con `aries-open-compiler` (`ce5b43b`) para `aries-open-runtime` (`>= 2933c50`) y `aries-open-driver` (`13c3856`). La cuantización es W8A16 con la variante Global8 y configuración de prefill en lote de 8 núcleos con `M=64`.

## Capacidades

- Generación de texto en coreano e inglés con instrucciones en formato chat.
- Razonamiento e instrucciones paso a paso, según la descripción del modelo base como instruct.
- Atención de contexto largo de hasta 32 768 tokens, con baja huella de caché KV gracias a la atención híbrida.
- Inferencia eficiente en NPU: el paquete `mxqpack` está compilado para el acelerador Mobilint MLA100 y se ejecuta mediante `aries-rt`.
- Modo chat en el runtime: el comando de ejemplo usa `--chat` con un prompt en coreano.
- No hay evidencia en la información disponible de soporte de tool calling, capacidades de agente multi-paso, visión o audio en este paquete.
- El modelo base pertenece a la familia Kanana-2 SLM, que incluye variantes base e instruct de 3B, 1,3B y 0,9B.

## Casos de uso

- Inferencia en dispositivo con NPU: el paquete está diseñado para ejecutarse en una NPU MLA100 con 1,23 GiB de DRAM, lo que permite desplegar un modelo de 1,3B en equipos sin GPU.
- Asistentes de voz o texto para coreano e inglés: el tokenizer de Kanana-2 mejora más de un 30 % la eficiencia de tokenización del coreano, lo que reduce tokens por frase en aplicaciones de chat locales.
- Procesamiento de documentos largos en local: con 32 768 tokens de contexto y un caché KV reducido (~72,7 % menos a 32K en el modelo base), se pueden resumir o consultar documentos extensos sin GPU.
- Servicios de generación de texto en borde (edge): el throughput medido de 35,80 tok/s en MLA100 con prefill `M=64` permite atender peticiones interactivas con un nodo NPU.
- Evaluación comparativa de cuantización: el repo incluye KL de WikiText-2 y KL de chat frente a FP32 (0,0055 y 0,0047), útil como referencia para medir la pérdida de calidad de la cuantización W8A16.
- Prototipado de chatbots con runtime abierto: los ejemplos con `aries-rt pack-llm --chat` permiten ejecutar una conversación multi-turno básica contra `/dev/aries0`.
- Despliegue en pipelines locales de procesamiento por lotes: el prefill en lote de 8 núcleos (`Global8`) está pensado para lotes de prompts, útil en tareas offline de etiquetado o generación masiva.

## Benchmarks y rendimiento

Métricas publicadas en la model card para el paquete `kanana2_1p3b_w8a16o16_global8.mxqpack`, medidas en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill en lote `M=64` de 8 núcleos) sobre WikiText-2 de 256 tokens y prompts de chat en inglés y coreano, comparadas con FP32 en Hugging Face.

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del archivo | 1,66 GB |
| DRAM usada en NPU | 1,23 GiB |
| WikiText-2 KL | 0,0055 (96,09 % top-1) |
| Chat EN+KO KL | 0,0047 (97,66 % top-1) |
| Throughput en MLA100 | 35,80 tok/s (`tg128`) |
| TTFT | 67,9 ms con `M=64` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible para este paquete ni para el modelo base en la model card suministrada.

## Requisitos de hardware

- VRAM/DRAM: 1,23 GiB de DRAM en la NPU MLA100 para el bundle W8A16; el archivo `mxqpack` ocupa 1,66 GB en disco.
- GPU recomendadas: no aplica directamente; este paquete está compilado para la NPU Mobilint ARIES (MLA100). Para inferencia en GPU habría que usar el modelo base `kakaocorp/kanana-2-1.3b-instruct` en safetensors.
- Cabe en GPU de consumo: no disponible para este bundle; el modelo base de 1,3B en safetensors en precisión completa es compatible con GPU de consumo de 8-16 GB combinadas con cuantización GGUF, aunque no se proporcionan datos concretos en la información disponible.
- Opciones de despliegue: `aries-rt` desde `aries-open-runtime` (`v0.1.5` o posterior) con `aries-open-driver` en `/dev/aries0`. El comando de ejemplo descarga el modelo con `hf download` y lo ejecuta con `aries-rt pack-llm`.
- Latencia y throughput: 35,80 tok/s en generación (`tg128`) y TTFT de 67,9 ms con `M=64` en MLA100, según las mediciones del autor.
- Dependencias del entorno de medida: PCIe 4.0 x8, firmware 1.2.8, CPU Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / acelerador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-2-1.3b-instruct-Mobilint-ARIES (este) | 1,3B | 32 768 | `.mxqpack` / NPU MLA100 | Kanana Open License | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | 32 768 | safetensors / GPU o CPU | Kanana Open License | Hugging Face (modelo base) |
| Kanana-2-3B-Instruct | 3B | no disponible en la información suministrada | safetensors | Kanana Open License | Hugging Face (misma colección Kanana-2 SLM) |
| Kanana-2-1.3B-Base | 1,3B | 32 768 | safetensors | Kanana Open License | Hugging Face (modelo base) |
| Kanana-2-0.9B | 0,9B (referido en el pipeline de poda) | no disponible | no disponible | Kanana Open License | Referido en la model card, sin enlace directo |

No se dispone de comparativas frente a modelos de otros fabricantes (Qwen, Llama, Gemma, etc.) en la información suministrada.

## Limitaciones y advertencias

- El repositorio es un proyecto comunitario independiente y no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- Licencia Kanana Open License: la model card indica que está permitido el uso para desarrollo y servicios propios, pero la distribución comercial embebida en dispositivos de terceros requiere una licencia separada de Kakao Corp.
- El formato `.mxqpack` solo es utilizable con el runtime `aries-rt` y el driver `aries-open-driver`; no es un formato portátil para vLLM, llama.cpp, Ollama o TGI.
- Idiomas limitados a coreano e inglés; no se declara soporte para otros idiomas, incluido el español.
- La cuantización W8A16 introduce una pérdida de calidad medible frente a FP32 (KL de 0,0055 en WikiText-2 y 0,0047 en chat, con 96,09 % y 97,66 % de top-1); en tareas sensibles puede ser relevante.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar razonamiento, código o matemáticas de forma objetiva.
- Riesgo de alucinación propio de un modelo de 1,3B con posentrenamiento por RL; no se documentan mitigaciones concretas.
- El paquete se publicó el 20 de diciembre de 2026 y en el momento de la consulta tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni de validación por terceros.
- No se documentan capacidades de tool calling, agentes o multimodalidad, por lo que no se deben asumir en producción.
- Las métricas de rendimiento se obtuvieron en una configuración concreta (Ryzen 5 9600X, 64 GB DDR5, PCIe 4.0 x8, firmware 1.2.8, prefill `M=64`); otros entornos pueden variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-1.3b-instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Revision del modelo base citada (`bf4786aa2a`): https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct/tree/bf4786aa2a1908adce942d53976270132732f720
- Coleccion Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog tecnico de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de NPU del autor: https://github.com/XylolabsInc/npu-benchmarks
- Assets y repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de referencia en el repositorio: `BENCHMARKS.md`, `MANIFEST`, `LICENSE`, `NOTICE` (en la raiz del repo de Hugging Face)
