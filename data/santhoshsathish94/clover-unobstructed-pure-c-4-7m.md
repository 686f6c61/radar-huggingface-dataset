# Santhoshsathish94/Clover-Unobstructed-Pure-C-4.7M

## Resumen

Clover-Unobstructed-Pure-C-4.7M es un modelo de 4,69 millones de parámetros publicado por Santhoshsathish94 dentro de la familia "Clover Unobstructed Learning". Se presenta como un experimento de síntesis de código en C11 entrenado sin datos escritos por humanos: el autor afirma que el modelo parte de una inicialización aleatoria y aprende únicamente a partir de la ejecución física de programas (entrada -> salida) y de las primitivas del lenguaje, sin reglas de estilo ni respuestas supervisadas.

El modelo se distribuye como checkpoints en formato NumPy `.npz` (no safetensors ni GGUF), con 4.694.568 parámetros en el checkpoint principal `clover_c46_Cup2_Empty_SelfTune.npz` (8,95 MB en BF16) y 4.731.432 en la variante `Cup3`. La relevancia es fundamentalmente de investigación: propone una metodología alternativa al aprendizaje supervisado y al RL con recompensas diseñadas por humanos, y publica ejemplos de funciones C generadas que el autor describe como no presentes en manuales.

No hay información sobre arquitectura detallada, tokenizador estándar, contexto, idiomas ni benchmarks públicos más allá de las métricas internas que reporta el autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor menciona "Cycles 20-21 6D Hypercube & Circular DFT embeddings" en la variante Cup3, sin especificar la arquitectura del modelo principal) |
| Parametros totales | 4.694.568 (Cup2) / 4.731.432 (Cup3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en BF16 y FP32 en `.npz`) |
| Idiomas soportados | No disponible (el dominio declarado es C11) |
| Licencia | MIT |
| Formato de pesos | NumPy `.npz` (carga con `allow_pickle=False`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo principal (tipo de capas, mecanismo de atención, número de capas o dimensión). Lo que sí detalla es el paradigma de entrenamiento, denominado "Unobstructed Learning": según el autor, el modelo se inicializa de forma aleatoria y se entrena exclusivamente con ejecución real de programas C11 (`input -> output`), sin código humano ni reglas de estilo. Se menciona una fase de "self-fine-tuning" escalón a escalón (rung-by-rung) que, según las métricas del autor, eleva la resolución de objetivos de 5/18 (control congelado tras la fase 0) a 11/18, un factor de 2,20x.

La variante Cup3 incorpora un "C-writer" vacío acoplado a unos embeddings propios de 49K parámetros descritos como "Cycles 20-21 6D Hypercube & Circular DFT", también sin código humano. No se especifican número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generación de funciones en C11 con operadores a nivel de bits, punteros y bucles.
- Síntesis de algoritmos sobre enteros de 64 bits (`int64_t`), incluyendo aritmética de complemento a dos y manipulación de bits.
- Manipulación de arrays mediante aritmética de punteros (el autor reporta 3/3 objetivos de "Rung-4 Pointer/Arrays" resueltos).
- Resolución de un conjunto interno de 18 objetivos de programa (11/18 en el checkpoint principal).
- Verificación declarada sobre 500 casos no vistos de 64 bits y con protección de páginas `mmap PROT_NONE`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje sin supervisión humana: el modelo sirve como banco de pruebas para estudiar si la ejecución como única señal de entrenamiento produce programas C correctos, comparando con el control congelado incluido en el repositorio.
- Generación de funciones auxiliares de bajo nivel en C: para tareas acotadas como cálculo de máximo de un array, `abs` sin ramas o comparaciones con complemento a dos, el modelo puede proponer implementaciones que luego se validan con tests unitarios.
- Aplicaciones educativas sobre aritmética de bits: los ejemplos publicados (potencia de dos sin ramas, orden inverso con `~x`) pueden usarse como material didáctico para ilustrar propiedades del complemento a dos.
- Ablación de metodologías de entrenamiento: el par Cup2 / control congelado permite reproducir el experimento de "self-fine-tuning" y medir su efecto sobre la tasa de objetivos resueltos.
- Prototipado de verificación formal ligera: al ser un modelo de 8,95 MB en BF16, se puede ejecutar en cualquier máquina para generar candidatos y filtrarlos con ejecución real, integrándolo en pipelines de test automáticos.
- Estudio de "geometría emergente": la variante Cup3 con embeddings propios (hipercubo 6D y DFT circular) permite investigar representaciones internas sin sesgo de código humano, siempre con las cautelas de que no hay validación externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas son internas del autor:

| Metrica | Valor | Fuente |
|---|---|---|
| Objetivos internos resueltos (Cup2 SelfTune) | 11/18 | Model card |
| Objetivos internos resueltos (control congelado) | 5/18 | Model card |
| Mejora declarada por self-fine-tuning | 2,20x | Model card |
| Casos no vistos de 64 bits verificados | 500/500 | Model card |
| Objetivos Rung-4 Pointer/Arrays | 3/3 | Model card |

Estas cifras no son comparables con benchmarks públicos y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en BF16 (8,95 MB de pesos) y aproximadamente 18 MB en FP32 para el checkpoint principal; el consumo real dependerá del runtime y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna y también en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La carga se realiza con PyTorch y un módulo propio (`pure_self_coder.load_pure_coder_npz`) sobre archivos `.npz`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (síntesis de C con entrenamiento sin código humano) ni datos de rendimiento que permitan una comparación rigurosa con alternativas como CodeGen, StarCoder o modelos de código de tamaño similar.

## Limitaciones y advertencias

- Ausencia de benchmarks públicos: todas las métricas provienen del autor y no hay evaluación independiente.
- Arquitectura no documentada: no se especifican capas, atención, tokenizador ni longitud de contexto, lo que dificulta evaluar su generalización.
- Dominio muy restringido: el modelo está orientado a funciones C11 pequeñas; no hay evidencia de capacidad para programas largos, proyectos completos ni otros lenguajes.
- Riesgo de alucinación: como cualquier generador de código, puede producir programas sintácticamente válidos pero semánticamente incorrectos; el propio autor enfatiza la verificación por ejecución.
- Sesgos: al entrenarse sin datos humanos, no hay sesgos de estilo humano documentados, pero tampoco hay análisis de sesgos de otro tipo.
- Licencia MIT: permite uso comercial, pero el código de carga (`pure_self_coder`) y las dependencias deben revisarse por separado.
- Formato de pesos no estándar (`.npz`): requiere código específico del autor; no es compatible con ecosistemas habituales de inferencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay comunidad ni soporte verificable.
- Las afirmaciones sobre "algoritmos inventados ausentes en manuales humanos" no están contrastadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Santhoshsathish94/Clover-Unobstructed-Pure-C-4.7M
- Página del proyecto: https://cloverframework.com/unobstructed-learning/
- Repositorio GitHub: https://github.com/santhoshsathish94/clover-framework/tree/main/research/unobstructed-learning
