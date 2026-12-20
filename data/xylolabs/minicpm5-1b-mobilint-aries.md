# Xylolabs/MiniCPM5-1B-Mobilint-ARIES

## Resumen
MiniCPM5-1B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo openbmb/MiniCPM5-1B, preparado por Xylolabs Inc. para ejecutarse sobre la NPU Mobilint ARIES (MLA100). El modelo base es un transformer denso tipo `LlamaForCausalLM` de 1.080.632.832 parametros totales (679.552.512 sin contar embeddings), 24 capas y atencion con GQA de 16 cabezas, pensado para despliegue local y en dispositivos con recursos limitados.

La relevancia de este artefacto concreto no esta en el modelo en si, sino en el empaquetado: un bundle W8A16 con precision de activaciones y salidas de 16 bits, compilado con `aries-open-compiler` para el runtime `aries-open-runtime` y el driver `aries-open-driver`. Segun las mediciones del autor sobre una MLA100 (PCIe 4.0 x8, firmware 1.2.8), el bundle ocupa 1,31 GB en disco, 857 MiB de DRAM de la NPU, y alcanza 51,94 tok/s con un TTFT de 79 ms a 128 tokens y un consumo de 17,75 W (0,342 J/token).

El modelo base incorpora razonamiento hibrido mediante plantilla de chat con etiquetas think, conmutables con `enable_thinking`, y se distribuye bajo licencia Apache-2.0. El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Mobilint, Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`LlamaForCausalLM`) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (Global8), formato propietario `.mxqpack` |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES MLA100) |

Datos adicionales del modelo base: 24 capas, GQA con 16 cabezas de atencion, 679.552.512 parametros sin embeddings.

## Arquitectura y entrenamiento
El modelo base MiniCPM5-1B es un transformer causal denso con arquitectura estandar `LlamaForCausalLM`, de 24 capas y atencion con grouped-query attention (16 cabezas de atencion). La model card del modelo base indica que la version final BF16 se postentreno con RL y OPD (on-policy distillation), y que existen checkpoints intermedios: `MiniCPM5-1B-SFT` (solo SFT, antes de RL/OPD) y `MiniCPM5-1B-Base` (solo preentrenamiento). El numero de tokens de entrenamiento, la composicion del dataset y los detalles de RLHF/DPO no estan disponibles en la informacion proporcionada.

Sobre el artefacto cuantizado: Xylolabs aplica una cuantizacion W8A16 en modo `Global8`, con prefill batcheado en 8 nucleos y `M=64`. La evaluacion de calidad se midio frente a la version Hugging Face FP32 sobre WikiText-2 de 256 tokens y prompts de chat en ingles y coreano, obteniendo una divergencia KL de 0,0029 (94,53% de coincidencia top-1) en WikiText-2 y 0,0044 (96,09% top-1) en chat. El bundle se compila con `aries-open-compiler` y se ejecuta con `aries-open-runtime` sobre el dispositivo `/dev/aries0`.

## Capacidades
- Generacion de texto autoregresiva en ingles, chino y otros idiomas (etiqueta `multilingual`).
- Razonamiento hibrido: la plantilla de chat del modelo base incluye etiquetas think y se puede activar o desactivar con `enable_thinking`, permitiendo usar el mismo checkpoint como asistente rapido o como razonador deliberado.
- Uso de herramientas y agentes: la model card del modelo base destaca ventajas en "agentic tool use", generacion de codigo y razonamiento dificil dentro de su clase de tamano.
- Generacion de codigo y tareas de programacion.
- Ejecucion en NPU: el bundle esta optimizado para inferencia en la NPU Mobilint MLA100 mediante el runtime `aries-rt`.
- Inferencia por lotes en prefill (hasta `M=64` con configuracion `Global8` de 8 nucleos).

## Casos de uso
- Asistentes locales en dispositivos con NPU Mobilint ARIES: el bundle permite ejecutar un LLM de 1B en la MLA100 con 857 MiB de DRAM de NPU y 17,75 W de consumo, adecuado para equipos de escritorio o embebidos con esa aceleradora.
- Razonamiento en el borde con modo thinking: activando `enable_thinking` se obtiene un modo deliberado para tareas de logica o matematicas sin cambiar de checkpoint; desactivandolo se reduce la latencia para respuestas rapidas.
- Agentes de uso de herramientas en local: la model card del modelo base senala el uso de herramientas como punto fuerte de la clase 1B, por lo que puede integrarse en flujos de function calling en entornos sin conexion.
- Generacion de codigo asistida en IDE o pipelines locales: con 1B de parametros y 51,94 tok/s en MLA100, es viable para autocompletado y generacion de fragmentos cortos en maquinas de desarrollo.
- Chat multilingue (ingles, chino y otros): util para interfaces conversacionales en entornos con requisitos de privacidad donde no se puede enviar trafico a la nube.
- Evaluacion y prototipado de despliegues en NPU: el paquete incluye benchmarks reproducibles (`BENCHMARKS.md`, `MANIFEST` con hashes SHA-256) que sirven para validar la fidelidad de la cuantizacion W8A16 frente a FP32 antes de pasar a produccion.
- Educacion e investigacion sobre cuantizacion para aceleradores: el par `aries-open-compiler` / `aries-open-runtime` es codigo abierto y permite estudiar el flujo de compilacion de un LLM a un formato propietario de NPU.

## Benchmarks y rendimiento

