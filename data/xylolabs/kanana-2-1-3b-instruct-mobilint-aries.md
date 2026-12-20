# Xylolabs/kanana-2-1.3b-instruct-Mobilint-ARIES

## Resumen

Kanana-2-1.3b-instruct-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo de lenguaje pequeño kakaocorp/kanana-2-1.3b-instruct, empaquetado por Xylolabs Inc. para ejecutarse en la NPU Mobilint ARIES (MLA100). No es un modelo nuevo: es una compilación optimizada del modelo base de Kakao, con cuantización W8A16 (activaciones y salidas en 16 bits, pesos en 8 bits) y un esquema de prefill por lotes denominado Global8, destinado a aceleradores de IA dedicados en lugar de GPU convencionales.

El modelo subyacente pertenece a la serie Kanana-2 SLM de Kakao, que incluye variantes de 3B, 1,3B y 0,9B. La versión de 1,3B se obtuvo mediante un pipeline de poda en cascada y destilación a partir del modelo de 3B, e incorpora atención de ventana deslizante (SWA) para reducir el uso de caché KV en contextos largos de hasta 32.768 tokens. El paquete está orientado a despliegue en dispositivo (on-device) y soporta coreano e inglés.

Su relevancia radica en que demuestra la viabilidad de ejecutar un SLM con razonamiento e instrucciones en hardware NPU de bajo consumo (23,36 W activos, 0,653 J/token según las mediciones del autor), algo útil para entornos embebidos, edge computing y dispositivos con restricciones térmicas y energéticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención de ventana deslizante (SWA) híbrida 3:1 (capas SWA y capas de atención completa); YaRN en capas de atención completa, RoPE en capas SWA |
| Parámetros totales | 1,3B (modelo base kanana-2-1.3b-instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantización | W8A16 (pesos INT8, activaciones/salidas FP16) empaquetado en `.mxqpack` con esquema Global8 |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Kanana Open License Agreement (licencia "other"; desarrollo y servicios propios; distribución comercial embebida en dispositivos de terceros requiere licencia separada de Kakao Corp.) |
| Formato de pesos | `.mxqpack` (bundle propietario para NPU Mobilint ARIES MLA100); no se distribuyen safetensors ni GGUF en este repositorio |
| Tamaño del repositorio | 1,7 GB (bundle de 1,66 GB) |
| Memoria NPU DRAM | 1,23 GiB |
| Librería | `mobilint` (runtime `aries-rt`) |

## Arquitectura y entrenamiento

El modelo base Kanana-2-3B fue preentrenado desde cero en clústeres de TPU y posteriormente refinado mediante supervisión fine-tuning y aprendizaje por refuerzo. La variante de 1,3B se derivó del modelo de 3B mediante poda progresiva en cascada (3B → 2B → 1,3B → 0,9B) combinada con destilación, lo que permite conservar capacidades de instrucción y razonamiento en un tamaño mucho menor.

La innovación arquitectónica principal es el uso de atención de ventana deslizante con un diseño híbrido 3:1: tres capas de ventana deslizante por cada capa de atención completa. Con una ventana de 1024 tokens, se reduce la lectura de caché KV por token y se logra una disminución de hasta aproximadamente el 72,7 % del uso de caché KV a 32K de contexto frente a un modelo de atención completa. Las capas de atención completa aplican YaRN para preservar el contexto de largo alcance, mientras que las capas SWA mantienen RoPE. El tokenizador Kanana-2 mejora la eficiencia de tokenización del coreano en más del 30 % respecto a la generación anterior.

El paquete de Xylolabs añade una capa de compilación específica para la NPU MLA100 mediante `aries-open-compiler`, con un esquema de prefill por lotes Global8 de 8 núcleos y `M=64`. Según el autor, no se utilizaron datos de usuarios de Kakao ni en el preentrenamiento ni en el postentrenamiento.

## Capacidades

- Generación de texto en coreano e inglés con seguimiento de instrucciones.
- Razonamiento y resolución de problemas de varios pasos, fruto del postentrenamiento con RL.
- Conversación multi-turno con prompts de chat (el runtime incluye modo `--chat`).
- Contexto largo de hasta 32.768 tokens con caché KV reducida gracias a SWA.
- Ejecución en NPU Mobilint ARIES MLA100 mediante el runtime `aries-rt` y el driver `aries-open-driver`.
- Prefill por lotes (Global8, `M=64`) para mejorar el rendimiento en cargas concurrentes.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo puede gestionar diálogos multi-turno en coreano e inglés con un contexto de hasta 32K tokens, lo que permite mantener historiales largos sin salir de la NPU y con un consumo medido de 23,36 W activos.
- Procesamiento de documentos largos en edge: con SWA y una reducción de hasta el 72,7 % en caché KV a 32K, es adecuado para resumir o extraer información de documentos extensos en dispositivos con memoria limitada.
- Atención al cliente embebida en hardware dedicado: el paquete `.mxqpack` y el runtime `aries-rt` permiten desplegar el modelo en cajas o terminales con NPU MLA100, con un TTFT medido de 67,9 ms a 13 tokens de entrada.
- Generación de texto en tiempo real con restricciones energéticas: los 0,653 J/token y 35,80 tok/s en `tg128` lo hacen apto para aplicaciones de borde donde el presupuesto térmico es crítico.
- Prototipado de pipelines de IA en NPU: el repositorio incluye `BENCHMARKS.md`, `MANIFEST` y el proyecto `npu-benchmarks`, útiles para validar latencia, calidad y consumo antes de pasar a producción.
- Evaluación de cuantización W8A16: con una pérdida de calidad medida de KL 0,0055 en WikiText-2 (96,09 % top-1) y KL 0,0047 en prompts de chat EN+KO (97,66 % top-1) frente a FP32, sirve como referencia para estudiar el impacto de la cuantización en SLM.
- Integración en dispositivos de terceros: siempre que se obtenga la licencia comercial correspondiente de Kakao Corp., el modelo puede embeberse en productos de terceros con NPU ARIES.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, Global8 con prefill por lotes `M=64`), evaluadas sobre WikiText-2 de 256 tokens y prompts de chat EN+KO frente a Hugging Face FP32:

