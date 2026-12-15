# Walkowicz/kairos-sophia-3.0-moe-26b

## Resumen

Kairos Sophia 3.0 MoE 26B es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por el usuario Walkowicz, especializado en ingenieria de software y modernizacion de sistemas legacy. Se trata de un fine-tuning sobre el modelo base `thinkingmachines/Inkling-2-Mini`, con 26.070.385.152 parametros totales, 128 expertos enrutados mas expertos compartidos y una torre de vision nativa. El modelo esta disenado para tareas de codigo, agentic coding, tool calling y comprension de imagen y texto, con enfasis en entornos COBOL, Java, Quarkus, Jakarta EE y frontend.

Su relevancia actual radica en que cubre un nicho poco atendido: la modernizacion de sistemas legacy y el desarrollo asistido por agentes en entornos empresariales. Ademas, se distribuye en formato GGUF con multiples cuantizaciones (BF16, Q5_K_M, UD-Q3_K_XL, UD-IQ1_M) y dispone de una edicion MLX para Apple Silicon, lo que facilita su despliegue local y en entornos con recursos limitados. El entrenamiento se realizo en tres etapas: SFT completo, DPO y RLVR con GRPO verificado por ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con torre de vision nativa; 128 expertos enrutados + expertos compartidos |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona 16K ctx en mediciones de throughput) |
| Tipos de cuantizacion | BF16, Q5_K_M, UD-Q3_K_XL, UD-IQ1_M; edicion MLX en bf16, 8bit y 5bit |
| Idiomas soportados | Ingles (EN) y portugues de Brasil (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal), MLX (repo separado), mmproj BF16 y Q8_0 para vision |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts multimodal con 128 expertos enrutados y expertos compartidos, junto con una torre de vision nativa que preserva 422 tensores `mmproj` (mas 74 tensores adicionales en F32 nativo). El pipeline de entrenamiento consta de tres etapas: primero un SFT completo (Gate G2) con 22.754 muestras curadas y un `eval_loss` de 0.3292; despues una etapa de DPO con 409 pares y una precision de recompensa del 100% en held-out; y finalmente una etapa de RLVR con GRPO verificado por ejecucion. La preservacion de los tensores multimodales durante todo el proceso indica que las capacidades de vision se mantuvieron intactas tras el fine-tuning.

