# scratchery/Qwen3.6-35B-A3B-MTP-4bit

## Resumen

`scratchery/Qwen3.6-35B-A3B-MTP-4bit` es un repositorio de pesos cuantizados en 4 bits de un modelo borrador (drafter) de Multi-Token Prediction (MTP) extraidos de `Qwen/Qwen3.6-35B-A3B`. No es un modelo de chat ni de generacion de texto autonomo: se carga como modelo borrador junto a un checkpoint objetivo compatible de Qwen3.6 35B-A3B para acelerar la decodificacion especulativa en el runtime `mlx-vlm` sobre Apple Silicon.

El repositorio es un espejo reelaborado de `mlx-community/Qwen3.6-35B-A3B-MTP-4bit` (revision `0295b81421bf4d0fccca9a7c0fcfb1418dda3516`) en el que los shards de safetensors se han reordenado para que los datos de los tensores queden alineados a 16 bytes (cabecera rellenada con espacios finales). Los nombres, dtypes, formas y bytes de cada tensor son identicos, por lo que cualquier lector de safetensors lo carga igual que el original.

Su relevancia es practica: permite aplicar decodificacion especulativa con bloques MTP de tamano 2 sobre el modelo objetivo Qwen3.6 35B-A3B en entornos MLX, reduciendo el numero de pasos de verificacion necesarios por token generado. El repo ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_mtp` (bloque MTP de Multi-Token Prediction, tipo MoE segun tags) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se debe inferir el tamano de pesos a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con config y tokenizer compatibles con MLX); shards alineados a 16 bytes |

## Arquitectura y entrenamiento

El checkpoint corresponde a un bloque de Multi-Token Prediction (MTP) con tamano de bloque 2, disenado como drafter para decodificacion especulativa. En este esquema, el modelo MTP propone tokens candidatos por paso de decodificacion y el modelo objetivo (`Qwen/Qwen3.6-35B-A3B`) verifica esos tokens, aceptando o rechazando las propuestas. Los tags del repositorio indican que el modelo base es de tipo MoE (Mixture of Experts), con arquitectura Qwen3.6 35B-A3B.

Los pesos estan cuantizados con cuantizacion afine de MLX a 4 bits con group size 64, segun se describe en `config.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF o DPO para este componente MTP. Tampoco se documentan innovaciones adicionales mas alla del propio mecanismo MTP y la decodificacion especulativa.

## Capacidades

- Generacion de tokens candidatos como modelo borrador en decodificacion especulativa (bloque MTP de tamano 2).
- Verificacion delegada al modelo objetivo Qwen3.6 35B-A3B, que acepta o rechaza las propuestas.
- Compatibilidad con el modo thinking del modelo objetivo mediante el flag `--enable-thinking` en `mlx-vlm`.
- Soporte multilingue: limitado a ingles segun el campo `language` de la model card.
- No es un modelo autonomo de chat, razonamiento, codigo o vision; no se documenta soporte de tool calling ni de agentes por si mismo.
- Integracion con `mlx-vlm` como runtime especifico para MLX.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: cargar el drafter junto al objetivo Qwen3.6 35B-A3B en `mlx-vlm` para reducir la latencia por token mediante decodificacion especulativa con bloques MTP de tamano 2.
- Servicio de chat interactivo de baja latencia en Mac con chip de la serie M: el modelo objetivo genera la respuesta y este drafter propone tokens candidatos que se verifican en cada paso.
- Evaluacion de pipelines de decodificacion especulativa: usar el repo como componente de referencia para medir tasas de aceptacion de tokens y throughput frente a generacion sin drafter.
- Prototipado de asistentes con modo thinking: combinado con `--enable-thinking`, permite mantener el razonamiento del modelo objetivo mientras el drafter acelera la emision de la respuesta final.
- Despliegue en entornos con memoria unificada limitada: al ocupar 0,5 GB en 4 bits, el drafter anade una huella reducida sobre el checkpoint objetivo.
- Reproduccion de experimentos MLX: al ser un espejo con tensores alineados a 16 bytes, sirve para validar compatibilidad de lectores safetensors y reproducir resultados de `mlx-community/Qwen3.6-35B-A3B-MTP-4bit`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para el drafter: el repo ocupa 0,5 GB en disco; la memoria en tiempo de ejecucion sera del orden de esa cifra mas las estructuras de runtime de MLX, aunque no se proporciona un dato exacto.
- Requiere ademas cargar el modelo objetivo Qwen3.6 35B-A3B, cuyo consumo de memoria no se detalla en la informacion disponible.
- GPU recomendadas: no disponible; el runtime es MLX, orientado a Apple Silicon (memoria unificada de los chips de la serie M).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato y el runtime son especificos de MLX.
- Opciones de despliegue: `mlx-vlm` (comando `mlx_vlm.generate` con `--model` y `--draft-model`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scratchery/Qwen3.6-35B-A3B-MTP-4bit | no disponible | no disponible | Drafter MTP 4-bit (MLX) | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3.6-35B-A3B-MTP-4bit | no disponible | no disponible | Drafter MTP 4-bit (MLX) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | no disponible | no disponible | Modelo objetivo MoE | Apache 2.0 | Hugging Face |

El primer repositorio es un espejo del segundo con los tensores realineados a 16 bytes; el tercero es el modelo objetivo con el que debe emparejarse. No se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- No es un modelo autonomo: no debe usarse para generacion de texto o chat por si solo; requiere un checkpoint objetivo compatible de Qwen3.6 35B-A3B.
- Requiere soporte de runtime para drafters MTP de Qwen en `mlx-vlm`; la generacion estandar mediante APIs genericas de Transformers no funciona con este repositorio.
- El campo `inference: false` en la model card indica que no esta pensado para inferencia independiente.
- Idioma limitado a ingles segun la metadata; el comportamiento multilingue depende del modelo objetivo.
- Al estar cuantizado a 4 bits, puede introducir degradacion en la tasa de aceptacion de tokens frente a un drafter en mayor precision; no se documentan mediciones.
- Riesgo de alucinacion: no aplica de forma directa al ser un drafter, pero los tokens propuestos se verifican contra el modelo objetivo, por lo que la calidad final depende de este.
- Restricciones de licencia: Apache 2.0, con las condiciones de uso del modelo base `Qwen/Qwen3.6-35B-A3B` segun su model card.
- Los shards han sido modificados (cabecera rellenada con espacios) respecto al repo original; aunque los tensores son identicos, conviene validar la carga en el lector safetensors concreto usado en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/scratchery/Qwen3.6-35B-A3B-MTP-4bit
- Repositorio original espejado: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-MTP-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
