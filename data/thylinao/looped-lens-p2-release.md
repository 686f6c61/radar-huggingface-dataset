# thylinao/looped-lens-p2-release

## Resumen

Looped Lens P2 (Phase 2) Release es un artefacto de pesos publicado por el usuario thylinao en Hugging Face bajo licencia MIT, consistente en un fichero `looped_lens_p2_release_v1.safetensors` de 24,092 MB con 120 tensores. No es un modelo base generativo, sino un conjunto de lentes y adaptadores de interpretabilidad entrenados específicamente para `thinkingmachines/Inkling-2-Mini`, un transformer en bucle (looped transformer), en el marco del NDIF Looped Lens Challenge Phase 2.

El artefacto se compone de tres piezas principales: un lector visual de parches condicionado por visita (`L1`) con una compuerta de modalidad intrínseca basada en la norma y el coseno respecto a `u_grey`; adaptadores residuales por visita inicializados a cero antes de la coda (`L2`); y puentes SwiGLU no lineales de tipo JLens condicionados por una coda previa (`L3`), además de máscaras deterministas de tokenizer con un vocabulario sin relleno de 200.058 entradas. Las visitas activas son exactamente `[42, 43, 44, 45, 46]`.

Su relevancia es puntual y acotada: sirve para investigar el comportamiento interno de las capas tardías de un transformer en bucle mediante logit lens, no para resolver tareas de usuario final. Las descargas y los likes son 0 en el momento de la consulta, el repositorio ocupa 0,0 GB en la interfaz y no se declara pipeline ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (modelo objetivo: `thinkingmachines/Inkling-2-Mini`); el artefacto contiene lentes y adaptadores de interpretabilidad, no pesos de un modelo completo |
| Parametros totales | no disponible (24,092 MB en 120 tensores, sin recuento de parametros publicado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`looped_lens_p2_release_v1.safetensors`) |

Datos adicionales del artefacto:

| Aspecto | Valor |
|---|---|
| Visit-conditioned components | `L1`, `L2`, `L3` (visitas `[42, 43, 44, 45, 46]`) |
| Vocabulario | 200.058 entradas sin relleno (`tok_valid_mask`, `tok_norm_group`) |
| Tamaño del fichero | 24,092 MB |
| SHA-256 | `1d6aed8207a714cb002234f541c7a1a7d094f6c26b75e0494e963e963169d01d` |
| Descargas y likes | 0 y 0 |
| Tamano del repo en la interfaz | 0,0 GB |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: construye componentes que se aplican sobre las visitas tardías (visitas 42 a 46) de un transformer en bucle. `L1` es un lector compartido de parches visuales condicionado por visitas, con salida `[h, b_0, b_-1]`, y una compuerta de modalidad intrínseca que decide a partir de `||b_0||` y de `cos(b_0, u_grey)`. `L2` agrupa adaptadores residuales per-visita inicializados a cero, aplicados antes de la coda (`sd_h_only_ct44`, salidas `v42..46`). `L3` contiene puentes SwiGLU no lineales denominados Coda-Preconditioned NonlinearLoopedJLens (`sd_coda_jlens_pure_ct44`, `v42..46`), que proyectan estados intermedios hacia logits en el espacio de los puentes de tipo logit lens.

El entrenamiento, según declara el autor, usó exclusivamente corpus públicos con licencias abiertas: OpenImages V7 (CC-BY-4.0), The Met Open Access (CC0), primitivas visuales sintéticas generadas con Pillow, TriviaQA (Apache-2.0), GSM8K (MIT), Alpaca-Cleaned (CC-BY-4.0), FineWeb-Edu (ODC-By-1.0) y prompts sintéticos de aritmética de dominio abierto, código e intercambio de posiciones. El autor afirma cero solapamiento con los conjuntos `practice`, `WorkspaceBench` y los splits de evaluación. No se publican número de tokens, composición por fracción, ni detalles de RLHF o DPO.

## Capacidades

- Generación de texto en el modelo objetivo: no disponible directamente; este artefacto no es un modelo generativo autónomo.
- Interpretabilidad mecanicista mediante logit lens sobre un transformer en bucle, restringida a las visitas 42, 43, 44, 45 y 46.
- Lectura de parches visuales condicionada por visita (`L1`) y compuerta de modalidad basada en la norma y el coseno respecto a `u_grey`.
- Adaptación residual por visita antes de la coda (`L2`), con inicialización a cero, lo que permite activar o desactivar la contribución sin reentrenar.
- Proyección a logits con puentes SwiGLU no lineales condicionados por la coda (`L3`).
- Higiene determinista de tokenizer: máscaras de validez y de normalización sobre un vocabulario de 200.058 entradas.
- Tool calling, function calling y agentes: no disponibles; el artefacto no incorpora bucle de agente ni interfaz de herramienta.
- Multilingüe, visión de entrada de usuario final, audio: no disponibles.

