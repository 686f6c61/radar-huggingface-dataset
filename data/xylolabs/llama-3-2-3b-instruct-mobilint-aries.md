# Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES

## Resumen

Llama-3.2-3B-Instruct-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo meta-llama/Llama-3.2-3B-Instruct, compilado específicamente para aceleradores NPU Mobilint ARIES (MLA100) mediante el compilador `aries-open-compiler` y el runtime `aries-open-runtime`. Lo publica Xylolabs Inc., un proyecto comunitario independiente no afiliado a Mobilint, con el objetivo de ofrecer una versión ejecutable del modelo de 3B parámetros sobre hardware NPU en lugar de GPU convencional.

El bundle contiene un único fichero de pesos en precisión W8A16 con un tamaño de 4,03 GB y un consumo de DRAM en la NPU de 3.094 MiB. La calidad medida frente a BF16 sobre 2.048 tokens de WikiText-2 es de KL 0,0009 (0,0010 en ejecución real), con un top-1 del 98,58% y 8/8 en pruebas de QA. En una tarjeta MLA100 PCIe 4.0 x8 en vivo se obtienen 14,55 tok/s en generación (`tg128`) con un 90,8% de ocupación de la NPU y 22,93 W de consumo.

Su relevancia radica en que demuestra un flujo de despliegue completo (cuantización, compilación y ejecución) para LLMs en NPUs de Mobilint, un nicho alternativo a las GPU NVIDIA/AMD, con telemetría de potencia y latencia publicada de forma reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), compilado para NPU Mobilint ARIES MLA100 |
| Parámetros totales | 3B (modelo base Llama-3.2-3B-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama 3.2, 128K según Meta; no confirmada en la card) |
| Tipos de cuantización | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Inglés, coreano y multilingüe (según tags del modelo base) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | `.mxqpack` (bundle propietario para runtime Mobilint; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una cuantización W8A16 del checkpoint `meta-llama/Llama-3.2-3B-Instruct` (commit `0cb88a4f76`), compilado con `aries-open-compiler` (commit `09a322d`) y destinado a ejecutarse sobre `aries-open-runtime` (versión `>= ee28b29`) con el driver `aries-open-driver` (commit `a1bfa28`). La arquitectura subyacente es la de Llama 3.2: transformer decoder-only con atención por grupos (GQA) y pesos entrenados por Meta con datos multilingües, ajuste supervisado y preferencias (RLHF/DPO), aunque la card no detalla la composición del dataset ni el número de tokens de entrenamiento.

La innovación técnica de este paquete no está en el entrenamiento sino en el pipeline de cuantización y compilación: se reduce el modelo a 4,03 GB de pesos W8A16 con una pérdida de calidad mínima (KL 0,0009 frente a BF16) y se genera un artefacto ejecutable directamente sobre `/dev/aries0`. El repositorio incluye métricas de calidad, latencia, potencia y telemetría medidas en silicio real (firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS).

## Capacidades

- Generación de texto en inglés, coreano y multilingüe, heredadas del modelo base Llama 3.2.
- Modo chat con plantilla de conversación (el runtime admite el flag `--chat`).
- Razonamiento y respuesta a preguntas (8/8 en el conjunto de QA reportado).
- Generación de código y matemáticas básicas (capacidades estándar del modelo base, no verificadas específicamente en la card).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking): no disponibles; el modelo base Llama 3.2 3B es solo texto.

## Casos de uso

