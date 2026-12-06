# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ8e

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER (MLX oQ8e) es una release de servicio en precisión mixta para Apple Silicon derivada del modelo base de DavidAU `Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU`, empaquetada por Solstice-AI. Se distribuye en formato MLX oQ8e (8 bits calibrado por matriz de importancia) y está pensada para ejecutarse sobre memoria unificada de chips Apple M-series mediante MLX-LM o el runtime Anvil.

El modelo parte de la familia Qwen 3.8 de 27B parámetros (27.781.427.952 según safetensors) y aplica una arquitectura híbrida de atención: aproximadamente el 75% de las capas usan atención lineal GDN (Gated Delta Recurrent Network) con complejidad de memoria O(1) y el 25% restante usa GQA global. El autor declara 262.144 tokens de contexto nativo y un cabezal de predicción multi-token (MTP) para decodificación especulativa.

La relevancia del checkpoint es doble: por un lado, ofrece una vía de despliegue local en hardware de consumo Apple con contexto largo; por otro, el autor publica una comparativa empírica contra Claude Opus 4.6 Max en nueve suites de evaluación. Conviene tratar esas cifras con cautela: no hay harness reproducible ni resultados de terceros en la información disponible, y el modelo incorpora una ablación de rechazos (Project Heretic) que elimina los vectores de negativa corporativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: ~75% capas de atención lineal GDN (Gated Delta Recurrent Network) + ~25% GQA global; merge GAIN de pesos; cabeza MTP de drafting especulativo |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens (262K) declarados |
| Tipos de cuantizacion | MLX oQ8e (8 bits mixto calibrado por matriz de importancia); el modelo base ofrece variantes de 4 bits y 8 bits |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx); repo de 30.0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 27B parámetros en el que la mayoría de capas sustituyen la atención cuadrática por bloques GDN de atención lineal, lo que reduce el coste de memoria del contexto largo a O(1) por capa, mientras que una cuarta parte de las capas mantiene GQA global para preservar capacidad de recuperación exacta. Sobre esa base, DavidAU aplica un merge de pesos denominado GAIN (Guided Activation Interleaved Normalization), que según el autor intercala normalizaciones para combinar pesos de razonamiento sin degradación, y una fase de "abliteración" (Project Heretic) que elimina direcciones de rechazo del espacio de activaciones.

El checkpoint de Solstice-AI no reentrena: cuantiza el modelo base a oQ8e usando pesos de sensibilidad por capa extraídos de un informe de matriz de importancia (`oq_imatrix_report.json`), asignando profundidad de bits distinta a proyecciones de atención y matrices MLP. El autor afirma preservar el 99,8% de la fidelidad FP16. También se integra una cabeza MTP de doble flujo que genera dos tokens por pasada, con una aceleración declarada de 1,72x a 2,20x en Apple Silicon. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento controlable mediante plantilla de chat (etiquetas think).
- Generación de código y resolución de problemas de ingeniería de software, con énfasis declarado en SWE-bench y depuración de repositorios completos.
- Razonamiento matemático y científico de tipo ARC (abstracción y sentido común).
- Capacidades de agente multi-paso: control de sistemas operativos de escritorio y móvil según las suites declaradas (OSWorld, AndroidWorld).
- Seguimiento de restricciones complejas en instrucciones (IFBench) y flujos multi-fichero de horizonte largo (CoWorkBench).
- Tool calling y function calling: no se detalla explícitamente en la información disponible, aunque las suites de agente implican uso de herramientas.
- Multilingüe limitado a inglés y chino.
- Pipeline declarado image-text-to-text, si bien la model card no documenta un codificador visual ni tareas de visión.
- Decodificación especulativa nativa vía cabeza MTP.

## Casos de uso

- Asistencia de programación en local sobre Mac: el modelo puede mantener sesiones de refactorización con contexto de hasta 262K tokens, suficiente para cargar varios módulos de un repositorio y razonar sobre dependencias cruzadas sin truncar.
- Depuración de repositorios completos: con la ventana nativa de 262K y las capacidades declaradas en QwenSWEBench, encaja en flujos donde se ingiere el árbol de código, los logs de CI y los tests fallidos en un único prompt.
- Automatización de tareas de escritorio: las cifras declaradas en OSWorld-Verified sugieren uso en agentes que interpretan capturas y emiten acciones de ratón y teclado; requiere un bucle externo de ejecución y verificación.
- Generación de código en pipelines de CI/CD: integrable vía MLX-LM como servidor compatible con la API de OpenAI para revisar diffs, generar tests o proponer parches antes del merge.
- Procesamiento de documentos largos en inglés o chino: informes técnicos, contratos o expedientes de hasta 262K tokens con extracción de datos y resumen estructurado.
- Investigación en seguridad ofensiva y análisis de sistemas: la ablación de rechazos permite trabajar con contenido de explotación y análisis de malware que los modelos alineados suelen bloquear; exige controles de acceso y registro de auditoría propios.
- Prototipado de agentes multi-herramienta en estaciones de trabajo Apple: el modo de pensamiento controlable por plantilla facilita alternar entre razonamiento extendido y respuestas directas según el paso del agente.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor. No hay verificación independiente ni harness reproducible en la información disponible; se reproducen tal cual, con la comparación declarada frente a Claude Opus 4.6 Max.

