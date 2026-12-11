# Snapkitty/sovereign-tournament

## Resumen

Sovereign Agent Tournament no es un modelo de lenguaje en el sentido convencional, sino un repositorio de investigación que documenta un torneo de razonamiento matemático formal entre agentes ajustados (fine-tunes) y modelos frontera. El autor, identificado como Snapkitty (Ahmad), publica el motor de torneo, las salidas crudas de cada ronda, los hilos de investigación derivados y los veredictos finales. El repositorio tiene un tamaño de 0.0 GB, lo que indica que no contiene pesos de modelo: es un artefacto documental y de código.

El elemento central es Nova, un fine-tune de Mistral entrenado sobre "matemáticas novedosas de Ahmad", que se enfrenta a Nemotron Super 120B de NVIDIA sin modificar, además de a otros modelos frontera (DeepSeek V3.2, GLM5, Qwen3, GPT-OSS, MiniMax, KIMI, Devstral) invocados todos ellos mediante AWS Bedrock a través de la API Converse. Según la model card, Nova obtiene 4800 puntos frente a los 1200 de Nemotron, con 24 teoremas formalmente demostrados sin `sorry` y una precisión de auditoría del 92%.

La relevancia del artefacto es metodológica: propone un protocolo de evaluación con auditoría cruzada, rondas de ataque adversarial (agente Palymis) y puntuación multidimensional. No obstante, la ausencia de pesos, de datos de entrenamiento reproducibles y de resultados de benchmarks estándar limita seriamente su valor como referencia técnica para evaluar modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos; Nova se describe como fine-tune de Mistral, arquitectura base no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (licencia personalizada, enlace a LICENSE.tri) |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo Nova más allá de identificarlo como un fine-tune de Mistral. No se especifican el número de parámetros, la variante base concreta, la composición del dataset de ajuste, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF, DPO o SFT. La única indicación sobre los datos es que el ajuste se realizó sobre "matemáticas novedosas de Ahmad", un conjunto no publicado ni descrito formalmente.