- Inferencia en edge con NPU Mobilint: despliegue del modelo directamente sobre una tarjeta MLA100 PCIe 4.0 x8 usando `aries-rt`, útil en entornos donde no hay GPU NVIDIA y se prioriza eficiencia energética (22,93 W, 1,576 J/tok).
- Asistentes conversacionales en inglés y coreano: el modelo base soporta ambos idiomas y el runtime ofrece modo chat, adecuado para chatbots ligeros con presupuesto de cómputo reducido.
- Prototipado de pipelines de cuantización: el bundle sirve como referencia reproducible para validar el flujo `aries-open-compiler` + `aries-open-runtime` antes de compilar modelos mayores.
- Evaluación de calidad de cuantización W8A16: las métricas KL y top-1 publicadas permiten comparar el impacto de distintas configuraciones de cuantización sobre el mismo modelo base.
- Investigación en eficiencia energética de LLMs: la telemetría de potencia (vatios, julios por token, ocupación de NPU) facilita estudios comparativos frente a GPU.
- Despliegue en entornos con restricciones de memoria: con 3.094 MiB de DRAM en la NPU, cabe en tarjetas con poca memoria dedicada, a diferencia de versiones BF16 del modelo base.
- Generación de texto por lotes en servidores con NPU dedicada: el throughput de 14,55 tok/s por instancia permite servir cargas moderadas con bajo consumo.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| KL frente a BF16 (2.048 tokens WikiText-2) | 0,0009 (0,0010 en ejecución real) |
| Top-1 accuracy | 98,58% |
| QA | 8/8 |
| Prompt processing (`pp74`) | 4.292 ms |
| Generación (`tg128`) | 14,55 tok/s |
| Ocupación de NPU | 90,8% |
| Consumo | 22,93 W |
| Energía por token | 1,576 J/tok |
| Hardware de medida | Mobilint MLA100 PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS |
| Configuración | 4-core local gang, greedy, `tg128` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas de la cuantización y del hardware NPU.

## Requisitos de hardware

- VRAM/DRAM: 3.094 MiB de DRAM en la NPU MLA100 para el bundle W8A16 de 4,03 GB.
- GPU recomendadas: no aplica; el bundle está compilado exclusivamente para NPU Mobilint ARIES MLA100.
- Compatibilidad con GPU de consumo: no disponible; el formato `.mxqpack` no es ejecutable en RTX 4090 ni GPUs convencionales.
- Opciones de despliegue: `aries-open-driver` + `aries-open-runtime` (`aries-rt pack-llm ...`) sobre `/dev/aries0`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `pp74` de 4.292 ms y 14,55 tok/s en `tg128` con 4-core local gang y decodificación greedy.
- Entorno de referencia: AMD Ryzen 5 9600X (6C/12T), placa AMD B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Mobilint-ARIES | 3B | No disponible | W8A16 (`.mxqpack`) | Llama 3.2 Community | NPU Mobilint MLA100 |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K (según Meta) | BF16/FP16 (safetensors) | Llama 3.2 Community | GPU/CPU genéricos |
| Versiones GGUF de Llama-3.2-3B-Instruct (p. ej. Q4_K_M) | 3B | 128K | Q4_K_M, Q8_0, etc. | Llama 3.2 Community | CPU, GPU consumer vía llama.cpp |

La ventaja del bundle de Xylolabs es la ejecución nativa en NPU con telemetría de potencia y calidad documentada; su desventaja es la dependencia exclusiva del hardware Mobilint y de su stack de runtime, frente a la portabilidad de las versiones safetensors o GGUF.

## Limitaciones y advertencias

- El bundle solo funciona en NPU Mobilint ARIES MLA100 con el driver y runtime específicos; no es portable a GPU ni CPU.
- Licencia Llama 3.2 Community: restricciones de uso comercial y obligaciones de atribución; revisar `LICENSE.txt` y `USE_POLICY.md`.
- Riesgo de alucinación inherente al modelo base de 3B parámetros, agravado por la cuantización W8A16 (pérdida de calidad pequeña pero no nula: KL 0,0009).
- Idiomas verificados: inglés y coreano; el soporte multilingüe del modelo base puede degradarse tras la cuantización.
- Longitud de contexto no confirmada en la card; no asumir 128K sin validación en el runtime.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Benchmarks cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del bundle: `BENCHMARKS.md` dentro del repositorio de Hugging Face
