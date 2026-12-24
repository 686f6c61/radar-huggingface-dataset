# onyul-ai/YURIS-ZS

## Resumen

YURIS-ZS es una receta de inferencia en dos modelos publicada por ONYULTEA (onyul-ai) para tareas de clasificación zero-shot y toma de decisiones estructurada. No es un checkpoint: el repositorio no contiene pesos, sino la configuración y el código de lectura que combinan dos modelos open-weight —un modelo de decisión de 31B con un adaptador LoRA entrenado por ONYULTEA y un modelo de decisión de 9B usado tal cual se publica— mediante el promedio simple de sus vectores de probabilidad.

El objetivo es responder tres tipos de decisión tipada (`choice`, selección entre opciones con distribución completa; `noul`, sí/no con probabilidad; y `score`, escala graduada con distribución) en el formato de una petición "System One". La propuesta relevante es que demuestra que promediar dos modelos de tamaños muy distintos, sin generación de texto y leyendo directamente los logits de las letras de opción, mejora la calibración y la precisión frente a cada componente por separado.

En la partición `test` del dataset LocalLLaMA/typed-decisions (400 casos, 2.000 decisiones) la versión principal declara una precisión de 0,8070 y un ECE (10 bins) de 0,1043. El repositorio creado el 6 de diciembre de 2026 tiene 0 descargas y 2 likes, lo que indica un proyecto incipiente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos modelos transformer de decisión (31B + 9B) leídos por logits; no se especifica la arquitectura interna de los componentes |
| Parametros totales | No disponible como modelo único; componente A: 31B, componente B: 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Componente A en 4-bit NF4; componente B en bf16 |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | El repositorio no contiene pesos; componente A: chinhnc/Quyet-1.0-Large (4-bit NF4) + adaptador LoRA en onyul-ai/YURIS-Decision; componente B: mukaddamzaid/amos-1-medium (bf16) |

## Arquitectura y entrenamiento

YURIS-ZS no es un modelo entrenado de forma conjunta, sino una regla de fusión. Cada componente se evalúa con una única pasada hacia delante por pregunta, sin generar tokens: se leen los logits de las letras de opción y se convierten en distribuciones de probabilidad. Para las preguntas de tipo `choice`, el componente A lee todas las reordenaciones cíclicas de las opciones y rota las log-probabilidades antes de promediarlas; el componente B lee cuatro órdenes rotados. La decisión final es el promedio con igual peso, `p = (p_A + p_B) / 2`, sin regla de desempate, sin pesos por tipo, sin corrección de prior y sin puerta de selección.

El componente A incorpora un adaptador LoRA entrenado en tres etapas sobre 69.496 decisiones. Los datos proceden de particiones públicas de trains/dev de conjuntos coreanos (KMMLU, SQuARe, KoBEST HellaSwag, MIRACL, NoMIRACL, RTP-LX) y de conjuntos de decisión internos de ONYULTEA. La escala del adaptador (0,25) se seleccionó en la partición `train` completa (6.000 decisiones) como primer candidato de cuatro en perder no más de 0,7 puntos respecto al modelo base. Las rotaciones del componente B y la regla de promediado (probabilidades, no log-probabilidades) se eligieron sobre 1.500 decisiones del corpus público Bekko, no usado en entrenamiento. El autor declara explícitamente que ningún dato del benchmark Typed Decisions entró en el entrenamiento del adaptador.

## Capacidades

- Toma de decisiones tipada en modo zero-shot: `choice` (distribución completa sobre opciones), `noul` (sí/no con probabilidad) y `score` (escala gradual con distribución).
- Salida de probabilidades calibradas, no texto generado; lectura directa de logits en una sola pasada por pregunta.
- Clasificación zero-shot sobre etiquetas arbitrarias definidas en la petición.
- Soporte bilingüe en inglés y coreano.
- Funciona como "System One": sin cadena de razonamiento ni generación intermedia.
- Integración mediante receta de inferencia (no se distribuyen pesos; hay que descargar por separado los dos componentes y aplicar el código de lectura publicado en onyul-ai/YURIS-Decision).
- No se declaran capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Enrutamiento de peticiones en un pipeline de IA: dado un catálogo cerrado de intenciones, el modelo devuelve una distribución sobre las opciones en una pasada; el ensemble reduce la varianza respecto a un único modelo y permite fijar un umbral de confianza para derivar a un humano cuando la máxima probabilidad es baja.
- Moderación de contenido con etiquetas tipadas: las decisiones `noul` (sí/no con probabilidad) permiten aplicar umbrales ajustables sobre la lista de riesgos definida por el equipo, y la calibración ECE de 0,1043 facilita estimar la tasa de falsos positivos esperada.
- Control de calidad y clasificación de tickets en coreano e inglés: la distribución `choice` sobre categorías permite ordenar alternativas y presentar la segunda y tercera opción como candidatos a revisión.
- Encuestas y anotación automática con escalas graduadas: el tipo `score` devuelve una distribución sobre la escala, apta para agregar respuestas con incertidumbre en lugar de una etiqueta única.
- Clasificación de documentos en lotes sin generación: cada pregunta cuesta una pasada hacia delante por componente, por lo que en flujos de alto volumen (miles o decenas de miles de documentos) resulta más barato que un modelo generativo y se evita la alucinación de etiquetas fuera del catálogo.
- Evaluación de intenciones en asistentes conversacionales: el formato de petición System One permite resolver el enrutado de cada turno sin generar texto y sin coste de decodificación, delegando la generación de la respuesta a otro modelo.

