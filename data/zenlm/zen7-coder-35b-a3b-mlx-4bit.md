# zenlm/zen7-coder-35b-a3b-mlx-4bit

## Resumen

Zen 7 Coder 35B-A3B MLX 4-bit es una cuantización de 4 bits en formato MLX (Apple Silicon) del modelo zenlm/zen7-35b-a3b, una especialización en código y programación agéntica desarrollada por zenlm (Hanzo AI / Zoo Labs). El modelo emplea una arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, 40 capas, 256 expertos enrutados con enrutamiento top-8 más un experto compartido, atención híbrida full/linear con Hyper-Connections y una arquitectura de contexto de hasta 1 millón de tokens.

La especialización "Coder" añade una superposición PLE (Probabilistic Layer Embedding) de 7.098 buckets dispersos de 3-gramas procedentes de 863 repositorios open source, integrada en la tabla PLE FP8 de la capa 1. Según la model card, el modelo alcanza un 87,6% en una suite de paridad de 1.214 preguntas (MMLU 79,0%, HumanEval 90,9%, ARC-C 94,3%, GSM8K 94,8%), superando en 2,8 puntos a la referencia Qwen4-35B-A3B-Unbound en BF16.

Es relevante porque combina un MoE de gran tamaño con cuantización 4-bit optimizada para Apple Silicon, decodificación especulativa DFlash-2, caché KV polar de 4/3 bits que reduce el footprint de 1M de tokens a 5,31 GiB, y soporte nativo de MCP y tool calling para flujos de codificación agéntica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados top-8 + experto compartido, atencion hibrida full/linear con Hyper-Connections, cabeza de prediccion multi-token, vision encoder) |
| Parametros totales | 35B (segun nombre del modelo y model card) |
| Parametros activos | ~3B (segun nombre "A3B") |
| Longitud de contexto | Hasta 1.048.576 tokens (arquitectura de contexto de 1M) |
| Tipos de cuantizacion | MLX 4-bit (4,523 bpw, 31,44 GB); capas densas L24..39 a 8-bit; tabla PLE en FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 104 GB, 11 shards) |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B totales y ~3B activos con 40 capas, 256 expertos enrutados mediante enrutamiento top-8 más un experto compartido. Utiliza atención híbrida que combina atención completa y atención lineal, con Hyper-Connections, una tabla PLE de n-gramas en FP8 en la capa 1, un codificador de visión, una cabeza de predicción multi-token y pesos de bucle de recurrencia embebidos de 1 a 9 veces. La arquitectura está diseñada para contextos de 1 millón de tokens, con una caché KV polar de 4/3 bits que reduce su huella a 5,31 GiB (4-bit) o 3,59 GiB (3-bit) a 1M de tokens.

La especialización "Coder" incorpora una superposición PLE de 7.098 buckets dispersos de 3-gramas sin colisiones, extraídos de 863 repositorios open source de Hanzo/Lux/Zoo, integrados directamente en la tabla PLE FP8 de la capa 1 (model-00001-of-00011.safetensors). Según la model card, esta superposición funciona de forma nativa en vLLM estándar y en hanzoai/engine. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset de preentrenamiento, ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento activable (thinking ON/OFF) y `reasoning_effort=high`.
- Generación de código y programación agéntica, con especialización declarada en tareas de codificación.
- Soporte de tool calling y function calling, con resultados verificados de 9/9 llamadas a herramientas en las pruebas de la model card.
- Soporte de MCP (Model Context Protocol) y flujos agénticos multi-paso.
- Capacidad de visión mediante codificador de visión integrado.
- Predicción multi-token y decodificación especulativa DFlash-2.
- Memoria neuronal ("neural-memory") y bucle de recurrencia 1-9x embebido.
- Multilingüe limitado al inglés (único idioma declarado).
- Modo de razonamiento con etiquetas think y esfuerzo de razonamiento configurable.

## Casos de uso

