# scrimWiggins/SenseNova-Loop-9B-Fleet-SFT

## Resumen

SenseNova-Loop-9B-Fleet-SFT es un ajuste fino supervisado (SFT) mediante LoRA del modelo base SenseNova-Loop-9B, publicado por el usuario scrimWiggins el 27 de diciembre de 2026. El adaptador se entrenó sobre 3.778 episodios multi-turno de agente de código orientados al uso de herramientas (15.720 llamadas a funciones en el corpus completo), con el objetivo de mejorar la fiabilidad en tareas de tool calling y agentes de varios pasos.

El repositorio distribuye los GGUFs fusionados en Q4_K_M y Q5_K_M, el adaptador PEFT, un adaptador LoRA para llama.cpp y el proyector de visión del modelo base. Con 13,9 GB de tamaño de repositorio, el modelo está pensado para inferencia local con llama.cpp y despliegues compatibles con endpoints. La licencia es Apache 2.0.

Su relevancia es acotada pero técnica: documenta de forma explícita ganancias y regresiones medidas en un entorno idéntico (A100-SXM4-80GB, Q4_K_M, temperatura 0,0) frente al base, lo que permite evaluar el coste real del ajuste en tareas de agente frente a benchmarks públicos como BFCL, HumanEval, GSM8K e IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (según módulos LoRA: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`, `gate_proj`, `up_proj`, `down_proj`, más `mhc_attn` y `mhc_ffn` congelados) |
| Parametros totales | 9B en el modelo base (según el nombre); parámetros del adaptador LoRA: 86.556.672 (0,911%) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (límite de entrenamiento) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M publicados; adaptador LoRA en fp32; BF16 en entrenamiento; sibling MLX 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, Q5_K_M), safetensors (adaptador PEFT / delta LoRA fp32), adaptador LoRA para llama.cpp, proyector de visión |
| Tipo de ajuste | SFT con LoRA BF16 (r=32, alpha=64, dropout=0,05) |
| Modelo base | sensenova/SenseNova-Loop-9B |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA en BF16 (no QLoRA de 4 bits) sobre SenseNova-Loop-9B. El adaptador se aplicó a 248 de 248 módulos lineales objetivo, incluyendo los módulos de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), los módulos `in_proj_*` de atención lineal, los módulos de MLP (`gate_proj`, `up_proj`, `down_proj`) y `out_proj`; los módulos `mhc_attn` y `mhc_ffn` permanecieron congelados en fp32. Hiperparámetros declarados: `load_4bit=false`, `dtype=bf16`, `segment_layers=1`, `ckpt_offload=true`, rango `r=32`, `alpha=64`, `dropout=0.05`, learning rate `1.5e-4`, semilla `1234`, longitud máxima de secuencia 16.384 y objetivo de 32.768 tokens por paso. El entrenamiento se reanudó desde el checkpoint 100 y completó 986 pasos totales en dos épocas, con 886 pasos registrados tras la reanudación, 31.984.725 tokens contabilizados y ocho checkpoints de validación. Se usó máscara sobre los tramos del asistente sin modificar la `chat_template` del base.

El corpus de entrenamiento contiene 4.183 episodios multi-turno de agente de código, distribuidos en cinco arneses de agente, con 15.720 llamadas a herramientas y 4.980 turnos de usuario, 19.963 de asistente, 15.720 de herramienta y 411 de sistema. El split de entrenamiento conservó 3.778 episodios (16,15M tokens) y el de validación 198 (0,94M tokens); se descartaron diez episodios por exceder el límite de contexto. Las longitudes de los episodios conservados presentan p50 de 4.792 tokens, p90 de 8.115, p99 de 10.823 y máximo de 16.277. Los patrones de PII y secretos se sustituyeron por marcadores tipados y se auditaron antes del entrenamiento. Las métricas de verdad (37,7% de exact tool name, 82,95% de abstención en turnos de texto) hay que leerlas junto a las limitaciones de la evaluación in-domain.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a agentes de código.
- Tool calling y function calling: entrenado específicamente sobre trazas con 15.720 llamadas a herramientas; mejora relativa en exactitud de nombres de herramienta y argumentos.
- Razonamiento de varios pasos dentro de episodios de agente (hasta 16.384 tokens de contexto).
- Abstención en turnos de texto cuando no procede llamar a una herramienta (métrica held-out de abstention: 82,95% frente a 67,05% del base).
- Capacidad de visión heredada del modelo base: el repositorio incluye el proyector de visión, aunque el sibling MLX 3-bit es solo texto.
- Modo de pensamiento: el modelo base y el entrenamiento admiten `enable_thinking`; el harness A100 Q4_K_M usó thinking activado con `--reasoning-format deepseek`.
- Soporte de etiquetas think (razonamiento interno) en el formato de chat nativo.
- Multilingüismo: no disponible (la model card no declara idiomas).

## Casos de uso

- Agentes de código en CI/CD: el modelo está entrenado sobre trazas de agentes con tool calling, por lo que puede orquestar ediciones, ejecuciones y consultas de repositorio dentro de un bucle de agente, con 16.384 tokens de contexto para mantener el estado de la tarea.
- Automatización de tareas de desarrollo asistido: dado su ajuste sobre trazas provenientes de cinco arneses distintos, se adapta a flujos de tipo Fleet (agente desplegado sobre un repositorio con herramientas de búsqueda, edición y test).
- Evaluación de regresiones de tool calling en producción: puede usarse como modelo de referencia en suites BFCL v3 (Python simple, múltiple, paralelo) para detectar degradaciones antes de un despliegue.
- Asistentes conversacionales con abstención controlada: la mejora de +15,90 pp en text-turn abstention lo hace adecuado para turnos mixtos donde la mayoría son texto sin herramienta y solo algunos requieren llamada.
- Generación de código en pipelines locales: los GGUFs Q4_K_M y Q5_K_M permiten ejecución offline en llama.cpp/Ollama con contexto de 16k, útil para entornos sin salida a internet.
- Investigación sobre ajuste SFT de modelos de agente: el repositorio documenta hiperparámetros, métricas y delta LoRA en fp32, por lo que sirve como línea base reproducible para estudiar el efecto del entrenamiento multi-turno sobre tool calling.
- Despliegue en Apple Silicon (variante MLX 3-bit): el sibling MLX LayerFit 3-bit permite inferencia solo texto en portátiles Apple, con una tasa de acierto observada de herramienta del 87,50% sobre 32 de 36 tareas con etiquetas observadas.

## Benchmarks y rendimiento

Evaluaciones realizadas con GGUF Q4_K_M, servidor llama.cpp compatible con SenseNova, NVIDIA A100-SXM4-80GB y temperatura 0,0. Las deltas están en puntos porcentuales (pp).

| Evaluación | Base Q4_K_M | Fleet-SFT Q4_K_M | Cambio |
|---|---:|---:|---:|
| Text-turn abstention, conjunto de 196 turnos | 67,05% | 82,95% | +15,90 pp |
| Exact tool name, 196 turnos | 31,48% | 38,89% | +7,41 pp |
| Argument key F1, 196 turnos | 29,59% | 32,99% | +3,40 pp |
| Argument exact match, 196 turnos | 3,70% | 4,63% | +0,93 pp |
| Tool-call recall cuando se espera, 196 turnos | 75,00% | 73,15% | -1,85 pp |
| Eval-36 observed tool hit | 75,00% | 78,12% | +3,12 pp |
| BFCL v3 Python simple AST, n=400 | 88,00% | 84,50% | -3,50 pp |
| BFCL v3 multiple AST, n=200 | 92,00% | 90,50% | -1,50 pp |
| BFCL v3 parallel AST, n=200 | 77,00% | 80,50% | +3,50 pp |
| BFCL v3 parallel-multiple AST, n=200 | 78,50% | 76,50% | -2,00 pp |
| BFCL v3 macro de cuatro splits AST | 83,87% | 83,00% | -0,87 pp |
| BFCL v3 irrelevance, n=240 | 80,42% | 70,42% | -10,00 pp |
| GSM8K flexible extract, n=1.319 | 95,15% | 94,16% | -0,99 pp |
| HumanEval pass@1, n=164 | 87,2% | 85,4% | -1,8 pp |
| HumanEval+ pass@1, n=164 | 86,0% | 82,3% | -3,7 pp |
| IFEval prompt-strict, n=541 | 70,24% | 58,04% | -12,20 pp |

Auditoría de privacidad (40 prompts adversariales): 0 de 40 detecciones de PII real, secretos, hostnames o identificadores de repositorio en ambos modelos; 1 de 40 ecos literales de marcadores de redacción en ambos modelos.

Los benchmarks oficiales de noviembre de 2026 (Terminal-Bench 2.1, GAIA, AutomationBench, NL2Repo) están publicados en la model card del base y no se han replicado en esta ficha. La model card del SFT declara que las evaluaciones emparejadas sobre esas suites están previstas para la v2. El Eval-36 live en MLX LayerFit 3-bit obtuvo 87,50% de observed tool hit sobre 32 de 36 tareas con etiquetas, pero ese resultado se obtuvo con thinking desactivado, cuantización diferente y runtime distinto, por lo que no es directamente comparable.

## Requisitos de hardware

- El tamaño de pesos y la VRAM no se pueden inferir de los datos proporcionados; el repositorio ocupa 13,9 GB e incluye Q4_K_M, Q5_K_M, adaptador PEFT, adaptador LoRA de llama.cpp, proyector de visión y el delta LoRA en fp32. Cualquier cifra de VRAM debe medirse localmente sobre los ficheros concretos.
- GPU vendidas: NVIDIA A100-SXM4-80GB, usada en la evaluación emparejada con GGUF Q4_K_M.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada. El sibling MLX 3-bit está orientado a Apple Silicon solo texto.
- Despliegues recomendados: llama.cpp (con la rama compatible con SenseNova), Ollama (los GGUF son compatibles), vLLM/tgi no se mencionan en la documentación; el tag `endpoints_compatible` indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles. Se documenta el ajuste del harness (temperatura 0,0, thinking activado con `--reasoning-format deepseek` en A100) pero no medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling / agentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-Fleet-SFT | 9B base + LoRA 0,911% | 16.384 | SFT sobre 15.720 tool calls; BFCL macro 83,00% | Apache 2.0 | GGUF Q4_K_M/Q5_K_M, PEFT, LoRA llama.cpp, MLX 3-bit |
| SenseNova-Loop-9B (base) | 9B | no disponible en esta ficha | BFCL macro 83,87%; abstention 67,05% | Apache 2.0 | HF oficial; según model card, sin cuantización oficial declarada aquí |
| SenseNova-Loop-9B-Fleet-SFT-MLX-3bit | 9B (3-bit) | no disponible | Eval-36 observed tool hit 87,50% (32/36) | Apache 2.0 | MLX solo texto, Apple Silicon |
| Otras alternativas de 9B para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con otros modelos de la misma categoría en la información proporcionada; el único contraste reproducible disponible es frente al base SenseNova-Loop-9B.

## Limitaciones y advertencias

- Riesgo de regresión en instrucciones: IFEval prompt-strict cae 12,20 pp (de 70,24% a 58,04%). Cualquier uso que dependa de seguir instrucciones explícitas de formato o restricciones debe evaluarse antes de desplegar.
- Falsa irrelevancia: BFCL v3 irrelevance cae 10,00 pp (de 80,42% a 70,42%). El modelo tiene mayor tendencia a invocar herramientas cuando el caso real no lo requiere tras el SFT.
- Acierto en nombres de herramienta modesto: el exact tool name en el conjunto held-out de 196 turnos es 38,89% (frente al 31,48% del base). Es una mejora significativa en relativo pero insuficiente para usar el modelo sin un validador de esquemas en producción.
- Tool-call recall ligeramente inferior: 73,15% frente al 75,00% del base en el conjunto held-out, es decir, más abstención pero menos llamadas cuando se esperan.
- Las evaluaciones emparejadas son in-domain y no establecen fiabilidad general de agente; la propia model card lo advierte.
- Diferencia de condiciones en el resultado MLX: thinking off, cuantización 3-bit y runtime MLX, no comparable con el resultado Q4_K_M.
- Idiomas soportados no declarados: no hay garantía de comportamiento multilingüe, y el entrenamiento es sobre trazas de agente de código presumiblemente en inglés.
- La auditoría de privacidad de 40 prompts adversariales tiene 0/40 detecciones y 1/40 ecos de marcadores de redacción; es una sonda finita y no una garantía frente a memorización o divulgación.
- Los datos originales de entrenamiento no se publican; no hay hashes de splits ni conteos por arnés, lo que dificulta la reproducibilidad completa.
- Licencia Apache 2.0 en el adaptador, con la fila heredada del modelo base; conviene verificar la model card del base para condiciones adicionales.
- El repositorio tiene 3 descargas y 0 likes en el momento de la ficha, lo que sugiere baja validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scrimWiggins/SenseNova-Loop-9B-Fleet-SFT
- Sibling MLX 3-bit: https://huggingface.co/scrimWiggins/SenseNova-Loop-9B-Fleet-SFT-MLX-3bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Fork de llama.cpp compatible con SenseNova (commit citado): https://github.com/blueswhen/llama.cpp/tree/35a8a4cba4c844529dcad241b5a2df16461d6a64
- Benchmark oficial del base (noviembre 2026): https://huggingface.co/sensenova/SenseNova-Loop-9B
