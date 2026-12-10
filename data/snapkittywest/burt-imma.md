# SNAPKITTYWEST/burt-imma

## Resumen

BURT-IMMA (Matrix-Memory Equilibrium Propagation) es una arquitectura de 13 capas publicada por el autor independiente SNAPKITTYWEST que propone una regla de aprendizaje alternativa a la retropropagación. En lugar de la diferenciación automática clásica, emplea Matrix-Memory Equilibrium Propagation (MMEP), un esquema de actualización local en dos fases de estilo hebbiano que, según el autor, no requiere cinta de gradientes ni transporte de pesos. La celda de memoria central es un CIFG (Convolutional-Input Forget Gate adaptado a memoria matricial) que mantiene un estado completo de dimensión d x d con recuperación por inversión de suma.

El modelo se presenta como una bifurcación explícita de la línea de retropropagación, con un aparato formal inusualmente extenso para un modelo de este tamaño: siete kernels CUDA propios para sm_86 (RTX 3080), una formalización en Lean 4 con libro de pruebas verificado por máquina, y un router restringido por entropía con cota demostrada H(alpha) <= 0,20 nats. La relevancia del proyecto es fundamentalmente metodológica y de verificación formal, no de rendimiento empírico: a fecha de la información disponible, los pesos preentrenados están pendientes y solo se publican arquitectura y código.

Por tanto, se trata de un artefacto de investigación y no de un modelo listo para producción. La licencia es una variante basada en AGPL-3.0 con cláusulas adicionales propias, el único idioma declarado es el inglés y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 13 capas con celda de memoria matricial CIFG y regla de aprendizaje MMEP (no backprop) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | sovereign-leviathan-sl-agpl3-001 (LicenseRef-Sovereign-Leviathan-SL-AGPL3-001, basada en AGPL-3.0) |
| Formato de pesos | no disponible (pesos preentrenados pendientes; se publican arquitectura y codigo) |

## Arquitectura y entrenamiento

La arquitectura consta de 13 capas y sustituye la atención estándar por una celda de memoria matricial CIFG con estado completo de d x d, actualizada mediante C_t = f_t * C_{t-1} + (1-f_t) * (v_t outer k_t) y recuperada por inversión de suma. El aprendizaje usa MMEP, una regla en dos fases computable localmente, sin cinta de gradientes ni transporte de pesos, y por tanto sin Adam ni SGD. Complementan el diseño una proyección espectral que garantiza relajación contractiva, una activación SmoothLeaky con especificación formal de cuatro axiomas, actores perceptrón booleanos verificados contra el postulado de Huntington y un router con restricción de entropía (H(alpha) <= 0,20 nats, demostrado en Lean 4).

El entrenamiento se realizó sobre hardware de consumo, una RTX 3080 con siete kernels CUDA propios para sm_86, y sobre el corpus SNAPKITTYWEST/sovereign-training-corpus. No se especifican el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. El autor acompaña el modelo con once artículos técnicos (ocho en Zenodo y tres en LaTeX dentro del repositorio), entre ellos GDR-9 sobre una pila de kernels verificada en nueve ISA, LiquidOps sobre compilación verificada de kernels canónicos NAND y Sovereign Entropy sobre la cota de entropía del router. Las innovaciones destacables son, por tanto, la regla de aprendizaje sin retropropagación y el aparato de verificación formal en Lean 4, no optimizaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés mediante el pipeline text-generation de transformers.
- Razonamiento y generación condicionada por una memoria matricial de estado completo, en lugar de atención clásica.
- Enrutamiento determinista con cota de entropía demostrada, orientado a salidas reproducibles de agentes.
- Verificación formal del comportamiento del router y de la regla de actualización mediante Lean 4.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no documentado como capacidad del modelo; el aparato formal apunta a agentes deterministas, pero no hay evidencia empírica publicada.
- Capacidades multilingües: limitadas al inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Pesos preentrenados: pendientes, por lo que las capacidades anteriores no son verificables en inferencia real.

