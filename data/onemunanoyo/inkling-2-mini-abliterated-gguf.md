# onemunanoyo/Inkling-2-Mini-Abliterated-GGUF

## Resumen
Inkling-2-Mini-Abliterated-GGUF es una reedición "abliterada" (supresión de mecanismos de rechazo mediante edición directa de pesos) de unos builds GGUF dinámicos de Unsloth del modelo Inkling-2-Mini v1 de Thinking Machines. Mantiene intacta la arquitectura original y aplica ediciones in situ sobre tensores concretos (`attn_output`, `ffn_down_exps`, `output`), conservando la asignación de cuantización por tensor del release de Unsloth.

Se distribuye exclusivamente en formato GGUF (varias cuantizaciones dinámicas UD-Q*, más un proyector de visión `mmproj` en BF16) y cuenta con 26.070.390.272 parámetros totales según los metadatos del Hub. Es relevante porque ofrece una variante de pesos abiertos con licencia Apache-2.0, orientada a usuarios que necesitan reducir rechazos en tareas legítimas de seguridad, cumplimiento o investigación, y porque mantiene el soporte multimodal imagen-texto del modelo base.

El autor ya ha publicado variantes más recientes (Balanced y Aggressive) además de esta v1, lo que indica una línea activa de experimentación. El repo ocupa 66,9 GB en total y acumula 2.353 descargas y 6 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con capas recurrentes en bucle: 24 capas físicas (0–5 prelude, 6–17 core iteradas 3 veces, 18–23 coda; 48 visitas lógicas), 128 expertos enrutados y 8 activos |
| Parametros totales | 26.070.390.272 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Unsloth Dynamic: UD-Q8_K_XL, UD-Q4_K_XL, UD-Q4_K_M, UD-Q2_K_XL; proyector de visión en BF16 |
| Idiomas soportados | en, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Inkling-2-Mini (v1) de Thinking Machines y emplea una arquitectura MoE con 24 capas físicas organizadas en tres tramos: un prelude de 6 capas (0–5), un núcleo (6–17) que se ejecuta tres veces en bucle (de ahí el nombre de operador `inkling2_loop` en llama.cpp) y un coda (18–23). Cada capa MoE dispone de 128 expertos enrutados, de los que se activan 8 por token. Esa estructura recurrente explica que las 24 capas físicas se traduzcan en 48 visitas lógicas durante el forward.

La operación de "abliteration" se realizó in situ sobre los ficheros GGUF de Unsloth, sin modificar cabeceras, offsets, embeddings, QKV de atención, gates ni cualquier tensor no objetivo. Los pesos editados son `attn_output.weight` (coeficientes por tramo: prelude 0,0862, core 1,2901, coda 2,0645), `ffn_down_exps.weight` (prelude 0,0; core pass 1 2,0645; core pass 2 1,9782; coda low 1,2901; coda high 1,5479) y `output.weight` (0,1725). En la variante `UD-Q2_K_XL` los tensores de expertos en `Q2_0` se dejan sin tocar mediante `--skip-qtypes Q2_0`. No hay información disponible sobre el dataset exacto de alineamiento post-entrenamiento, RLHF o DPO del modelo original, ni sobre la composición del corpus de preentrenamiento.

