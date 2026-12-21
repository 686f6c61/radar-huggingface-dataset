# Xylolabs/LFM3-1.7B-Mobilint-ARIES

## Resumen

LFM3-1.7B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo LiquidAI/LFM3-1.7B, preparado específicamente para ejecutarse en las NPU Mobilint ARIES (MLA100). El trabajo lo firma Xylolabs Inc. como proyecto comunitario independiente, no afiliado a Mobilint, y se apoya en su cadena de herramientas abierta (`aries-open-compiler`, `aries-open-runtime`, `aries-open-driver`) para compilar y ejecutar el modelo sobre el acelerador `/dev/aries0`.

El modelo base, LFM3-1.7B de Liquid AI, es un transformer de 1.700 millones de parámetros con capa de convolución corta (`shortconv`), orientado a generación de texto multilingüe (12 idiomas, incluido español). Esta variante concreta convierte el checkpoint original en BF16 a precisión W8A16/O16 y lo empaqueta en un único fichero de 2,30 GB con un DRAM de NPU de 1,63 GiB.

Su relevancia radica en que ofrece una ruta de despliegue en hardware de bajo consumo (23,76 W activos, 0,781 J/token) con una degradación de calidad muy contenida frente al modelo FP32 (KL de 0,0023 en WikiText-2 y 0,0031 en chat EN+KO, con retención de top-1 superior al 96 %). Es, por tanto, una opción para inferencia local en NPU con requisitos energéticos reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con convolución corta (`shortconv`), derivada de LiquidAI/LFM3-1.7B |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16/O16 (Global8, 8 núcleos, prefill batcheado M=64) en formato `.mxqpack` |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th |
| Licencia | LFM Open License v1.0 (`lfm1.0`); uso comercial por entidades con ingresos anuales ≥ 10 M USD requiere licencia separada de Liquid AI, Inc. |
| Formato de pesos | `.mxqpack` (bundle propietario para NPU Mobilint ARIES); checkpoint base original en BF16 |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura transformer con una capa de convolución corta (`shortconv`) que reduce el coste de atención en secuencias largas. Esta variante no ha sido reentrenada: Xylolabs ha tomado el checkpoint BF16 publicado por Liquid AI (commit `f72dfe953f`) y lo ha cuantizado a W8A16/O16, empaquetándolo con el compilador `aries-open-compiler` (commit `aa00f0a`) para el runtime `aries-open-runtime` (≥ `ac6bfd3`) y el driver `aries-open-driver` (`13c3856`).

La cuantización utiliza una estrategia `Global8` con prefill batcheado de 8 núcleos (M=64) sobre la NPU MLA100. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable de este paquete es la cadena de compilación abierta que traduce el grafo del transformer a instrucciones ejecutables en la NPU, con métricas de fidelidad publicadas frente al modelo FP32.

## Capacidades

- Generación de texto en 12 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita y tailandés).
- Conversación multi-turno con plantilla de chat (invocable mediante `--chat` en `aries-rt`).
- Razonamiento y generación de código: capacidades heredadas del modelo base LFM3-1.7B, aunque no se documentan métricas específicas en esta ficha.
- Ejecución en NPU Mobilint ARIES (MLA100) con decodificación greedy y prefill batcheado.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (pipeline `text-generation`).

## Casos de uso

