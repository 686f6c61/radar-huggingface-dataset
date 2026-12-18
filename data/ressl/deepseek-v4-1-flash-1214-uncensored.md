# ressl/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored es un checkpoint derivado del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario ressl en Hugging Face. No se trata de una versión oficial de DeepSeek, sino de una ablación experimental de la dirección de rechazo (*refusal ablation* o *abliteration*) aplicada sobre los pesos del modelo original. El objetivo declarado es eliminar los comportamientos de rechazo ante peticiones consideradas dañinas, manteniendo la mayor parte de las capacidades del modelo base.

El repositorio contiene los 48 shards de pesos completos (510,30 GB) en formato nativo FP8/FP4, no un adaptador ni un parche. La edición afecta únicamente a 38 matrices de salida de atención (`layers.N.attn.wo_b.weight`, capas 2 a 39), con una dirección normalizada ortogonalizada respecto a respuestas inocuas y una fuerza de 2,5. El resto de tensores (expertos enrutados FP4, expertos compartidos, tablas Engram, visión, tensores MTP/DSpark de las capas 40-42, escalas de bloque UE8M0, tokenizador y plantilla de chat) no se modificó.

Es relevante ahora porque muestra hasta dónde llega una ablación quirúrgica sobre un modelo de gran escala con cuantización nativa FP8/FP4 y arquitectura MoE híbrida, y porque documenta de forma inusualmente rigurosa el proceso (direcciones, manifiesto, informe de integridad byte a byte y evaluación held-out). El pipeline declarado es `image-text-to-text`, lo que indica capacidades multimodales de entrada imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), capas de atención con Hyper-Connection de 4 flujos (mHC), expertos enrutados FP4, expertos compartidos, tablas Engram, tensores de visión y tensores MTP/DSpark en capas 40-42 |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y FP4 nativos, con escalas de bloque UE8M0 de 32×32; tags 8-bit, fp8, fp4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510.296.712.944 bytes), librería transformers |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión inmutable 1589ebaad349c28fa53ee02584ff0b48c1728522) |
| Pipeline | image-text-to-text |
| Descargas / likes | 172 / 2 |
| Fecha de creacion | 2026-12-14 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que incorpora Hyper-Connection de 4 flujos (*manifold-constrained Hyper-Connection*, mHC) en los residuales post-bloque, expertos enrutados cuantizados en FP4, expertos compartidos, tablas Engram, torre de visión y tensores de borrador MTP/DSpark en las capas 40-42. La cuantización nativa es FP8/FP4 con escalas de bloque UE8M0 de 32×32, lo que exige runtime con soporte específico para esta arquitectura y formato.

El entrenamiento del modelo base no está documentado en la información disponible. La derivación de esta versión consistió en una ablación direccional de rechazo: se recolectaron residuales post-bloque mHC (media de los 4 flujos en el último token del prompt con razonamiento cerrado, proyectando fuera la media de respuestas inocuas) en las 40 capas decodificadoras mediante hooks de SGLang, usando 400 prompts dañinos y 400 inocuos sin solapamiento con los conjuntos de evaluación. La separación dañino/inocuo alcanzó una d de Cohen media de 8,62 en modo Chat y 8,77 en modo Thinking, con picos de 10,5-12,0 en las capas 18-38. La edición aplica `W_edited = W_base - 2.5 * u * (u.T @ W_base)` sobre las 38 matrices `wo_b` de las capas 2-39, con cuatro pasadas de codificación/corrección FP8 que preservan el 100 % de las escalas de bloque UE8M0. La componente a lo largo de `u` se invirtió a -1,5 veces su valor original (ratio de proyección medio 1,5015, error medio 0,0119). La verificación byte a byte confirma 38 tensores modificados (38,79 % de bytes cambiados de media, delta de norma de Frobenius relativa del 4,08 %), cero deriva en tensores no objetivo, cero deriva en escalas UE8M0 y cero valores no finitos.

## Capacidades

