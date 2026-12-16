# Panga-Azazia/Wuro-Zamu-mc26-GGUF

## Resumen

Wuro-Zamu-mc26-GGUF es un modelo multimodal (vision-language, con soporte de audio segun la arquitectura de referencia `lfm3_audio`) de aproximadamente 1.728 millones de parametros, publicado por el usuario Panga-Azazia en formato GGUF para su uso con llama.cpp. El repositorio contiene dos ficheros: un cuantizado Q4_K_M del modelo principal y un proyector multimodal en F16 para el pipeline `llama-mtmd-cli`. Segun la model card, el modelo fue afinado y convertido a GGUF con Unsloth.

El modelo deriva de la familia LFM3-Audio de 2B (la nomenclatura de los ficheros es `LFM3-Audio-2B`), lo que lo situa en la categoria de modelos pequenos multimodal orientados a inferencia local en hardware de consumo. Su relevancia practica radica en que permite ejecutar un modelo de vision y audio en CPU o GPU de gama media mediante llama.cpp, sin necesidad de servidores de inferencia dedicados.

La informacion publicada es muy escasa: no se documentan datos de entrenamiento, licencia, idiomas ni resultados de benchmarks, por lo que esta ficha se limita a los datos disponibles en los metadatos del Hub y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `lfm3_audio`; vision-language-model) |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal) y F16 (proyector multimodal `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna. Los metadatos y la model card indican que se trata de un modelo vision-language con soporte de audio (etiqueta `lfm3_audio`, ficheros `LFM3-Audio-2B`), compatible con el pipeline multimodal de llama.cpp, que requiere un fichero proyector separado (`LFM3-Audio-2B.F16-mmproj.gguf`) junto al modelo cuantizado. El tamano de pesos completo (1,73 B parametros) es coherente con un modelo de la clase 2B.

Respecto al entrenamiento, la unica informacion disponible es que el modelo fue afinado y convertido a GGUF mediante Unsloth, con un entrenamiento indicado como "2x faster" gracias a esa herramienta. No se publican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion (etiqueta `conversational`).
- Procesamiento multimodal de vision, segun la etiqueta `vision-language-model` y el pipeline `llama-mtmd-cli`.
- Soporte de audio, inferido de la etiqueta `lfm3_audio` y del nombre de los ficheros (`LFM3-Audio-2B`); no se documentan las tareas concretas de audio soportadas.
- Compatibilidad con llama.cpp y llama-cpp, incluyendo el flag `--jinja` para plantillas de chat.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local multimodal en portatil o estacion de trabajo: con una cuantizacion Q4_K_M de ~1,7 B parametros, el modelo puede ejecutarse en CPU o en una GPU de consumo mediante `llama-cli` o `llama-mtmd-cli`, lo que lo hace adecuado para prototipos de descripcion de imagenes o audio sin infraestructura en la nube.
- Procesamiento de audio en aplicaciones de accesibilidad: la arquitectura LFM3-Audio permite transcribir o resumir contenido de audio en local; el proyector F16 se carga junto al modelo cuantizado con el pipeline multimodal de llama.cpp.
- Clasificacion y descripcion de imagenes en pipelines de datos: para etiquetar lotes de imagenes en entornos sin conexion, donde el coste de una API externa o la privacidad de los datos lo desaconsejan.
- Asistente conversacional ligero embebido: la etiqueta `conversational` y el soporte de `--jinja` permiten integrarlo en aplicaciones de chat con plantillas de conversacion, siempre que el contexto requerido no sea muy grande (longitud de contexto no documentada).
- Pruebas de concepto de modelos vision-language en investigacion: util como baseline pequeno para comparar tecnicas de cuantizacion o de prompting multimodal frente a modelos mayores.
- Despliegue en entornos con restricciones de memoria: el peso del repo (1,7 GB) y la cuantizacion Q4_K_M lo hacen viable en maquinas con 4-8 GB de RAM/VRAM, aunque el rendimiento real no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para el fichero Q4_K_M, mas el proyector F16 (del orden de cientos de MB, no cuantificado). Cifras estimadas a partir del tamano del repo (1,7 GB); no hay datos oficiales.
- GPU recomendadas: no disponible. Por tamano, cabe en cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) y probablemente en GPUs con 4 GB o menos en cuantizacion Q4_K_M.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 4 GB de VRAM o mas, y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli` para texto, `llama-mtmd-cli` para multimodal con el fichero `mmproj`), y herramientas derivadas como Ollama o servidores compatibles con llama.cpp. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wuro-Zamu-mc26-GGUF | ~1,73 B | no disponible | no disponible | GGUF en Hugging Face |
| Qwen2-VL-2B (referencia de la categoria) | ~2 B | no disponible en esta ficha | no disponible | safetensors y GGUF en Hugging Face |
| Gemma 3 4B (referencia multimodal pequena) | ~4 B | no disponible en esta ficha | no disponible | safetensors y GGUF en Hugging Face |

La comparativa es solo orientativa por tamano y categoria (modelos multimodales pequenos). No hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan licencia, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad para produccion.
- Riesgo de alucinacion: inherente a modelos de ~2 B parametros; no hay evaluaciones publicadas que lo cuantifiquen.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los terminos del modelo base LFM3-Audio y del autor del afinado.
- Requiere `custom_code` segun los tags del Hub, lo que implica dependencias de codigo especificas para cargar el modelo fuera de llama.cpp.
- El proyector multimodal solo esta en F16, por lo que la parte multimodal no se beneficia de la cuantizacion Q4_K_M.
- Capacidades de audio y vision declaradas por etiquetas y nombres de fichero, sin documentacion de tareas concretas ni ejemplos verificados.
- Sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026: modelo muy reciente y sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Panga-Azazia/Wuro-Zamu-mc26-GGUF
- Unsloth (herramienta de afinado y conversion): https://github.com/unslothai/unsloth
- llama.cpp (motor de inferencia GGUF): https://github.com/ggml-org/llama.cpp