## Casos de uso

- Investigación en reglas de aprendizaje alternativas: el modelo sirve como banco de pruebas reproducible para estudiar MMEP frente a retropropagación en tareas pequeñas, dado que se publica la arquitectura y el código de los kernels.
- Verificación formal de sistemas de IA: el libro de pruebas en Lean 4 y la cota de entropía del router permiten reutilizar el enfoque en proyectos que exijan garantías mecánicamente comprobadas sobre el enrutamiento.
- Estudio de memoria asociativa matricial: la celda CIFG con estado d x d y recuperación por inversión de suma es un objeto de estudio adecuado para experimentos de capacidad de almacenamiento y olvido.
- Reproducción de kernels CUDA: los siete kernels para sm_86 permiten a investigadores reproducir el entrenamiento en una RTX 3080 y comparar costes frente a frameworks estándar.
- Docencia de arquitecturas no convencionales: el material (once artículos, especificaciones formales, código) es útil para cursos avanzados sobre aprendizaje local y verificación.
- Prototipado de agentes deterministas: el router con cota de entropía es un componente candidato para entornos donde se exige reproducibilidad de la salida, siempre que se entrenen pesos propios.
- Evaluación de licencias AGPL en investigación: sirve como caso práctico para analizar las implicaciones de una licencia derivada de AGPL-3.0 en un artefacto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara la métrica de perplejidad como métrica prevista, sin valores asociados, y no incluye comparaciones con MMLU, HumanEval, GSM8K ni otras tareas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no publicarse el número de parámetros ni los formatos de pesos.
- GPU de referencia del entrenamiento: NVIDIA RTX 3080 (sm_86), con siete kernels CUDA propios.
- GPU recomendadas: no disponible; el diseño está validado únicamente en sm_86.
- Compatibilidad con GPU de consumo: el entrenamiento se realizó en una RTX 3080, pero la inferencia no es verificable sin pesos publicados.
- Opciones de despliegue: la librería declarada es transformers, con arquitectura personalizada (model_type burt-imma); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (regla de aprendizaje sin retropropagación con verificación formal en Lean 4), ni datos de rendimiento que permitan una comparación cuantitativa con alternativas de tamaño similar.

## Limitaciones y advertencias

- Pesos preentrenados pendientes: sin pesos publicados no es posible evaluar el modelo ni desplegarlo en producción.
- Ausencia total de benchmarks: no hay evidencia empírica de calidad, por lo que cualquier afirmación de rendimiento carece de respaldo.
- Sesgos conocidos: no documentados; el corpus de entrenamiento no se describe en composición ni procedencia.
- Riesgo de alucinación: no evaluado; no se han publicado estudios de fidelidad.
- Limitación de idioma: solo inglés declarado, sin soporte multilingüe.
- Longitud de contexto: no especificada, lo que impide planificar casos de uso con contexto largo.
- Licencia restrictiva y poco estándar: la Sovereign Leviathan (basada en AGPL-3.0) impone obligaciones de copyleft y cláusulas adicionales propias; requiere revisión legal antes de cualquier uso comercial.
- Madurez del proyecto: autor único, cero likes y veinte descargas en el momento de la consulta, con once artículos dirigidos a venues pero sin constancia de aceptación.
- Ecosistema: arquitectura personalizada fuera de los caminos soportados por las herramientas de inferencia habituales, lo que incrementa el coste de integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SNAPKITTYWEST/burt-imma
- Licencia (ancla en el README): https://huggingface.co/SNAPKITTYWEST/burt-imma/blob/main/README.md#license
- Dataset de entrenamiento: https://huggingface.co/datasets/SNAPKITTYWEST/sovereign-training-corpus
- Artículos en Zenodo: los DOIs se referencian en el README de sovereign-engine-v2, sin enlace directo en la información disponible.
- Papers en LaTeX dentro del repositorio: gdr_kernels.tex, liquidops_kernel.tex y sovereign_entropy.tex, sin URL directa en la información disponible.
