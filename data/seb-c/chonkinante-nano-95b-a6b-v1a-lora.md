# seb-c/Chonkinante-Nano-95B-A6B-v1a-lora

## Resumen

Chonkinante-Nano-95B-A6B-v1a-lora es un adaptador LoRA extraído de un GGUF y publicado por el usuario seb-c. No es un modelo completo, sino un conjunto de pesos de adaptación (rank 128, alpha 128) que se aplica en tiempo de inferencia sobre el modelo base `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`. Se ha generado con la herramienta ExLORA a partir del GGUF original de `BeaverAI/Chonkinante-Nano-95B-A6B-v1a-GGUF` (`Chonkinante-Nano-95B-A6B-v1a-MXFP4-BF16.gguf`) y es compatible tanto con `llama.cpp` como con el cargador de LoRA en formato GGUF de Basalt.

El adaptador captura el 95,8 % de la energía diferencial media a lo largo de 224 capas lineales, lo que permite reproducir el ajuste del modelo de origen sin redistribuir el modelo base completo. Su utilidad práctica radica en que reduce el coste de almacenamiento y distribución (el repositorio ocupa 0,7 GB) y permite modular la intensidad del ajuste en tiempo de ejecución mediante escalado (`--lora-scaled`). El nombre sugiere un modelo de arquitectura MoE de unos 95B de parámetros totales y unos 6B activos, si bien el dato no está verificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base GGUF de arquitectura no especificada (el nombre sugiere MoE con ~95B totales y ~6B activos, dato no verificado) |
| Parametros totales | No disponible (adaptador LoRA; rank 128, alpha 128) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en `bf16` y `q8_0`; modelo base en cuantizaciones GGUF (`Q4_K_M` como ejemplo en la model card) y MXFP4-BF16 en el origen |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (`Chonkinante-Nano-95B-A6B-v1a-r128-bf16.gguf`, `Chonkinante-Nano-95B-A6B-v1a-r128-q8_0.gguf`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 128 (alpha 128) extraído mediante ExLORA a partir de la diferencia entre el GGUF ajustado `Chonkinante-Nano-95B-A6B-v1a-MXFP4-BF16.gguf` y el modelo base `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`. La extracción aplica descomposición SVD sobre las diferencias de pesos en 224 capas lineales, capturando el 95,8 % de la energía diferencial media. El resultado se serializa como GGUF para permitir su carga dinámica con los loaders de LoRA de `llama.cpp` y Basalt.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, el proceso de alineación (RLHF/DPO) ni innovaciones en la arquitectura del modelo base. El único dato técnico verificable es la descomposición LoRA y su compatibilidad con los motores mencionados. Existe además un adaptador relacionado en `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` que sirve como base alternativo; la model card no aclara la relación exacta entre ambos modelos base.

## Capacidades

- Aplicación de un ajuste fino sobre el modelo base en tiempo de inferencia, sin necesidad de fusionar los pesos.
- Modulación de la intensidad del adaptador mediante el parámetro de escala (`--lora-scaled`), por ejemplo `:0.8`.
- Compatible con `llama.cpp` (servidor `llama-server` con `--lora`) y con Basalt.
- Dos variantes de precisión del adaptador: `bf16` (recomendada para Basalt y precisión completa) y `q8_0` (menor tamaño para `llama.cpp`).
- Las capacidades de generación, razonamiento, código, tool calling, agentes o multilingüismo dependen íntegramente del modelo base y no se detallan en la información disponible.

## Casos de uso

- Evaluación de ajustes finos sin fusionar pesos: cargar el modelo base y aplicar el adaptador con `--lora` permite comparar el comportamiento del modelo base y del ajustado en la misma máquina sin duplicar almacenamiento.
- Distribución de ajustes en entornos con ancho de banda limitado: al ocupar el repositorio 0,7 GB frente al tamaño del modelo base completo, se puede distribuir el adaptador como parche.
- Experimentación con escalado del ajuste: usar `--lora-scaled` con valores como 0.5, 0.8 o 1.0 para analizar cómo varía la salida en función de la intensidad del adaptador.
- Integración en pipelines de `llama.cpp` existentes: los usuarios que ya sirven `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` con `llama-server` pueden añadir el adaptador sin cambiar de motor.
- Investigación sobre extracción LoRA desde GGUF: el adaptador sirve como caso de estudio de ExLORA con una métrica publicada (95,8 % de energía diferencial en 224 capas) para reproducir o comparar métodos de extracción.
- Despliegue en Basalt con precisión completa: la variante `bf16` está pensada para el cargador de LoRA de Basalt cuando se prioriza fidelidad sobre tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,7 GB en el repositorio; la VRAM de inferencia viene determinada por el modelo base `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` y su cuantización, dato no disponible en la información proporcionada.
- La model card ejemplifica el uso con una cuantización `Q4_K_M` del modelo base, pero no indica requisitos de memoria ni GPU concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `llama.cpp` (`llama-server -m .gguf --lora <adapter>.gguf`) y Basalt. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| seb-c/Chonkinante-Nano-95B-A6B-v1a-lora | Adaptador LoRA GGUF | Rank 128, alpha 128 | No disponible | No disponible | Extraído con ExLORA; 0,7 GB |
| BeaverAI/Chonkinante-Nano-95B-A6B-v1a-GGUF | Modelo ajustado en GGUF | No disponible | No disponible | No disponible | Repositorio de origen del adaptador |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | Modelo base en GGUF | No disponible | No disponible | No disponible | Base sobre la que se aplica el LoRA |

No se dispone de datos de rendimiento ni de licencia para ninguno de los tres, por lo que la comparativa se limita a su rol en la cadena de adaptación.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar el modelo base `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` para funcionar.
- La licencia no está especificada; no se puede asumir uso comercial sin verificar la licencia del modelo base y del repositorio de origen.
- Los idiomas soportados no están declarados.
- La model card menciona dos modelos base (`unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF` y `BeaverAI/Chonkinante-Nano-95B-A6B-v1a-GGUF`) sin aclarar cuál es el base efectivo para la inferencia; conviene verificar la compatibilidad antes de desplegar.
- El adaptador captura el 95,8 % de la energía diferencial, por lo que existe una pérdida residual frente al modelo ajustado original que puede afectar a tareas sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación.
- No hay benchmarks publicados que permitan estimar la calidad de la salida.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible, dependen del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seb-c/Chonkinante-Nano-95B-A6B-v1a-lora
- Modelo base (unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Repositorio de origen (BeaverAI): https://huggingface.co/BeaverAI/Chonkinante-Nano-95B-A6B-v1a-GGUF
