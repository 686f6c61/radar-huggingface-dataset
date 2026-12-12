# Xylolabs/Pine-1-Preview

## Resumen

Pine-1-Preview es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Xylolabs, un laboratorio surcoreano. Se trata de un fine-tuning del modelo base Qwen/Qwen4-35B-A3B, orientado especificamente al razonamiento, la generacion de codigo y el uso de herramientas en coreano e ingles. El modelo combina una arquitectura hibrida que integra Gated DeltaNet y atencion dispersa, junto con un codificador de vision y un cabezal nativo de prediccion multi-token (MTP).

El modelo activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones, lo que lo situa en la categoria de modelos MoE eficientes. Ademas, incorpora una capa de embeddings n-gram de 20.000 millones de parametros, lo que eleva el total de parametros almacenados en safetensors hasta los 56.800 millones. Su ventana de contexto alcanza 1.048.576 tokens, lo que lo hace adecuado para tareas de contexto largo.

La relevancia de Pine-1-Preview radica en su enfoque en el mercado coreano, con mejoras notables en benchmarks de conocimiento coreano (CLIcK, KMMLU-Pro, KoBALT) respecto a su modelo base, manteniendo un rendimiento competitivo en razonamiento matematico y generacion de codigo en ingles. Su licencia Apache-2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Gated DeltaNet + atencion dispersa) + codificador de vision + MTP nativo |
| Parametros totales | 56.823.261.843 (incluye 20B de embeddings n-gram; 35B en el cuerpo MoE) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Pine-1-Preview emplea una arquitectura hibrida MoE con 40 capas organizadas en 10 bloques de 3 capas Gated DeltaNet mas 1 capa de atencion dispersa. La dimension oculta es de 2.048, con 32 cabezas V y 16 QK en Gated DeltaNet (dimension de cabeza 128), y 16 cabezas Q con 2 KV en la atencion dispersa (dimension de cabeza 256). El MoE cuenta con 256 expertos enrutados, de los cuales se activan 8 mas 1 compartido por token, con dimension de experto 512. El vocabulario es de 248.320 tokens con cabeza LM no atada, y conserva intacto el codificador de vision del modelo base.

El entrenamiento consistio en un fine-tuning supervisado en coreano e ingles seguido de aprendizaje por refuerzo verificable. El cabezal nativo de prediccion multi-token (MTP) de 31 tensores (K=1..3) se entreno con los pesos base congelados, logrando una deriva de logits base de 0.000000 y unas tasas de aceptacion de tokens del 82,0% (K=1), 74,1% (K=2) y 66,4% (K=3). Esta innovacion permite decodificacion especulativa integrada sin degradar la distribucion del modelo base.

## Capacidades

- Generacion de texto y razonamiento complejo, con resultados destacados en AIME 2026 (83,3%) y GPQA Diamond (86,4%).
- Generacion de codigo, con soporte para lenguajes de programacion y evaluacion en LiveCodeBench v6 (57,7%) y HumanEval+ (78,7%).
- Razonamiento matematico avanzado (MATH-500: 84,8%).
- Capacidades de vision: el codificador de vision del modelo base se mantiene intacto, con resultados en MMMU-Pro del 70,7%.
- Soporte de tool calling y function calling, evaluado en BFCL v4 (73,0%) y AutomationBench (26,7% pass, 59,9% partial).
- Razonamiento multi-paso y uso de agentes.
- Capacidades multilingues centradas en ingles y coreano, con buen rendimiento en benchmarks coreanos (CLIcK 79,8%, KMMLU-Pro 70,2%, KoBALT-700 55,1%).
- Modo de razonamiento extendido (etiquetas think) que mejora el rendimiento en benchmarks de razonamiento.
- Prediccion multi-token nativa para decodificacion especulativa.

## Casos de uso

