# Xylolabs/kanana-2-3b-instruct-Mobilint-ARIES

## Resumen

Kanana-2-3B-Instruct-Mobilint-ARIES es un paquete cuantizado del modelo de lenguaje Kakaocorp/kanana-2-3b-instruct, empaquetado por Xylolabs Inc. en formato `.mxqpack` para su ejecución en la NPU Mobilint ARIES (MLA100). El modelo base es un SLM de 3.000 millones de parámetros desarrollado por Kakao Corp., entrenado desde cero en clústeres de TPU y afinado mediante supervisión y aprendizaje por refuerzo para tareas de instrucción y razonamiento. Soporta coreano e inglés y dispone de una ventana de contexto nativa de 32.768 tokens.

El paquete concreto publicado emplea cuantización W8A16 con la variante Global8 de 8 núcleos y se distribuye como bundle de 3,89 GB con 3,00 GiB de DRAM en la NPU. Es relevante porque permite ejecutar un modelo de 3B en hardware NPU de bajo consumo (24,65 W medidos en inferencia en vivo), con una pérdida de calidad muy contenida respecto al modelo en FP32 (KL de 0,0036 en WikiText-2 y 0,0046 en chat EN+KO).

La ficha describe tanto el modelo base como el bundle cuantizado, ya que el repositorio publicado solo contiene los artefactos de despliegue para ARIES y depende del compilador, runtime y driver abiertos de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Kanana-2; la variante 3B no usa SWA, que se reserva para los modelos 1.3B derivados) |
| Parametros totales | 3.000 millones (modelo base kanana-2-3b-instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (nativo en la serie Kanana-2) |
| Tipos de cuantizacion | W8A16 (Global8, 8-core batched prefill M=64) en formato `.mxqpack` |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Kanana Open License Agreement (licencia "other"; uso para desarrollo y servicios propios, distribución comercial embebida en dispositivos de terceros requiere licencia separada de Kakao Corp.) |
| Formato de pesos | `.mxqpack` (bundle propietario para NPU Mobilint ARIES MLA100); el modelo base se distribuye en safetensors |
| Tamano del repositorio | 3,9 GB |
| Tamano del bundle | 3,89 GB |
| DRAM en NPU | 3,00 GiB |
| Libreria / runtime | mobilint (requiere aries-open-runtime v0.1.5+, aries-open-driver v0.1.1+, aries-open-compiler v0.1.1+) |
| Hardware objetivo | Mobilint ARIES MLA100 (NPU, PCIe 4.0 x8) |

## Arquitectura y entrenamiento

El modelo base, kanana-2-3b-instruct, es un transformer decoder-only de 3B parámetros preentrenado desde cero por Kakao Corp. en clústeres de TPU. El post-entrenamiento combina supervisión fina (SFT) y aprendizaje por refuerzo (RL) para mejorar el seguimiento de instrucciones y el razonamiento. La serie Kanana-2 introduce un tokenizador propio que mejora la eficiencia de tokenización del coreano en más del 30 % respecto a la generación anterior, y soporta de forma nativa contextos de hasta 32.768 tokens. Kakao declara que no se han usado datos de usuarios de Kakao ni en preentrenamiento ni en post-entrenamiento.

Las innovaciones de SWA (Sliding Window Attention con ventana de 1024 y disposición híbrida 3:1 con capas de atención completa, con YaRN en las capas full-attention) y del pipeline de poda y destilación en cascada (3B → 2B → 1.3B → 0.9B) se aplican a los modelos derivados de 1.3B y 0.9B, no al 3B original. El bundle ARIES añade una cuantización W8A16 Global8 generada con aries-open-compiler, con validación cualitativa (KL y top-1) frente a FP32 de Hugging Face sobre 256 tokens de WikiText-2 y prompts de chat EN+KO. No se proporcionan detalles sobre el número total de tokens de entrenamiento, composición del dataset ni si hubo DPO o RLHF concreto más allá de la mención genérica a "reinforcement learning".

## Capacidades

- Generación de texto en coreano e inglés con seguimiento de instrucciones (modelo instruct).
- Razonamiento y matemáticas de nivel medio, mejorados mediante la fase de aprendizaje por refuerzo del modelo base.
- Generación y asistencia de código (capacidad estándar de la familia Qwen3 de la que deriva Kanana-2, según tags del repo).
- Conversación multi-turno con ventana de contexto nativa de 32.768 tokens.
- Soporte de etiquetas think (modo de razonamiento, herencia de Qwen3; no confirmado explícitamente en la model card).
- Ejecución en NPU Mobilint ARIES MLA100 mediante el runtime abierto de Xylolabs (`aries-rt pack-llm --chat`).
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Asistente de chat en coreano e inglés sobre NPU: el bundle se ejecuta en MLA100 con 17,22 tok/s en generación (`tg128`) y 190,3 ms de TTFT a 13 tokens, lo que permite conversaciones interactivas en hardware embebido de bajo consumo.
- Despliegue en dispositivo (set-top box, cámara, terminal industrial) con restricción energética: 24,65 W y 1,432 J/token medidos permiten integrar un LLM de 3B en equipos con presupuesto térmico reducido.
- Procesado de documentos largos en coreano (hasta 32K tokens) con cuantización W8A16 y KL de 0,0036 sobre WikiText-2, apto para resumen y extracción de información en textos nativos.
- Traducción y atención al cliente bilingüe ko/en: el prompt de chat EN+KO mantiene un 96,48 % de top-1 frente a FP32, suficiente para flujos de soporte con contexto largo.
- Prototipado de inferencia en NPU para desarrolladores que quieran validar el stack aries-open-runtime (driver, compiler, runtime) antes de llevar modelos propios al formato `.mxqpack`.
- Generación de código asistida en entornos locales sin GPU: el modelo base es de 3B y puede ejecutarse tanto en CPU/GPU con el formato de origen como en la NPU ARIES con este bundle.
- Investigación en cuantización Hardware-Aware: el bundle incluye MANIFEST y BENCHMARKS.md con hashes SHA-256 y salidas en vivo, útil como referencia reproducible para comparar técnicas Global8 frente a otras.

## Benchmarks y rendimiento

Se han publicado métricas de calidad y rendimiento del bundle en la model card (medidas en MLA100 con PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill batcheado Global8 de 8 núcleos M=64):

| Metrica | Valor |
|---|---|
| Precisión | W8A16 (Global8) |
| Tamano | 3,89 GB |
| DRAM NPU | 3,00 GiB |
| WikiText-2 KL (256 tokens) | 0,0036 (97,66 % top-1) |
| Chat EN+KO KL | 0,0046 (96,48 % top-1) |
| Throughput | 17,22 tok/s (`tg128`) |
| TTFT @ 13 tokens | 190,3 ms |
| Potencia | 24,65 W |
| Energía por token | 1,432 J/tok |
| Árbol / pipeline | Compilado con aries-open-compiler v0.1.1 |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM / DRAM: 3,00 GiB de DRAM en la NPU MLA100 para el bundle Global8 (3,89 GB en disco).
- GPU: no aplica; el bundle `.mxqpack` solo se ejecuta en NPU Mobilint ARIES MLA100. Para ejecutar el modelo base en GPU se debe usar la versión FP32/BF16 de `kakaocorp/kanana-2-3b-instruct` (requiere ~6-8 GB de VRAM en BF16).
- Consumer GPU: el bundle no; el modelo base de 3B en BF16 sí cabe en GPUs consumer con 8 GB o más (RTX 3060/4060/4070).
- Opciones de despliegue: `aries-rt` de aries-open-runtime v0.1.5+ sobre `/dev/aries0`, más `hf download` para obtener el `.mxqpack`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: 17,22 tok/s y TTFT de 190,3 ms a 13 tokens en MLA100; 1,432 J/token a 24,65 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| Kanana-2-3B-Instruct (base, Kakao) | 3B | 32.768 | Kanana Open License | Hugging Face (safetensors) | Modelo original en FP32/BF16; sin cuantización NPU |
| Kanana-2-1.3B-Instruct (Kakao) | 1,3B | 32.768 | Kanana Open License | Hugging Face | Deriva del 3B por poda y destilación; introduce SWA; menor capacidad |
| Kanana-2-3B-Instruct-Mobilint-ARIES (Xylolabs) | 3B | 32.768 | Kanana Open License (restricciones de distribución) | Este repo (solo `.mxqpack`) | Cuantizado W8A16 y compilado para NPU MLA100 |

No se dispone de datos de benchmarks entre las tres variantes en la información proporcionada, más allá de las métricas KL/top-1 del bundle frente a FP32.

## Limitaciones y advertencias

- Solo cubre coreano e inglés; no se garantiza rendimiento en castellano ni en otras lenguas.
- La cuantización W8A16 Global8 introduce una pérdida no nula de calidad (KL 0,0046 en chat; 96,48 % top-1 frente a FP32), aceptable en la mayoría de aplicaciones pero no idéntica al modelo original.
- El bundle está atado al stack de Xylolabs (compilador v0.1.1, runtime v0.1.5+, driver v0.1.1+ sobre `/dev/aries0`); cambios de versión pueden requerir recompilación.
- Dependencia de hardware propietario Mobilint ARIES MLA100; no ejecutable en GPU, CPU ni en otras NPU con este formato.
- Restricción de licencia: la Kanana Open License permite desarrollo y servicios propios, pero la distribución comercial embebida en dispositivos de terceros requiere una licencia separada de Kakao Corp.
- Proyecto comunitario no afiliado, patrocinado ni respaldado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas.
- Riesgo de alucinación inherente a un SLM de 3B; no apto para tareas críticas sin validación humana o grounding externo.
- No se documentan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta comparar la calidad cruda con otras alternativas sin ejecutar evaluaciones propias.
- No se proporciona información sobre sesgos específicos ni sobre la composición exacta del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face del bundle: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2: https://tech.kakao.com/posts/826
- Compilador abierto ARIES (Xylolabs): https://github.com/XylolabsInc/aries-open-compiler
- Runtime abierto ARIES (Xylolabs): https://github.com/XylolabsInc/aries-open-runtime
- Driver abierto ARIES (Xylolabs): https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de la NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (logo y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
