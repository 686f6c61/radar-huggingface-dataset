# zimmer54321/depth-read-sharing-paper-checkpoints

## Resumen

Depth-Read Sharing in Grouped-Query Attention es un archivo de checkpoints de investigación publicado por zimmer54321 (Zimu Zhao) que acompaña a un artículo sobre compartición de lecturas de profundidad en atención con consultas agrupadas (GQA). El repositorio contiene 24 checkpoints finales: ocho patrones de compartición de consumidores, cada uno entrenado con tres semillas (2026, 613 y 123). Todos los modelos se inicializaron desde cero y se detuvieron en la actualización 2.000 de un calendario de aprendizaje original de 20.000 actualizaciones.

Los modelos emplean una arquitectura transformer de 36 capas con anchura de 1.280, FFN de 5.120, 16 cabezas de consulta, 8 cabezas KV y anchura de cabeza de 80, manteniendo fija la relación GQA mientras varía qué consumidores (Q1, Q2, K, V) comparten las lecturas de profundidad de MHAR. El entrenamiento usó BF16 nativo con AdamW, microbatch 4, longitud de secuencia 1.024 y acumulación 8 sobre muestras fijas de FineWeb-Edu, procesando 65.536.000 posiciones de entrada por ejecución. El tokenizador procede de Qwen/Qwen3-0.6B, aunque los pesos de Qwen no se usaron para inicializar estos modelos.

La relevancia de esta publicación es metodológica: permite reproducir y auditar un estudio comparativo sobre patrones de compartición en GQA, con estados de entrenamiento completos (momentos de AdamW, contadores, planificador, estados RNG y progreso de datos) y verificación SHA-256. No obstante, los propios autores advierten de que se trata de resultados de entrenamiento temprano que no establecen rankings convergidos ni capacidad general de uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con GQA y compartición de lecturas de profundidad (MHAR), 36 capas |
| Parametros totales | No disponible de forma explícita (ancho 1.280, FFN 5.120, 16 cabezas Q, 8 cabezas KV, anchura de cabeza 80) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en BF16 nativo durante entrenamiento) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (estado de entrenamiento en PyTorch `training-state.pt` aparte) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 36 capas con atención de consultas agrupadas (GQA) de 16 cabezas de consulta y 8 cabezas KV (relación 2:1), anchura de modelo 1.280, FFN de 5.120 y anchura de cabeza 80. La innovación estudiada es la compartición de lecturas de profundidad de MHAR entre consumidores dentro de cada grupo GQA fijo, identificados en orden (Q1, Q2, K, V). Los ocho patrones evaluados son AAAA, AAAB, AABC, ABBC, ABAA, AABA, AABB y ABBA, donde las letras indican qué consumidores comparten la misma lectura de profundidad.

El entrenamiento partió de inicialización aleatoria (sin pesos preentrenados de Qwen, solo su tokenizador), con BF16 nativo y AdamW, microbatch 4, secuencia 1.024 y acumulación 8, sobre muestras fijas de HuggingFaceFW/fineweb-edu. Cada ejecución procesó 65.536.000 posiciones de entrada y se detuvo en la actualización 2.000 de un plan de 20.000. No se menciona RLHF ni DPO. El archivo incluye estados de entrenamiento completos para continuar desde el límite guardado, aunque el autor aclara que no se ha validado una continuación completa a 20.000 actualizaciones ni paridad numérica exacta entre hardware.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autoregresivo con contexto de 1.024 tokens.
- Capacidad experimental para estudiar patrones de compartición de lecturas de profundidad en GQA.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del inglés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Reproducción académica del artículo: cargar cada patrón y semilla con las clases de referencia del repositorio de código para verificar las curvas de pérdida y comparar patrones de compartición.
- Auditoría de integridad de checkpoints: usar `verify_checkpoint.py` con el SHA-256 del manifiesto para validar cada archivo nativo, incluido el estado de entrenamiento, sin deserializarlo.
- Estudio de eficiencia arquitectónica: analizar cómo la compartición de lecturas de profundidad afecta a la pérdida de seguimiento en un régimen temprano de entrenamiento (2.000 actualizaciones).
- Investigación sobre GQA: comparar patrones como AAAA frente a AAAB, AABC o ABBC manteniendo fija la relación 16Q/8KV y la anchura de cabeza.
- Continuación de entrenamiento experimental: reanudar desde el estado guardado (momentos de AdamW, planificador, RNG y progreso de datos) si se dispone de datos adicionales y un protocolo de continuación declarado.
- Docencia y formación: ilustrar en un curso de arquitecturas de atención cómo se diseña un experimento controlado con múltiples semillas y verificación de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que todos los patrones multi-lectura probados tienen una pérdida media de seguimiento inferior a AAAA en este régimen temprano, que las dos puertas de promoción originales de ABBC fallaron, y que AABC y ABBC no establecen una ventaja incremental consistente sobre AAAB. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 36 capas, anchura 1.280 y FFN 5.120, el tamaño del modelo es del orden de cientos de millones de parámetros, pero el repositorio completo ocupa 155,5 GB por incluir 24 checkpoints y estados de entrenamiento.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el autor advierte de que las pruebas de carga se hicieron en fixtures de CPU reducidos y no se ha validado una restauración completa en CUDA.
- Opciones de despliegue: no se registran como `AutoModelForCausalLM` estándar; requieren las clases de referencia del repositorio de código y su `requirements-model.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Depth-Read Sharing (este) | No disponible explícito (36 capas, 1.280 ancho) | 1.024 | MIT | Checkpoints de investigación en HF |
| Qwen/Qwen3-0.6B | ~0,6B | No disponible en la información | No disponible en la información | HF (solo se usó su tokenizador) |
| Alternativas GQA de investigación | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa de rendimiento con modelos de la misma categoría; el autor indica explícitamente que estos checkpoints no establecen capacidad general de uso.

## Limitaciones y advertencias

- Entrenamiento temprano: los modelos se detuvieron en la actualización 2.000 de 20.000; los resultados no establecen rankings convergidos ni capacidad downstream general.
- No son modelos listos para producción: son checkpoints de investigación con fines comparativos.
- Carga no estándar: no funcionan con `AutoModelForCausalLM`; requieren las clases de referencia y verificación de manifiesto previa.
- Estado de entrenamiento separado: `training-state.pt` debe leerse con `weights_only=True`; la continuación a 20.000 actualizaciones no está validada.
- Idioma: solo inglés; sin cobertura multilingüe documentada.
- Contexto limitado a 1.024 tokens.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia MIT permite uso comercial, pero la naturaleza experimental y la falta de validación desaconsejan su uso en producción.
- El repositorio excluye documentos brutos de entrenamiento, flujos de tokens, evaluaciones retenidas y checkpoints intermedios de paso 500.

## Enlaces

- Hugging Face: https://huggingface.co/zimmer54321/depth-read-sharing-paper-checkpoints
- Repositorio de código y artículo: https://github.com/Zimmer061310/Depth-Read-Sharing-in-Grouped-Query-Attention
- Revisión de código fijada: https://github.com/Zimmer061310/Depth-Read-Sharing-in-Grouped-Query-Attention/tree/f78613c33818c99fbf73877f43fbb1ac64b4399a
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizador de referencia: https://huggingface.co/Qwen/Qwen3-0.6B
