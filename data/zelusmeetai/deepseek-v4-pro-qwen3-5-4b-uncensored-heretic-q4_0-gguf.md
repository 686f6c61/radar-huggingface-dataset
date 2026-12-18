# zelusmeetai/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-Q4_0-GGUF

## Resumen
DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-Q4_0-GGUF es una cuantizacion pura en Q4_0, en formato GGUF, del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, publicada por el usuario zelusmeetai en Hugging Face. El modelo base combina en su nombre referencias a DeepSeek-V4-Pro y Qwen3.5 con un tamano de 4B parametros, y ha sido modificado para eliminar restricciones de contenido ("uncensored" / "heretic"), segun indica la nomenclatura del propio modelo base.

El motivo principal de esta publicacion es tecnico: el backend Qualcomm Hexagon (NPU) de llama.cpp y ciertas pruebas de autoverificacion en GPU requieren pesos por bloques exclusivamente en Q4_0, mientras que las GGUF publicadas previamente mezclan varios tipos de cuantizacion. Esta version mantiene todos los bloques en Q4_0 para garantizar compatibilidad con esos entornos.

Por su tamano (4.326.350.848 parametros y un archivo de 2,4 GB), esta pensado para inferencia on-device y en GPUs de consumo, con licencia Apache 2.0. La ficha se basa unicamente en la informacion disponible en el Hub y en la model card; muchos datos tecnicos del modelo base no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere familia Qwen3.5 / DeepSeek, no confirmado) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los bloques en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo unico de 2.447.902.944 bytes) |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre del modelo base (DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic) sugiere una arquitectura transformer de tipo decoder-only de aproximadamente 4B parametros, pero no se confirma ni el numero de capas, ni la dimension de atencion, ni si emplea tecnicas como attention lineal, GQA o decodificacion especulativa.

El proceso de creacion de esta cuantizacion esta documentado: se parte del archivo `DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.f16.gguf` de mradermacher (commit `8b9d295420a253e789ab41c3f6099d06a0a492be`) y se aplica `llama-quantize --allow-requantize --pure ... Q4_0` de llama.cpp release b13368. No hay informacion sobre datos de entrenamiento, tokens procesados ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional (la etiqueta `conversational` aparece en el Hub).
- Inferencia on-device y en entornos con backend llama.cpp, incluido el backend Qualcomm Hexagon (NPU).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- El nombre del modelo base indica que ha sido modificado para reducir restricciones de contenido ("uncensored", "heretic"); no se detallan las capacidades especificas resultantes.
- No hay informacion publicada sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso
- Despliegue en dispositivos con NPU Qualcomm Hexagon: el formato Q4_0 puro permite ejecutar el modelo en el backend Hexagon de llama.cpp, donde las GGUF con tipos mixtos no son compatibles.
- Inferencia en GPU de consumo: con 2,4 GB de pesos en Q4_0, el modelo cabe en GPUs con 4-8 GB de VRAM, lo que facilita prototipos locales y aplicaciones de escritorio.
- Autoverificacion de cuantizaciones: util como referencia para pruebas de self-test de GPU que requieren bloques Q4_0 homogeneos.
- Aplicaciones conversacionales offline: la etiqueta `conversational` y el tamano reducido permiten chatbots locales sin conexion en portatiles o moviles.
- Experimentacion con modelos "uncensored": para investigadores que quieran evaluar el comportamiento de variantes sin filtros de contenido en un tamano manejable.
- Integracion en pipelines llama.cpp: uso como modelo base en herramientas que esperan GGUF Q4_0 puro (por ejemplo, flujos de cuantizacion o benchmarking).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q4_0, considerando el archivo de 2,4 GB mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo cabe en RTX 3050, RTX 4060, RTX 4090, A100 y H100, aunque estas dos ultimas estan sobredimensionadas para un modelo de 4B.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (incluido backend Qualcomm Hexagon), Ollama, y cualquier runtime compatible con GGUF; no se confirma soporte de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Q4_0 GGUF) | 4,33B | no disponible | Q4_0 puro | apache-2.0 | Hugging Face (0 descargas) |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | no disponible | no disponible | GGUF (f16 y mixtas) | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias
- El modelo base ha sido modificado para eliminar restricciones de contenido ("uncensored", "heretic"); puede generar contenido sensible, ofensivo o inapropiado sin filtros, lo que supone un riesgo en produccion.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que dificulta su evaluacion para casos de uso concretos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene verificar la licencia del modelo original.
- Las etiquetas del Hub indican 0 descargas y 0 likes, por lo que no hay evidencia de uso o validacion por la comunidad.
- El nombre del modelo mezcla referencias a DeepSeek-V4-Pro y Qwen3.5; no se confirma la arquitectura real ni la procedencia de los pesos.
- El formato Q4_0 puro puede degradar la calidad respecto a cuantizaciones mixtas o de mayor precision (Q5, Q6, Q8); no se han publicado evaluaciones de perplexidad.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/zelusmeetai/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-Q4_0-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- GGUF de origen (mradermacher): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
