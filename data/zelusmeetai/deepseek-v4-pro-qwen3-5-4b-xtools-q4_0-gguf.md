# zelusmeetai/DeepSeek-V4-Pro-Qwen3.5-4B-xtools-Q4_0-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-xtools-Q4_0-GGUF es una cuantizacion pura en Q4_0, en formato GGUF, del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, publicada por el usuario zelusmeetai. El modelo base combina en su nombre referencias a DeepSeek-V4-Pro y a Qwen3.5-4B, con aproximadamente 4.326 millones de parametros segun los metadatos del Hub, y se distribuye bajo licencia Apache 2.0.

La particularidad de esta publicacion es que todos los pesos por bloque se mantienen en Q4_0, sin mezclar otros tipos de cuantizacion. El autor justifica esta decision por la necesidad del backend Qualcomm Hexagon (NPU) de llama.cpp y de sus propias pruebas de GPU, que requieren bloques Q4_0 homogeneos. El resultado es un unico archivo GGUF de 2,45 GB, pensado para inferencia en dispositivo (on-device) con llama.cpp.

Su relevancia actual es practica: ofrece una variante de cuantizacion uniforme para despliegues en hardware con requisitos estrictos de formato, algo que las cuantizaciones mixtas habituales no garantizan. La ficha se limita a los datos disponibles en la informacion proporcionada; muchos detalles del modelo base no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, inferido del formato GGUF y del pipeline conversacional; no confirmado en la informacion) |
| Parametros totales | 4.326.350.848 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los pesos por bloque en Q4_0) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 2.447.902.944 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones), ni sobre el proceso de entrenamiento, el numero de tokens, la composicion del dataset o el uso de tecnicas como RLHF o DPO. La model card de esta publicacion no describe el modelo original, sino unicamente el procedimiento de cuantizacion.

El proceso de cuantizacion si esta documentado: se parte del archivo `DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.f16.gguf` publicado por mradermacher (commit `8b9d295420a253e789ab41c3f6099d06a0a492be`, SHA-256 `c32eea4818de2cbd4e666f22d5e01058091ed1c6b73799149a8f765d0a9bb44b`) y se ejecuta `llama-quantize` de llama.cpp release b13368 con los flags `--allow-requantize --pure` y tipo `Q4_0`. El flag `--pure` fuerza que todos los tensores por bloque se cuantizen a Q4_0, evitando la mezcla de tipos que suele aparecer en las cuantizaciones habituales. El archivo resultante tiene SHA-256 `90e300af2a4fde1ac93c3b6e6c54721e100dfe6f460feca4121b4312af072037`.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el pipeline de la libreria GGUF indican uso para dialogos multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con servidores de inferencia compatibles con la API de llama.cpp.
- Inferencia on-device: el tag `on-device` y el formato Q4_0 puro estan orientados a ejecucion local en hardware con backend Qualcomm Hexagon (NPU) y GPU.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia en dispositivo con NPU Qualcomm: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que este archivo permite ejecutar el modelo en dispositivos con esa NPU sin necesidad de reconvertir pesos.
- Pruebas de GPU con requisitos de formato: el autor indica que sus pruebas de GPU exigen bloques Q4_0 homogeneos; este GGUF sirve como artefacto de referencia para validar pipelines de inferencia.
- Chat conversacional local con llama.cpp: con 2,45 GB de pesos y ~4,3B de parametros, el modelo cabe en memoria de equipos de consumo y puede servir como asistente conversacional offline.
- Prototipado rapido de aplicaciones: al ser un unico archivo GGUF y estar marcado como `endpoints_compatible`, se puede desplegar detras de un servidor de llama.cpp para pruebas de integracion.
- Evaluacion de cuantizaciones: permite comparar la calidad de una cuantizacion Q4_0 pura frente a cuantizaciones mixtas del mismo modelo base.
- Uso en entornos con memoria limitada: la reduccion a Q4_0 (2,45 GB frente al f16 de origen) facilita ejecutar el modelo en portatiles y dispositivos embebidos.
- Base para ajustes o derivados: al estar bajo Apache 2.0, se puede reutilizar como punto de partida para cuantizaciones adicionales o despliegues comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para los pesos Q4_0 (2,45 GB) mas la cache KV y overhead; la cifra exacta depende del contexto y no esta documentada.
- GPU recomendadas: no disponible en la informacion; el formato Q4_0 puro esta orientado a backend Qualcomm Hexagon (NPU) y a pruebas de GPU del autor.
- Cabe en GPU de consumo: si, por tamano (2,45 GB de pesos) es compatible con GPUs de consumo con 4 GB o mas de VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (release b13368 o posterior, usado para la cuantizacion), servidores compatibles con endpoints de llama.cpp; Ollama, vLLM y TGI no estan confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/DeepSeek-V4-Pro-Qwen3.5-4B-xtools-Q4_0-GGUF | ~4,33B | no disponible | GGUF Q4_0 puro | Apache 2.0 | Cuantizacion uniforme Q4_0 |
| mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | ~4,33B | no disponible | GGUF (f16 y otras) | Apache 2.0 (heredada) | Fuente de la cuantizacion; mezcla de tipos |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic | ~4,33B | no disponible | no disponible | Apache 2.0 | Modelo base original |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El nombre del modelo base incluye "UNCENSORED-heretic", lo que sugiere un ajuste orientado a reducir filtros de seguridad; no se documenta el alcance de esa modificacion ni sus implicaciones.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser una cuantizacion Q4_0 de un modelo de ~4,3B, es esperable cierta perdida de calidad frente al f16, aunque no hay mediciones publicadas.
- Longitud de contexto e idiomas soportados no documentados, lo que impide garantizar comportamiento en contextos largos o en castellano.
- La cuantizacion Q4_0 pura puede degradar mas la calidad que esquemas mixtos (por ejemplo, Q4_K_M) en algunas capas, a cambio de compatibilidad con backends que exigen formato uniforme.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia; el archivo `LICENSE` incluido es el texto canonico de Apache 2.0.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- El modelo fue creado y actualizado el 2026-12-18; no hay historial de versiones ni mantenimiento documentado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/zelusmeetai/DeepSeek-V4-Pro-Qwen3.5-4B-xtools-Q4_0-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- GGUF de origen (mradermacher): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- llama.cpp (herramienta de cuantizacion, release b13368): no se proporciona URL en la informacion disponible
- Texto canonico de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
