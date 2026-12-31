# smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF

## Resumen

Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF es una cuantización en formato GGUF del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario smoothovalrock. Se trata de una variante ajustada mediante la técnica denominada Plato's Key, orientada a reducir el consumo de tokens en tareas de razonamiento y a mejorar el rendimiento en programación y uso de herramientas (tool calling). El modelo conserva la arquitectura híbrida NemotronH del original: 31.580 millones de parámetros totales con 3.000 millones activos por token, combinando capas Mamba-2 SSM, atención global y capas MoE con 128 expertos.

El modelo está pensado para ejecución local en GPUs de consumo y estaciones de trabajo, con soporte nativo para llama.cpp, Ollama y LM Studio. Su contexto nativo alcanza 1 millón de tokens, aunque la cuantización GGUF distribuida está configurada para ventanas prácticas de 131.072 tokens. La licencia es MITNC-1.0 para los deltas propios del autor (MIT con restricción adicional) y OpenMDW-1.1 para los pesos base de NVIDIA.

La relevancia actual radica en que ofrece un motor de programación agéntica local con un rendimiento declarado de ~143 tok/s en una sola GPU de 24 GB, y una caché KV aproximadamente 16 veces menor que la de un transformer estándar de 30B, gracias a que solo 6 de las 52 capas asignan caché KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH híbrida: 23 capas Mamba-2 SSM + 6 capas de atención global NoPE con 2 cabezas KV + 23 capas MoE de 128 expertos con activación relu2 |
| Parametros totales | 31.577.940.288 (~31,58B) |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | 1M nativo en el modelo base; 131.072 configurados en el ejemplo de ejecución GGUF |
| Tipos de cuantizacion | GGUF (variantes Q4_0-Q8Trunk, FiskQ-Q5_0, entre otras) |
| Idiomas soportados | Inglés (en) |
| Licencia | MITNC-1.0 (deltas Plato's Key) + OpenMDW-1.1 (pesos base NVIDIA) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura NemotronH, un diseño híbrido que alterna capas Mamba-2 (modelo de espacio de estados) con capas de atención global sin codificación posicional (NoPE) y capas MoE con 128 expertos y función de activación relu2. Solo 6 de las 52 capas totales asignan caché KV, y cada una con únicamente 2 cabezas KV, lo que reduce drásticamente el consumo de memoria en contextos largos frente a un transformer convencional de tamaño similar.

El ajuste Plato v1 se realizó mediante destilación de dos profesores (DeepSeek-V4.1-Flash-1214 y Amazon Ergo 1.1T) usando proyección lineal CKA imparcial y Dr. GRPO bimodal, aplicada exclusivamente a las 139 matrices densas del tronco y al router en FP32, sin modificar ninguno de los 2.944 expertos enrutados. Según la model card, este proceso reduce un 57,0% los tokens necesarios para resolver la misma tarea (2,33 veces más rápido) y mejora el rendimiento en tool calling paralelo (BFCL de 56,2% a 82,8%) y en LiveCodeBench v6 (2,5 veces más resueltos). También se menciona una LoRA conmutadora de 1,5 MiB para alternar entre la versión limpia y la ajustada.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo de pensamiento eficiente en tokens (etiquetas think).
- Programación y resolución de algoritmos: el autor reporta mejoras en LiveCodeBench v6 y en un conjunto local de Polyglot + Hard Algorithms.
- Tool calling y function calling, incluido tool calling paralelo (BFCL).
- Flujos agénticos: Terminal-Bench 2.1 (85,3% en el base) y SWE-bench Pro V2 (95,3% en el base).
- Capacidades multilingües limitadas al inglés según los metadatos del Hub.
- Contexto largo de hasta 1M tokens en el modelo base, útil para repositorios completos o documentos extensos.
- Compatibilidad con endpoints y servidores compatibles con la API de chat (llama.cpp, Ollama, LM Studio).

## Casos de uso

- Asistente de programación local en IDE: el modelo puede autocompletar y refactorizar código en una GPU de 24 GB con ~143 tok/s, manteniendo el contexto de un repositorio mediano gracias a la ventana de 131K tokens configurada.
- Agente de terminal autónomo: con soporte de tool calling y multi-step reasoning, puede ejecutar comandos, interpretar salidas y corregir errores en pipelines de automatización de sistemas.
- Generación de pruebas y corrección de bugs en CI/CD: su rendimiento en SWE-bench Pro V2 y Terminal-Bench 2.1 lo hace adecuado para tareas de parcheo automático y validación de cambios.
- Atención al cliente técnica con contexto largo: la ventana extendida permite mantener historiales de conversación y documentación de producto sin truncar.
- Análisis de código en repositorios grandes: la arquitectura híbrida Mamba-2 reduce la caché KV, permitiendo procesar archivos extensos en hardware de consumo.
- Evaluación y benchmarking de modelos locales: útil para investigadores que necesitan comparar cuantizaciones GGUF y técnicas de destilación en entornos sin clúster.
- Despliegue en estaciones de trabajo con GPU AMD (RX 7900 XTX) o NVIDIA: el autor reporta ejecución nativa en una RX 7900 XTX con 9/16 tareas resueltas en su suite local.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y comparan la variante Plato v1 frente al modelo base Cascade-3 en tareas seleccionadas. No se han publicado resultados completos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Benchmark | Base Cascade-3 | Plato v1 | Mejora |
|---|---|---|---|
| BFCL (tool calling paralelo) | 56,2% | 82,8% | +26,6 pp |
| LiveCodeBench v6 | 6,2% | 15,6% | 2,5× |
| MMLU-Pro Graduate STEM | 70,3% | 79,7% | +9,4 pp |
| Suite local Polyglot + Hard Algos (RX 7900 XTX) | 8/16 | 9/16 | +1 tarea (Hard Algos 4/10 → 6/10) |
| Tareas retenidas (320 tareas) | 60,0% | 65,6% | +18 resueltas netas (McNemar p = 0,0505) |
| Tokens por tarea resuelta | — | -57,0% | 2,33× más rápido |

El modelo base declara además 95,3% en SWE-bench Pro V2 y 85,3% en Terminal-Bench 2.1, aunque no se especifica si estos valores se mantienen íntegramente tras la cuantización GGUF.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 115,2 GB en total, pero las variantes cuantizadas individuales permiten ejecución en 16–24 GB. La variante Q4_0-Q8Trunk está pensada para GPUs de 24 GB; la FiskQ-Q5_0 para rangos similares.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), A100, H100 para despliegues de mayor throughput; el autor reporta funcionamiento nativo en AMD RX 7900 XTX.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con cuantizaciones Q4/Q5; para 16 GB se requiere cuantización más agresiva o descarga parcial de capas.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, y servidores compatibles con la API de chat.
- Latencia y throughput: ~143 tok/s nativos en una sola GPU de 24 GB según el autor; sin necesidad de drafter especulativo.
- Caché KV: aproximadamente 16 veces menor que un transformer estándar de 30B, gracias a que solo 6 capas asignan KV con 2 cabezas cada una.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B (base) | 31,58B totales / 3B activos | 1M | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF | 31,58B totales / 3B activos | 1M nativo, 131K configurado | MITNC-1.0 + OpenMDW-1.1 | Hugging Face (smoothovalrock) |
| Qwen4-35B-A3B-Plato-v5.6-Coding (mismo autor) | ~35B totales / ~3B activos | no disponible en la información | MITNC-1.0 (según enlaces) | Hugging Face (smoothovalrock) |
| Gemma-4-26B-A4B-Plato-v2 (mismo autor) | ~26B totales / ~4B activos | no disponible en la información | MITNC-1.0 (según enlaces) | Hugging Face (smoothovalrock) |

