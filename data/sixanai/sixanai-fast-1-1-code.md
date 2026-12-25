# SixanAI/SixanAI-Fast-1.1-CODE

## Resumen

SixanAI-Fast-1.1-CODE es un modelo especializado en generacion de codigo e ingenieria de software desarrollado por SixanAI. Se obtiene mediante una fusion lineal (merge, `alpha = 0.675`) del fine-tune DoRA en BFloat16 `SixanAI/SixanAI-Fast-1-CODE` contra el modelo base `google/gemma-4-E2B-it`, ambos de la familia Gemma 4. El objetivo del merge es recuperar capacidad de seguimiento de instrucciones y razonamiento matematico sin perder la identidad y el sesgo hacia codigo de la version previa.

El modelo se publica bajo licencia Apache 2.0 con pesos en `safetensors` (BFloat16) y una version cuantizada GGUF Q4_K_M lista para inferencia local con Ollama o llama.cpp, ademas de un proyector multimodal en F16 para configuraciones de vision. Su relevancia actual radica en que, frente a la version 1, mejora un +11,09 % en IFEval prompt strict y un +7,50 % en GSM8K flexible, y corrige problemas de compatibilidad del tokenizer y processor con `vllm`.

Al ser un modelo filtrado para coding de baja latencia y tamano moderado (repo de 14,7 GB con pesos completos de 10,25 GB en BFloat16), resulta util para entornos donde se prioriza throughput y despliegue sencillo sobre rendimiento bruto en benchmarks generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B, fusion lineal de un fine-tune DoRA con el base (merge, alpha=0.675) |
| Parametros totales | no disponible (recuento sin verificar; no se infiere tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (usado en evaluacion con `max_model_len=4096`) |
| Tipos de cuantizacion | BFloat16 (nativo), GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BFloat16), GGUF (Q4_K_M y proyector F16), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4 E2B de Google y se construye en dos pasos: primero un fine-tune con DoRA (variante de LoRA) en BFloat16 sobre `SixanAI/SixanAI-Fast-1-CODE`, orientado a codigo y generacion de software; despues una fusion lineal con el checkpoing base `google/gemma-4-E2B-it` usando un coeficiente `alpha = 0.675`. Estafusion busca un compromiso entre la especializacion en codigo del fine-tune y la capacidad general del modelo base.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o attention lineal. El modelo se ha validado con `lm-evaluation-harness` usando backend `vllm` en `bfloat16`, `max_model_len=4096` y `--apply_chat_template`.

## Capacidades

- Generacion de codigo en multiples lenguajes y tareas de ingenieria de software (tarea principal del modelo).
- Seguimiento de instrucciones, avaluado con IFEval (mejora respecto a la v1).
- Razonamiento matematico basico-medio, evaluado con GSM8K.
- Comprension de texto y tareas generales (MMLU, HellaSwag, ARC-Challenge, WinoGrande, TruthfulQA).
- Capacidad multimodal image-text-to-text (etiqueta `image-text-to-text` y proyector multimodal F16 incluido).
- Uso conversacional con plantilla de chat (`apply_chat_template`).
- Multilingue (etiqueta `multilingual`; idiomas concretos no disponibles).
- Compatibilidad con `vllm`, `transformers` y `text-generation-inference` (etiqueta `text-generation-inference`).
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y multi-step reasoning: no disponible (no se documenta).
- Modo de razonamiento explicito o thinking mode: no disponible (no se documenta).

## Casos de uso

- Asistente de autocompletado y generacion de codigo en IDE: el modelo puede integrarse via `transformers` u Ollama para sugerir funciones, clases y explicaciones tecnicas con baja latencia, aprovechando su sesgo hacia coding.
- Revision de codigo automatizada en pipelines de CI/CD: su capacidad de seguir instrucciones (IFEval prompt strict 73,94 %) permite generar comentarios estructurados sobre diffs o PRs.
- Generacion de tests unitarios: el modelo puede recibir una firma de funcion y producir casos de prueba en varios lenguajes, usandose como paso previo a la ejecucion en el pipeline.
- Explicacion de complejidad y analisis de algoritmos: el modelo mantiene capacidad de razonamiento matematico (GSM8K flexible 68,99 %) adecuada para documentar complejidad y pasos de un algoritmo.
- Chat de documentacion tecnica multilingue: con etiqueta `multilingual` y soporte de plantilla de chat, puede atender consultas de documentacion o APIs en varios idiomas.
- Despliegue local en estaciones de desarrollo: el GGUF Q4_K_M de 3,43 GB permite ejecutar el modelo con Ollama en GPU de consumo o CPU, ideal para entornos sin acceso a la nube.
- Procesamiento de capturas de pantalla o diagramas en flujos de codigo: el proyector multimodal F16 (986 MB) permite usar la variante image-text-to-text para describir diagramas de arquitectura o UI antes de generar codigo.

