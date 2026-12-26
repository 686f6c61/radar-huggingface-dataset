# OhRats/Qwen3.5-2B-Water

## Resumen

OhRats/Qwen3.5-2B-Water es un conjunto de cuantizaciones del modelo base Qwen/Qwen3.5-2B publicadas por el usuario OhRats bajo el formato propietario `water` y la etiqueta `trellis2d`. No es un modelo entrenado desde cero ni un fine-tune con datos nuevos: la model card describe cuatro packs cuantizados (`4.0b`, `5.0b`, `6.0b` y `8.0b`) que empaquetan los pesos del modelo original para ejecutarse en GPUs NVIDIA mediante la herramienta Water.

La propuesta resulta relevante porque ofrece una alternativa de compresión que reduce el peso en disco de 14.6 GB (tamaño total del repositorio con los cuatro packs) hasta 1.65–2.9 GiB por pack, manteniendo la fidelidad de predicción respecto al modelo original medida en WikiText-2. El pack `8.0b` alcanza un 97.9 % de coincidencia Top-1 con el modelo original y una divergencia KL de 0.001.

No hay información en la model card sobre arquitectura interna, número de parámetros, longitud de contexto ni licencia, más allá del vínculo con Qwen/Qwen3.5-2B como modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | packs `4.0b`, `5.0b`, `6.0b` y `8.0b` en formato Water |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Water (libreria `water`, empaquetado propietario para GPU NVIDIA) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos del modelo base en la información proporcionada. La model card del pack Water únicamente indica que se trata de cuantizaciones de `Qwen/Qwen3.5-2B` con la etiqueta `trellis2d`, y que los packs `4.0b`, `5.0b` y `6.0b` cuantizan también los embeddings de tokens y la cabeza de salida, además de emplear feedback de error a partir de las activaciones del propio modelo.

La fidelidad de cada pack frente al modelo original se mide con dos métricas: Top-1 (porcentaje de veces que el pack y el modelo original predicen el mismo siguiente token) y KL (distancia entre las distribuciones predictivas, menor es mejor). Los packs `4.0b`, `5.0b` y `6.0b` se evaluaron sobre 2 046 tokens de WikiText-2, y el pack `8.0b` sobre 4 088 tokens. No se indica si hubo entrenamiento adicional, calibración con dataset específico ni proceso de destilación.

## Capacidades

Las capacidades son las heredadas del modelo base Qwen/Qwen3.5-2B, que no se detallan en la model card; las que se pueden afirmar con la información disponible son:

- Generación de texto autoregresiva (el propio README compara predicciones del siguiente token frente al modelo original).
- Inferencia sobre GPUs NVIDIA mediante el runtime Water.
- Cuatro niveles de fidelidad/precisión ajustables: 91.7 %, 94.3 %, 95.8 % y 97.9 % de coincidencia Top-1 con el modelo original.
- Ejecución en packs de 1.65 GiB a 2.9 GiB, aptos para entornos con restricciones de memoria.
- Capacidades multilingües, tool calling, agentes, visión, audio o razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo con poca VRAM: el pack `4.0b` ocupa 1.65 GiB, por lo que puede cargarse en tarjetas con 4 GB o menos, útil para prototipos locales de generación de texto.
- Evaluación comparativa de cuantización: los cuatro packs permiten medir la curva precisión/tamaño sobre una misma tarea (coincidencia Top-1 con el modelo original) y elegir el equilibrio adecuado.
- Servicio de inferencia con presupuesto fijo de memoria: el pack `6.0b` (1.98 GiB, 95.8 % Top-1) reduce drásticamente la huella del modelo respecto a los 14.6 GB del repositorio completo.
- Investigación sobre compresión de modelos: el empleo de feedback de error con activaciones propias y el empaquetado de embeddings y cabeza de salida son técnicas reproducibles para estudiar en trabajos de cuantización.
- Pipelines de CI/CD que validan fidelidad de modelos: los valores de Top-1 y KL publicados sirven como referencia de regresión al actualizar packs.
- Entornos de desarrollo con NVIDIA CUDA: al integrarse con el runtime Water, el modelo se puede arrancar con un único comando (`water start qwen3.5-2b:4.0b`) para pruebas rápidas.

## Benchmarks y rendimiento

| Quant | Size | Top-1 | KL |
|---|---:|---:|---:|
| `4.0b` | 1.65 GiB | 91.7 % | 0.030 |
| `5.0b` | 1.81 GiB | 94.3 % | 0.013 |
| `6.0b` | 1.98 GiB | 95.8 % | 0.006 |
| `8.0b` | 2.9 GiB | 97.9 % | 0.001 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte CUDA: el runtime Water solo ejecuta estos packs en GPUs NVIDIA, según la model card.
- VRAM estimada: no disponible de forma explícita; el tamaño de cada pack (1.65–2.9 GiB) permite orientar la planificación, pero no se indica el overhead de activaciones ni de KV cache.
- GPU recomendadas: no disponible. El tamaño del repositorio (14.6 GB) corresponde a la suma de los cuatro packs, no a un requisito de VRAM.
- Opciones de despliegue: únicamente el runtime Water (instalación con `curl -fsSL https://water.ohrats.party/install.sh | sh` y arranque con `water start qwen3.5-2b:4.0b`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Si se instaló Water antes del 26 de diciembre de 2026, la model card indica ejecutar `water update` antes de usar estos packs.

## Comparativa con modelos similares

No disponible. No se dispone de datos de benchmarks ni especificaciones arquitectónicas del modelo base o de alternativas cuantizadas comparables en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes en el momento de la consulta; no hay validación comunitaria publicada.
- Licencia del pack no disponible; la reutilización comercial depende de la licencia del modelo base Qwen/Qwen3.5-2B y del runtime Water, ambas no detalladas en la información aportada.
- Los packs `4.0b`, `5.0b` y `6.0b` implican degradación medible: hasta un 8.3 % de discrepancia Top-1 y KL de 0.030 en el caso `4.0b`; no son aproximaciones libres de pérdida.
- Las métricas se midieron solo sobre WikiText-2 (2 046 o 4 088 tokens), por lo que no hay garantía de que el comportamiento se mantenga en dominios especializados.
- Dependencia estricta del runtime Water y de GPUs NVIDIA; no hay alternativa documentada para otras plataformas.
- No hay información sobre sesgos, riesgo de alucinación, longitud de contexto ni idiomas soportados en la model card.
- El repositorio ocupa 14.6 GB en disco, aunque cada pack individual pesa entre 1.65 y 2.9 GiB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OhRats/Qwen3.5-2B-Water
- Repositorio de Water: https://github.com/OhRats-Technologies/water
- Instalador de Water: https://water.ohrats.party/install.sh
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