| Métrica | Valor |
|---|---|
| Precisión | W8A16 (Global8) |
| Tamaño del bundle | 1,66 GB |
| NPU DRAM | 1,23 GiB |
| WikiText-2 KL | 0,0055 (96,09 % top-1) |
| Chat EN+KO KL | 0,0047 (97,66 % top-1) |
| Throughput (`tg128`) | 35,80 tok/s |
| TTFT a 13 tokens | 67,9 ms |
| Consumo activo | 23,36 W |
| Energía por token | 0,653 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU requerida: Mobilint ARIES (MLA100), accesible en `/dev/aries0`.
- Memoria NPU DRAM: 1,23 GiB para el bundle W8A16 Global8.
- Software: `aries-open-driver` (commit 13c3856), `aries-open-runtime` (>= 2933c50) y `aries-open-compiler` (ce5b43b).
- No es ejecutable en GPU convencionales (A100, H100, RTX 4090) ni en consumer GPU con llama.cpp, Ollama, vLLM o TGI, ya que el formato `.mxqpack` es específico de la NPU MLA100.
- Entorno de referencia del autor: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, PCIe 4.0 x8.
- Latencia y throughput medidos: TTFT de 67,9 ms a 13 tokens y 35,80 tok/s en `tg128` con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-1.3b-instruct-Mobilint-ARIES (este) | 1,3B | 32K | `.mxqpack` para NPU MLA100 | Kanana Open License | Hugging Face (Xylolabs) |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | 32K | Pesos originales (no especificado en la información disponible) | Kanana Open License | Hugging Face (Kakao) |
| kakaocorp/kanana-2-3b-instruct | 3B | No disponible en la información proporcionada | Pesos originales | Kanana Open License | Hugging Face (Kakao) |
| kanana-2-1.3b-base | 1,3B | 32K | Pesos originales | Kanana Open License | Hugging Face (Kakao) |

La comparativa se limita a la familia Kanana-2 porque la información proporcionada no incluye datos de modelos de otros fabricantes con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El paquete solo funciona en NPU Mobilint ARIES (MLA100); no hay soporte documentado para GPU, CPU ni otros aceleradores.
- La licencia Kanana Open License restringe la distribución comercial embebida en dispositivos de terceros, que requiere una licencia separada de Kakao Corp.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Solo se soportan coreano e inglés; no hay información sobre otros idiomas.
- No se documentan capacidades de tool calling, function calling, visión ni audio.
- Riesgo de alucinación inherente a un SLM de 1,3B; no se han publicado evaluaciones de seguridad o sesgo en la información disponible.
- Los benchmarks publicados se limitan a métricas de fidelidad de cuantización (KL, top-1) y rendimiento en NPU; no hay resultados de tareas estándar como MMLU o HumanEval.
- El modelo base fue sometido a poda y destilación desde 3B, lo que puede implicar pérdida de capacidades frente al modelo original.
- La fecha de creación del repositorio (2026-12-20) y la versión de firmware (1.2.8) indican que el ecosistema de runtime puede estar en evolución; conviene fijar versiones de `aries-open-runtime` y `aries-open-driver`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-1.3b-instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Repositorio del modelo base (commit): https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct/tree/bf4786aa2a1908adce942d53976270132732f720
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
