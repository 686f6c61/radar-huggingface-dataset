# WUrbane/vartrace-coverage-130m

## Resumen

RebindEval · VarTrace · 130M · Coverage variant es un conjunto de ocho modelos de lenguaje de 130 millones de parámetros (265,6 millones totales contando embeddings), publicados por WUrbane como artefactos de investigación del benchmark RebindEval. El trabajo evalúa si un modelo afinado sobre problemas de razonamiento generados por reglas ejecuta de verdad el cómputo aprendido o se apoya en la memorización: se testea con números nuevos (condición Seen) y con nombres entrenados trasladados a roles que nunca ocuparon (condición Rebind).

Los modelos parten de dos checkpoints de 130M preentrenados con 10.000 millones de tokens, uno con AdamW y otro con Muon, y se afinan durante una época sobre la variante "coverage" de la tarea VarTrace, que cambia únicamente los nombres usados en el entrenamiento. El repositorio contiene el mundo 0 de una generación en tres mundos; cada subcarpeta es un modelo completo con pesos, configuración, tokenizador y ficha.

Su relevancia es metodológica más que de producto: permiten comparar cómo dos optimizadores (AdamW y Muon) convergen en la misma arquitectura y datos, y observar su divergencia en la vinculación de variables, un fenómeno relevante para quienes estudian generalización composicional y razonamiento simbólico en modelos pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only) |
| Parámetros totales | 265,6M (134,3M sin embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con prompt ≤ 1.024 tokens y objetivo ≤ 768 tokens, máximo 2.048 tokens por secuencia) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, ejemplos de carga en float32) |
| Idiomas soportados | inglés (en) |
| Licencia | other / base-model-terms |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Arquitectura Llama de 32 capas, dimensión oculta 512, tamaño de MLP 2.048 y 8 cabezas de atención. Los modelos base fueron preentrenados sobre 10.000 millones de tokens; el afinado se realizó durante una época (682 pasos, lotes de 64 secuencias de hasta 2.048 tokens) sobre la variante coverage de VarTrace, que modifica solo los nombres del conjunto de entrenamiento.

Tres cuartas partes de los eventos de entrenamiento de cada familia usan una asignación base (stable) o permutaciones de sus nombres que no colocan ningún nombre en un rol Rebind (permuted); el cuarto restante usa asignaciones nuevas que contienen pares rol–nombre de los problemas Rebind (covered) o ninguno (uncovered). El optimizador bajo comparación actualiza las matrices ocultas de los bloques de atención y MLP, mientras que embeddings, capa de salida y normalizaciones se actualizan siempre con AdamW a η = 3e-5. Los ocho modelos cubren las combinaciones de nombres stable/permuted con pares covered/uncovered, y de optimizador AdamW (η = 1e-4) o Muon (η = 1e-3) partiendo del checkpoint fuente AdamW.

## Capacidades

- Generación de texto autoregresiva en inglés con decodificación greedy, formato de entrenamiento sin token de inicio de secuencia.
- Resolución de problemas aritméticos con variables y vinculación de nombres: asignaciones encadenadas, operaciones módulo 23 y consultas sobre el valor de una variable.
- Producción de trazas de solución paso a paso con formato `Answer:` para evaluación automática.
- Capacidad específica de generalización evaluada: ejecución de cómputo con números nuevos (Seen) y con nombres reasignados a roles no vistos (Rebind).
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en generalización composicional: usar los ocho modelos como conjunto controlado para medir si el afinado induce ejecución de reglas o memorización, comparando Seen frente a Rebind.
- Estudio comparativo de optimizadores: replicar el protocolo con AdamW y Muon sobre el mismo checkpoint fuente para analizar divergencias en la vinculación de variables.
- Validación de pipelines de evaluación simbólica: el formato de prompt y la regla de parada en la primera línea `Answer:` completa sirven como caso de prueba para evaluadores automáticos.
- Análisis de cobertura de pares rol–nombre: comparar los modelos covered y uncovered para cuantificar cuánto depende el rendimiento de haber visto ciertos pares durante el entrenamiento.
- Banchmarking ligero en GPU de consumo: al tener 130M de parámetros no embeddings, permite ejecutar experimentos de ablación con coste mínimo en una sola GPU.
- Docencia y formación en interpretabilidad: los modelos son lo bastante pequeños para inspeccionar activaciones y pesos en ejercicios sobre circuitos y representaciones de variables.
- Base para experimentos de destilación o curriculum: los checkpoints afinados pueden servir de punto de partida para estudiar cómo distintos conjuntos de nombres afectan a la transferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo (sección "Same Fit, Different Bindings" y apéndice "Coverage of Role–Name Pairs") y al conjunto de datos de registros de evaluación de Hugging Face para consultar las métricas.

## Requisitos de hardware

- VRAM estimada: en float32 los 265,6M de parámetros ocupan aproximadamente 1,1 GB de pesos; en float16 o bfloat16, unos 0,55 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. No requiere A100 ni H100.
- Cabe con holgura en GPU de consumo y también en CPU para inferencia de una sola secuencia.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `AutoTokenizer` indicando `subfolder`); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de la model card genera hasta 256 tokens con decodificación greedy.
- El repositorio completo ocupa 8,5 GB, por lo que conviene descargar solo la subcarpeta del modelo deseado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia |
|---|---|---|---|---|
| RebindEval · VarTrace · 130M (coverage) | 265,6M totales / 134,3M sin embeddings | no disponible | Investigación en vinculación de variables y comparación de optimizadores | base-model-terms |
| OptimizerStudy/adamw_130m_4 | 130M | no disponible | Checkpoint fuente preentrenado con AdamW | no disponible |
| OptimizerStudy/muon_130m_4 | 130M | no disponible | Checkpoint fuente preentrenado con Muon | no disponible |

No se han identificado en la información disponible otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación de 130M orientado a un dominio sintético concreto (aritmética módulo 23 y asignación de variables); no es un modelo de propósito general y su rendimiento fuera de ese formato no está documentado.
- Sesgos: al entrenarse con datos sintéticos generados por reglas, no se documenta nada sobre sesgos sociales; sin embargo, el dominio reducido limita cualquier uso fuera del benchmark.
- Riesgo de alucinación: no evaluado en la información disponible; en problemas matemáticos encadenados puede producir trazas plausibles con resultados incorrectos.
- Idioma: solo inglés.
- Contexto: los prompts de entrenamiento se limitan a 1.024 tokens y los objetivos a 768; no se especifica la longitud de contexto máxima del modelo.
- Licencia: `other` con nombre `base-model-terms`; las condiciones exactas no están detalladas en la información disponible y deben consultarse antes de cualquier uso comercial.
- El repositorio contiene ocho subcarpetas de modelo; es necesario especificar `subfolder` al cargar y usar `add_special_tokens=False` y decodificación greedy para reproducir el protocolo de entrenamiento y evaluación.
- El evaluador detiene la lectura en la primera línea `Answer:` completa, por lo que formatos distintos pueden invalidar la extracción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-coverage-130m
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Código en GitHub: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_130m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_130m_4
