# SabaPivot/inkling2-mini-lens-translator

## Resumen

Inkling2-mini-lens-translator es un conjunto de pesos de "lentes" (lenses) de interpretabilidad diseñado para el modelo `thinkingmachines/Inkling-2-Mini`. No es un modelo de lenguaje en sí, sino un artefacto auxiliar que permite leer el estado interno del modelo base y traducirlo a distribuciones de tokens sobre el vocabulario. Lo desarrolla el equipo Dropout (autor de Hugging Face: SabaPivot) como participación en el NDIF Looped Lens Challenge.

La técnica empleada es una variante de logit lens con compuertas (gates) y traductores afines de bajo rango. Para cada visita a una capa (0-47, en orden de ejecución), la lente toma el estado `h` en la posición de lectura, lo normaliza a RMS unitaria, aplica una compuerta lineal que decide si usar el traductor o la lente plana, y en caso afirmativo transforma el estado con una proyección de bajo rango antes de pasarlo por el `lm_head` y la normalización final del propio modelo base.

El artefacto es relevante para investigadores en interpretabilidad mecanicista que quieran inspeccionar qué "piensa" Inkling-2-Mini en cada capa y visita, especialmente en tareas aritméticas de uno y dos pasos y en rutas de preguntas factuales. El repositorio ocupa 0,2 GB y contiene varios ficheros safetensors versionados (v1 a v9).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes de interpretabilidad (compuerta lineal + traductor afín de bajo rango) sobre estados de un transformer looped; no es un modelo generativo |
| Parametros totales | No disponible (depende del fichero; los tensores son de rango 64-128 sobre dimensión 2304) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base `thinkingmachines/Inkling-2-Mini`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada lente se compone de una compuerta lineal (`w` de dimensión [2304], `b` escalar) y un traductor afín de bajo rango con matrices `U` [2304, r] y `V` [r, 2304] más un sesgo `c` [2304]. El rango `r` es 64 en las versiones iniciales y 128 en versiones posteriores. La operación es: normalizar el estado a RMS unitaria, evaluar la compuerta, y si dispara, aplicar `z = x + (x @ U) @ V + c` y pasar `z` por la normalización final y el `lm_head` del modelo base. Si la compuerta no dispara, se aplica la lente logit plana sobre `h`.

El entrenamiento es supervisado por tarea y por tipo de lente. La lente `T` (compuerta `G`) se ajusta sobre expresiones aritméticas de dos pasos con operandos frescos, en múltiples formatos de chat y con/sin turno de sistema; su etiqueta es el valor del primer paso. La lente `N` (compuerta `M`) se ajusta sobre preguntas aritméticas de un paso en el formato del practice set; su etiqueta es la respuesta calculada. La lente `C` (compuerta `D`) se ajusta sobre afirmaciones de dos saltos de TwoHopFact (CC-BY-4.0) con puentes de un token, y nombra la entidad puente. La lente `Q` (compuerta `R`, siempre activa) se ajusta sobre WebQuestions y SciQ, y predice la respuesta desde el estado en el signo de interrogación. Las compuertas se calibran con umbrales que limitan los falsos positivos sobre negativos retenidos (0,5 % para la mayoría, hasta 25 % para las compuertas `D`). No se usaron preguntas del challenge ni ítems de WorkspaceBench en entrenamiento.

## Capacidades

- Lectura de estados internos de `thinkingmachines/Inkling-2-Mini` capa a capa (visitas 0-47 en orden de ejecución).
- Traducción de estados a distribuciones de tokens sobre el vocabulario del modelo base mediante su propio `lm_head`.
- Lectura especializada de valores intermedios en aritmética de dos pasos (lente `T`).
- Lectura de la respuesta inminente en preguntas aritméticas de un paso (lente `N`).
- Lectura de la entidad puente en afirmaciones factuales de dos saltos (lente `C`).
- Lectura de la respuesta en preguntas de un solo token en rutas de pregunta (lente `Q`).
- Selección automática de la posición de lectura: en preguntas de chat, el último signo de interrogación del turno final del usuario.
- Fallback a lente logit plana en visitas sin mapa o cuando la compuerta no dispara.

