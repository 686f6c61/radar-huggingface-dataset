# Walkowicz/kairos-sophia-3.0-moe-26b

## Resumen

Kairos Sophia 3.0 MoE 26B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts desarrollado por Walkowicz, afinado a partir de `thinkingmachines/Inkling-2-Mini`. Con 26.070.385.152 parámetros totales, 128 expertos enrutados más expertos compartidos y una torre de visión nativa, está especializado en ingeniería de software, modernización de sistemas legacy (COBOL, Java, Quarkus, Jakarta EE), desarrollo frontend y codificación agéntica con tool calling.

El modelo se distribuye principalmente en formato GGUF (con variantes BF16, Q5_K_M, UD-Q3_K_XL y UD-IQ1_M) y está pensado para ejecutarse en Ollama y entornos compatibles con endpoints. Su entrenamiento siguió un pipeline de tres etapas: SFT completo (22.754 muestras curadas, eval_loss 0.3292), DPO (409 pares, 100% de precisión de recompensa en held-out) y GRPO RLVR verificado por ejecución, preservando la integridad del proyector multimodal (422 tensores mmproj).

Es relevante ahora porque combina visión, razonamiento agéntico y conocimiento de dominios empresariales concretos en un único modelo de licencia Apache 2.0, con soporte bilingüe inglés y portugués de Brasil nativo, y porque ofrece cuantizaciones que lo hacen desplegable en hardware consumer. Su enfoque en modernización de legacy y en tool calling lo diferencia de modelos generalistas del mismo rango de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Inkling2Loop), transformer multimodal con torre de vision nativa |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan pruebas a 16K de contexto) |
| Tipos de cuantizacion | BF16, Q5_K_M, UD-Q3_K_XL, UD-IQ1_M; MLX en bf16, 8bit y 5bit |
| Idiomas soportados | Ingles (en), portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal), safetensors (pesos originales), MLX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Inkling2Loop de `thinkingmachines/Inkling-2-Mini`, un transformer MoE con 128 expertos enrutados más expertos compartidos y una torre de vision integrada. El proyector multimodal (`mmproj`) consta de 422 tensores y se preserva en BF16 y Q8_0, con integridad nativa F32 en 74 tensores adicionales. La pipeline de entrenamiento tuvo tres etapas: primero un SFT completo (Gate G2) con 22.754 muestras curadas que alcanzo un eval_loss de 0.3292; despues un DPO de 409 pares centrados en WCAG y Jakarta EE con un 100% de precisión de recompensa en held-out (+10.77); y finalmente un GRPO RLVR verificado por ejecución.

La innovacion principal es la preservacion completa del stack multimodal durante el afinado: los 422 tensores del `mmproj` se mantienen intactos, lo que permite conservar la capacidad de vision del modelo base tras las tres etapas de entrenamiento. Ademas, el uso de RLVR verificado por ejecucion sugiere un enfasis en correccion funcional del codigo generado, no solo en preferencia humana.

## Capacidades

- Generacion de texto y razonamiento general en ingles y portugues de Brasil.
- Vision-language: procesamiento de imagenes junto con texto (pipeline `image-text-to-text`).
- Generacion de codigo en dominios de ingenieria de software: COBOL, Java, Quarkus, Jakarta EE y frontend.
- Modernizacion de sistemas legacy: traduccion y refactorizacion de COBOL a stacks modernos.
- Tool calling y function calling para integracion en pipelines agenticos.
- Codificacion agentica con razonamiento multi-paso.
- Soporte de MCP (Model Context Protocol) segun los resultados reportados en la model card.
- Capacidades de WorldSim segun la evaluacion interna del autor.
- Cumplimiento de accesibilidad WCAG (entrenado con pares DPO especificos).

## Casos de uso