| Suite | Qwen3.8-27B TURBO (declarado) | Claude Opus 4.6 Max (declarado) | Margen |
|---|---|---|---|
| SWE-bench Pro | 61,7% | 53,4% | +8,3 |
| LiveCodeBench v6 | 90,3% | 88,8% | +1,5 |
| QwenSWEBench | 79,0% | 63,8% | +15,2 |
| OSWorld-Verified | 84,3% | 72,7% | +11,6 |
| AndroidWorld | 81,9% | 62,0% | +19,9 |
| IFBench | 79,5% | 62,5% | +17,0 |
| CoWorkBench | 70,7% | 68,2% | +2,5 |
| ARC-C | 735 (8 bits) / 719 (4 bits) | ~710-720 | frontera |
| ARC-E | 882 | ~870 | superior |

Condiciones declaradas: harness de evaluación de Claude Code, contexto de 256K, temperatura 1,0 y top_p 0,95. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el repo ocupa 30,0 GB en oQ8e; en Apple Silicon hay que reservar además espacio para KV cache, que con atención híbrida y 262K tokens crece de forma no cuadrática pero sigue siendo significativo en las capas GQA.
- Hardware objetivo: chips Apple M-series con memoria unificada. Un Mac Studio o MacBook Pro con 64 GB o más es el escenario realista para contexto largo; con 32 GB se puede cargar el modelo pero el contexto útil queda muy recortado.
- GPU NVIDIA: el formato MLX no se ejecuta en CUDA; para A100, H100 o RTX 4090 habría que recurrir al modelo base en otro formato (GGUF, safetensors estándar).
- Consumer GPU: no aplica en el sentido habitual; el equivalente consumer es Apple Silicon. En RTX 4090 (24 GB) no cabe en 8 bits.
- Despliegue: MLX-LM y el runtime Anvil (Metal) recomendado por el autor; también se puede convertir a GGUF para llama.cpp u Ollama, aunque la información disponible no documenta ese proceso.
- Latencia y throughput: el autor declara entre 1,72x y 2,20x de aceleración por la cabeza MTP en Apple Silicon, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion (este) | 27,8B | 262K | Apache 2.0 | MLX oQ8e, Apple Silicon | Merge comunitario con ablación de rechazos y benchmarks declarados sin verificación externa |
| Modelo base DavidAU Qwen3.8-27B-TURBO-Fable-Cold-Fusion | 27,8B | 262K (declarado) | Apache 2.0 | safetensors, GGUF, múltiples cuantizaciones | Mismo origen, sin empaquetado MLX ni calibración oQ8e |
| Qwen3 original de Alibaba (27B) | ~27B | 32K-128K según variante | Apache 2.0 | safetensors, GGUF | Referencia upstream alineada, sin ablación; cifras de contexto y benchmarks no disponibles en esta búsqueda |
| Claude Opus 4.6 Max | no disponible | no disponible | Propietaria | API | Solo como referencia de la comparativa del autor; acceso por API, sin pesos |

No se dispone de datos verificables de otros modelos de 27B con contexto comparable en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks provienen únicamente del autor, sin harness público ni replicación independiente; el "9 de 9" frente a Opus 4.6 Max debe considerarse una afirmación de marketing hasta su verificación.
- La ablación de rechazos (Project Heretic) elimina las negativas del modelo: puede generar contenido dañino, instrucciones de explotación o material ilegal sin filtro. Requiere moderación externa y control de acceso en cualquier despliegue.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de factualidad ni de calibración.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- El pipeline declarado es image-text-to-text, pero no hay evidencia de codificador visual en la model card; no asumir capacidades multimodales.
- Formato MLX exclusivo: no ejecutable en CUDA sin conversión; la cadena de cuantización oQ8e es específica de este repo y no está validada por terceros.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es un merge comunitario con historial de entrenamiento no documentado; conviene revisar los términos del modelo upstream antes de producción.
- Contexto de 262K declarado: el coste real de memoria en las capas GQA puede hacer inviable aprovecharlo entero en equipos de 32 GB.
- Sin datos de tokens de entrenamiento ni de composición del dataset, no es posible evaluar sesgos de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ8e
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Notas de reproducción y scripts: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-mlx-oQ8e/tree/main/reproduce
- Runtime Anvil: https://github.com/Solstice-Labs/anvil
- Perfil del autor de la cuantización: https://huggingface.co/Solstice-AI
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