Metricas del bundle medidas por el autor sobre Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, prefill batcheado `Global8` con `M=64`):

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano en disco | 1,31 GB |
| DRAM de la NPU | 857 MiB |
| Calidad WikiText-2 (256 tokens) | KL 0,0029, 94,53% top-1 frente a FP32 |
| Calidad chat EN+KO | KL 0,0044, 96,09% top-1 frente a FP32 |
| Throughput | 51,94 tok/s |
| TTFT a 128 tokens | 79 ms |
| Consumo | 17,75 W |
| Energia por token | 0,342 J/tok |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este artefacto. La model card del modelo base menciona una comparativa radar por dominio y afirma SOTA en la clase 1B dentro de su conjunto de comparacion, pero no incluye cifras numericas en la informacion proporcionada.

## Requisitos de hardware
- Acelerador: NPU Mobilint ARIES (MLA100) con conexion PCIe 4.0 x8 y firmware 1.2.8 o compatible.
- Memoria del dispositivo: 857 MiB de DRAM de la NPU para el bundle W8A16.
- Almacenamiento: 1,31 GB para el fichero `.mxqpack` (el repositorio completo ocupa 1,3 GB).
- Software: `aries-open-driver` y `aries-rt` de `aries-open-runtime`, con el dispositivo expuesto en `/dev/aries0`.
- CPU y RAM del host (segun la configuracion de referencia): Ryzen 5 9600X y 64 GB DDR5; no se especifica un minimo.
- No cabe en GPU de consumo: el formato `.mxqpack` es especifico de la NPU MLA100 y no es compatible con CUDA, ROCm ni Metal.
- Opciones de despliegue: `aries-rt pack-llm` con el fichero `.mxqpack` (modo `--chat`, `--prompt`, `--max-tokens`). Para GPU/CPU convencionales existen variantes del modelo base: GGUF (llama.cpp, Ollama, LM Studio) y MLX 4-bit para Apple Silicon.
- Latencia y throughput medidos: 51,94 tok/s, TTFT de 79 ms a 128 tokens, 17,75 W y 0,342 J/token en la MLA100 de referencia.
- No se dispone de datos de latencia o throughput en otras configuraciones de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-Mobilint-ARIES | 1,08B (denso) | No disponible | `.mxqpack` para NPU Mobilint MLA100 | Apache-2.0 | Hugging Face (Xylolabs) |
| openbmb/MiniCPM5-1B | 1,08B (denso) | No disponible | BF16 safetensors | Apache-2.0 | Hugging Face, ModelScope |
| openbmb/MiniCPM5-1B-GGUF | 1,08B (denso) | No disponible | GGUF para llama.cpp/Ollama/LM Studio | Apache-2.0 | Hugging Face, ModelScope |
| openbmb/MiniCPM5-1B-MLX | 1,08B (denso) | No disponible | MLX 4-bit para Apple Silicon | Apache-2.0 | Hugging Face, ModelScope |

La comparativa directa con modelos de otros fabricantes en la clase 1B (por ejemplo, familias de 1B a 1,5B de parametros) no esta disponible en la informacion proporcionada: no se aportan cifras de benchmarks que permitan una comparacion cuantitativa. La diferencia principal entre las variantes listadas es el destino de ejecucion: el artefacto de Xylolabs es el unico orientado a la NPU MLA100, mientras que GGUF y MLX cubren CPU, GPU de consumo y Apple Silicon.

## Limitaciones y advertencias
- Dependencia de hardware propietario: el bundle solo se ejecuta en la NPU Mobilint ARIES MLA100 con `aries-open-driver` y `aries-rt`; no es portable a GPU ni CPU.
- La cuantizacion W8A16 introduce una perdida de calidad medible: 94,53% de coincidencia top-1 en WikiText-2 y 96,09% en chat frente a FP32, segun las mediciones del autor. Para tareas sensibles a la fidelidad exacta conviene validar con el modelo base en BF16.
- El proyecto es una iniciativa comunitaria independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc., y "Mobilint" y "ARIES" son marcas registradas de Mobilint, Inc.
- Los datos de rendimiento proceden de una unica configuracion de referencia (Ryzen 5 9600X, 64 GB DDR5, firmware 1.2.8, decodificacion greedy); no hay datos de variabilidad entre unidades ni de otras configuraciones.
- La longitud de contexto no esta disponible en la informacion proporcionada, por lo que no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Al ser un modelo de 1B, la tasa de alucinacion en conocimiento factual y el rendimiento en razonamiento complejo son inferiores a los de modelos de mayor tamano; la model card del modelo base solo reivindica SOTA dentro de su clase de tamano.
- Idiomas: la model card declara ingles, chino y multilingue, pero la evaluacion de calidad del bundle solo cubre WikiText-2 en ingles y prompts de chat en ingles y coreano; no hay evaluacion para espanol.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero se deben conservar los avisos de licencia y el fichero NOTICE del proyecto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-Mobilint-ARIES
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Modelo base (revision ac83f813ba): https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- MiniCPM5-1B-SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- MiniCPM5-1B-Base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- MiniCPM5-1B-GGUF: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- MiniCPM5-1B-MLX: https://huggingface.co/openbmb/MiniCPM5-1B-MLX
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- Documentacion MiniCPM (chino): https://openbmb.cn/docs/
- UltraData: https://ultradata.openbmb.cn/
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de la NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Papers referenciados en las etiquetas: arXiv 2602.09003, arXiv 2512.16649, arXiv 2604.13016 (sin enlace directo en la informacion disponible)
