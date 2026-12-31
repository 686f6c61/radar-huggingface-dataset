# open-athena/Snowball-67B-A2B-Math-RL-E14-Step16

## Resumen

Snowball-67B-A2B-Math-RL-E14-Step16 es un checkpoint de investigación publicado por open-athena dentro de la campaña Snowball, un conjunto de experimentos de aprendizaje por refuerzo (RL) sobre un modelo MoE de tipo grug_moe entrenado en el ecosistema Marin. El artefacto corresponde a la variante E14, paso 16, seleccionada por el autor como el checkpoint final y más fuerte de esa rama experimental, orientada a razonamiento matemático.

El modelo está etiquetado explícitamente como *research-artifact*, no como un lanzamiento para producción, y su utilidad depende de preservar un router con sesgo congelado (*frozen router bias*). El autor advierte de que repositorios de nombre similar (`laion/rl-snowball-*`) pueden contener exportaciones con router mutable que colapsan en inferencia. El tamaño del repositorio (268,3 GB) y la nomenclatura 67B-A2B sugieren un MoE de gran tamaño total con unos pocos miles de millones de parámetros activos, pero el recuento no está verificado en la información disponible.

La relevancia actual es metodológica: documenta una receta completa de RL para matemáticas (DAPO/GRPO con contexto de 10k) sobre un MoE, con puntuaciones held-out en AIME24, MATH-500 y OlympiadBench, y un archivo de evidencias asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo grug_moe (ecosistema Marin); detalles internos no disponibles |
| Parametros totales | 67B (según nomenclatura; recuento no verificado) |
| Parametros activos | A2B (≈2B activos, según nomenclatura; no verificado) |
| Longitud de contexto | no disponible (la receta de RL indica `ctx10`, presumiblemente 10k, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (con `model.safetensors.index.json` particionado en shards) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un MoE `grug_moe` dentro del proyecto Marin/Snowball. No se detallan el número de capas, dimensión oculta, número de expertos ni el mecanismo de enrutamiento más allá de la mención a un router con sesgo congelado (*frozen router bias*), que es una condición necesaria para que el checkpoint funcione en inferencia.

El entrenamiento es de aprendizaje por refuerzo sobre tareas matemáticas. Según la ruta del artefacto fuente, la ejecución combina DAPO y GRPO (`dapo17k-grpo-ctx10`), con un conjunto de prompts de aproximadamente 17k y contexto de 10k tokens. El checkpoint corresponde al paso global 16 de la rama E14. No se especifican el modelo base, el número de tokens de preentrenamiento, la composición del dataset ni si hubo etapas previas de SFT o DPO. La selección del checkpoint se hizo por ser el más fuerte de E14 según las métricas held-out reportadas.

## Capacidades

- Generación de texto y razonamiento matemático, con evaluación específica en competición (AIME24, OlympiadBench) y matemáticas escolares (MATH-500).
- Razonamiento multi-paso orientado a problemas matemáticos, resultado directo del entrenamiento con RL (DAPO/GRPO).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible; el artefacto no documenta capacidades de agente.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo de pensamiento (etiquetas think): no documentado en la información disponible.
- Visión o audio: no disponibles.

## Casos de uso

- Evaluación de recetas de RL para matemáticas: el checkpoint sirve como referencia reproducible para comparar configuraciones DAPO/GRPO sobre un MoE, usando las métricas held-out reportadas y el archivo de evidencias.
- Investigación sobre routers en MoE: al fijar el sesgo del router, permite estudiar la estabilidad de la inferencia frente a exportaciones con router mutable que colapsan.
- Reproducción de experimentos: la ruta S3 del artefacto fuente y el issue de Marin permiten reconstruir la ejecución y verificar el paso 16 de la rama E14.
- Generación de soluciones matemáticas en entornos de investigación: con 73,80 en MATH-500, es adecuado para prototipos de resolución de problemas de nivel escolar, no para producción.
- Análisis de fallos en razonamiento: los 20,67 en AIME24 y 15,67 en OlympiadBench lo convierten en un caso de estudio útil sobre dónde falla el RL en problemas de competición.
- Base para experimentos de continuación: al ser un checkpoint intermedio de una campaña, puede servir como punto de partida para estudios de escalado o de ajuste posterior, siempre que se preserve la integridad del router.

## Benchmarks y rendimiento

| Benchmark | Resultado (held-out) |
|---|---|
| AIME24 | 20,67 |
| MATH-500 | 73,80 |
| OlympiadBench | 15,67 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni desgloses adicionales. Las advertencias de evaluación están en `MATH_EVALS.md` del archivo de evidencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 268,3 GB en safetensors; el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; con 268,3 GB de pesos en precisión de almacenamiento, no cabe en GPU de consumo sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI). El formato safetensors particionado con índice es compatible con cargadores estándar de Hugging Face, pero la model card no lo confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencias de la misma campaña, la model card menciona repositorios `laion/rl-snowball-*` de nombre similar, pero advierte de que pueden contener exportaciones con router mutable que colapsan en inferencia y no deben sustituir a este artefacto.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E14-Step16 | 67B totales / A2B (no verificado) | no disponible | openmdw-1.1 | Router con sesgo congelado; checkpoint de investigación |
| `laion/rl-snowball-*` | no disponible | no disponible | no disponible | Exportaciones con router mutable; pueden colapsar en inferencia |

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica que no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro; el uso en producción es bajo responsabilidad del usuario.
- Integridad del router: el checkpoint solo es válido con el sesgo del router congelado. Sustituirlo por exportaciones de nombre similar con router mutable provoca colapso en inferencia.
- Evaluación limitada: solo se reportan tres benchmarks held-out (AIME24, MATH-500, OlympiadBench) y las advertencias están en `MATH_EVALS.md`; no hay evaluación general de capacidades.
- Idiomas no declarados: no se especifican idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas matemáticas fuera de distribución (AIME24 con 20,67) el margen de error es alto.
- Licencia openmdw-1.1: no se detallan en la información disponible las restricciones concretas para uso comercial; debe revisarse el texto de la licencia antes de cualquier despliegue.
- Preservación de ficheros: deben conservarse juntos `config.json`, los ficheros del tokenizer y todos los shards referenciados por `model.safetensors.index.json`.
- Sin datos de cuantización ni de despliegue: no se documentan formatos GGUF ni recetas de inferencia optimizada.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E14-Step16
- Archivo de evidencias: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
