# xocialize/SenseNova-U1.6-8B-MoT-LoRAs

## Resumen

SenseNova-U1.6-8B-MoT-LoRAs es un repositorio espejo que contiene dos adaptadores LoRA de destilación (8 pasos y 4 pasos) para el modelo base SenseNova-U1.6-8B-MoT, desarrollado por SenseTime / SenseNova. El repositorio original pertenece a `sensenova`; esta copia la mantiene el usuario `xocialize` con el objetivo declarado de garantizar la durabilidad de la cadena de suministro del runtime `sensenova-u1-swift`. Los adaptadores son idénticos a los originales, sin modificar, bajo licencia Apache-2.0.

Cada adaptador tiene rango 128, alpha 8, afecta únicamente al flujo de generación y contiene 882 tensores. El propósito es acelerar la inferencia del modelo base reduciendo el número de pasos de muestreo (de los pasos por defecto a 8 o 4) con cfg 1, lo que resulta relevante para despliegues con restricciones de latencia. El repo ocupa 1,6 GB y no incluye los ficheros en formato ComfyUI.

Este repositorio no es un modelo autónomo: requiere el modelo base SenseNova-U1.6-8B-MoT y, según la model card, está pensado para ejecutarse con el runtime `sensenova-u1-swift` (rutas de fusión al cargar y `--convert`). También existen artefactos MLX precompilados con los LoRA ya fusionados en 8 y 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base SenseNova-U1.6-8B-MoT |
| Parametros totales | no disponible (el adaptador contiene 882 tensores; el modelo base tiene 8B según su nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repo; existen artefactos MLX precompilados en 8 bits y 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`SenseNova-U1.6-8B-MoT-LoRA-8step-v1.0.safetensors`, `SenseNova-U1.6-8B-MoT-LoRA-4step-v1.0.safetensors`) |

## Arquitectura y entrenamiento

El repositorio contiene dos adaptadores LoRA de destilación, uno para 8 pasos y otro para 4 pasos, ambos de rango 128 y alpha 8, aplicados exclusivamente al flujo de generación del modelo base. Cada adaptador consta de 882 tensores. La model card indica que deben ejecutarse con cfg 1 y con el número de pasos correspondiente (8 pasos para el adaptador de 8 pasos, 4 pasos para el de 4 pasos). No se detalla en la información disponible la arquitectura interna del modelo base ni la composición del dataset de destilación.

La model card del espejo no describe el proceso de entrenamiento más allá de la naturaleza destilada de los adaptadores. Los hashes SHA-256 de ambos ficheros y el commit upstream (`3f955cc`) están documentados para verificación de integridad. No se dispone de información sobre RLHF, DPO ni innovaciones técnicas adicionales del modelo base en esta fuente.

## Capacidades

- Aceleración de inferencia mediante destilación: reduce el número de pasos de muestreo a 8 o 4 con cfg 1.
- Compatible con el runtime `sensenova-u1-swift` (fusión al cargar y ruta `--convert`).
- Disponible en artefactos MLX precompilados (8step-8bit, 8step-4bit, 4step-8bit, 4step-4bit) para entornos Apple Silicon.
- Las capacidades funcionales (texto, código, razonamiento, tool calling, multilingüismo, etc.) dependen del modelo base SenseNova-U1.6-8B-MoT y no se detallan en esta model card.

## Casos de uso

- Inferencia de baja latencia en producción: usar el adaptador de 4 pasos para reducir el coste computacional por generación en pipelines donde la latencia es crítica.
- Despliegue en Apple Silicon: emplear los artefactos MLX precompilados (4step-4bit o 8step-8bit) para ejecutar el modelo base con los LoRA ya fusionados en equipos con memoria unificada.
- Balance calidad/latencia: seleccionar el adaptador de 8 pasos cuando se requiera mayor fidelidad que el de 4 pasos pero manteniendo una aceleración respecto al muestreo completo.
- Reproducibilidad y auditoría de cadena de suministro: verificar los hashes SHA-256 y el commit upstream antes de integrar los adaptadores en un pipeline de CI/CD.
- Integración en el runtime `sensenova-u1-swift`: cargar los adaptadores con la ruta de fusión al cargar para prototipado rápido sin reentrenamiento.
- Espejo de respaldo: mantener una copia independiente de los adaptadores oficiales para evitar dependencias de un único punto de fallo en la infraestructura de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 1,6 GB en total (ambos ficheros safetensors); requiere el modelo base SenseNova-U1.6-8B-MoT para funcionar.
- VRAM estimada para inferencia: no disponible en la información proporcionada (depende del modelo base y de la cuantización).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible para CUDA; existen artefactos MLX orientados a Apple Silicon (8step-8bit, 8step-4bit, 4step-8bit, 4step-4bit).
- Opciones de despliegue: runtime `sensenova-u1-swift` (fusión al cargar y `--convert`); artefactos MLX precompilados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.6-8B-MoT-LoRAs (este repo) | adaptador sobre base 8B | no disponible | LoRA de destilación | Apache-2.0 | Hugging Face |
| SenseNova-U1.6-8B-MoT (base) | 8B | no disponible | modelo base | no disponible | Hugging Face |
| SenseNova-U1.6-8B-MoT-LoRAs (upstream, sensenova) | adaptador sobre base 8B | no disponible | LoRA de destilación | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base SenseNova-U1.6-8B-MoT y no funciona de forma aislada.
- Los adaptadores están diseñados para ejecutarse con un número de pasos concreto (8 o 4) y cfg 1; usarlos con otros valores puede degradar la calidad.
- Solo se aplican al flujo de generación, no a otros componentes del modelo base.
- No se incluyen los ficheros en formato ComfyUI en este espejo.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma del modelo base en esta fuente.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base por separado.
- Repositorio espejo mantenido por un tercero (`xocialize`), no por el autor original; la responsabilidad de actualización recae en el mantenedor del espejo.

## Enlaces

- Repositorio espejo: https://huggingface.co/xocialize/SenseNova-U1.6-8B-MoT-LoRAs
- Repositorio upstream: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT-LoRAs
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- Commit upstream: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT-LoRAs/commit/3f955cc2e3ed9077f38844ae3b9ec5fedda5d660
- Runtime: https://github.com/xocialize/sensenova-u1-swift
- MLX 8step-8bit: https://huggingface.co/mlx-community/SenseNova-U1.6-8B-MoT-8step-8bit
- MLX 8step-4bit: https://huggingface.co/mlx-community/SenseNova-U1.6-8B-MoT-8step-4bit
- MLX 4step-8bit: https://huggingface.co/mlx-community/SenseNova-U1.6-8B-MoT-4step-8bit
- MLX 4step-4bit: https://huggingface.co/mlx-community/SenseNova-U1.6-8B-MoT-4step-4bit