## Casos de uso

- Auditoría de capas tardías en In​kling-2-Mini: aplicar los puentes `L3` sobre las visitas 42-46 permite obtener distribuciones de logits intermedios y estudiar cómo evoluciona la probabilidad del token siguiente a lo largo del bucle.
- Diagnóstico de compuerta de modalidad: usar `L1` y su gating `(||b_0||, cos(b_0, u_grey))` para cuantificar en qué visitas el modelo mantiene información visual frente a información textual.
- Ablación controlada de componentes: dado que `L2` se inicializa a cero, se puede comparar con y sin adaptadores por visita para aislar el efecto de la adaptación antes de la coda.
- Reproducción de resultados del NDIF Looped Lens Challenge: verificar el SHA-256 `1d6aed82...` y reejecutar el pipeline de evaluación con las mismas visitas activas.
- Investigación de estabilidad del bucle: comparar las distribuciones de logits en las visitas 42, 43, 44, 45 y 46 para detectar divergencia o convergencia en el estado oculto.
- Saneamiento del vocabulario en análisis cuantitativo: aplicar `tok_valid_mask` y `tok_norm_group` para excluir tokens de relleno y agrupar variantes de normalización antes de agregar métricas.
- Integración en experimentos NDIF (National Deep Inference Fabric): cargar los tensores en un entorno remoto de inferencia para inspeccionar activaciones de un modelo en bucle sin replicar el modelo en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El fichero pesa 24,092 MB (~24 MB), por lo que la carga del artefacto cabe en cualquier GPU consumer o incluso en CPU.
- Requisito dominante: la inferencia del modelo objetivo `thinkingmachines/Inkling-2-Mini`, cuyos requisitos no están disponibles en la información proporcionada.
- GPU recomendadas para el modelo objetivo: no disponible.
- Cabeza en GPU consumer: el artefacto sí; el modelo objetivo no se puede confirmar.
- Opciones de despliegue: `safetensors` con `transformers` o el framework del pipeline de NDIF; no se indican soportes para vLLM, llama.cpp, Ollama ni TGI, y no son aplicables al artefacto de lentes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Lens P2 Release (este artefacto) | Lentes y adaptadores de interpretabilidad para transformer en bucle | no disponible (24,092 MB, 120 tensores) | no disponible | MIT | Hugging Face, 0 descargas |
| Altos artefactos de interpretabilidad para transformers en bucle | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos base generativos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre artefactos alternativos equivalentes de la misma categoría (lentes entrenados para visitas tardías de transformers en bucle).

## Limitaciones y advertencias

- No es un modelo general: no genera texto por sí mismo y requiere el modelo objetivo `thinkingmachines/Inkling-2-Mini` para tener sentido.
- Solo cubre las visitas 42 a 46; las inferencias sobre visitas anteriores no están soportadas por el artefacto.
- No se declara pipeline, idiomas ni longitud de contexto; cualquier uso fuera de interpretabilidad debe considerarse no validado.
- Riesgo de alucinación: no aplica en su forma habitual, pero existe riesgo de sobreinterpretación de las distribuciones de logits intermedias si no se calibran.
- Sesgos: los datos de entrenamiento declarados son públicos y en su mayoría en inglés (OpenImages, The Met, TriviaQA, GSM8K, Alpaca-Cleaned, FineWeb-Edu), por lo que los análisis pueden sesgarse hacia ese dominio; no hay evaluación multilingüe publicada.
- El autor afirma cero solapamiento con `practice`, `WorkspaceBench` y splits de evaluación; esta afirmación no es verificable externamente con la información disponible.
- Descargas y likes en 0: no hay evidencia de uso comunitario ni de revisión independiente al día de la consulta.
- Licencia MIT: uso comercial permitido en principio, pero verificando la licencia y los términos del modelo objetivo, que no se detallan aquí.
- El tamaño del repositorio en la interfaz figura como 0,0 GB pese a los 24,092 MB declarados en la model card; conviene verificar la integridad con el SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thylinao/looped-lens-p2-release
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- NDIF (National Deep Inference Fabric): no disponible
- Paper, blog o repositorio adicionales: no disponibles en la búsqueda web