## Casos de uso

- Investigación en interpretabilidad mecanicista: inspeccionar en qué capa y visita el modelo base representa el valor intermedio de una operación aritmética, usando la lente `T` sobre prompts controlados.
- Auditoría de razonamiento aritmético: comparar la lectura de la lente `T` con la respuesta final del modelo para detectar errores de cálculo intermedios antes de que se propaguen.
- Análisis de rutas factuales de dos saltos: usar la lente `C` para identificar si el modelo base representa la entidad puente en visitas 43-47 antes de responder.
- Diagnóstico de respuestas de un token: emplear la lente `Q` para ver qué palabra anticipa el modelo en el signo de interrogación en preguntas de SciQ o WebQuestions.
- Validación de técnicas de logit lens: comparar la lente plana con la variante con compuerta y traductor para medir la ganancia de la proyección de bajo rango en cada visita.
- Reproducción del NDIF Looped Lens Challenge: usar los pesos versionados (v1 a v9) como referencia para replicar o comparar resultados del equipo Dropout.
- Estudio de calibración de compuertas: analizar cómo los umbrales (0,5 % vs 25 % de falsos positivos) afectan a la precisión de la lectura en distintos bancos de WorkspaceBench.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,2 GB en disco; la inferencia requiere además cargar el modelo base `thinkingmachines/Inkling-2-Mini` (tamaño no disponible en la información proporcionada).
- GPU recomendadas: no disponible; depende del modelo base. Para el artefacto de lentes en sí, cualquier GPU con suficiente memoria para el modelo base.
- Cabe en GPU de consumo: el artefacto de lentes sí; el modelo base depende de su tamaño (no disponible).
- Opciones de despliegue: carga directa de safetensors con `safetensors` o `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles; la lente añade una operación de rango 64-128 por visita y posición de lectura, coste despreciable frente al forward del modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SabaPivot/inkling2-mini-lens-translator | Lentes de interpretabilidad con compuerta y traductor de bajo rango | No disponible (tensores rango 64-128 sobre dim 2304) | No disponible | MIT | Hugging Face |
| Lente logit plana (tuning logit lens) | Lente de interpretabilidad sin entrenamiento | 0 | No aplica | No aplica | Técnica estándar |
| Tuned lens (Belrose et al.) | Lente de interpretabilidad con proyección afín por capa | Proyecciones afines por capa | No aplica | Varía | Repositorios públicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto de forma autónoma; solo lee estados internos del modelo base `thinkingmachines/Inkling-2-Mini`.
- Dependencia estricta del modelo base: los tensores están ajustados a la arquitectura y al `lm_head` de Inkling-2-Mini; no son portables a otros modelos.
- Cobertura limitada a tareas específicas: aritmética de uno y dos pasos, afirmaciones de dos saltos y preguntas de un token; fuera de esos dominios se usa la lente plana o la compuerta no dispara.
- Calibración de compuertas con umbrales permisivos en algunos casos (hasta 25 % de falsos positivos en las compuertas `D`), lo que puede introducir lecturas espurias en bancos no aritméticos.
- La selección de la posición de lectura en preguntas de chat depende de la plantilla de chat y de la puntuación (signo de interrogación), lo que puede fallar en formatos no contemplados.
- No se documentan sesgos conocidos del artefacto; los sesgos del modelo base no se abordan en la model card.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base puede tener su propia licencia no especificada aquí.
- Repositorio con 0 descargas y 1 like: ecosistema de validación muy limitado, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SabaPivot/inkling2-mini-lens-translator
- Modelo base: `thinkingmachines/Inkling-2-Mini` (referenciado en la model card, sin URL directa disponible)
- NDIF Looped Lens Challenge: no disponible (mencionado en la model card sin enlace)
- Dataset TwoHopFact (CC-BY-4.0): no disponible (mencionado sin enlace)
- Stanford WebQuestions: no disponible (mencionado sin enlace)
- AllenAI SciQ: no disponible (mencionado sin enlace)
- WorkspaceBench: no disponible (mencionado sin enlace)