## Benchmarks y rendimiento

LocalLLaMA/typed-decisions, partición `test` (400 casos, 2.000 decisiones):

| Version | Accuracy ↑ | KL from gold ↓ | Brier ↓ | ECE (10-bin) ↓ |
|---|---|---|---|---|
| Dos modelos tal cual, con regla de desempate (2026-12-08) | 0,8155 (1.631/2.000) | 0,1249 | 0,0605 | 0,1148 |
| Ensemble con adaptador, sin regla de desempate (2026-12-17) | 0,8070 (1.614/2.000) | 0,1195 | 0,0614 | 0,1043 |

Desglose por tipo de decisión de la segunda versión: `choice` 0,7850 (471/600), `noul` 0,8683 (521/600), `score` 0,7775 (622/800). Primeras y últimas 200 casos: 0,7850 y 0,8290. Todas las decisiones fueron respondidas, sin errores.

Referencias de los componentes: el componente A por sí solo, con la misma lectura, obtiene 0,7955 (1.591/2.000); el autor del componente B reporta 0,7645 para su modelo en esta partición. La fila con 0,8155 no figura en las tablas clasificatorias del benchmark y el propio autor la considera no elegible para ellas.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: componente A (31B en 4-bit NF4) alrededor de 17–20 GB de pesos; componente B (9B en bf16) alrededor de 18 GB; con activaciones, la ejecución declarada cabe en una sola RTX 3090 de 24 GB ejecutando los componentes por separado.
- GPU recomendadas: el autor cita una RTX 3090 (24 GB) como hardware de referencia; por encima, resultados de memoria se benefician de A100 40/80 GB o H100.
- Caber en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) ejecutando ambos componentes secuencialmente; no se especifican requisitos si se cargan simultáneamente.
- Despliegue: el repositorio no distribuye pesos ni scripts de servidor; se requiere descargar los dos modelos de origen, el adaptador de onyul-ai/YURIS-Decision y reimplementar la lectura de logits con el framework habitual de transformers (se menciona NF4, por lo que se presupone bitsandbytes). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publica latencia por petición. Se declara cómputo de aproximadamente 30 minutos de GPU para la partición completa de 2.000 decisiones (componente A unos 25 minutos, incluida la rotación de opciones; componente B unos 5 minutos), cifra en lote offline, no por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en typed-decisions (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YURIS-ZS (receta) | 31B + 9B | no disponible | 0,8070 accuracy; ECE 0,1043 | Apache 2.0 | Receta sin pesos en Hugging Face |
| Componente A: Quyet-1.0-Large + adaptador YURIS-Decision | 31B | no disponible | 0,7955 accuracy | No disponible para el modelo base | Modelo base y adaptador públicos |
| Componente B: amos-1-medium | 9B | no disponible | 0,7645 accuracy (según su autor) | No disponible | Modelo público de 9B |
| Modelos de clasificación zero-shot basados en latencia corta (por ejemplo, NLI cross-encoder) | 0,4B–1B típicos | no disponible | no disponible | No disponible | Públicos, pero sin datos en este benchmark |

La comparación directa sólo es posible con los dos componentes de la propia receta; no se dispone de resultados de terceros en la misma partición del benchmark.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una receta y requiere descargar modelos de terceros, por lo que la licencia de los modelos base y del adaptador condiciona el uso comercial aunque la receta declare Apache 2.0.
- El propio autor declara que esta configuración no es elegible para las tablas clasificatorias del benchmark: el par se eligió con conocimiento de las etiquetas de `test`, y su cota de 0,8070 es la mejor de tres intentos registrados (los otros dos puntuaron 0,8025 y 0,7960).
- El re-score del benchmark para la versión defendida está pendiente; las métricas de ECE y accuracy son autoevaluadas con una reimplementación de la regla de referencia (argmax del primer máximo, 10 bins de igual anchura).
- El alcance multilingüe se limita a inglés y coreano; la calidad en el cambio de idioma no está documentada.
- Riesgo de alucinación reducido respecto a modelos generativos, pero las probabilidades dependen de la calibración de cada componente; no hay validación de calibración fuera de los conjuntos citados.
- Sesgos no documentados: no se publican análisis de sesgo demográfico, habilidades del adaptador en dominios no coreanos ni comportamiento ante etiquetas no relacionadas.
- La reproducibilidad depende de la versión exacta de los componentes (chinhnc/Quyet-1.0-Large en NF4 y mukaddamzaid/amos-1-medium en bf16) y del código de lectura; cualquier cambio en esos modelos invalida las cifras publicadas.
- Advertencia de despliegue: la latencia por petición no se publica; las cifras de cómputo son de lote offline y no deben extrapolarse a entornos interactivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onyul-ai/YURIS-ZS
- Adaptador y código de lectura: https://huggingface.co/onyul-ai/YURIS-Decision
- Componente A (modelo base): https://huggingface.co/chinhnc/Quyet-1.0-Large
- Componente B: https://huggingface.co/mukaddamzaid/amos-1-medium
- Sitio del autor: https://onyultea.kr
- Dataset de evaluación: LocalLLaMA/typed-decisions (referencia de benchmark, no se incluye enlace directo en la información disponible)
