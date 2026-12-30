# Xylolabs/kanana-2-1.3b-instruct-Mobilint-ARIES

## Resumen

kanana-2-1.3b-instruct-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo de lenguaje kakaocorp/kanana-2-1.3b-instruct, preparado por Xylolabs para ejecutarse en el acelerador NPU Mobilint ARIES (MLA100). No es un modelo entrenado desde cero: es una compilación y cuantización W8A16 del modelo instruct de 1,3B de la familia Kanana-2 de Kakao, pensada para despliegue en hardware NPU dedicado en lugar de GPU.

El modelo base Kanana-2-1.3B deriva del Kanana-2-3B mediante un pipeline de poda en cascada y destilación, y emplea Sliding Window Attention (SWA) para reducir el consumo de memoria del KV-cache manteniendo un contexto de hasta 32K tokens. Está orientado a coreano e inglés y a tareas de generación de texto e instrucciones.

Su relevancia radica en que demuestra un flujo de despliegue en NPU de bajo consumo (perfil de 1,23 GiB de DRAM en el NPU y 35,80 tok/s en decodificación) con una pérdida de calidad medida muy baja frente a la referencia FP32 (KL de 0,0055 en WikiText-2 y 0,0047 en chat EN+KO). Es una alternativa interesante para entornos edge, pero con restricciones de licencia notables para uso comercial.

