# WUrbane/vartrace-coverage-520m

## Resumen

`WUrbane/vartrace-coverage-520m` es un repositorio de investigación que agrupa 16 modelos de 520M de parámetros (536,9M sin embeddings, 799,6M totales) afinados sobre la variante *coverage* del conjunto de tareas VarTrace. Forma parte del benchmark RebindEval, cuyo objetivo es medir si un modelo que ha aprendido a resolver problemas de razonamiento generados por reglas ejecuta realmente el cómputo aprendido o, por el contrario, depende de la memorización. Para ello se evalúa al modelo con números nuevos (*Seen*) y con nombres entrenados reubicados en roles que nunca ocuparon (*Rebind*).

Los modelos parten de dos checkpoints preentrenados de 520M con 42B tokens: uno optimizado con AdamW y otro con Muon. Cada uno de los 16 subdirectorios corresponde a una combinación de fuente (AdamW o Muon), optimizador de ajuste fino (AdamW o Muon), tasa de aprendizaje y esquema de nombres de entrenamiento (estables, permutados, con pares cubiertos o sin cubrirlos). El repositorio ocupa 51,2 GB y cada subcarpeta es un directorio de modelo completo con pesos, configuración, tokenizador y fichero `EXPORT.json`.

Su relevancia es metodológica más que de producto: permite comparar de forma controlada cómo dos optimizadores (AdamW y Muon) inducen generalización composicional distinta sobre la misma arquitectura y el mismo presupuesto de datos, un fenómeno poco estudiado en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 32 capas, hidden size 1.024, MLP 4.096, 16 cabezas |
| Parametros totales | 799,6M (536,9M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de carga usa float32) |
| Idiomas soportados | inglés (campo `language: en`) |
| Licencia | `other` (`base-model-terms`), heredada del modelo base |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Arquitectura Llama estándar de 520M: 32 capas transformer, dimensión oculta de 1.024, tamaño de MLP de 4.096 y 16 cabezas de atención. No emplea mezcla de expertos ni mecanismos híbridos SSM/atención. Los checkpoints de partida (`OptimizerStudy/adamw_520m_4` y `OptimizerStudy/muon_520m_4`) fueron preentrenados con 42B tokens, uno con AdamW y otro con Muon.

El ajuste fino se realiza durante una sola época sobre la variante *coverage* de VarTrace, que solo modifica los nombres usados en el entrenamiento. Tres cuartas partes de los eventos de entrenamiento de cada familia emplean una asignación base (*stable*) o permutaciones de sus nombres que no colocan ningún nombre en un rol de Rebind (*permuted*); el cuarto restante usa asignaciones nuevas que contienen pares rol–nombre de los problemas Rebind (*covered*) o ninguno (*uncovered*). La variante se genera en tres mundos con nombres distintos y este repositorio contiene el mundo 0. Las tasas de aprendizaje documentadas son 3e-5 y 1e-3 para AdamW según la fuente, y 3e-6 y 1e-4 para Muon. No se documentan fases de RLHF, DPO ni datos adicionales de instrucciones.

## Capacidades

- Generación de texto en inglés con el pipeline `text-generation` de `transformers`.
- Resolución de problemas de razonamiento aritmético generados por reglas: asignación de variables, evaluación de expresiones y aritmética módulo 23, tal como muestra el ejemplo de la model card.
- Seguimiento de cadenas de dependencias entre variables (variable binding) dentro de un mismo enunciado.
- Evaluación de generalización composicional: capacidad de aplicar reglas aprendidas a números no vistos (*Seen*) y a nombres reubicados en roles nuevos (*Rebind*).
- No dispone de tool calling, function calling, modo agente, multimodalidad ni modo de razonamiento extendido documentados.
- Capacidad multilingüe limitada al inglés según el campo `language`.

## Casos de uso

- Investigación sobre optimizadores: comparar los 16 checkpoints en condiciones idénticas (misma arquitectura, mismos datos, distinto optimizador y tasa de aprendizaje) para medir el efecto de AdamW frente a Muon en generalización composicional.
- Estudio de memorización frente a ejecución de reglas: usar los pares *Seen* y *Rebind* para distinguir si un modelo pequeño resuelve problemas aplicando el algoritmo o recuperando patrones vistos durante el entrenamiento.
- Evaluación de cobertura de pares rol–nombre: analizar cómo la presencia o ausencia de pares concretos en el conjunto de entrenamiento (*covered* frente a *uncovered*) afecta al rendimiento en Rebind.
- Línea base para experimentos de interpretabilidad: al ser un modelo de 520M con tarea sintética y vocabulario controlado, es adecuado para sondear circuitos internos de binding de variables sin el ruido de datos naturales.
- Reproducción de experimentos académicos: los subdirectorios incluyen configuración, tokenizador y `EXPORT.json`, lo que facilita replicar el ajuste fino y las evaluaciones del paper.
- Validación de pipelines de entrenamiento: servir de prueba de humo para verificar que un framework de ajuste fino con AdamW o Muon reproduce las tasas de aprendizaje y los resultados publicados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (sección *Same Fit, Different Bindings* y apéndice *Coverage of Role–Name Pairs*) y al dataset `WUrbane/rebindeval-results` para las métricas, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 3,2 GB solo para pesos (799,6M parámetros), más overhead de activaciones y KV cache; en float16 o bfloat16 bajaría a unos 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente en precisión reducida; para float32 se recomienda 12 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (método documentado en la model card); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, aunque al ser arquitectura Llama y pesos safetensors son conversiones viables.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WUrbane/vartrace-coverage-520m | 799,6M totales (536,9M sin embeddings) | no disponible | Ajuste fino sintético para evaluación de binding de variables | `other` (base-model-terms) | Hugging Face, 16 subdirectorios |
| OptimizerStudy/adamw_520m_4 | 520M | no disponible | Checkpoint base preentrenado con AdamW (42B tokens) | no disponible | Hugging Face |
| OptimizerStudy/muon_520m_4 | 520M | no disponible | Checkpoint base preentrenado con Muon (42B tokens) | no disponible | Hugging Face |

Los dos checkpoints base son las alternativas naturales porque comparten arquitectura y presupuesto de preentrenamiento; la diferencia es el optimizador. No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con otros modelos de 520M.

## Limitaciones y advertencias

- Modelo de investigación: está ajustado exclusivamente para la tarea VarTrace y no es apto para uso conversacional general ni para producción.
- Riesgo de alucinación alto fuera del dominio sintético: no se ha entrenado con datos naturales ni con instrucciones generales.
- Sesgos conocidos: no disponibles; el entrenamiento con datos sintéticos y nombres generados limita la exposición a sesgos sociales, pero también la generalidad.
- Limitación de idioma: solo inglés según el campo `language`.
- Longitud de contexto no documentada; no debe asumirse una ventana mayor que la usada en entrenamiento.
- Restricciones de licencia: licencia `other` con nombre `base-model-terms`, heredada de los modelos base; es necesario revisar los términos de esos checkpoints antes de cualquier uso comercial.
- El repositorio contiene 16 modelos en subcarpetas; cargar el repositorio completo implica descargar 51,2 GB, por lo que conviene seleccionar el subdirectorio concreto.
- El ejemplo de la model card indica que en entrenamiento y evaluación no se usa token de inicio (`bos`); no aplicarlo en inferencia puede degradar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-coverage-520m
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Repositorio de código: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset de resultados de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_520m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_520m_4