La infraestructura del torneo sí está descrita con cierto detalle: el motor (`engine/*.mjs`) usa `@aws-sdk/client-bedrock-runtime` para invocar modelos mediante la API Converse, ejecuta a ambos contendientes en paralelo con el mismo enunciado, aplica una puntuación automática (marcadores matemáticos, estructura, densidad de código) combinada con el juicio manual de Ahmad, y añade una fase de auditoría cruzada y una ronda de ataque con un agente adversarial denominado Palymis. No hay intervención humana durante los combates; el juicio final se emite tras recopilar todas las evidencias. Los hilos de investigación derivados cubren un motor de agujero negro no lineal (6 teoremas en Q# y Lean 4), códigos de superficie y unitarias de Clifford generalizadas (Agda), invariantes de proyector en tres lenguajes (Agda, Ada/SPARK, LiquidHaskell) y un simulador de estados cuánticos en Go.

## Capacidades

- Formalización matemática en Lean 4: generación de teoremas con ausencia declarada de `sorry` y sin contraejemplos en la evaluación del torneo.
- Auditoría de pruebas formales: detección de errores de tipo, afirmaciones falsas y `sorry` en el trabajo de un oponente (92% de precisión declarada en el campeonato).
- Resistencia a ataques adversariales: supervivencia a 7 ataques de Palymis sin invalidación de teoremas.
- Razonamiento multi-step y resolución de problemas bajo escrutinio, según la dimensión "Defense Response" del sistema de puntuación.
- Generación de código en varios lenguajes: Python, Go, Q#, Agda, Ada/SPARK y LiquidHaskell aparecen en los hilos de investigación.
- Formalización multi-lenguaje de invariantes (ronda GLM5 vs Qwen3).
- No hay evidencia de soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito con etiquetas think.
- Capacidades multilingües naturales: no disponible.

## Casos de uso

- Evaluación comparativa de fine-tunes frente a modelos frontera en tareas de razonamiento formal: el motor del torneo permite lanzar el mismo enunciado a dos modelos vía Bedrock y puntuar automáticamente estructura, densidad de código y marcadores matemáticos. Es adecuado como plantilla para montar evaluaciones propias con auditoría cruzada.
- Auditoría automática de pruebas Lean 4: el protocolo de cross-audit puede reutilizarse para que un modelo revise los teoremas de otro y señale `sorry`, errores de tipo o afirmaciones no demostradas antes de fusionar un PR en un repositorio de matemáticas formalizadas.
- Pruebas de robustez adversarial: la ronda de ataque con Palymis sirve como banco de pruebas para medir cuántos teoremas sobreviven a contraejemplos generados automáticamente, útil en equipos que verifican especificaciones críticas.
- Investigación en verificación multi-lenguaje: los hilos de Agda, Ada/SPARK y LiquidHaskell documentan un mismo invariante formalizado en tres sistemas, aprovechable como material de referencia para proyectos de verificación de software crítico.
- Docencia e investigación en matemáticas asistidas por IA: el repositorio incluye papers curados (NLBHE, códigos de superficie, invariantes de proyector) extraídos de las salidas del torneo, útiles como corpus de estudio de formalización.
- Reproducción de infraestructura de torneos con Bedrock: los scripts `.mjs` muestran cómo orquestar invocaciones paralelas a modelos de distintos proveedores sin gestionar claves de API directas, patrón aplicable a pipelines internos de evaluación.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos de rendimiento son los del torneo propio, con un sistema de puntuación definido por el autor:

| Modelo | Tipo | Puntuación | Detalle |
|---|---|---|---|
| Nova | Fine-tune de Mistral (SnapKitty) | 4800 | 24 teoremas, 0 `sorry`, 0 kills por Palymis, 92% de precisión de auditoría |
| Nemotron 120B | NVIDIA stock, sin modificar | 1200 | 0 teoremas sólidos, 8 kills por Palymis, 0% de precisión de auditoría |
| DeepSeek V3.2 | Frontera stock | Eliminado en ronda 1 | No se detalla |
| KIMI | Frontera stock | Eliminado, salida cero | No se detalla |
| MiniMax | Frontera stock | Eliminado, salida cero | No se detalla |
| GPT-OSS | Frontera stock | Salida cero | No se detalla |

Estos números proceden de un protocolo definido por el propio autor, sin revisión por pares ni reproducibilidad independiente; no son comparables con benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no incluye pesos (0.0 GB), por lo que no hay modelo que desplegar localmente.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no aplicable, al no publicarse pesos.
- Despliegue: el artefacto se ejecuta como motor de torneo en Node.js (`.mjs`) contra AWS Bedrock; requiere credenciales de AWS y acceso a los modelos de Bedrock, no un runtime de inferencia local como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables en el sentido habitual, ya que el artefacto no es un modelo con pesos publicados. La comparación relevante es la que el propio autor establece dentro del torneo:

| Modelo | Parámetros | Contexto | Resultado en el torneo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nova (SnapKitty Mistral fine-tune) | no disponible | no disponible | 4800 puntos, campeón | snapkitty-tri-license | No se publican pesos |
| Nemotron Super 120B (NVIDIA) | 120B | no disponible | 1200 puntos, finalista | no disponible en la ficha | Modelo frontera accesible vía Bedrock |
| DeepSeek V3.2 | no disponible | no disponible | Eliminado en ronda 1 | no disponible en la ficha | Accesible vía Bedrock |
| KIMI, MiniMax, GPT-OSS | no disponible | no disponible | Salida cero | no disponible en la ficha | Accesibles vía Bedrock |

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo Nova; es un artefacto de documentación y código, no un modelo descargable. El pipeline no está definido y las descargas son 0.
- Los resultados del torneo proceden de un protocolo diseñado por el propio autor, con juicio manual en la puntuación final y sin revisión independiente ni replicación externa. No deben tratarse como evidencia de superioridad general.
- No se publican datos de entrenamiento de Nova, hiperparámetros ni la variante base de Mistral, lo que impide reproducir el fine-tune.
- La licencia `snapkitty-tri-license` es personalizada; las condiciones de uso comercial no están resumidas en la model card y deben consultarse en LICENSE.tri antes de cualquier uso en producción.
- No se declaran idiomas soportados ni sesgos conocidos; tampoco hay evaluación de alucinación fuera del dominio de la matemática formal.
- El alcance declarado es la matemática formal y la verificación multi-lenguaje; extrapolar el rendimiento a otras tareas (código general, atención al cliente, agentes) carece de respaldo en la información disponible.
- Los modelos externos que produjeron "salida cero" (KIMI, MiniMax, GPT-OSS) indican posibles fallos de integración con Bedrock más que una inferioridad de razonamiento; el autor no analiza esta posibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/sovereign-tournament
- Licencia: https://huggingface.co/Snapkitty/sovereign-tournament/blob/main/LICENSE.tri
- Código fuente en GitHub: https://github.com/SNAPKITTYWEST/sovereign-tournament