## Especificaciones tecnica

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Sliding Window Attention (SWA), derivado por poda en cascada y destilacion |
| Parametros totales | 1,3 mil millones (modelo base Kanana-2-1.3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 32K tokens (modelo base) |
| Tipos de cuantizacion | W8A16 (Global8) en formato mxqpack; el repo tambien menciona una variante W8A16o16 |
| Idiomas soportados | ko (coreano), en (ingles) |
| Licencia | xylolabs-proprietary-1.0 (Xylolabs Proprietary License 1.0) sobre los ficheros compilados; modelo original bajo Kanana Open License Agreement |
| Formato de pesos | mxqpack (bundle para runtime NPU ARIES) |

## Arquitectura y entrenamiento

El modelo base kakaocorp/kanana-2-1.3b-instruct pertenece a la segunda generación de SLM de Kakao. Kanana-2-3B se preentrenó desde cero en clústeres TPU y se ajustó posteriormente con supervised fine-tuning y reinforcement learning. Kanana-2-1.3B se obtiene de ese 3B mediante poda en cascada y destilación, e incorpora Sliding Window Attention para reducir el KV-cache y habilitar contextos largos de hasta 32K tokens.

La versión de Xylolabs no añade entrenamiento: es una compilación del checkpoint Instruct (commit `bf4786aa2a`) con mblt-open-compiler (build de desarrollo anterior a `v0.1.1`) y cuantización W8A16 (Global8). Se ejecuta con mblt-open-runtime v0.1.5 o superior y aries-open-driver 1.15.0 en /dev/aries0. No se han detallado la composición del dataset ni el número de tokens de entrenamiento en la información disponible; la model card solo indica que no se usaron datos de usuario de Kakao.

## Capacidades

- Generación de texto e instrucciones en coreano e inglés.
- Razonamiento y seguimiento de instrucciones (el modelo base fue ajustado con SFT y RL).
- Conversación en formato chat (se muestra un ejemplo con `--chat` en aries-rt).
- Decodificación autoregresiva con soporte de pooling de prefill batcheado (Global8, M=64).
- Inferencia en contexto largo (hasta 32K tokens) gracias a SWA.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Despliegue en dispositivos edge con NPU Mobilint ARIES: el paquete `.mxqpack` está compilado para el runtime aries-rt y ocupa 1,23 GiB de DRAM en el NPU, lo que lo hace apto para entornos sin GPU.
- Chat local en coreano e inglés: el formato chat y los ejemplos de prompt en coreano indican su uso como asistente conversacional en dispositivos de usuario final.
- Traducción y generación de contenido entre coreano e inglés: el modelo soporta ambos idiomas y el modelo base fue entrenado para instrucciones multilingües.
- Inferencia de baja latencia en hardware embebido: TTFT@13 de 67,9 ms y 35,80 tok/s en decodificación permiten respuestas interactivas en periféricos.
- Prototipado de aplicaciones SLM en NPU: la disponibilidad de un runtime y driver abiertos permite integrar el modelo en pipelines propios sin dependencia de CUDA.
- Evaluación de cuantización W8A16: las métricas de KL (0,0055 Wiki / 0,0047 Chat) permiten usar el bundle como caso de estudio para validar cuantización en NPU.
- No se documentan casos de uso de tool calling, agentes o visión en la información proporcionada.

## Benchmarks y rendimiento

| Métrica | Valor | Entorno |
|---|---|---|
| Tamaño del fichero | 1,66 GB | W8A16 (Global8) |
| DRAM en NPU | 1,23 GiB | — |
| WikiText-2 KL (256 tokens) | 0,0055 (96,09 % top-1) | vs Hugging Face FP32 |
| Chat KL EN+KO | 0,0047 (97,66 % top-1) | vs Hugging Face FP32 |
| Throughput decodificación | 35,80 tok/s (`tg128`) | greedy decode |
| TTFT@13 | 67,9 ms | — |

Medido en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, Global8 8-core batched prefill M=64). Los hashes y salidas completas están en BENCHMARKS.md y el repositorio npu-benchmarks. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES (MLA100) accesible como /dev/aries0; el bundle no está pensado para GPU.
- DRAM en NPU: 1,23 GiB; tamaño del fichero .mxqpack: 1,66 GB.
- Software requerido: aries-open-driver 1.15.0 y mblt-open-runtime v0.1.5 o superior.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible; el formato mxqpack no es un formato GGUF/safetensors estándar.
- Opciones de despliegue documentadas: aries-rt (comando `aries-rt pack-llm` con `--chat` y `--max-tokens`).
- Latencia y throughput de referencia: 35,80 tok/s en `tg128` y TTFT@13 de 67,9 ms (medidos en Ryzen 5 9600X, 64 GB DDR5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kanana-2-1.3b-instruct-Mobilint-ARIES (este) | 1,3B | 32K | Xylolabs Proprietary 1.0 + Kanana Open License | HF (bundle NPU) |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | 32K | Kanana Open License Agreement | HF |
| kakaocorp/kanana-2-3b-instruct | 3B | 32K (no confirmado) | Kanana Open License Agreement | HF |

No se dispone de comparativas de rendimiento frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: el bundle compilado se distribuye bajo Xylolabs Proprietary License 1.0; el modelo original lo hace bajo Kanana Open License Agreement, que permite desarrollo y servicios propios, pero la distribución comercial embebida en dispositivos de terceros requiere una licencia separada de Kakao Corp.
- El uso debe cumplir las leyes aplicables y las Guidelines for Responsible AI de Kakao; esta obligación se extiende a terceros a los que se transfieran los ficheros.
- Proyecto comunitario independiente: no está afiliado, avalado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Sólo coreano e inglés; no hay declaración de otros idiomas.
- Riesgo de alucinación inherente a un SLM de 1,3B, aunque no se cuantifica en la información disponible.
- La compilación se hizo con un build de desarrollo de mblt-open-compiler anterior a v0.1.1, lo que puede afectar a la reproducibilidad.
- El formato mxqpack está atado al runtime y driver de Mobilint ARIES; no es portable a GPU ni a stacks estándar como vLLM, llama.cpp u Ollama.
- No se documentan capacidades de tool calling, agentes ni visión; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-1.3b-instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-1.3b-instruct-mobilint-aries/
- Repositorio mblt-open-suite: https://github.com/XylolabsInc/mblt-open-suite
- Repositorio mblt-open-compiler: https://github.com/XylolabsInc/mblt-open-compiler
- Repositorio mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarking NPU: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Guías de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