El modelo base es `thinkingmachines/Inkling-2-Mini`, del que hereda la arquitectura MoE y la torre de vision. El fine-tuning se orienta a dominios concretos: modernizacion legacy (COBOL, Java, Quarkus, Jakarta EE), frontend, agentic coding y tool calling. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de las 22.754 muestras del SFT y los 409 pares de DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y portugues de Brasil.
- Generacion y analisis de codigo en dominios COBOL, Java, Quarkus, Jakarta EE y frontend.
- Comprension multimodal de imagen y texto (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling.
- Capacidades de agentic coding y razonamiento multi-paso.
- Modernizacion de sistemas legacy.
- Compatible con endpoints y despliegue conversacional.
- Etiquetas think mencionadas en la model card para modos de razonamiento.

## Casos de uso

- Modernizacion de sistemas COBOL: el modelo puede analizar codigo COBOL legado y proponer equivalentes en Java o Quarkus, aprovechando su entrenamiento especifico en ambos dominios.
- Migracion de aplicaciones Jakarta EE: asistencia en la conversion de componentes empresariales hacia arquitecturas modernas con Quarkus, con soporte de tool calling para integrarse en pipelines de refactorizacion.
- Desarrollo frontend asistido: generacion y revision de codigo frontend en conversaciones multi-turno, con capacidad de analizar capturas de pantalla gracias a la torre de vision.
- Agentes de codigo autonomos: el soporte de agentic coding y tool calling permite construir agentes que ejecuten tareas multi-paso sobre repositorios, invocando herramientas y verificando resultados.
- Atencion al cliente tecnica bilingue: gestion de conversaciones en ingles y portugues de Brasil con contexto de hasta 16K tokens (segun mediciones de throughput), adecuado para soporte de producto en mercados lusofonos.
- Revision de codigo con evidencia visual: analisis de diagramas de arquitectura, capturas de errores o interfaces para diagnosticar problemas en entornos Java y frontend.
- Automatizacion de pruebas y verificacion: la etapa de RLVR verificada por ejecucion sugiere capacidad para generar codigo que pase pruebas, util en pipelines de CI/CD.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Held-Out Eval (UD-Q3_K_XL) | 85.27% (292) | 95.59% Mod, 100% WorldSim y MCP |
| Stage 2 DPO (Step 12 Eval) | 100% Acc (+10.77) | 409 pares (WCAG + Jakarta EE) |
| Throughput A100 (UD-Q3_K_XL) | 50-53 tok/s | Prompt 930+ tok/s, 16K ctx |
| Integridad de vision | 422 + 74 tensores | mmproj BF16 y Q8_0 incluidos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores provienen de evaluaciones internas del autor y deben interpretarse con cautela al no estar contrastados con suites publicas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano del repo es de 96.9 GB, lo que sugiere que la version BF16 requiere aproximadamente esa cifra de almacenamiento y VRAM equivalente. Las cuantizaciones UD-Q3_K_XL y UD-IQ1_M reducen sustancialmente el requisito.
- GPU recomendadas: A100 (throughput medido de 50-53 tok/s con UD-Q3_K_XL). No se especifican otras GPU.
- Compatibilidad con consumer GPU: no disponible. La existencia de cuantizaciones UD-IQ1_M y UD-Q3_K_XL sugiere viabilidad en GPUs de gama alta con VRAM limitada, pero no se confirma.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama (tag `ollama`), MLX para Apple Silicon (edicion separada), endpoints compatibles.
- Latencia y throughput: 50-53 tok/s de generacion y 930+ tok/s de prompt en A100 con UD-Q3_K_XL y contexto de 16K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kairos Sophia 3.0 MoE 26B | 26B (MoE) | no disponible (16K en pruebas) | Apache 2.0 | Multimodal, EN/PT-BR, especializado en legacy y agentic coding |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Alternativas MoE de ~26B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa rigurosa con modelos de la misma categoria. El unico punto de referencia claro es el modelo base `thinkingmachines/Inkling-2-Mini`, del que hereda arquitectura y torre de vision.

## Limitaciones y advertencias

- Solo soporta ingles y portugues de Brasil; no hay soporte declarado para castellano ni otros idiomas.
- El modelo es un fine-tuning de comunidad (autor Walkowicz) con 0 likes y 2.298 descargas; no hay validacion externa independiente.
- Los benchmarks reportados son internos del autor (held-out eval, DPO accuracy) y no incluyen suites estandar como MMLU o HumanEval, lo que limita la comparabilidad.
- Riesgo de alucinacion no cuantificado; como todo LLM, puede generar codigo o explicaciones plausibles pero incorrectas, especialmente en dominios legacy poco representados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene licencia no disponible en la informacion proporcionada, lo que podria introducir restricciones adicionales no verificadas.
- El tamano del repo (96.9 GB) y la ausencia de datos de parametros activos dificultan estimar requisitos de inferencia en hardware consumer.
- La longitud de contexto no esta declarada formalmente; el dato de 16K proviene de mediciones de throughput, no de una especificacion oficial.
- El modelo esta orientado a dominios muy especificos (COBOL, Java, Quarkus, Jakarta EE, frontend); su rendimiento fuera de esos dominios no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-sophia-3.0-moe-26b
- Edicion MLX: https://huggingface.co/Walkowicz/kairos-sophia-3.0-moe-26b-mlx
- Auditoria de benchmarks: https://huggingface.co/Walkowicz/kairos-sophia-3.0-moe-26b/blob/main/BENCHMARK.md
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado en la model card; sin URL directa en la informacion proporcionada)