- Modernizacion de COBOL a Java/Quarkus: el modelo puede recibir fragmentos de codigo COBOL legacy y generar equivalentes en Java con Jakarta EE, aprovechando su entrenamiento especifico en estos stacks y su capacidad de razonamiento multi-paso para preservar la logica de negocio.
- Asistente de codificacion agentica en IDE: gracias al soporte de tool calling y MCP, puede integrarse en entornos como Continue o Cline para ejecutar tareas de refactorizacion con acceso a herramientas externas y verificacion por ejecucion.
- Revision de accesibilidad frontend: su entrenamiento DPO con pares WCAG lo hace adecuado para auditar componentes de interfaz y proponer correcciones de accesibilidad en HTML/CSS/JS.
- Procesamiento de documentacion tecnica con vision: al conservar la torre de vision, puede interpretar diagramas de arquitectura, capturas de pantalla de errores o esquemas de bases de datos junto con texto explicativo.
- Atencion al cliente tecnica en portugues de Brasil: su soporte nativo de pt-BR permite gestionar conversaciones multi-turno con usuarios lusohablantes en contextos de soporte de software.
- Generacion de tests y verificacion: el entrenamiento con RLVR verificado por ejecucion sugiere utilidad para generar pruebas unitarias y validar correccion funcional en pipelines de CI/CD.
- Migracion de aplicaciones Jakarta EE: puede analizar descriptores de despliegue, anotaciones y configuracion de servidores de aplicaciones para proponer migraciones a Quarkus.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Held-out eval (UD-Q3_K_XL) | 85.27% (292 muestras) | 95.59% en modalidad, 100% en WorldSim y MCP |
| Stage 2 DPO (step 12) | 100% accuracy (+10.77) | 409 pares WCAG + Jakarta EE |
| Throughput A100 (UD-Q3_K_XL) | 50-53 tok/s generacion | Prompt 930+ tok/s, 16K contexto |
| Integridad multimodal | 422 + 74 tensores | mmproj BF16 y Q8_0 incluidos |

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 96.9 GB (incluye todas las cuantizaciones). La variante UD-IQ1_M deberia caber en GPUs consumer de 8-12 GB, y UD-Q3_K_XL en torno a 12-16 GB, aunque estas cifras no se confirman en la model card.
- GPU recomendadas: A100 para la variante UD-Q3_K_XL (throughput medido de 50-53 tok/s).
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con cuantizaciones Q3/Q5; en GPUs de 8-12 GB solo con UD-IQ1_M.
- Opciones de despliegue: Ollama (soporte explicito via tag), llama.cpp (formato GGUF), MLX para Apple Silicon (edicion separada con bf16, 8bit y 5bit), endpoints compatibles.
- Latencia y throughput: 50-53 tok/s de generacion y 930+ tok/s de prompt en A100 con UD-Q3_K_XL a 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kairos Sophia 3.0 MoE 26B | 26B totales (MoE) | no disponible | Apache 2.0 | Vision, EN/PT-BR, especializado en legacy y agentic coding |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Alternativas generalistas de ~26B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y portugues de Brasil; no hay soporte declarado de castellano ni de otros idiomas.
- Los benchmarks reportados son internos del autor (held-out propio, DPO propio) y no comparables con estandares publicos como MMLU o HumanEval.
- Riesgo de alucinacion en generacion de codigo legacy: la traduccion de COBOL a Java puede producir equivalentes sintacticamente validos pero semanticamente incorrectos; se recomienda verificacion por ejecucion.
- El modelo base `thinkingmachines/Inkling-2-Mini` no tiene ficha publica de licencia confirmada en la informacion disponible; aunque el afinado se distribuye como Apache 2.0, conviene revisar la licencia del base antes de uso comercial.
- El repo pesa 96.9 GB por incluir multiples cuantizaciones; la descarga completa no es necesaria pero el almacenamiento debe planificarse.
- La longitud de contexto no esta declarada oficialmente; las pruebas se hicieron a 16K, por lo que no se debe asumir mas.
- El numero de parametros activos no se publica, lo que dificulta estimar coste real de inferencia por token.
- El modelo tiene 0 likes y 1873 descargas, lo que sugiere adopcion limitada y poca validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-sophia-3.0-moe-26b
- Edicion MLX: https://huggingface.co/Walkowicz/kairos-sophia-3.0-moe-26b-mlx
- Auditoria de benchmarks: https://huggingface.co/Walkowicz/kairos-sophia-3.0-moe-26b/blob/main/BENCHMARK.md
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
