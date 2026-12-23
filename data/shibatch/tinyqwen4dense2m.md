# shibatch/tinyqwen4dense2m

## Resumen

Tiny Qwen4 dense with MTP es un modelo de lenguaje de tipo dense entrenado desde inicialización aleatoria por el autor shibatch, publicado en Hugging Face bajo licencia MIT. No es un checkpoint oficial de Qwen ni un modelo ajustado por instrucciones: se trata de un experimento de continuación de historias en inglés entrenado sobre el split completo de TinyStories (2.119.489 filas y 205.475 actualizaciones). El backbone tiene 2.000.888 parámetros y un drafter NextN de 556.352 parámetros para decodificación especulativa (MTP).

La arquitectura combina Gated DeltaNet con puertas de salida sigmoideas, Qwen Sparse Attention (QSA) y cuatro flujos residuales con puertas. QSA selecciona como máximo 192 tokens agrupados en bloques completos de cuatro tokens, más una cola parcial, dentro de un contexto de 512 tokens. El modelo está orientado a la generación de texto y a la validación de componentes arquitectónicos (PLE/QSA, rutas recurrentes, residuales con puertas y feed-forward), más que a aplicaciones de producción generales.

Su relevancia actual es doble: por un lado, sirve como banco de pruebas reproducible para estudiar mecanismos de atención dispersa y decodificación especulativa con MTP en modelos mínimos; por otro, demuestra un flujo completo de entrenamiento, auditoría de épocas y verificación de paridad entre pesos Hugging Face y GGUF usando llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaNet con puertas de salida sigmoideas, Qwen Sparse Attention (QSA) y cuatro flujos residuales con puertas |
| Parametros totales | 2.000.888 (backbone) + 556.352 (drafter NextN / MTP) |
| Parametros activos | No aplica (modelo dense) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16 (GGUF disponible); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento

El backbone emplea Gated DeltaNet, un mecanismo recurrente con puertas, combinado con Qwen Sparse Attention. QSA selecciona como máximo 192 tokens de entre grupos completos de cuatro tokens más una cola parcial, dentro de una ventana de 512 tokens. Además, el modelo incorpora cuatro flujos residuales con puertas y componentes feed-forward, cuyas ablaciones se documentan en `features.json`. El drafter NextN de 556.352 parámetros habilita decodificación especulativa mediante MTP.

El entrenamiento se realizó desde inicialización aleatoria sobre el split completo de entrenamiento de TinyStories (2.119.489 filas, 205.475 actualizaciones, 1 época). La pérdida AR en held-out fue de 1.444 (perplejidad 4,24). El repositorio incluye una auditoría de época completa (`epoch_audit.json`) con los shards de entrada, bloques empaquetados y el checkpoint final coincidente con el número esperado de pasos del optimizador. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés orientada a continuación de historias infantiles.
- Decodificación especulativa mediante MTP/NextN con llama.cpp (`--spec-type draft-mtp`), con 163/440 tokens de borrador aceptados (37,0%) en cinco pruebas greedy.
- Verificación de componentes arquitectónicos: ablaciones de PLE/QSA, rutas recurrentes, flujos residuales con puertas y feed-forward.
- Reproducción de pruebas de características sin descarga de dataset mediante prefijos incluidos en `features.json`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación de atención dispersa: el modelo permite reproducir y medir el efecto de QSA (selección de hasta 192 tokens en grupos de cuatro) sobre pérdida y perplejidad en un entorno de 2M parámetros, útil para validar ideas antes de escalar a modelos mayores.
- Estudio de decodificación especulativa con MTP: el drafter NextN y los scripts de verificación permiten medir tasas de aceptación y comparar secuencias greedy con MTP activado y desactivado, sin necesidad de infraestructura grande.
- Validación de paridad HF/GGUF: el repositorio incluye `parity.json` y un GGUF F16, lo que permite comprobar que la conversión y la inferencia en llama.cpp coinciden con Transformers antes de aplicar el mismo pipeline a modelos mayores.
- Docencia y formación en LLM: con 2M parámetros y un dataset público (TinyStories), es adecuado para explicar entrenamiento desde cero, empaquetado de bloques, auditoría de épocas y pérdida AR en un entorno reproducible.
- Pruebas de integración de llama.cpp: el script `verify_qwen4_features.py` permite reproducir pruebas de características contra una revisión concreta de llama.cpp (`b74d39007538b9785dba36efee303149a0acb4f6`), útil en pipelines de CI para detectar regresiones.
- Generación de continuaciones de historias en inglés: mediante el endpoint `/completion` de llama-server o `example_generate.py`, se pueden generar continuaciones a partir de prefijos como "Once upon a time" para evaluar cualitativamente el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos reportados son:

| Metrica | Valor |
|---|---|
| Pérdida AR held-out | 1,444 |
| Perplejidad held-out | 4,24 |
| Tokens de borrador aceptados (MTP, 5 pruebas greedy) | 163/440 (37,0%) |
| Contexto de texto | 512 tokens |
| Presupuesto de selección QSA | 192 tokens máximo |

El autor indica que la tasa de aceptación del 37,0% verifica el uso del drafter, no una garantía de aceleración.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16, dado el tamaño del backbone (2.000.888 parámetros) más el drafter (556.352 parámetros); no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobradamente suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: llama.cpp / llama-server (con soporte MTP mediante `--spec-type draft-mtp`), Transformers con `example_generate.py`, y GGUF F16.
- Latencia y throughput estimados: no disponibles. El autor no reporta cifras de velocidad, solo la tasa de aceptación del drafter.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas oficiales con otros modelos en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de modelos mínimos de continuación de historias entrenados sobre TinyStories (del orden de 1M-10M parámetros), pero no se documentan métricas comparables con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tiny Qwen4 dense with MTP | 2.000.888 (backbone) + 556.352 (drafter) | 512 tokens | MIT | Hugging Face (safetensors y GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un checkpoint oficial de Qwen ni un modelo ajustado por instrucciones; su uso esperado es la continuación de historias, no el diálogo ni tareas de instrucción.
- Entrenado exclusivamente en inglés; no hay soporte multilingüe documentado.
- Contexto limitado a 512 tokens, lo que restringe tareas que requieran ventanas largas.
- Riesgo de alucinación y de contenido incoherente fuera del dominio de TinyStories (historias infantiles simples); el modelo no está alineado ni filtrado para producción.
- La tasa de aceptación del drafter MTP (37,0%) no garantiza aceleración; el autor lo indica explícitamente.
- El recuento de parámetros del repositorio figura como no verificado por Hugging Face ("Alcance del recuento de parámetros sin verificar"); no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El tamaño del repositorio se reporta como 0.0 GB, lo que sugiere que los pesos pueden no estar incluidos o que el dato no es fiable; conviene verificar antes de usar.
- Licencia MIT: permite uso comercial, pero el modelo carece de garantías de calidad para aplicaciones reales.
- Solo se documenta una cuantización (F16 en GGUF); no hay cuantizaciones de menor precisión publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/shibatch/tinyqwen4dense2m
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Revisión de llama.cpp probada: `b74d39007538b9785dba36efee303149a0acb4f6` (repositorio llama.cpp)
- Ficheros de verificación incluidos en el repo: `features.json`, `samples.json`, `training.json`, `parity.json`, `validation.json`, `epoch_audit.json`
- Script de verificación: `verify_qwen4_features.py` (incluido en el repositorio)