La comparativa con modelos de otros autores no está disponible en la información proporcionada. Los modelos del mismo autor comparten la técnica Plato y el enfoque de eficiencia en tokens, pero difieren en arquitectura base y tamaño.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente en inglés, puede presentar sesgos culturales y lingüísticos propios de ese dominio.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos largos.
- Limitaciones de contexto e idioma: el modelo está etiquetado solo para inglés; el soporte multilingüe no está garantizado. La ventana de 1M es nativa del base, pero la cuantización GGUF se distribuye con configuración de 131K.
- Restricciones de licencia: MITNC-1.0 incluye una cláusula "No Claude" que puede restringir el uso en determinados productos o servicios; los pesos base de NVIDIA están bajo OpenMDW-1.1, que debe respetarse en redistribuciones.
- Caveats para producción: los benchmarks reportados provienen del autor y de conjuntos locales, no de evaluaciones independientes; la cuantización GGUF puede degradar ligeramente el rendimiento frente al modelo base en precisión completa. La LoRA conmutadora de 1,5 MiB añade complejidad operativa si se desea alternar entre versiones.
- El modelo es una cuantización de terceros (smoothovalrock), no una publicación oficial de NVIDIA; la reproducibilidad y el soporte dependen del autor.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio GitHub Plato's Key: https://github.com/Clifford-Swartz/platos-key
- Colección Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Hermano uncensored: https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF
