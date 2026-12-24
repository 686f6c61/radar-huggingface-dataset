# ONYULTEA/YURIS-ZS

## Resumen

YURIS-ZS es una receta de inferencia en dos modelos publicada por ONYULTEA, no un checkpoint con pesos. Combina un modelo de decisión open-weight de 31B (chinhnc/Quyet-1.0-Large en cuantización NF4 de 4 bits) al que se le aplica un adaptador LoRA entrenado por ONYULTEA, con un modelo de decisión open-weight de 9B (mukaddamzaid/amos-1-medium en bf16) usado tal cual se publica. La decisión final se obtiene promediando las distribuciones de probabilidad de ambos componentes con pesos iguales.

El modelo resuelve tres tipos de decisión en el formato de una petición "System One": `choice` (elegir una opción con distribución completa de probabilidad), `noul` (sí/no con probabilidad) y `score` (escala graduada con distribución completa). No genera texto: lee los logits de las letras de opción en una pasada forward por pregunta.

Su relevancia radica en el enfoque: un ensemble calibrado de dos modelos de distinto tamaño (31B con adaptador + 9B) evaluado en el benchmark LocalLLaMA/typed-decisions, con predicciones y configuración públicas y un registro fechado de selección. La licencia es Apache 2.0 y los idiomas declarados son inglés y coreano.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos; receta de ensemble sobre dos modelos de decisión) |
| Parametros totales | Componente A: 31B; componente B: 9B; sin pesos propios en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Componente A en NF4 (4 bits); componente B en bf16 |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible: el repositorio no contiene pesos; los componentes se cargan desde chinhnc/Quyet-1.0-Large y mukaddamzaid/amos-1-medium |

## Arquitectura y entrenamiento

YURIS-ZS no tiene arquitectura propia: es una receta que lee los logits de las letras de opción del componente A (31B, cuantización NF4, con adaptador LoRA) usando el prompt de decisión publicado por el modelo base y sus temperaturas por tipo (choice 1.3007, noul 1.4957, score 1.3159); para preguntas `choice` se leen todas las reordenaciones cíclicas de las opciones, se rotan las log-probabilidades hacia atrás y se promedian. El componente B (9B, bf16) se lee con su readout de servicio publicado sin temperatura, y para `choice` se leen cuatro órdenes rotados y se promedian. La salida es el promedio de pesos iguales `p = (p_A + p_B) / 2`, con temperatura de salida 1, sin regla de desempate, sin pesos por tipo, sin corrección de prior y sin gate.

El adaptador del componente A se entrenó en tres etapas con 69.496 decisiones usando splits públicos de train/dev de datasets coreanos (KMMLU, SQuARe, KoBEST HellaSwag, MIRACL, NoMIRACL, RTP-LX) y conjuntos de decisión internos en coreano. No se incluyó ningún dato de Typed Decisions en el entrenamiento. La escala del adaptador (0,25) se eligió en el split `train` completo (6.000 decisiones); las rotaciones del componente B y la regla de promediado (probabilidades, no log-probabilidades) se eligieron sobre datos de validación held-out no usados en entrenamiento (1.500 decisiones del corpus público Bekko). El autor declara que el par de modelos no se eligió independientemente del split `test`, por lo que no considera esta variante elegible para las tablas clasificadas del benchmark.

## Capacidades

- Clasificación zero-shot en tres tipos de decisión: `choice` (distribución completa sobre opciones), `noul` (sí/no con probabilidad) y `score` (escala graduada con distribución completa).
- Probabilidades calibradas mediante promediado de dos modelos de distinto tamaño y lecturas con rotaciones de opciones.
- No genera texto: la salida es una decisión con vector de probabilidades obtenido directamente de los logits.
- Multilingüe limitado a inglés y coreano según los metadatos del repositorio.
- Sin soporte declarado de tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades de visión ni audio.

## Casos de uso

- Clasificación de encuestas y formularios: el modelo puede asignar probabilidades a opciones cerradas (`choice`) o a escalas graduadas (`score`), lo que permite ponderar respuestas y detectar incertidumbre en lugar de forzar una etiqueta única.
- Enrutamiento de tickets en soporte: para decisiones sí/no (`noul`) como "escalar a humano" o "requiere revisión", el modelo devuelve una probabilidad que se puede usar como umbral configurable en el pipeline.
- Moderación de contenido binaria: la salida `noul` con probabilidad calibrada permite ajustar el umbral de bloqueo según el riesgo aceptado, con la incertidumbre explícita en la decisión.
- Evaluación automática de calidad: usando `score` con distribución completa se pueden puntuar respuestas o documentos en una escala graduada y analizar la dispersión de la decisión.
- Filtrado de candidatos en pipelines de datos: para conjuntos con preguntas de elección entre opciones, el promediado de rotaciones cíclicas reduce la sensibilidad al orden de las opciones, lo cual es útil cuando el orden no es informativo.
- Investigación en calibración y ensembles: las predicciones, la configuración y el registro de selección son públicos, lo que permite reproducir la receta y comparar métricas de calibración (ECE, Brier, KL) entre variantes.

## Benchmarks y rendimiento

Resultados en LocalLLaMA/typed-decisions, split `test` (400 casos, 2.000 decisiones):

| Version | Accuracy | KL from gold | Brier | ECE (10-bin) | Estado |
|---|---|---|---|---|---|
| Dos modelos tal cual, con regla de desempate (2026-12-08) | 0.8155 (1.631/2.000) | 0.1249 | 0.0605 | 0.1148 | Autoinformado en el fichero de score; no elegible para tablas clasificadas |
| Ensemble con adaptador, sin regla de desempate (2026-12-17) | 0.8070 (1.614/2.000) | 0.1195 | 0.0614 | 0.1043 | Versión defendida por el autor; enviada para re-score (#114) |

Por tipo de decisión (versión sin desempate): `choice` 0.7850 (471/600), `noul` 0.8683 (521/600), `score` 0.7775 (622/800). Primeros / últimos 200 casos: 0.7850 / 0.8290. Todas las decisiones fueron respondidas, sin errores.

Como referencia, el componente A solo, con el mismo readout, obtiene 0.7955 (1.591/2.000); el autor del componente B declara 0.7645 para su modelo en este split.

Cómputo: una RTX 3090 (24 GB), unos 30 minutos de tiempo de GPU para todo el split (componente A unos 25 minutos incluyendo rotaciones de opciones; componente B unos 5 minutos); cifra de lote offline, no de latencia por petición. Autoevaluado con una reimplementación de la regla de referencia del benchmark (argmax de primer máximo, 10 bins de igual anchura para ECE). Re-score de los mantenedores del benchmark: no disponible todavía para esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación; la medición del autor usa una única RTX 3090 de 24 GB para ejecutar ambos componentes (31B en NF4 y 9B en bf16).
- GPU recomendadas: RTX 3090 (24 GB) verificada por el autor como suficiente para la receta completa; no se han publicado pruebas en A100, H100 u otras.
- Cabe en GPU consumer: sí, al menos en RTX 3090 con 24 GB según la cifra de cómputo publicada.
- Opciones de despliegue: no disponible; el repositorio no contiene pesos ni scripts de servicio publicados en la información disponible.
- Latencia y throughput: no disponible por petición; solo se publica el tiempo total de lote offline para el split `test` (unos 30 minutos en una RTX 3090).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en split `test` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YURIS-ZS (ensemble, sin desempate) | 31B + 9B (receta) | No disponible | Accuracy 0.8070; ECE 0.1043 | Apache 2.0 | Receta pública sin pesos; predicciones y configuración publicadas |
| Componente A solo (Quyet-1.0-Large + adaptador ONYULTEA) | 31B en NF4 | No disponible | Accuracy 0.7955 | No disponible en la información | Adaptador y readout en onyul-ai/YURIS-Decision |
| Componente B (amos-1-medium) | 9B en bf16 | No disponible | Accuracy 0.7645 (declarado por su autor) | No disponible en la información | Publicado en mukaddamzaid/amos-1-medium |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una receta que depende de dos modelos externos; su disponibilidad y licencias son las de esos repositorios, no las de este.
- El autor reconoce que el par de modelos no se eligió independientemente del split `test`: un run anterior ya había puntuado al componente 9B con el modelo base sin modificar sobre el `test` completo, por lo que no considera esta variante elegible para las tablas clasificadas del benchmark.
- Dos intentos registrados adicionales sobre la misma configuración puntuaron 0.8025 y 0.7960, así que los últimos dígitos de 0.8070 deben leerse como el mejor de tres.
- La primera versión (0.8155) usaba una regla de desempate dependiente de la convención de primer máximo del scorer de referencia; el autor no la defiende.
- La evaluación es autoinformada con una reimplementación de la regla de referencia; el re-score de los mantenedores no está completado para la versión sin desempate.
- Los datos de entrenamiento del modelo base del componente A y de los componentes de B no están divulgados por sus autores y no se han podido verificar.
- Idiomas limitados a inglés y coreano; el adaptador se entrenó principalmente con datos coreanos y su retención en inglés se midió en tres conjuntos según la model card.
- El modelo no genera texto ni razona de forma multi-paso: solo emite decisiones con distribuciones de probabilidad; no es apto para tareas generativas.
- Riesgo de alucinación no aplica en el mismo sentido que en modelos generativos, pero sí existe riesgo de calibración deficiente: ECE de 0.1043 a 0.1148 según la variante, y Brier de 0.0605 a 0.0614.
- Sin datos de benchmarks en contextos largos, hardware distinto de una RTX 3090 ni latencias por petición.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ONYULTEA/YURIS-ZS
- Adaptador y readout del componente A: https://huggingface.co/onyul-ai/YURIS-Decision
- Modelo base del componente A: https://huggingface.co/chinhnc/Quyet-1.0-Large
- Componente B: https://huggingface.co/mukaddamzaid/amos-1-medium
- Sitio del autor: https://onyultea.kr
- Dataset de evaluación: LocalLLaMA/typed-decisions (referenciado en los metadatos; sin URL directa disponible en la información)
