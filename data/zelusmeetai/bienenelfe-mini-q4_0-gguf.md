# zelusmeetai/Bienenelfe-Mini-Q4_0-GGUF

## Resumen

Bienenelfe-Mini-Q4_0-GGUF es una cuantización pura en Q4_0 del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario zelusmeetai en Hugging Face. El objetivo de esta versión es ofrecer un GGUF en el que todos los pesos por bloque mantienen el formato Q4_0, requisito del backend Qualcomm Hexagon (NPU) de llama.cpp y de pruebas de autodiagnóstico en GPU, ya que los GGUF publicados originalmente mezclan otros tipos de cuantización.

El modelo base cuenta con aproximadamente 11.924.513.024 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de ~12B. El archivo GGUF ocupa 6.780.843.360 bytes (unos 6,8 GB), coherente con una cuantización de 4 bits. Está pensado para inferencia en dispositivo (on-device) mediante llama.cpp, con licencia Apache-2.0 heredada del modelo original.

Su relevancia actual radica en que permite ejecutar un modelo de ~12B en hardware con NPU Qualcomm o GPUs de gama media con requisitos de memoria reducidos, manteniendo una cuantización homogénea que evita problemas de compatibilidad con backends que exigen bloques Q4_0 puros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Aleph-Alpha/Bienenelfe-Mini; no se detalla en la información proporcionada) |
| Parámetros totales | 11.924.513.024 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 (cuantización pura, todos los bloques en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Bienenelfe-Mini-Q4_0.gguf`, 6.780.843.360 bytes) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Aleph-Alpha/Bienenelfe-Mini en la información proporcionada. Los metadatos del Hub indican un total de 11.924.513.024 parámetros, sin especificar si se trata de un transformer denso, MoE u otra variante, ni datos sobre tokens de entrenamiento, composición del dataset o técnicas de alineación (RLHF/DPO).

La información disponible se centra en el proceso de cuantización: esta versión se generó a partir de `Bienenelfe-Mini-Q6_K.gguf` del repositorio Aleph-Alpha/Bienenelfe-Mini-GGUF (commit `f6781ff8130aed18b546452ba1e925618be47099`), usando `llama-quantize` de llama.cpp release b13368 con el comando `llama-quantize --allow-requantize --pure Bienenelfe-Mini-Q6_K.gguf Bienenelfe-Mini-Q4_0.gguf Q4_0`. La opción `--pure` garantiza que todos los bloques de pesos queden en Q4_0, lo que habilita el backend Qualcomm Hexagon (NPU) de llama.cpp y las pruebas de autodiagnóstico en GPU.

## Capacidades

- Generación de texto conversacional (el tag `conversational` aparece en los metadatos del repositorio).
- Inferencia en dispositivo (on-device) mediante llama.cpp, con compatibilidad con el backend Qualcomm Hexagon (NPU).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Uso de matriz de importancia (tag `imatrix`) en el proceso de cuantización.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en dispositivos con NPU Qualcomm Hexagon: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que este GGUF permite desplegar el modelo en portátiles o dispositivos con NPU Snapdragon usando llama.cpp sin mezclar tipos de bloque.
- Pruebas de autodiagnóstico en GPU: el autor indica que la cuantización pura Q4_0 se usa en su prueba de autodiagnóstico en GPU, por lo que sirve para validar el correcto funcionamiento de kernels de inferencia en GPU.
- Despliegue en equipos con memoria limitada: con un archivo de 6,8 GB, el modelo puede cargarse en GPUs de consumo con 8 GB de VRAM o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) mediante llama.cpp.
- Asistentes conversacionales locales: el tag `conversational` sugiere uso en chat multi-turno ejecutado íntegramente en el dispositivo, sin depender de la nube.
- Integración en pipelines con endpoints compatibles: el tag `endpoints_compatible` indica que puede servirse a través de servidores compatibles con la API de endpoints, útil para prototipos de servicios de inferencia locales.
- Evaluación comparativa de cuantizaciones: al proceder de un Q6_K requantizado a Q4_0 puro, permite comparar la degradación de calidad frente al Q6_K original en tareas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,8 GB solo para los pesos en Q4_0; con overhead de contexto y KV cache, se recomienda al menos 8 GB de VRAM para contextos moderados.
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, encaja en GPUs de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, en modelos con 8 GB de VRAM o superior, siempre que el contexto no sea muy largo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), backend Qualcomm Hexagon (NPU), y cualquier runtime compatible con GGUF como Ollama o servidores compatibles con endpoints; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini-Q4_0-GGUF (esta ficha) | 11.924.513.024 | no disponible | Q4_0 puro (GGUF) | Apache-2.0 | Hugging Face (zelusmeetai) |
| Aleph-Alpha/Bienenelfe-Mini | no disponible | no disponible | pesos originales | Apache-2.0 (heredada) | Hugging Face (Aleph-Alpha) |
| Aleph-Alpha/Bienenelfe-Mini-GGUF (Q6_K) | 11.924.513.024 (según base) | no disponible | Q6_K y mixtas | Apache-2.0 | Hugging Face (Aleph-Alpha) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_0 introduce pérdida de precisión frente al modelo original y al Q6_K del que procede; no se han publicado evaluaciones de la degradación de calidad.
- El proceso es una recuantización (Q6_K a Q4_0 con `--allow-requantize`), lo que puede acumular pérdidas adicionales respecto a una cuantización directa desde los pesos originales.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo base Aleph-Alpha/Bienenelfe-Mini antes de producción.
- El repositorio tiene un número muy bajo de descargas (61) y ningún like, por lo que no hay evidencia comunitaria de validación en producción.
- El backend Qualcomm Hexagon (NPU) de llama.cpp puede tener limitaciones específicas de versión; el archivo se generó con llama.cpp release b13368.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Bienenelfe-Mini-Q4_0-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- GGUF del modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
