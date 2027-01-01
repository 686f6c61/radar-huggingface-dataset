# open-athena/Snowball-67B-A2B-Math-RL-E6-Repro-Step20

## Resumen

Snowball-67B-A2B-Math-RL-E6-Repro-Step20 es un checkpoint de investigación de un modelo de lenguaje de gran tamaño entrenado con aprendizaje por refuerzo para matemáticas (RLVR sobre datos tipo math), desarrollado por open-athena dentro de la campaña Snowball del proyecto Marin. Corresponde a la reproducibilidad del brazo experimental E6 en su paso 20, y se publica como artefacto de investigación para documentar una fila concreta del experimento de math-RL, no como un modelo de producción.

El identificador indica una arquitectura MoE del tipo grug_moe con 67B de parámetros totales y aproximadamente 2B activos por token ("A2B"), orientada a tareas de razonamiento matemático. El repositorio ocupa 134,2 GB en formato safetensors. La model card advierte explícitamente de que el estado del router es "frozen router bias" y de que checkpoints de nombre similar de la organización laion pueden contener exportaciones con router mutable que colapsan en inferencia.

Su relevancia es metodológica: sirve como evidencia reproducible de una configuración de RL con verificación (RLVR) y como referencia de integridad de router para reproducción de experimentos en marcos MoE de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE del tipo grug_moe (según tags del repositorio) |
| Parametros totales | 67B (según el nombre del modelo; no verificado) |
| Parametros activos | ~2B (según el sufijo A2B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (con model.safetensors.index.json y shards) |

## Arquitectura y entrenamiento

Arquitectura de mezcla de expertos (grug_moe) de 67B parámetros totales con alrededor de 2B activos por token, según el identificador del checkpoint; no hay confirmación independiente en la información disponible. El estado del router está congelado con sesgo fijo ("frozen router bias"), lo que es un detalle crítico: la model card indica que modelos de nombre parecido como `laion/rl-snowball-*` pueden contener exportaciones con router mutable que colapsan durante la inferencia y no deben sustituir a este artefacto.

El entrenamiento corresponde a la campaña Snowball de Marin, concretamente al brazo "E6 reproduction A" en el paso 20, con ajuste de refuerzo mediante RLVR sobre datos matemáticos. Se trata de un "final representative reproduction". No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de SFT o DPO previas.

## Capacidades

- Razonamiento matemático y resolución de problemas competitivos y de nivel superior, evaluado en AIME24, MATH-500 y OlympiadBench.
- Generación de trayectorias de razonamiento paso a paso, aparentemente habilitadas por el ajuste con RLVR.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes o planificación multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no documentadas.
- Modo de pensamiento explícito: no documentado.

## Casos de uso

- Investigación reproducible en RL para matemáticas: el checkpoint es exactamente el paso 20 del brazo E6 y se referencia junto a su evidencia, por lo que sirve para reproducir y auditar los resultados del experimento en AIME24, MATH-500 y OlympiadBench.
- Estudios de integridad de router en MoE: al conservar el router con sesgo congelado, permite comparar el comportamiento frente a exportaciones con router mutable y analizar el colapso en inferencia.
- Evaluación de metodologías RLVR: útil como punto de partida en comparativas de algoritmos de RL con recompensa verificable sobre datos matemáticos.
- Docencia e investigación sobre arquitecturas MoE poco comunes (grug_moe), con un modelo de tamaño realista para estudios de activación dispersa.
- Benchmarking académico de razonamiento matemático: permite comprobar los resultados publicados de 19,67 en AIME24, 73,60 en MATH-500 y 20,00 en OlympiadBench usando los datos y criterios del archivo de evidencia.
- Análisis forense de checkpoints de investigación: utilizable para estudiar cómo se documentan y reempaquetan artefactos con router fijo en Hugging Face, incluyendo la preservación conjunta de config.json, tokenizer e index.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AIME24 (held-out) | 19,67 | Reportado en la model card |
| MATH-500 (held-out) | 73,60 | Reportado en la model card |
| OlympiadBench (held-out) | 20,00 | Reportado en la model card |

No se han publicado resultados de otros benchmarks en la información disponible, ni comparativa numérica frente a modelos similares. La model card remite a MATH_EVALS.md dentro del archivo de evidencia para advertencias de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 134,2 GB en safetensors, lo que sugiere requisitos de memoria muy elevados, pero no se ofrecen cifras oficiales ni configuraciones de cuantización.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio y del número anunciado de parámetros, se requerirían nodos multi-GPU con memoria agregada alta.
- Cabe en GPU consumer: no hay evidencia de ello; la información disponible no lo respalda.
- Opciones de despliegue: no disponibles. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el checkpoint incluye un router con estado especial que podría requerir soporte específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E6-Repro-Step20 | 67B totales / ~2B activos (según nombre; no verificado) | no disponible | AIME24 19,67 / MATH-500 73,60 / OlympiadBench 20,00 | openmdw-1.1 | Hugging Face (40 descargas) |
| laion/rl-snowball-* | no disponible | no disponible | no disponible | no disponible | Repositorios relacionados, no equivalentes (router mutable) |
| Otros modelos de la campaña Snowball de Marin | no disponible | no disponible | no disponible | no disponible | No disponible |

No se dispone de comparativas numéricas con modelos similares en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que no ha sido probado ni evaluado exhaustivamente y que no es necesariamente seguro para producción.
- Riesgo de colapso por sustitutos: no se debe sustituir por repositorios de nombre parecido de laion, que pueden contener router mutable y fallar en inferencia.
- Integridad de agrupación: hay que preservar config.json, los ficheros del tokenizer y todos los shards referenciados por model.safetensors.index.json en conjunto; perder alguno invalida el artefacto.
- Idiomas soportados no documentados, lo que impide asegurar calidad multilingüe.
- No hay datos de sesgos conocidos, riesgo de alucinación cuantificado ni métricas de robustez.
- Licencia openmdw-1.1: no se detallan aquí sus términos, restricciones comerciales ni obligaciones; conviene revisarlos antes de cualquier uso en producción.
- Resultados de evaluación condicionados a los criterios descritos en MATH_EVALS.md del archivo de evidencia; pueden no ser directamente comparables con otras evaluaciones.
- Uso bajo responsabilidad del usuario y cumplimiento de la legislación aplicable, según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E6-Repro-Step20
- Issue del experimento (Marin): https://github.com/marin-community/marin/issues/7786
- Archivo de evidencia: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