## Benchmarks y rendimiento

Evaluado con `lm-evaluation-harness` (backend `vllm`, `dtype=bfloat16`, `max_model_len=4096`, `--apply_chat_template`):

| Benchmark | Metrica | Muestras | Fast-1-CODE (v1) | Fast-1.1-CODE (0.675) |
|---|---|---|---|---|
| GSM8K | strict / flexible | 1.319 | 54,51 % / 61,49 % | 60,42 % / 68,99 % |
| IFEval | prompt strict / inst strict | 541 | 62,85 % / 72,18 % | 73,94 % / 81,41 % |
| MMLU | acc | 14.042 | 54,83 % | 53,33 % |
| WinoGrande | acc | 1.267 | 62,43 % | 62,12 % |
| HellaSwag | acc / acc_norm | 10.042 | 48,49 % / 61,84 % | 47,80 % / 60,80 % |
| ARC-Challenge | acc / acc_norm | 1.172 | 45,56 % / 47,35 % | 44,71 % / 46,76 % |
| TruthfulQA (MC2) | acc | 817 | 46,77 % | 47,32 % |

No se han publicado resultados especificos de benchmarks de generacion de codigo (HumanEval, MBPP) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 10,25 GB en BFloat16 (pesos completos `model.safetensors`) para cargar el modelo en precision nativa; aproximadamente 3,43 GB en GGUF Q4_K_M mas overhead de contexto y activaciones.
- GPU recomendadas para BFloat16: GPU con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090, A10, L4, A100, H100). El modelo cabe en A100 40/80 GB y H100 con holgura.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BFloat16 y en GPUs con 8-12 GB usando la cuantizacion Q4_K_M (por ejemplo, RTX 3060 Ti/4070). En 6-8 GB la Q4_K_M es el formato recomendado.
- Despliegues soportados: `transformers` (con `device_map="auto"`), `vllm` (compatibilidad de tokenizer y processor corregida en esta version), Ollama (incluye `Modelfile`) y llama.cpp a traves del GGUF. `text-generation-inference` aparece como etiqueta.
- Latencia y throughput estimados: no disponibles (no se proporcionan numeros).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SixanAI-Fast-1.1-CODE | no disponible | 4096 tokens | IFEval prompt strict 73,94 %; GSM8K flexible 68,99 %; MMLU 53,33 % | Apache 2.0 | Hugging Face + Ollama |
| SixanAI-Fast-1-CODE (v1) | no disponible | no disponible | IFEval prompt strict 62,85 %; GSM8K flexible 61,49 %; MMLU 54,83 % | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | Apache 2.0 (segun NOTICE del repo) | Hugging Face |
| SixanAI-Fast-1 (general) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparacion muestra que 1.1-CODE mejora claramente a la v1 en IFEval y GSM8K, a costa de una ligera bajada en MMLU y algunos benchmarks de razonamiento general. Frente al modelo base Gemma 4 E2B no se han aportado numeros comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al derivar de Gemma 4 E2B hay que asumir los sesgos del modelo base y de los datos de preentrenamiento; no hay analisis de sesgo publicado en la ficha.
- Riesgo de alucinacion: TruthfulQA (MC2) alrededor del 47,32 %, lo que indica un margen significativo de mejora en veracidad; se recomienda validar salidas de codigo y matematicas antes de produccion.
- Limitaciones de contexto: el contexto evaluado es de 4096 tokens (`max_model_len=4096`); no se documenta soporte mas alla de esa longitud.
- Idiomas: etiqueta `multilingual` pero sin lista de idiomas soportados ni evaluacion por idioma, por lo que el rendimiento fuera de ingles no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero existen `TERMS.md` y `NOTICE` que conviene revisar; la atribucion a Google LLC sobre la arquitectura base es obligatoria segun la ficha.
- Compatibilidad de tokenizer y processor: se indica que la version 1.1 corrige problemas de integracion con `vllm`; aun asi, conviene probar la plantilla de chat en cada framework.
- Tamano del repo: 14,7 GB en total; el peso sin cuantizar (10,25 GB) exige planificacion de almacenamiento y VRAM.
- Sin datos de rendimiento en tareas de generacion de codigo (HumanEval, MBPP), lo que limita la evaluacion especifica para el caso de uso principal.

## Enlaces

- Hugging Face: https://huggingface.co/SixanAI/SixanAI-Fast-1.1-CODE
- SixanAI/SixanAI-Fast-1-CODE (version previa): https://huggingface.co/SixanAI/SixanAI-Fast-1-CODE
- SixanAI/SixanAI-Fast-1 (modelo general): https://huggingface.co/SixanAI/SixanAI-Fast-1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
