# RenormalizationTech/Qwen3-4B-tuneLLM-PRL-Writing-QLoRA

## Resumen

Qwen3-4B-tuneLLM-PRL-Writing-QLoRA es un adaptador LoRA/QLoRA de investigación publicado por RenormalizationTech sobre el modelo base cuantizado en NF4 RenormalizationTech/Qwen3-4B-tuneLLM-NF4, que a su vez deriva de Qwen/Qwen3-4B. No se trata de un modelo completo, sino de un adaptador PEFT de rango 128 que se carga sobre el checkpoint NF4 congelado. El objetivo declarado es la adaptación de dominio a texto científico de física, entrenando sobre un corpus de 100 artículos de Physical Review Letters con licencia CC BY 4.0.

El experimento mide la pérdida de verosimilitud (NLL) sobre artículos retenidos, que baja de 1,975 a 1,734 con el adaptador, y evalúa además un conjunto de tareas de opción múltiple, GSM8K e IFEval. El autor es explícito: la mejora de calidad de escritura humana no está establecida y existe una regresión medida en precisión numérica de GSM8K (de 117/128 a 111/128). Es, por tanto, un artefacto de reproducibilidad científica más que un modelo listo para producción.

La relevancia es metodológica: documenta con detalle el linaje de revisiones (commit del base NF4, commit upstream de Qwen3-4B), los presupuestos de entrenamiento (época 1, paso 69, 522.380 tokens de pérdida frente a la ejecución completa de 3 épocas y 1.567.140 tokens), y publica el paquete de reproducción con splits 70/10/20 y atribuciones de los 100 artículos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA all-linear sobre base NF4 |
| Parametros totales | No disponible (adaptador LoRA de rango 128; el base es Qwen3-4B, ~4.000 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenado con longitud de secuencia 1024) |
| Tipos de cuantizacion | Base en NF4; adaptadores en FP32; se reportan variantes q8, q4 y GGUF bf16 en la evaluacion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only Qwen3 de aproximadamente 4.000 millones de parametros. La configuracion LoRA es all-linear con rango 128, alpha 256, dropout 0,05, learning rate 5e-05, semilla 42 y longitud de secuencia 1024. Los pesos del base NF4 se restauran desde la cuantizacion almacenada y los modulos no cuantizados en FP32 coinciden con la preparacion PEFT; los adaptadores se exportan en FP32. El config PEFT exportado fija el commit e9af208e44e083b77702a71d8aa65b7d97f78ce6 del repositorio NF4, no el commit upstream de Qwen.

El entrenamiento consiste en continuar el modelado causal de lenguaje sobre LaTeX limpio de articulos cientificos. El corpus son 100 papers de PRL con atribuciones, URLs versionadas y DOIs verificados; el preprocesado elimina comentarios, bloques ocultos, autores, financiacion y material final, preservando ecuaciones, citas y macros. El split preparado es 70/10/20. El artefacto exportado corresponde a la epoca 1, paso 69, con 522.380 tokens de perdida, mientras que la ejecucion completa contemplaba 3 epocas y 207 pasos con 1.567.140 tokens. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto causal sobre el modelo base Qwen3-4B, con adaptacion al registro y estructura del texto cientifico de fisica en LaTeX.
- Razonamiento y respuesta a preguntas de opcion multiple de caracter general (general_mc) y de fisica (physics_mc).
- Razonamiento matematico de tipo GSM8K, con una regresion medida respecto al base NF4.
- Seguimiento de instrucciones con formato estricto, evaluado con el scorer oficial de IFEval.
- Generacion de texto de escritura cientifica en modo zero-shot y few-shot (dos ejemplos), con diagnostico automatico de fidelidad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en adaptacion de dominio: reproducir el experimento de QLoRA sobre corpus cientifico con los splits publicados y comparar la NLL en articulos retenidos frente al base NF4 y al control BF16.
- Estudio de tradeoffs de cuantizacion: usar las condiciones nf4_base, bf16_base, bf16_control, q8 y q4 para analizar como afecta la cuantizacion a tareas de matematicas y seguimiento de instrucciones.
- Generacion asistida de borradores en LaTeX para fisica: el adaptador ha visto ecuaciones, citas y macros de PRL, por lo que puede emplearse como punto de partida experimental para redactar secciones tecnicas, siempre con revision humana.
- Auditoria de evaluaciones: reutilizar el paquete de reproduccion (evaluation.json, selection.json) como plantilla para disenar evaluaciones con gates de seleccion y controles pareados.
- Docencia y formacion en tecnicas PEFT: servir de ejemplo completo de linaje de revisiones, presupuestos de entrenamiento y trazabilidad de licencias de un adaptador LoRA.
- Analisis de fidelidad en escritura cientifica: emplear los diagnosticos automaticos (fidelity flags, generation caps) para estudiar la tendencia del adaptador a introducir contenido no fiel frente al base.
- Base para experimentos de steering o refusal: al formar parte del proyecto tuneLLM, puede integrarse en pipelines de trait steering y compararse con otros adaptadores del catalogo.

## Benchmarks y rendimiento

Resultados reportados por el autor (subconjuntos locales, no leaderboards estandar):

