# rhedwan/qwen3-4b-a11y-repair-grpo

## Resumen

Qwen3-4B-a11y-repair-grpo es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario rhedwan para la competición White Circle Halo (pista `ft-hf`). El modelo está especializado en la reparación automática de violaciones de accesibilidad WCAG en secciones HTML del mundo real: recibe un fragmento HTML con problemas de accesibilidad y devuelve el fragmento corregido, preservando el texto visible, enlaces, imágenes, controles de formulario y atributos protegidos (`href`, `src`, `action`, `name`, `type`).

La relevancia del modelo reside en su método de entrenamiento: en lugar de un ajuste supervisado clásico (SFT) sobre pares sintéticos, se empleó GRPO offline (Halo) directamente sobre secciones HTML reales extraídas de 119 dominios de 68 países, con recompensas calculadas por un Chromium headless con axe-core 4.14.1. Este enfoque evitó el sesgo de copia que el SFT sintético provocaba (caída de 76/91 a 36/91 reparaciones completas en validación) y logró una mejora de +10,5 puntos porcentuales en reparaciones completas sobre el modelo base en el conjunto de test.

El modelo tiene 4.022.468.096 parámetros, arquitectura transformer densa (no MoE), licencia Apache 2.0 y pesos en safetensors. Su tamaño contenido permite desplegarlo en GPU de consumo, lo que lo hace atractivo para pipelines de auditoría y corrección de accesibilidad web a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajustado mediante LoRA rank 16 fusionado en pesos bf16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bf16 safetensors) |
| Idiomas soportados | Multilingue (segun metadatos del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros. El ajuste se realizo con LoRA de rango 16 y `alpha=32` sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con los pesos posteriormente fusionados en bf16. El objetivo de entrenamiento fue GRPO offline (Halo) con `advantage_method: z_norm`, `loss_type: grpo`, formulacion de gradiente de politica `prob_weighted` y `kl_beta=0.04` aplicado mediante adaptadores LoRA desactivados. Se uso learning rate `2e-5`, schedule coseno, 1 epoca, 270 pasos de optimizador y semilla 42.

Los datos de entrenamiento consisten en 3.111 secciones HTML reales procedentes de 119 dominios web de 68 paises (dataset `rhedwan/halo-a11y-repair-dataset`, split `sections/train`). Para cada prompt se muestrearon 8 completions (`temperature=0.7`, `top_p=0.95`), generando 24.888 completions que fueron evaluadas offline por Chromium headless con axe-core 4.14.1 y un verificador de preservacion de estructura HTML (la recompensa externa de alt-text M4 se mantuvo desactivada). El entrenamiento utilizo los 539 grupos de contraste no degenerados (4.312 completions, publicados en `offline_grpo_r1`). La innovacion clave es el uso de GRPO offline sobre datos reales en lugar de SFT sintetico, que en la ablacion M5 (5.623 pares sinteticos) degradaba las reparaciones completas de validacion de 76/91 a 36/91 por sesgo de copia.

## Capacidades

- Reparacion de accesibilidad HTML: recibe una seccion HTML con violaciones WCAG y devuelve la seccion corregida en un unico bloque `html`.
- Preservacion de estructura: mantiene texto visible, enlaces, imagenes, controles de formulario y atributos protegidos (`href`, `src`, `action`, `name`, `type`).
- Adicion de atributos de accesibilidad: `alt`, `label`, `aria-label`, `aria-labelledby`, `title`, `lang` y texto visualmente oculto.
- Inferencia de texto alternativo a partir del contexto (nombre de fichero, texto cercano, destino del enlace).
- Uso de `alt=""` exclusivamente para imagenes puramente decorativas.
- Generacion de texto general y razonamiento (capacidades heredadas del modelo base, verificadas con GSM8K y MMLU).
- Soporte multilingue segun metadatos del modelo.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Auditoria y correccion automatica de accesibilidad en sitios web: el modelo puede procesar secciones HTML extraidas de un CMS o scraper y devolver versiones corregidas que cumplan reglas axe-core como `select-name`, `image-alt`, `link-name`, `button-name`, `label` y `frame-title`, reduciendo el trabajo manual de revision.
- Integracion en pipelines de CI/CD: como paso previo al despliegue, un job puede enviar fragmentos HTML al modelo y validar con axe-core que las violaciones se han resuelto, bloqueando el merge si persisten fallos estructurales.
- Migracion de plantillas legacy: al modernizar un sitio antiguo, el modelo puede reparar formularios sin etiquetas, imagenes sin alt y enlaces sin nombre accesible preservando la funcionalidad original (atributos `href`, `src`, `action`).
- Generacion de texto alternativo contextual: para catalogos de imagenes o blogs, el modelo infiere descripciones a partir del nombre de fichero y el texto circundante, útil en revisiones masivas de contenido.
- Correccion de formularios accesibles: reparacion de `select-name` y `label` en formularios de contacto, registro o checkout, manteniendo los controles y sus atributos `name` y `type` intactos.
- Preprocesamiento para herramientas de auditoria: el modelo puede actuar como capa de reparacion antes de pasar el HTML a validadores humanos o a suites de testing de accesibilidad, disminuyendo el volumen de incidencias reportadas.
- Formacion y documentacion tecnica: generacion de ejemplos corregidos a partir de fragmentos reales para materiales de formacion en WCAG.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (676 secciones no vistas, 23 dominios no vistos), decodificacion greedy (`temperature=0`, `max_tokens=4096`), evaluado con Chromium offline axe-core 4.14.1 y verificador de estructura (M4 desactivado):

| Metrica | Qwen3-4B base | Este modelo (qwen-grpo-r1) | Cambio |
|---|---:|---:|---:|
| Reparaciones completas | 495/676 (73,2%) | 566/676 (83,7%) | +71 (+10,5 pp) |
| Nota media M1 (0-1) | 0,7356 | 0,8406 | +0,1050 (IC 95% +0,0791 a +0,1324) |
| HTML valido + estructura preservada | 544/676 (80,5%) | 627/676 (92,8%) | +83 (+12,3 pp) |
| Fallos de estructura (parseables) | 128 | 46 | -82 (-64,1%) |
| Transiciones pareadas de reparacion completa | — | +81 ganadas / -10 perdidas | McNemar exacto p = 5,90e-15 |
| Copias sin cambios / nuevas violaciones | 0 / 0 | 0 / 0 | 0 |

Desglose por regla WCAG en test:

| Regla | Filas | Base (reparaciones completas) | GRPO R1 | Cambio |
|---|---:|---:|---:|---:|
| `select-name` | 272 | 207 (76,1%) | 241 (88,6%) | +12,5 pp |
| `image-alt` | 170 | 143 (84,1%) | 156 (91,8%) | +7,6 pp |
| `link-name` | 163 | 109 (66,9%) | 131 (80,4%) | +13,5 pp |
| `button-name` | 60 | 43 (71,7%) | 49 (81,7%) | +10,0 pp |
| `label` | 48 | 32 (66,7%) | 38 (79,2%) | +12,5 pp |
| `frame-title` | 21 | 3 (14,3%) | 5 (23,8%) | +9,5 pp |
| `aria-input-field-name` | 1 | 0 (0,0%) | 0 (0,0%) | 0,0 pp |

En validacion (91 filas, 9 dominios no vistos), las reparaciones completas subieron de 76/91 (83,5%, nota media 0,8407) a 82/91 (90,1%, nota media 0,9066, +6/-0).

Comprobaciones de regresion en capacidades generales (Modal H100, greedy, `seed=42`):

| Benchmark | Qwen3-4B base | Este modelo | Delta | Pareado (+/-) | McNemar exacto p |
|---|---:|---:|---:|---:|---:|
| GSM8K (1.319 problemas) | 93,71% (1.236/1.319) | 93,03% (1.227/1.319) | -0,68 pp | +7/-16 | 0,093 (n.s.) |
| MMLU (570 estratificados, 57 materias) | 71,75% (409/570) | 71,23% (406/570) | -0,53 pp | +1/-4 | 0,375 (n.s.) |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 12-16 GB para contexto moderado.
- Cuantizacion a 8 bits: aproximadamente 4-5 GB de pesos, viable en GPU de consumo de 8 GB con contexto corto.
- Cuantizacion a 4 bits: aproximadamente 2,5-3 GB de pesos, viable en GPU de consumo de 6-8 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia individual.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080, 4070 Ti y modelos con 12 GB o mas en bf16; en 8 GB con cuantizacion.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), entre otras.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica evaluacion en Modal H100 con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| rhedwan/qwen3-4b-a11y-repair-grpo | 4.022 M | No disponible | Reparacion accesibilidad HTML (GRPO offline) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022 M | No disponible | Instruccion general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en accesibilidad HTML | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base Qwen3-4B-Instruct-2507 es la referencia directa: mismo tamano y licencia, pero sin especializacion en accesibilidad (73,2% de reparaciones completas frente a 83,7%). No se dispone de informacion sobre otros modelos especializados en reparacion de accesibilidad WCAG con los que comparar directamente.