- Asistente conversacional en dispositivo con NPU: el modelo puede atender diálogos multi-turno en los 12 idiomas soportados ejecutándose en una MLA100 con 1,63 GiB de DRAM de NPU y 23,76 W activos, lo que lo hace apto para equipos de escritorio o edge con presupuesto térmico limitado.
- Generación de texto en tiempo real con baja latencia: con un TTFT de 140,8 ms a 128 tokens y 30,41 tok/s en `tg128`, es adecuado para autocompletado y respuestas interactivas en aplicaciones locales.
- Procesamiento multilingüe en entornos con restricciones de conectividad: al cubrir español, árabe, chino, japonés, coreano y vietnamita, sirve para traducción y resumen en escenarios offline donde no se puede recurrir a APIs en la nube.
- Prototipado de pipelines de IA en NPU: los repositorios `aries-open-compiler`, `aries-open-runtime` y `aries-open-driver` permiten a desarrolladores integrar el modelo en flujos de compilación y despliegue reproducibles sobre `/dev/aries0`.
- Evaluación de fidelidad de cuantización: las métricas publicadas (KL 0,0023 en WikiText-2, 97,27 % top-1; KL 0,0031 en chat EN+KO, 96,48 % top-1) permiten usar este paquete como referencia para comparar estrategias de cuantización W8A16/O16 frente al modelo FP32.
- Investigación en eficiencia energética: el consumo medido (0,781 J/token, 20,47 W de media completa) lo convierte en una plataforma útil para estudios de coste energético por token en inferencia local.
- Despliegue en entornos con requisitos de licencia controlada: al heredar la LFM Open License v1.0, encaja en organizaciones por debajo del umbral de 10 M USD de ingresos anuales que necesitan uso comercial sin licencia adicional.

## Benchmarks y rendimiento

Métricas del bundle `lfm3_1p7b_w8a16o16_global8.mxqpack` medidas en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy) frente al modelo FP32 de Hugging Face:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del fichero | 2,30 GB |
| DRAM de NPU | 1,63 GiB |
| WikiText-2 KL (256 tokens) | 0,0023 (97,27 % top-1) |
| Chat EN+KO KL | 0,0031 (96,48 % top-1) |
| Throughput (`tg128`) | 30,41 tok/s |
| TTFT a 128 tokens | 140,8 ms |
| Consumo activo | 23,76 W (20,47 W media completa) |
| Eficiencia | 0,781 J/token |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100), accesible como `/dev/aries0`.
- DRAM de NPU requerida: 1,63 GiB para el bundle W8A16/O16.
- Tamano en disco: 2,30 GB para el fichero `.mxqpack`.
- Entorno de referencia medido: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, PCIe 4.0 x8, firmware 1.2.8.
- GPU consumer (RTX 4090, etc.): no aplica; el bundle está compilado exclusivamente para la NPU MLA100 y no se distribuye en formatos GGUF, safetensors ni similares.
- Opciones de despliegue: `aries-rt` (runtime `aries-open-runtime` ≥ `ac6bfd3`) con `aries-open-driver` (`13c3856`) y el compilador `aries-open-compiler` (`aa00f0a`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 30,41 tok/s en `tg128` y TTFT de 140,8 ms a 128 tokens, con decodificación greedy y prefill batcheado Global8 (M=64).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Mobilint-ARIES (este) | 1,7 B | No disponible | `.mxqpack` (NPU MLA100) | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | No disponible | BF16 (safetensors) | LFM Open License v1.0 | Hugging Face |
| Alternativas de ~1,7 B en GGUF (p. ej. Llama, Qwen) | ~1,7 B | No disponible | GGUF | Variable | Hugging Face |

La comparativa con modelos de terceros no está disponible en la información proporcionada; no se han publicado métricas comparativas frente a otros modelos de tamaño similar.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el bundle solo se ejecuta en la NPU Mobilint ARIES (MLA100) mediante los drivers y el runtime de Xylolabs; no es portable a GPU ni CPU sin recompilación.
- Licencia: la LFM Open License v1.0 exige una licencia separada de Liquid AI, Inc. para entidades con ingresos anuales de 10 M USD o más; conviene revisar el fichero `LICENSE` antes de uso comercial.
- Proyecto comunitario no oficial: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual ni de seguridad en la información disponible.
- Sesgos: no se han publicado análisis de sesgos del modelo base ni de la variante cuantizada.
- Contexto: la longitud máxima de contexto no está disponible, lo que impide garantizar el comportamiento en conversaciones largas.
- Idiomas: aunque se listan 12 idiomas, no hay métricas por idioma; el único benchmark de chat publicado es EN+KO.
- Métricas de benchmarks estándar (MMLU, HumanEval, GSM8K): no disponibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del compilador: https://github.com/XylolabsInc/aries-open-compiler
- Repositorio del runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio del driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Consola de API: https://console.liquid.ai/dashboard
- Paper referenciado (arXiv:2612.00514): https://arxiv.org/abs/2612.00514
