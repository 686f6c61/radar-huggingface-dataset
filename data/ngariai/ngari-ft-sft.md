# NGARiAI/ngari-ft-sft

## Resumen

NGARi ngari-ft-sft es un conjunto de tres adaptadores LoRA de ajuste supervisado (SFT) publicados por NGARiAI sobre el modelo base Qwen2.5-1.5B-Instruct. Cada adaptador ocupa aproximadamente 37 MB (0,04 GB) y se distribuye en formato GGUF bajo las etiquetas `ngari-ft-sft:v1`, `:v2` y `:v3`. El modelo se enmarca en la iniciativa Open Source Saturday, un programa de publicación de linaje de modelos que documenta las etapas intermedias de un pipeline de destilación.

El problema que aborda es la trazabilidad: en lugar de publicar únicamente el modelo final destilado, NGARiAI expone los experimentos de SFT previos a la destilación para que el linaje refleje el punto de partida real. No se trata de un modelo de chat ni de un modelo de herramientas, sino de adaptadores que requieren la descarga separada del modelo base Qwen2.5-1.5B-Instruct.

La relevancia de esta ficha es limitada en términos de rendimiento: el autor declara explícitamente que ninguno de los tres adaptadores cuenta con registro de evaluación. Su valor es documental y de reproducibilidad, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre Qwen2.5-1.5B-Instruct (transformer decoder-only) |
| Parametros totales | 18.464.768 (dato del repositorio en safetensors); cada adaptador GGUF pesa aproximadamente 37 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF (adaptadores en formato GGUF); no se detallan niveles de cuantizacion |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptadores); el modelo base se distribuye por separado en sus propios formatos |

## Arquitectura y entrenamiento

Los tres artefactos son capas LoRA de ajuste supervisado sobre el mismo modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. Cada adaptador se publica como un fichero GGUF independiente (`sft-v1-adapter.gguf`, `sft-v2-adapter.gguf`, `sft-v3-adapter.gguf`) con hashes sha256 documentados en la model card. El autor indica que estos adaptadores constituyen la etapa pre-destilación del linaje.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card remite a los datos de entrenamiento publicados en `NGARiAI/ngari-datasets` y a la receta en el directorio `training/` del mismo repositorio. No se documenta ninguna innovación técnica destacable más allá del propio enfoque de publicación de linaje.

## Capacidades

- Generación de texto condicionada al modelo base Qwen2.5-1.5B-Instruct.
- Ajuste supervisado (SFT) sobre el base; no se documentan capacidades adicionales específicas de los adaptadores.
- Soporte de tool calling: no disponible; la model card indica explícitamente que no es un modelo de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reproducción de linaje de destilación: descargar los tres adaptadores junto con el base para reconstruir la secuencia de experimentos SFT previos a la destilación y verificar hashes.
- Auditoría de experimentos SFT: comparar los tres adaptadores (v1, v2, v3) sobre el mismo base para estudiar diferencias de comportamiento entre iteraciones, aun sin métricas publicadas.
- Investigación sobre adaptadores LoRA en GGUF: usar los ficheros como ejemplo de empaquetado de capas LoRA en formato GGUF para pipelines de llama.cpp u Ollama.
- Docencia y formación: ilustrar el concepto de linaje de modelos y publicación de checkpoints intermedios con un caso real y licencia permisiva.
- Punto de partida para fine-tuning propio: partir del base Qwen2.5-1.5B-Instruct y de la receta publicada en `training/` para reproducir o extender el SFT con datos propios.
- Validación de infraestructura de despliegue: probar la carga de adaptadores GGUF en entornos de inferencia local antes de integrar modelos finales del mismo linaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no existe registro de evaluación para ninguno de los tres adaptadores y que no se toman prestadas cifras de otras versiones.

## Requisitos de hardware

- VRAM estimada: no disponible para los adaptadores de forma aislada; el modelo base Qwen2.5-1.5B-Instruct requiere aproximadamente 3-4 GB en FP16 y menos de 2 GB en cuantizaciones de 4 bits, aunque estos valores no se confirman en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probable dado el tamaño del base (1.500 millones de parámetros), pero no confirmado en la documentación.
- Opciones de despliegue: el formato GGUF y la etiqueta `ollama` sugieren compatibilidad con llama.cpp y Ollama; no se detallan otras opciones como vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NGARi ngari-ft-sft | Adaptadores LoRA sobre base de 1.5B | no disponible | Apache-2.0 | Hugging Face (GGUF) | Sin registro de evaluación |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible en esta ficha | Apache-2.0 | Hugging Face | Modelo base, con evaluación publicada por Qwen |
| Alternativas de 1.5B de la familia Qwen2.5 | 1.5B | no disponible | Apache-2.0 | Hugging Face | no disponible comparativa detallada en la información proporcionada |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada; la model card rechaza explícitamente presentar comparaciones de capacidad con modelos mayores.

## Limitaciones y advertencias

- Ausencia total de evaluación: ninguno de los tres adaptadores tiene registro de evaluación; no deben usarse en producción sin una validación propia.
- No es un modelo de chat ni de herramientas: la model card lo declara explícitamente.
- Requiere descarga separada del modelo base Qwen2.5-1.5B-Instruct; los adaptadores no son autónomos.
- Idioma limitado al inglés; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: inherente al modelo base y no cuantificado para estos adaptadores.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no garantiza idoneidad; la responsabilidad de validación recae en el usuario.
- Longitud de contexto no especificada en la ficha; debe consultarse la del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGARiAI/ngari-ft-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/NGARiAI/ngari-datasets
- Colección Open Source Saturday: https://huggingface.co/collections/NGARiAI/open-source-saturday-6b0a5e2732568212b40439a4
- Programa y reglas: https://ngari.ai/open-source-saturday