- Asistente de codificación en IDE: el modelo puede autocompletar y generar código en lenguajes como Python y JavaScript, con HumanEval verificado al 90,9% y soporte de tool calling para invocar herramientas del editor o del sistema.
- Agente de resolución de incidencias en repositorios (SWE-bench): con un 45,0% en SWE-bench Verified sobre una muestra de 20 problemas Python, es adecuado para flujos agénticos que editan parches en repositorios reales con hasta 14 turnos.
- Automatización de pipelines CI/CD: el soporte de tool calling y MCP permite integrar el modelo en pipelines para revisar pull requests, generar tests o corregir errores de build de forma automatizada.
- Generación de código en producción con cuantización 4-bit en Apple Silicon: la cuantización MLX 4-bit de 31,44 GB permite ejecutar el modelo localmente en Macs con memoria unificada alta, útil para desarrolladores que necesitan inferencia privada sin GPU dedicada.
- Atención al cliente técnica multi-turno: la ventana de contexto de hasta 1M de tokens permite mantener conversaciones largas con historial extenso de documentación o tickets, aunque el modelo solo está declarado en inglés.
- Aplicaciones de razonamiento matemático y científico: con AIME 2025 al 66,7% y GPQA Diamond al 76,3% en modo thinking, es adecuado para asistentes de resolución de problemas matemáticos y preguntas de posgrado.
- Análisis de código con contexto largo: la arquitectura de 1M de tokens permite analizar repositorios completos o grandes volúmenes de código en una sola pasada, con caché KV polar que reduce el consumo de memoria.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (thinking OFF, temp=0.0):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit + PLE) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16 ref.) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Benchmarks externos (thinking ON, reasoning_effort=high, temp=0.0):

| Benchmark | Resultado | Notas |
|---|---:|---|
| GPQA Diamond (198/198) | 76,3% (151/198) | Boxed estricto 75,8% (150/198) |
| AIME 2025 (30/30) | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 (slice de 30) | 46,7% (14/30) | Easy 77,8%, Medium 57,1%, Hard 21,4% |
| SWE-bench Verified (20 problemas) | 45,0% (9/20) | Django 50,0%, Flask 100%, SymPy 33,3% |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 104 GB (11 shards), pero la cuantización 4-bit declarada son 31,44 GB (4,523 bpw). Con la caché KV polar de 4 bits, el footprint KV a 1M de tokens es de 5,31 GiB (3,59 GiB en 3-bit).
- GPU recomendadas: el formato MLX está optimizado para Apple Silicon (memoria unificada). La model card menciona también soporte en Linux CUDA (sm_121a DGX Spark / sm_120a), ROCm (gfx1151 Strix Halo) e Intel Xe2/Xe3 Vulkan mediante hanzo-engine v1.7.114.
- Cabe en GPU de consumo: en Apple Silicon con memoria unificada suficiente (el modelo 4-bit ocupa 31,44 GB más overhead y caché KV). En GPUs NVIDIA de consumo no está confirmado por la información disponible.
- Opciones de despliegue: MLX (librería declarada), hanzo-engine v1.7.114, vLLM estándar (según la model card, la superposición PLE funciona nativamente), hanzoai/engine. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras de latencia o throughput de generación. La model card menciona 232,7 GB/s de ancho de banda sostenido en GEMV uint4 sobre Blackwell sm_121a (DGX Spark GB10) y 9,33 ms de restauración de cold-page en Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite paridad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-Coder-35B-A3B MLX 4-bit | 35B totales / ~3B activos | 1M | 87,6% (1.064/1.214) | Apache 2.0 | Hugging Face (zenlm) |
| Zen7-35B-A3B MLX 4-bit | 35B totales / ~3B activos | 1M | 87,4% (1.061/1.214) | Apache 2.0 | Hugging Face (zenlm) |
| Qwen4-35B-A3B-Unbound BF16 | 35B totales / ~3B activos | no disponible | 84,8% (1.030/1.214) | no disponible | no disponible |

La comparativa se limita a los modelos de la misma familia y a la referencia Qwen4 citada en la model card; no se dispone de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. La model card reporta 0/803 de bleed corporativo y 0/803 de encuadres propagandísticos en su evaluación Propaganda_Eval, pero no se detallan metodologías de sesgo general.
- Riesgo de alucinación: no se proporcionan tasas de alucinación. Los benchmarks de razonamiento (GPQA 76,3%, AIME 66,7%) indican margen de error en tareas de alta dificultad.
- Limitaciones de contexto e idioma: el único idioma declarado es inglés, por lo que el rendimiento en castellano u otros idiomas no está verificado. Aunque la arquitectura soporta 1M de tokens, no se documenta la degradación de calidad con contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar las condiciones de los repositorios OSS incluidos en la superposición PLE (863 repositorios de Hanzo/Lux/Zoo).
- Caveats para producción: el formato MLX está orientado a Apple Silicon; el despliegue en otras plataformas requiere hanzo-engine o vLLM. La cuantización 4-bit implica pérdida de precisión frente a BF16 (87,6% vs 89,5% en la suite de paridad). El modelo base es zenlm/zen7-35b-a3b, por lo que hereda sus limitaciones. El recuento de parámetros no está verificado según la información de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Organización zenlm en Hugging Face: https://huggingface.co/zenlm
- Página del producto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalación de hanzo-engine: https://hanzo.sh
