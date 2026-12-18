# zelusmeetai/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-Q4_0-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-Q4_0-GGUF es una cuantizacion pura en Q4_0, en formato GGUF, del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, publicada por el usuario zelusmeetai. Se trata de un derivado de un modelo base de aproximadamente 9.197 millones de parametros, orientado a inferencia en dispositivo (on-device) mediante llama.cpp y con soporte declarado para el backend Qualcomm Hexagon (NPU).

El motivo de esta cuantizacion concreta es tecnico: el backend Hexagon de llama.cpp y las pruebas de autodiagnostico en GPU requieren pesos por bloques en Q4_0, y los GGUF publicados anteriormente mezclaban otros tipos de cuantizacion. Esta ficha mantiene todos los bloques de pesos en Q4_0, lo que la hace adecuada para entornos con requisitos estrictos de formato de cuantizacion.

El modelo no presenta descargas ni likes en el momento de la consulta, no declara idiomas soportados y no incluye datos de benchmarks ni de entrenamiento en la informacion disponible. La licencia declarada es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, sin detalle en la informacion proporcionada) |
| Parametros totales | 9.197.093.888 (~9,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (cuantizacion pura, todos los bloques en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero unico de 5.188.065.280 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, uso de MoE o tecnicas hibridas) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion). La model card de esta cuantizacion no describe el modelo original, solo el procedimiento de cuantizacion.

El procedimiento de cuantizacion si esta documentado: se parte del fichero `DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic.f16.gguf` publicado por mradermacher (revision `a713868aa6cd2df2225dee8f77d1b8b07414d742`, SHA-256 `2c0ab130b9c377056e5a4fd3653fce364de2ef9bb6defb6151dfe13b937b1b05`) y se aplica `llama-quantize` de la release b13368 de llama.cpp con los parametros `--allow-requantize --pure` y tipo `Q4_0`. El resultado es un GGUF de 5,19 GB con SHA-256 `8e6d44153d45ecacb73228de4a68ea36c66208783e1c98eaa7a2200676a3e07d`. El sufijo "heretic" y "UNCENSORED" del nombre base sugiere que el modelo original ha sido modificado para reducir rechazos o restricciones de contenido, pero no se detalla el metodo en la informacion disponible.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y la naturaleza del modelo base indican uso en dialogos multi-turno.
- Inferencia en dispositivo: disenado para ejecutarse con llama.cpp en hardware local, incluido el backend Qualcomm Hexagon (NPU).
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse a traves de APIs compatibles con el formato de endpoints de Hugging Face.
- Comportamiento "uncensored": el nombre del modelo base indica una reduccion deliberada de filtros de contenido, sin detalle tecnico disponible.
- Razonamiento, codigo, matematicas, tool calling, agentes, vision, audio y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles y equipos de sobremesa: al ocupar 5,19 GB en Q4_0, el modelo cabe en GPU consumer con 8 GB de VRAM o mas y permite ejecutar un modelo de ~9B sin conexion a la nube mediante llama.cpp.
- Despliegue en dispositivos con NPU Qualcomm Hexagon: la cuantizacion pura Q4_0 es requisito del backend Hexagon de llama.cpp, por lo que este fichero es el adecuado para prototipos en hardware Snapdragon.
- Pruebas de autodiagnostico en GPU: la model card menciona que las pruebas de autodiagnostico en GPU requieren pesos Q4_0 puros, de modo que este GGUF sirve como entrada de referencia para validar pipelines de llama.cpp.
- Chat conversacional offline: el tag `conversational` permite integrarlo en asistentes locales sin dependencia de servicios externos, con la ventaja de privacidad que implica el procesamiento en dispositivo.
- Evaluacion de cuantizacion: util como punto de comparacion frente a GGUF mixtos (Q4_K_M, Q5_K_M, etc.) para medir el impacto de una cuantizacion uniforme Q4_0 en calidad y velocidad.
- Integracion en pipelines de servidores compatibles con endpoints: el tag `endpoints_compatible` facilita exponer el modelo mediante una API HTTP en entornos de desarrollo o pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,2 GB solo para los pesos en Q4_0; con overhead de contexto y buffers de llama.cpp, el consumo real se situa tipicamente entre 6 y 7 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100, H100); en GPUs de 16 GB o mas se puede ampliar la longitud de contexto.
- Cabe en GPU consumer: si, en tarjetas de 8 GB en adelante; en 6 GB puede requerir reducir el contexto o descargar capas a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con la API de llama.cpp y backends con soporte de endpoints; tambien el backend Qualcomm Hexagon (NPU) de llama.cpp, que es el objetivo declarado de esta cuantizacion.
- Latencia y throughput estimados: no disponible; dependen de la GPU, del contexto y del backend, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-Q4_0-GGUF (este) | ~9,2B | no disponible | Q4_0 pura | apache-2.0 | Hugging Face, 0 descargas |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | ~9,2B | no disponible | pesos originales | apache-2.0 | Hugging Face (modelo base) |
| mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF | ~9,2B | no disponible | GGUF mixto (incluye f16) | apache-2.0 | Hugging Face (fuente de la cuantizacion) |

No se dispone de datos de rendimiento ni de contexto para comparar con modelos de otros autores de tamano equivalente (por ejemplo, familias Qwen o Llama de ~8-9B), por lo que la comparativa se limita a los derivados directos del mismo modelo base.

## Limitaciones y advertencias

- Ausencia de datos de entrenamiento y evaluacion: no hay informacion sobre dataset, alineacion ni benchmarks, lo que impide estimar su calidad frente a alternativas.
- Modelo "uncensored": el nombre del modelo base indica una reduccion deliberada de filtros de contenido; en produccion conviene anadir capas de moderacion propias.
- Cuantizacion Q4_0: al ser una cuantizacion de 4 bits uniforme, la perdida de calidad frente a pesos f16 puede ser mayor que en esquemas mixtos como Q4_K_M o Q5_K_M; no se han publicado mediciones de esa degradacion.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la licencia del modelo original.
- Idiomas no declarados: no se especifica que idiomas soporta, por lo que el rendimiento en castellano no esta garantizado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas sin verificarlo en el modelo base.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Fecha de creacion futura en los metadatos (2026-12-18): conviene verificar la integridad del fichero mediante el SHA-256 publicado antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zelusmeetai/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-Q4_0-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- GGUF de origen (mradermacher): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Texto canonico de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