## Limitaciones y advertencias

- La verificacion automatica con axe-core cubre solo reglas programaticas de HTML; excluye contraste de color, hojas de estilo externas, scripts y validacion humana.
- El modelo puede fallar en reglas con pocos ejemplos (por ejemplo, `aria-input-field-name` con una sola fila en test: 0% de reparacion en ambos modelos).
- La regla `frame-title` muestra un rendimiento bajo (23,8% en test), lo que sugiere dificultad para reparar iframes sin contexto adicional.
- Riesgo de alucinacion en la inferencia de texto alternativo: el modelo deduce `alt` del contexto (nombre de fichero, texto cercano, destino del enlace) y puede generar descripciones incorrectas si el contexto es ambiguo.
- El sesgo de copia observado en SFT sintetico se mitigo con GRPO offline, pero no se descarta en secciones muy distintas a la distribucion de entrenamiento (119 dominios, 68 paises).
- La longitud de contexto no se documenta en la informacion proporcionada; se hereda del modelo base y debe verificarse antes de usarlo con secciones HTML muy largas.
- El modelo esta entrenado para devolver un unico bloque `html` con la seccion completa; usos fuera de ese formato (preguntas generales, otras tareas) no estan garantizados.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda validar las reparaciones con auditoria humana antes de desplegar en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rhedwan/qwen3-4b-a11y-repair-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/rhedwan/halo-a11y-repair-dataset
- Repositorio Halo: https://github.com/whitecircle/halo
- axe-core: https://github.com/dequelabs/axe-core
- WCAG (W3C): https://www.w3.org/WAI/standards-guidelines/wcag/