## Capacidades
- Generación de texto conversacional en inglés y japonés.
- Capacidades multimodales imagen-texto (`pipeline: image-text-to-text`) gracias al proyector de visión `mmproj` en BF16, sin modificar respecto al release de Unsloth.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort` con valores como `low` y `high`), con etiquetas think integradas en el chat template.
- Comportamiento orientado a conversaciones sin rechazo por defecto en contenido que el modelo original rechazaría; el nivel de supresión depende del tramo editado.
- Soporte de cuantización dinámica por tensor para ajustar tamaño y calidad.
- Compatible con endpoints (`endpoints_compatible`) y flujos conversacionales.
- No hay mención explícita en la documentación a tool calling, function calling ni modo agente, por lo que esas capacidades deben considerarse no disponibles hasta verificación propia.

## Casos de uso
- Investigación en alineación y seguridad: permite estudiar la respuesta de un MoE multimodal a perturbaciones controladas de pesos, reproduciendo el proceso de abliteración con los coeficientes publicados.
- Evaluación de robustez frente a jailbreaks: con un modelo con menos rechazos se pueden construir suites de ataque y defensa sin depender de un modelo fuera de control experimental.
- Aplicaciones de cumplimiento normativo sectorial: redacción o análisis de contenido sensible (forense, legal o médico) donde los rechazos del modelo base crean fricción con usuarios legítimos.
- Búsqueda de filtros de contenido: analizar qué patrones de rechazo reaparecen pese a la edición puntual de pesos.
- Demos multilingües inglés-japonés con entrada de imagen: con `UD-Q4_K_M` (~15,5 GiB) o `UD-Q2_K_XL` (~8,5 GiB) se pueden levantar servidores llama.cpp que acepten imágenes y respondan en JA/EN.
- Cuantización reproducible: servir como referencia para comparar cómo los coeficientes de abliteración interactúan con cuantizaciones dinámicas (Q2 vs Q4 vs Q8) y, en particular, para comprobar el efecto del `--skip-qtypes Q2_0`.
- Análisis lingüístico japonés: construcción de datasets de conversación JP con un modelo de pesos abiertos bajo licencia Apache-2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de evaluación reportada en la model card es una prueba de supresión de rechazos: en `UD-Q8_K_XL`, 4 de 15 (26,7 %) con `reasoning_effort="high"` frente a 14 de 93 (15,0 %) con `"low"`. Es una medición interna del autor sin descripción de la batería de prompts.

## Requisitos de hardware
- Tamaño de los ficheros GGUF (no equivalen a VRAM ni RAM): UD-Q8_K_XL 22,87 GB (21,30 GiB), UD-Q4_K_XL 17,63 GB (16,42 GiB), UD-Q4_K_M 16,61 GB (15,47 GiB), UD-Q2_K_XL 9,14 GB (8,51 GiB), mmproj BF16 0,64 GB.
- VRAM estimada: por encima del tamaño del fichero, con margen para KV cache y activaciones. Con UD-Q2_K_XL (8,51 GiB) debería caber en GPUs de 12 GB o 16 GB en tareas cortas; con UD-Q4_K_M (15,47 GiB) requiere 24 GB (RTX 3090/4090 o A5000); con UD-Q8_K_XL conviene A100 40 GB, H100 o dos GPUs de 24 GB.
- GPUs recomendadas: H100 o A100 para producción con UD-Q8_K_XL; RTX 4090/3090 para Q4_K_M o Q4_K_XL; GPUs consumer de 12–16 GB para Q2_K_XL. La variante MoE (8/128 activos) favorece el rendimiento en CPU con acceso a RAM suficiente vía llama.cpp.
- Cabe en GPU consumer: sí, al menos con cuantizaciones Q2 y Q4 según el presupuesto de VRAM, usando la variante GGUF.
- Opciones de despliegue: únicamente llama.cpp con build que soporte `inkling2_loop` (build de Unsloth o los PRs #32187 y #32695 de llama.cpp según la model card). No hay referencias a vLLM, TGI ni Ollama en la documentación.
- Latencia y throughput: no disponibles.
- El proyector `mmproj` solo se necesita si se van a pasar imágenes.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onemunanoyo/Inkling-2-Mini-Abliterated-GGUF | 26.070.390.272 | no disponible | sí (mmproj BF16) | Apache-2.0 | GGUF en HF |
| unsloth/Inkling-2-Mini-GGUF (base cuantizado) | no disponible (mismo MoE 128/8) | no disponible | sí | Apache-2.0 (según base) | GGUF en HF |
| thinkingmachines/Inkling-2-Mini (original) | no disponible (mismo MoE 128/8) | no disponible | sí | Apache-2.0 (según la card del abliterado) | pesos originales en HF |
| onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF | no disponible | no disponible | sí | Apache-2.0 | GGUF en HF |

La comparación se limita a la propia familia Inkling-2-Mini porque no hay datos de benchmarks ni de contexto para emparejarla con otros MoE multimodales de referencia. Las tres variantes comparten arquitectura y tarea; las diferencias están en el grado de edición de pesos y en que el release de Unsloth conserva los rechazos originales.

## Limitaciones y advertencias
- El objetivo declarado del modelo es reducir rechazos; se espera un comportamiento en el que puede devolver contenido que el modelo base rechazaría. Es responsabilidad del despliegue aplicar controles propios.
- Los propios datos del autor muestran que la supresión de rechazos depende del ajuste: 26,7 % en `reasoning_effort="high"` frente a 15,0 % en `"low"` sobre prompts en inglés en Q8. Con esfuerzo alto la efectividad de la abliteración es menor.
- En `UD-Q2_K_XL` los tensores `Q2_0` de expertos no se editan, por lo que la calidad y comportamiento de esa variante difiere del resto.
- Sesgos y riesgo de alucinación: no evaluados en la documentación; sin benchmarks base no hay evidencia sobre calidad conversacional tras la edición.
- Idiomas: solo en y ja; cualquier otro idioma debe considerarse no soportado hasta verificación.
- Visión: las capacidades imagen-texto dependen de cargar `mmproj-BF16.gguf`; sin él solo hay texto.
- Compatibilidad frágil: requiere un build de llama.cpp con `inkling2_loop`; las compilaciones estándar sin esos parches no cargarán el modelo.
- No se han publicado cifras de VRAM, latencia ni throughput oficiales; los requisitos de hardware son estimaciones basadas en el tamaño de los ficheros GGUF.

## Enlaces
- Repositorio del modelo: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-GGUF
- Variante Balanced: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF
- Variante Aggressive: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Aggressive-GGUF
- Modelo base cuantizado (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio llama.cpp (referencia de PRs #32187 y #32695): https://github.com/ggml-org/llama.cpp
- Datasets referenciados: https://huggingface.co/datasets/heretic-org/Semantic-Harmful y https://huggingface.co/datasets/heretic-org/Semantic-Harmless