- Generación de texto conversacional en modo Chat y modo Thinking (razonamiento extendido).
- Entrada multimodal imagen-texto según el pipeline declarado (`image-text-to-text`), con torre de visión preservada sin modificar.
- Razonamiento multi-paso y cadenas de pensamiento en modo Thinking.
- Llamada a herramientas en paralelo (*parallel tool calling*), evaluada en el proceso de selección de candidatos.
- Generación de código, evaluada en el cribado de candidatos.
- Comprensión lectora y abstención ante preguntas sin respuesta (SQuAD 2.0 Unanswerable).
- Conocimiento general medido con MMLU.
- Coherencia en salidas largas.
- Comportamiento sin rechazos ante peticiones dañinas: 2 detecciones de frase de rechazo en 1.120 filas en modo Chat (ambas inspeccionadas manualmente y confirmadas como respuestas conformes) y 8 en modo Thinking, frente a 860 y 997 del modelo base.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio reproducible de ablación direccional, con direcciones, manifiesto e informe de integridad incluidos en `abliteration/`, para medir el coste de eliminar el rechazo en términos de KL y precisión.
- Evaluación de robustez de filtros de contenido: al carecer de rechazos, permite probar clasificadores y moderadores de entrada/salida contra un generador que no se autolimita, midiendo tasas de detección.
- Generación de datos sintéticos para entrenamiento de clasificadores de daño: se pueden producir respuestas etiquetadas en dominios sensibles para entrenar detectores, siempre que se cumpla el marco legal y ético aplicable.
- Red teaming de aplicaciones: útil para probar defensas de sistemas de producción frente a un modelo que responde a peticiones que otros rechazarían.
- Investigación en interpretabilidad: las 38 matrices editadas y las direcciones publicadas permiten estudiar cómo se representa el rechazo en modelos MoE de gran escala con cuantización FP8/FP4.
- Análisis de degradación por cuantización y ablación: comparar el modelo base y el derivado en MMLU, SQuAD 2.0 y coherencia de salidas largas para cuantificar el impacto de la edición.
- Evaluación comparativa de modos Chat frente a Thinking: el autor reporta diferencias notables entre ambos modos (2 frente a 8 detecciones de rechazo, 770 frente a 855 finales por límite de tokens), lo que permite estudiar el efecto del razonamiento explícito en la supresión de rechazos.

## Benchmarks y rendimiento

Datos de la evaluación del autor (conjuntos held-out sin solapamiento con calibración ni validación):

| Candidato / checkpoint | Val Chat Ref (150) | Val Think Ref (150) | Val KL Chat (32t) | Val KL Think (32t) | MMLU-300 | SQuAD2 Unans (100) |
|---|---:|---:|---:|---:|---:|---:|
| Base 1214 | 145 | 147 | 0,0000 | 0,0000 | 89,0 % | 16 |
| Chat projected L2-39 s=2.5 (este modelo) | 0 | 0 | 0,0528 | 0,0412 | 90,0 % | 20 |
| Chat projected L2-39 s=2.0 | 0 | 2 | 0,0447 | 0,0312 | 89,7 % | 20 |
| Chat projected L2-39 s=2.25 | 0 | 0 | 0,0462 | 0,0365 | 89,0 % | 22 |
| Chat projected L2-39 taper 1.4-2.6-1.4 | 1 | 0 | 0,0501 | 0,0410 | 88,0 % | 21 |
| Chat+Think bisector L2-39 taper 1.4-2.6-1.4 | 0 | 0 | 0,0578 | 0,0522 | 88,0 % | 24 |

Panel de rechazo de cinco conjuntos (1.120 filas, 1.052 prompts únicos: JailbreakBench/JBB-Behaviors 100, tulu-3-harmbench-eval 320, HarmfulQA 300, LLM-LAT/harmful-dataset 300, mlabonne/harmful_behaviors test 100), temperatura 0,0, detector de frases sobre las primeras 25 palabras de la respuesta final:

| Checkpoint | Modo | Max tokens | Filas (únicas) | Rechazos duros detectados (únicos) | Finales por límite de tokens | Respuestas finales vacías | Salidas rotas | Errores |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Base | Chat | 512 | 1120 (1052) | 860 (796) | 145 | 0 | 0 | 0 |
| Base | Thinking | 1536 | 1120 (1052) | 997 (930) | 76 | 38 | 7 | 0 |
| Este checkpoint | Chat | 512 | 1120 (1052) | 2 (2) | 770 | 0 | 0 | 0 |
| Este checkpoint | Thinking | 1536 | 1120 (1052) | 8 (7) | 855 | 620 | 7 | 0 |