- Atencion al cliente automatizada en coreano e ingles: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales de conversacion extensos y documentacion de referencia en la misma ventana.
- Generacion de codigo en produccion: con soporte de tool calling y un rendimiento del 78,7% en HumanEval+, puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo y generacion de tests.
- Analisis de documentos largos con vision: gracias a su contexto de un millon de tokens y su codificador de vision, puede procesar informes, contratos o articulos cientificos con imagenes y tablas integradas.
- Asistentes de razonamiento matematico y cientifico: sus resultados en AIME 2026 y GPQA Diamond lo hacen adecuado para tutoria y resolucion de problemas complejos de nivel universitario.
- Agentes autonomos con uso de herramientas: el soporte de BFCL v4 y AutomationBench permite construir agentes que interactuen con APIs y flujos de trabajo tipo Zapier.
- Localizacion y procesamiento de contenido en coreano: con mejoras significativas en benchmarks coreanos respecto al modelo base, es util para tareas de traduccion, resumen y generacion de contenido nativo en coreano.
- Evaluacion de conocimiento especializado en coreano: su rendimiento en el examen CSAT 2027 (383,3/450) lo hace adecuado para plataformas educativas coreanas.

## Benchmarks y rendimiento

| Categoria | Benchmark | Pine-1-Preview (Full) | Pine-1-Preview (Std) | Qwen4-35B-A3B | Raon-1-mini | Kanana-2-30B-Inst | A.X-3.1 | Gravity-30B-A5B |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Razonamiento | AIME 2026 | 83,3% | 53,3% | 50,0% | 30,0% | 23,3% | 6,7% | 16,7% |
| Razonamiento | HMMT Feb 2026 | 51,5% | - | 27,3% | 18,2% | 15,2% | 6,1% | 0,0% |
| Razonamiento | MATH-500 | 84,8% | - | 78,4% | 74,4% | - | - | - |
| Razonamiento | GPQA Diamond | 86,4% | 71,7% | 70,7% | 54,6% | 49,5% | 41,4% | 44,4% |
| Razonamiento | HLE (Text) | 18,6% | 10,4% | 11,4% | - | - | - | - |
| Codigo | LiveCodeBench v6 | 57,7% | 36,6% | 36,6% | - | - | - | - |
| Codigo | HumanEval+ (pass@1) | 78,7% | 73,2% | 76,2% | 63,4% | 66,5% | 64,0% | 57,9% |
| Codigo | MBPP+ (pass@1) | 80,2% | - | 76,2% | 75,1% | 61,4% | 71,7% | 63,8% |
| Instrucciones | IFEval (EN, Inst/Prompt) | 90,4% / 85,6% | - | 74,3% / 69,0% | 81,7% / 82,3% | - | - | - |
| Instrucciones | IFBench (Inst/Prompt) | 50,9% / 48,7% | 33,4% / 30,7% | 22,1% / 22,0% | 36,6% / 38,0% | - | - | - |
| Instrucciones | IFEval-Ko (Inst/Prompt) | 67,3% / 54,7% | - | 79,7% / 72,7% | 63,1% / 54,0% | 65,4% / 54,7% | 64,5% / 52,7% | 51,6% / 41,3% |
| Contexto largo | AA-LCR | 29,0% | - | 13,0% | - | - | - | - |
| Factualidad | AA-Omniscience Index | -9,33 | -8,67 | -21,67 | - | - | - | - |
| Agentes | BFCL v4 (Micro) | 73,0% | - | 70,3% | - | - | - | - |
| Agentes | AutomationBench (Pass/Partial) | 26,7% / 59,9% | - | - | - | - | - | - |
| Conocimiento | MMLU-Pro | 83,6% | - | 64,7% | - | - | - | - |
| Conocimiento | SuperGPQA | 64,8% | - | 41,3% | - | - | - | - |
| Vision | MMMU-Pro (10-opt) | 70,7% | - | - | - | - | - | - |
| Coreano | CLIcK (Micro) | 79,8% | - | 78,4% | 74,7% | 71,2% | 73,2% | 62,6% |
| Coreano | KMMLU-Pro 2026 (Micro) | 70,2% | - | 65,9% | 59,7% | 57,3% | 53,0% | 42,1% |
| Coreano | KoBALT-700 | 55,1% | - | 50,7% | 36,7% | 32,1% | 37,0% | 26,4% |
| Coreano | HAE-RAE 1.1 (Micro) | - | 64,6% | 64,3% | 66,3% | 67,9% | 65,8% | 64,3% |
| Coreano | KoBEST (Macro) | - | 84,9% | 85,4% | 80,8% | 85,1% | 88,0% | 81,5% |
| Coreano | KMMLU (Micro) | - | 55,6% | 54,5% | 54,1% | 47,7% | 48,1% | 50,3% |
| Coreano | 2027 CSAT (Text 358Q) | 283,2 / 352,5 | - | 247,3 / 352,5 | 161,1 / 352,5 | 116,6 / 352,5 | 196,5 / 352,5 | 124,9 / 352,5 |
| Coreano | 2027 CSAT (Standard /450) | 383,3 / 450 | - | - | - | - | - | - |
| Multilingue | C-Eval (Val) | - | 86,8% | 87,4% | 65,7% | 67,6% | 53,1% | 52,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 56.800 millones de parametros en safetensors (incluyendo embeddings n-gram), lo que requiere al menos 114 GB en precision de 16 bits. Con cuantizacion a 8 bits se reduciria a unos 57 GB, y a 4 bits a unos 28-30 GB, aunque no se han publicado configuraciones de cuantizacion oficiales.
- GPU recomendadas: para precision completa (bf16) se necesitan multiples GPU de clase A100 80GB o H100 80GB. Para cuantizacion 4-bit, una RTX 4090 (24 GB) podria ser insuficiente por los embeddings n-gram; se recomendarian GPUs con 32 GB o mas, como A100 40GB o RTX 6000 Ada.
- Cabe en consumer GPU: parcialmente, solo con cuantizaciones agresivas y posiblemente con offloading de los embeddings n-gram a CPU.
- Opciones de despliegue: transformers (libreria nativa), vLLM, TGI y llama.cpp (si se generan GGUF). No se ha confirmado soporte oficial en Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | AIME 2026 | GPQA Diamond | MMLU-Pro | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Pine-1-Preview | 35B (3B activos) + 20B embeddings | 1.048.576 | Apache-2.0 | 83,3% | 86,4% | 83,6% | Hugging Face |
| Qwen4-35B-A3B | 35B (3B activos) | no disponible | no disponible | 50,0% | 70,7% | 64,7% | Hugging Face |
| Kanana-2-30B-Inst | 30B | no disponible | no disponible | 23,3% | 49,5% | - | no disponible |
| Gravity-30B-A5B | 30B (5B activos) | no disponible | no disponible | 16,7% | 44,4% | - | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta oficialmente ingles y coreano; su rendimiento en otros idiomas, incluido el castellano, no esta documentado y probablemente sea limitado.
- Los benchmarks de conocimiento coreano en configuracion "Std" (sin modo de razonamiento extendido) muestran rendimientos inferiores al modelo base en algunos casos (HAE-RAE 1.1, KoBEST, KMMLU), lo que sugiere que las mejoras dependen del modo de razonamiento completo.
- El indice AA-Omniscience es negativo (-9,33), lo que indica cierta tendencia a la factualidad imperfecta y riesgo de alucinacion en tareas de conocimiento abierto.
- El rendimiento en IFEval-Ko (67,3%) es inferior al del modelo base (79,7%), lo que sugiere una posible regresion en el seguimiento de instrucciones en coreano.
- Aunque la licencia es Apache-2.0, se recomienda revisar los terminos del modelo base Qwen4-35B-A3B por si imponen restricciones adicionales.
- El modelo es una "Preview", lo que implica que puede haber cambios incompatibles en versiones futuras y que su soporte a largo plazo no esta garantizado.
- El gran tamano del repositorio (113,7 GB) y la inclusion de embeddings n-gram de 20B incrementan los requisitos de almacenamiento y memoria en produccion.
- No se han publicado datos sobre sesgos especificos, latencia o throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview
- Pagina oficial de Xylolabs: https://xylolabs.com/en/
- Perfil de Hugging Face de Xylolabs: https://huggingface.co/Xylolabs
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
