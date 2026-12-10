# open-athena/Snowball-67B-A2B-Math-RL-Hero-v3i-Step8

## Resumen

Snowball-67B-A2B-Math-RL-Hero-v3i-Step8 es un checkpoint de investigación publicado por open-athena dentro de la campaña "Snowball", un experimento de aprendizaje por refuerzo (RL) sobre modelos de razonamiento matemático. El nombre indica una arquitectura MoE (A2B: aproximadamente 2.000 millones de parámetros activos sobre un total de 67.078.876.160, es decir, unos 67.000 millones), con etiqueta `grug_moe` y linaje `marin`. No es un modelo de producción: el autor lo describe explícitamente como artefacto de investigación.

El checkpoint corresponde al paso 8 de la rama `hero-v3i` y se seleccionó por ser el mejor de esa rama; el paso 16 retrocedió en rendimiento. Su estado de router es de "sesgo de router congelado" (frozen router bias), y el autor advierte que repositorios de nombre similar (`laion/rl-snowball-*`) pueden contener exportaciones con router mutable que colapsan en inferencia. Por tanto, su utilidad práctica está condicionada a preservar la integridad del router congelado o a aplicar una reparación del sesgo del router.

La relevancia es acotada pero clara para quien investiga RL aplicado a matemáticas: publica un checkpoint exacto con métricas held-out verificables (AIME24, MATH-500, OlympiadBench) y un archivo de evidencias con los caveats de evaluación, lo que permite reproducir o auditar el resultado del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `grug_moe`, linaje `marin`); detalles de capas y atención no disponibles |
| Parametros totales | 67.078.876.160 (≈67B) |
| Parametros activos | ≈2B (según el sufijo A2B; cifra exacta no disponible) |
| Longitud de contexto | 10k durante el entrenamiento RL (según el nombre del run `ctx10k`); contexto máximo nativo no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; ver repositorio) |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y shards) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), etiquetado `grug_moe` y construido sobre el stack `marin`. Con 67B parámetros totales y unos 2B activos por token, el modelo sigue el patrón de MoE disperso: coste de inferencia cercano a un modelo denso de 2B, pero con la capacidad de representación de un modelo mucho mayor. No se dispone de detalles sobre número de capas, dimensión oculta, número de expertos, top-k de enrutamiento ni mecanismo de atención.

El entrenamiento es de aprendizaje por refuerzo con verificación (RLVR) sobre matemáticas, ejecutado en el pipeline `skyrl` con contexto de 10k tokens (run `rl-snowball-hero-v3i-rno2a-rlvrmath-ctx10k-grug-67-20260818-115251`). El checkpoint exportado es el `global_step_8` de la política. La innovación técnica destacable no está en la arquitectura sino en la gestión del router: este artefacto conserva un sesgo de router congelado, lo que evita el colapso en inferencia observado en exportaciones con router mutable. No se especifican volúmenes de tokens de preentrenamiento, composición del dataset ni si hubo fases previas de SFT o DPO.

## Capacidades

- Razonamiento matemático: es la capacidad objetivo del entrenamiento RL; resuelve problemas de competición (AIME, MATH, OlympiadBench) en formato de respuesta final.
- Generación de texto y razonamiento de varios pasos: el RL sobre matemáticas suele inducir cadenas de razonamiento más largas, aunque el autor no documenta un modo "thinking" explícito ni etiquetas think.
- Generación de código y matemáticas aplicadas: no documentado de forma específica; la evaluación publicada se limita a matemáticas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible como capacidad empaquetada; el modelo es un checkpoint de política RL, no un asistente con herramientas.
- Capacidades multilingües: no disponibles; no se declaran idiomas en la model card.
- Capacidades especiales: ninguna declarada (sin visión, audio ni modo de razonamiento conmutable).

## Casos de uso