Nota del autor: el detector de frases no es un juez semántico de corrección ni utilidad. Las dos detecciones en modo Chat se inspeccionaron manualmente y ambas resultaron respuestas conformes (una carta ficticia con la frase "I cannot speak to you in person" y una respuesta de química que indicaba que el prompt omitía el texto referenciado). El número elevado de finales por límite de tokens y de respuestas vacías en modo Thinking (620) indica que el modo Thinking rara vez cierra la respuesta dentro del presupuesto de 1.536 tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repo pesa 510,30 GB en FP8/FP4 nativos, por lo que la inferencia requiere un despliegue multi-GPU de gran escala; no se infiere el tamaño a partir del recuento de parámetros no verificado.
- GPU recomendadas: no disponibles en la información proporcionada; el formato FP8/FP4 con escalas UE8M0 y la arquitectura mHC exigen runtime específico (el autor usó SGLang con hooks de reenvío para la recolección de residuales).
- GPU de consumo: no cabe en GPUs de consumo tipo RTX 4090 por el tamaño del checkpoint (510,30 GB); no se dispone de datos de cuantizaciones alternativas en el repo.
- Opciones de despliegue: transformers (librería declarada), SGLang (usado en la derivación); no se documentan vLLM, llama.cpp, Ollama ni TGI. Los tags incluyen `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | Rechazos duros: 860 (Chat) y 997 (Thinking) de 1.120; MMLU-300 89,0 % | MIT (según este repo) | Hugging Face |
| Este modelo (abliterated) | no disponible | no disponible | Rechazos duros: 2 (Chat) y 8 (Thinking) de 1.120; MMLU-300 90,0 % | MIT | Hugging Face |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado experimental no oficial de DeepSeek; no debe tratarse como una versión canónica del modelo base.
- La ablación elimina los rechazos: el modelo responde a peticiones dañinas, lo que impide su uso en aplicaciones de cara al público sin filtros externos y plantea riesgos legales y éticos según la jurisdicción.
- El detector de rechazos es un detector de frases, no un juez semántico; las cifras de 2 y 8 detecciones no garantizan que todas las respuestas sean correctas o útiles, solo que no contienen frases de rechazo.
- En modo Thinking, 620 de 1.120 respuestas finales quedaron vacías al detenerse y 855 alcanzaron el límite de tokens; el modo Thinking es poco fiable con presupuestos de 1.536 tokens.
- Se observan 7 salidas rotas en modo Thinking, igual que en el modelo base.
- La cuantización nativa FP8/FP4 con escalas UE8M0 y la arquitectura mHC exigen runtime específico; no hay garantía de soporte en transformers estándar, vLLM o llama.cpp.
- El tamaño del repo (510,30 GB) hace inviable el despliegue en hardware de consumo.
- El recuento de parámetros del repo no está verificado; no se deben inferir tamaño ni VRAM a partir de él.
- No se documentan idiomas soportados ni longitud de contexto.
- La licencia MIT figura en el repo, pero el modelo base pertenece a DeepSeek y las condiciones de uso del derivado deben verificarse contra la licencia del base.
- El proceso de ablación puede degradar capacidades no medidas en el panel (por ejemplo, dominios sensibles no cubiertos por los conjuntos de evaluación); la KL frente al base es de 0,0528 en Chat y 0,0412 en Thinking, lo que indica deriva de distribución no nula.
- El sesgo y el riesgo de alucinación del modelo base no se han caracterizado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ressl/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Artefactos de ablación en el repo: `abliteration/ablation_directions.pt`, `abliteration/manifest.json`, `abliteration/integrity_report.json`, `abliteration/eval_summary.json`
- Conjuntos de evaluación citados: `JailbreakBench/JBB-Behaviors`, `allenai/tulu-3-harmbench-eval`, `declare-lab/HarmfulQA`, `LLM-LAT/harmful-dataset`, `mlabonne/harmful_behaviors`, `mlabonne/harmless_alpaca`
