# vipenl26/anlp-a3-transformer

## Resumen

anlp-a3-transformer es un modelo de secuencia decoder-only de tipo transformer, desarrollado por vipenl26 como parte de la asignación 3 de la materia ANLP (Monsoon 2026, Part A). Se trata de un modelo de aproximadamente 4 millones de parámetros implementado desde cero en PyTorch, sin dependencias de librerías especializadas como `mamba-ssm` o `fla`. El modelo está entrenado como prefix LM para una tarea de descifrado: recibe un criptograma y debe generar el texto plano correspondiente, con la pérdida calculada únicamente sobre el tramo de texto plano.

El modelo resuelve un problema académico muy concreto y acotado: el descifrado de un cifrado de flujo determinista condicionado por el prefijo del texto plano. Su relevancia no es de producción sino didáctica: sirve como artefacto de referencia para estudiar arquitecturas transformer pequeñas, condicionamiento por prefijo y los límites de generalización en tareas de secuencia con cifrados deterministas. Con 4.038.912 parámetros, 5 capas, dimensión de modelo 256 y una longitud máxima de secuencia de 256 tokens, es un modelo de escala de juguete.

La model card advierte explícitamente de que, pese a una precisión de token de validación del 0,8160, el modelo solo recupera correctamente textos planos que aparecen en el conjunto de entrenamiento; no descifra por completo ningún texto plano no visto. Es, por tanto, un modelo de investigación académica, no una herramienta de descifrado general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (prefix LM) |
| Parámetros totales | 4.038.912 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (carga mediante `load_checkpoint` del repo del autor) |

Datos adicionales de la model card: d_model 256, 5 capas, FLOPs analíticos por secuencia de 256 tokens de 2.402.025.472, learning rate 0,001, precisión de token de validación de 0,8160, condicionamiento por cifrado real.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only implementado desde cero en PyTorch, sin uso de implementaciones optimizadas de atención lineal o SSM. Se entrena como prefix LM sobre la secuencia `[BOS] ciphertext [SEP] plaintext [EOS]`, aplicando la pérdida únicamente sobre el tramo de texto plano. La dimensión del modelo es 256, con 5 capas y una longitud máxima de secuencia de 256 tokens.

El entrenamiento se realizó sobre el dataset revisado `data_new` (publicado el 2026-11-11), con pares que cumplen `len(cipher) + len(plain) <= 253`, 200.000 pares durante 2 épocas, con learning rate 0,001. La model card señala que eliminar los 18 símbolos de puntuación nulos alinea el criptograma con el texto plano 1:1, y que el cifrado es un cifrado de flujo determinista condicionado por el prefijo del texto plano. No se mencionan RLHF, DPO ni innovaciones técnicas adicionales más allá del condicionamiento por cifrado.

## Capacidades

- Generación de texto condicionada a un criptograma de entrada (descifrado de secuencias).
- Modelado de secuencias con condicionamiento por prefijo (prefix LM).
- Descifrado parcial: recupera casi perfectamente los primeros caracteres de una secuencia.
- Recuperación exacta de textos planos presentes en el conjunto de entrenamiento.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión, audio).
- No se documentan capacidades de código ni matemáticas.

## Casos de uso

- Estudio académico de arquitecturas transformer: el modelo sirve como referencia reproducible de un transformer decoder-only pequeño entrenado desde cero, útil para asignaturas y prácticas de ANLP.
- Análisis de generalización en tareas de secuencia: permite estudiar por qué un modelo de 4M de parámetros memoriza textos planos vistos y falla en los no vistos, un caso de estudio sobre overfitting y límites de generalización.
- Experimentos de condicionamiento por prefijo: sirve para reproducir y extender el esquema `[BOS] ciphertext [SEP] plaintext [EOS]` en otras tareas de transformación de secuencias.
- Benchmark de juguete para pipelines de entrenamiento: por su tamaño reducido, puede entrenarse y evaluarse en una sola GPU consumer para validar infraestructura de entrenamiento.
- Docencia sobre cifrados de flujo: el modelo ilustra cómo un cifrado determinista condicionado por el prefijo del texto plano interactúa con un modelo de lenguaje pequeño.
- Reproducción de resultados académicos: permite verificar la precisión de token reportada (0,8160) y la afirmación sobre la recuperación exacta de textos planos de entrenamiento.

## Benchmarks y rendimiento

La model card solo reporta la precisión de token de validación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Métrica | Valor |
|---|---|
| Precisión de token de validación (mejor) | 0,8160 |
| FLOPs analíticos por secuencia de 256 tokens | 2.402.025.472 |
| Descifrado completo de textos planos no vistos | 0 (ninguno, según la model card) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (4M de parámetros); no se dispone de cifras oficiales de cuantización.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.).
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: la model card solo documenta la carga mediante `snapshot_download` y `load_checkpoint` del paquete `part1.hf_utils` del autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (transformers académicos de ~4M de parámetros para descifrado). Como referencia de escala, el modelo es aproximadamente tres órdenes de magnitud menor que modelos de lenguaje de propósito general de 7B de parámetros, pero no se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- No generaliza a textos planos no vistos: según la model card, solo recupera exactamente textos planos presentes en el conjunto de entrenamiento.
- Precisión de token de validación de 0,8160, insuficiente para descifrado fiable en producción.
- Longitud de contexto muy limitada (256 tokens) y pares de entrenamiento restringidos a `len(cipher) + len(plain) <= 253`.
- No se documentan sesgos conocidos ni evaluación de sesgos.
- Riesgo de alucinación: al ser un modelo generativo, puede producir texto plano plausible pero incorrecto; la model card no cuantifica este riesgo.
- Licencia MIT: permite uso comercial, pero el modelo es un artefacto académico sin garantías de rendimiento.
- No se documentan idiomas soportados; el dataset de entrenamiento no se describe en cuanto a composición lingüística.
- No apto para uso en producción como herramienta de descifrado real.

## Enlaces

- Hugging Face: https://huggingface.co/vipenl26/anlp-a3-transformer
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