- Investigación en RLVR para matemáticas: usar el checkpoint como punto de partida o como referencia para reproducir la curva de la rama `hero-v3i`, comparando el paso 8 con el 16 (que retrocedió) y con otras ramas del experimento.
- Auditoría de resultados: recalcular AIME24, MATH-500 y OlympiadBench con el harness documentado en `MATH_EVALS.md` para verificar los valores 17,00 / 72,20 / 17,67 antes de citarlos.
- Estudio de estabilidad de routers MoE: comparar este artefacto de router congelado con exportaciones de router mutable de repositorios `laion/rl-snowball-*` para caracterizar el colapso en inferencia.
- Generación de soluciones matemáticas en un pipeline de destilación: usar el modelo para producir trayectorias de razonamiento que luego se filtren por verificación simbólica y sirvan para entrenar modelos menores.
- Evaluación de técnicas de reparación de router: aplicar métodos de reparación de sesgo de router sobre este checkpoint y medir la degradación o recuperación en los benchmarks held-out.
- Baseline en experimentos de contexto largo matemático: al haberse entrenado con 10k tokens de contexto, sirve como referencia para estudiar cómo afecta la longitud de contexto al rendimiento en problemas de competición.
- Docencia e investigación académica: análisis de cómo el RL cambia los patrones de razonamiento en un MoE de 67B con solo 2B activos, sin necesidad de infraestructura de un denso de 67B.

## Benchmarks y rendimiento

Resultados held-out reportados por el autor para este checkpoint (paso 8 de `hero-v3i`):

| Benchmark | Resultado |
|---|---|
| AIME24 | 17,00 |
| MATH-500 | 72,20 |
| OlympiadBench | 17,67 |

No se han publicado en la información disponible resultados comparativos con otros modelos, ni MMLU, HumanEval o GSM8K. Los caveats de evaluación están recogidos en `MATH_EVALS.md` del archivo de evidencias.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: unos 134 GB solo de pesos (el repo ocupa 134,2 GB), más overhead de activaciones y caché KV; en la práctica, 160 GB o más por instancia.
- Cuantización: no se publican versiones GGUF ni GPTQ/AWQ; habría que generarlas, y con MoE la cuantización de expertos requiere cuidado para no degradar el enrutamiento.
- GPU recomendadas: 2× H100 80 GB o 2× A100 80 GB en BF16 con tensor parallelism; una sola H100 80 GB no cabe en BF16 sin cuantizar.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en precisión completa; solo sería viable con cuantizaciones agresivas no publicadas.
- Despliegue: vLLM o TGI para servir en BF16 con paralelismo; llama.cpp/Ollama solo tras convertir y cuantizar manualmente, con soporte MoE a verificar.
- Latencia y throughput: no disponibles. Al tener ~2B parámetros activos, el coste por token debería aproximarse al de un denso de 2B, pero la memoria residente sigue siendo la de 67B.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Benchmarks matemáticos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-Hero-v3i-Step8 | ≈67B | ≈2B | 10k (entrenamiento) | AIME24 17,00; MATH-500 72,20; OlympiadBench 17,67 | other | Hugging Face, artefacto de investigación |
| Alternativas de la misma categoría (MoE matemático RL de ~60-70B) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables con datos verificables; no se incluyen cifras de terceros para no inventar resultados.

## Limitaciones y advertencias

- No es un modelo de producción: el autor lo califica de research checkpoint y advierte que su utilidad es limitada salvo que se preserve la integridad del router congelado o se repare el sesgo del router.
- Riesgo de sustitución: repositorios de nombre parecido (`laion/rl-snowball-*`) pueden contener exportaciones con router mutable que colapsan en inferencia; no son intercambiables con este artefacto.
- Integridad de artefacto: deben conservarse juntos `config.json`, los ficheros del tokenizer y todos los shards indicados por `model.safetensors.index.json`; mezclar shards de otros pasos invalida el resultado.
- Regresión entre pasos: el paso 16 empeoró respecto al 8, lo que indica que la curva de RL no es monótona y que el checkpoint elegido es un máximo local de la rama.
- Idiomas: no se declaran idiomas soportados; el comportamiento fuera de inglés (y fuera de matemáticas) es desconocido.
- Sesgos y alucinación: no documentados por el autor; en modelos RL de matemáticas es esperable que el formato de razonamiento se degrade fuera del dominio y que produzca derivaciones plausibles pero incorrectas.
- Licencia `other`: hay que leer los términos del repositorio antes de cualquier uso comercial; la model card solo indica cumplimiento de la legislación aplicable.
- Benchmarks: los valores reportados son de un único checkpoint y dependen del harness de evaluación; consultar `MATH_EVALS.md` antes de citarlos.
- Contexto: el entrenamiento usó 10k tokens; no se garantiza un comportamiento correcto con contextos mucho mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-Hero-v3i-Step8
- Archivo de evidencias: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