| Condicion | general_mc | physics_mc | gsm8k | ifeval | writing (flags fidelidad) |
|---|---|---|---|---|---|
| nf4_base | 85/128 | 63/96 | 117/128 | 24/32 | 60/60, 0 flags |
| nf4_adapter | 93/128 | 67/96 | 111/128 | 23/32 | 60/60, 3 flags, 1 cap |
| bf16_base | 92/128 | 63/96 | 119/128 | 24/32 | 60/60, 0 flags |
| bf16_control | 95/128 | 64/96 | 114/128 | 25/32 | 60/60, 7 flags |
| bf16_gguf | 92/128 | 62/96 | 119/128 | 25/32 | no disponible |
| q8 | 89/128 | 61/96 | 121/128 | 25/32 | no disponible |
| q4 | 89/128 | 61/96 | 116/128 | 24/32 | no disponible |

Perdida y perplejidad en articulos retenidos:

| Condicion | NLL | Perplejidad |
|---|---:|---:|
| nf4_base | 1,974938 | 7,206173 |
| nf4_adapter | 1,733950 | 5,662979 |
| bf16_base | 1,929116 | 6,883423 |
| bf16_control | 1,713637 | 5,549108 |
| nf4_repeat | 1,733926 | 5,662842 |

Notas del autor: MMLU usa subconjuntos locales zero-shot de verosimilitud, GSM8K usa fallback numerico e IFEval su scorer oficial estricto; no son puntuaciones de leaderboard. Una NLL menor mide ajuste, no calidad de escritura ni capacidad de benchmark.

## Requisitos de hardware

- El adaptador ocupa 1,1 GB en el repositorio; el consumo real depende del base Qwen3-4B en NF4, que ronda los 2,5-3 GB de VRAM en pesos, mas overhead de activaciones y KV cache.
- Para inferencia en NF4 sobre GPU consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 son suficientes para secuencias moderadas.
- Para evaluacion en BF16 completa se recomienda A100 40/80 GB o H100; en BF16 el base de 4.000 M ocupa unos 8 GB solo en pesos.
- Despliegue: al ser un adaptador PEFT, requiere cargar el base NF4 con transformers + peft; las variantes GGUF/q4/q8 reportadas por el autor sugieren compatibilidad con llama.cpp/Ollama para el base, aunque no se documenta un GGUF especifico del adaptador.
- vLLM y TGI pueden servir el base, pero la carga de adaptadores LoRA sobre un base NF4 requiere verificacion adicional no cubierta en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-tuneLLM-PRL-Writing-QLoRA (este) | Adaptador sobre ~4.000 M | No disponible | QLoRA de dominio fisica | Apache 2.0 | Hugging Face, 53 descargas |
| Qwen/Qwen3-4B (base upstream) | ~4.000 M | No disponible en la informacion | Modelo generalista | Apache 2.0 | Hugging Face |
| RenormalizationTech/Qwen3-4B-tuneLLM-NF4 (base directo) | ~4.000 M cuantizado NF4 | No disponible | Base cuantizado del proyecto tuneLLM | Apache 2.0 | Hugging Face |
| Adaptadores del catalogo tuneLLM (p. ej. Gemma 4 QASPER) | Variable | No disponible | Adaptacion de dominio cientifico | Apache 2.0 | GitHub releases |

No se dispone de comparaciones con adaptadores de dominio equivalentes de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora de calidad de escritura cientifica humana no esta establecida; el autor lo declara explicitamente.
- Regresion medida en GSM8K numerico: de 117/128 a 111/128 respecto al base NF4, aunque las respuestas con formato estricto correcto suben de 97 a 106.
- El adaptador genera mas flags automaticos de fidelidad (3 frente a 0 del base NF4) y un caso de generation cap, lo que sugiere mayor riesgo de contenido no fiel en escritura.
- IFEval baja ligeramente (24/32 a 23/32) respecto al base NF4.
- No se establece mejora en aceptacion en PRL, novedad, originalidad, preferencia humana ni correccion cientifica.
- El texto limpio del corpus no es LaTeX compilable de forma autonoma y las versiones de origen pueden preceder a la redaccion final en PRL.
- Dependencia estricta de un commit concreto del base NF4; usar otra revision puede invalidar la reproducibilidad.
- El repositorio se publico inicialmente en privado; algunas tarjetas y recibos historicos conservan ese estado como registro.
- Idiomas soportados no documentados; el uso fuera de ingles cientifico no esta validado.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto es experimental y no esta validado para produccion.
- Riesgo de alucinacion en citas, DOIs y ecuaciones al generar texto cientifico; requiere verificacion humana.

## Enlaces

- Hugging Face: https://huggingface.co/RenormalizationTech/Qwen3-4B-tuneLLM-PRL-Writing-QLoRA
- Modelo base NF4: https://huggingface.co/RenormalizationTech/Qwen3-4B-tuneLLM-NF4
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio tuneLLM: https://github.com/RenormalizationTech/tuneLLM
- Resultados y ejemplos: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/showcase.md
- Reproduccion y entorno: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/reproduce.md
- Metodos y referencias: https://github.com/RenormalizationTech/tuneLLM/blob/main/docs/references.md
- Catalogo de releases: https://github.com/RenormalizationTech/tuneLLM/blob/main/releases/README.md
