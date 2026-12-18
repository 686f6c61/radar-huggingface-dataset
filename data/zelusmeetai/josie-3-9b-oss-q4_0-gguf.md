# zelusmeetai/JOSIE-3-9B-OSS-Q4_0-GGUF

## Resumen

JOSIE-3-9B-OSS-Q4_0-GGUF es una cuantización en formato GGUF del modelo base josie-labs/JOSIE-3-9B-OSS, publicada por el usuario zelusmeetai. Se trata de una conversión "pura" a Q4_0, es decir, todos los pesos cuantizables se almacenan en bloques Q4_0 sin mezclar otros tipos de cuantización, algo que el autor justifica por la necesidad del backend Qualcomm Hexagon (NPU) de llama.cpp y de su propio autotest de GPU.

El modelo base tiene 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) y el repositorio ocupa 5,2 GB. La cuantización se generó con `llama-quantize` de la release b13368 de llama.cpp a partir de un Q4_K_M intermedio publicado por prithivMLmods, usando las opciones `--allow-requantize --pure`.

Su relevancia radica en que ofrece una variante homogénea Q4_0 lista para ejecución en dispositivo (on-device) con llama.cpp, orientada a despliegues en NPU Qualcomm y entornos donde se exige un único tipo de bloque de cuantización. La licencia declarada es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 9.197.093.888 (~9,2 B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 (pura, sin mezcla de tipos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `JOSIE-3-9B-OSS-Q4_0.gguf`, 5.188.067.968 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base josie-labs/JOSIE-3-9B-OSS: no se especifica si es un transformer denso, MoE o híbrido, ni el número de capas, dimensiones o mecanismo de atención. Tampoco se documentan los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas del modelo original.

Lo único documentado es el proceso de cuantización: se partió del fichero `JOSIE-3-9B-OSS.Q4_K_M.gguf` de prithivMLmods/JOSIE-3-9B-OSS-GGUF (commit `0542de6f8b6d8d8109bdd58cfaeb45b5ae0e1aa9`, SHA-256 `7f0a276ccf4f94a6f703700c86fc489b1db490892ae4b24ca55b9091a17aea0c`) y se recuantizó con `llama-quantize --allow-requantize --pure ... Q4_0` usando llama.cpp b13368. El resultado es un GGUF con todos los bloques cuantizables en Q4_0, con SHA-256 `ecd8b7accb6bab75d4a264e57256160c917b6ec61b215ba54d0c07ca82d750c1`.

## Capacidades

- Generación de texto conversacional: la etiqueta del repositorio incluye `conversational`, por lo que está orientado a diálogo multi-turno.
- Ejecución on-device mediante llama.cpp, con compatibilidad declarada con endpoints (`endpoints_compatible`).
- Compatibilidad con el backend Qualcomm Hexagon (NPU) de llama.cpp, que requiere pesos en bloques Q4_0.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia en dispositivo con NPU Qualcomm: el formato Q4_0 puro permite cargar el modelo en el backend Hexagon de llama.cpp, que exige bloques Q4_0 homogéneos, facilitando despliegues en móviles o equipos con Snapdragon.
- Autotest de GPU en llama.cpp: el autor indica que su test de GPU necesita pesos Q4_0 puros, por lo que este fichero sirve para validar kernels y rendimiento en GPU sin interferencias de otros tipos de cuantización.
- Asistentes conversacionales locales: con 9,2 B de parámetros en Q4_0 (~5,2 GB), el modelo cabe en equipos de consumo con 8 GB de VRAM o en memoria unificada, permitiendo chatbots offline sin conexión.
- Prototipado de aplicaciones de chat en portátiles: al ser un GGUF estándar, se puede ejecutar con llama.cpp, Ollama o servidores compatibles para pruebas rápidas de producto.
- Despliegue en entornos con restricciones de licencia permisiva: la licencia Apache-2.0 facilita la integración en productos comerciales sin obligaciones copyleft.
- Evaluación comparativa de cuantizaciones: al existir variantes Q4_K_M del mismo modelo base, este fichero permite medir el impacto de Q4_0 puro frente a cuantizaciones mixtas en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,2 GB solo para los pesos en Q4_0; con overhead de contexto y KV cache, se recomienda al menos 6-8 GB de memoria.
- GPU recomendadas: no se especifican; por tamaño, cabría en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100, aunque no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4070), siempre que se limite la longitud de contexto.
- Opciones de despliegue: llama.cpp (incluido el backend Qualcomm Hexagon NPU), Ollama y servidores compatibles con GGUF; el repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zelusmeetai/JOSIE-3-9B-OSS-Q4_0-GGUF | ~9,2 B | no disponible | Q4_0 pura | Apache-2.0 | Hugging Face (0 descargas) |
| prithivMLmods/JOSIE-3-9B-OSS-GGUF | ~9,2 B | no disponible | Q4_K_M y otras | Apache-2.0 (según fuente) | Hugging Face |
| josie-labs/JOSIE-3-9B-OSS | ~9,2 B | no disponible | pesos originales | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre sesgos del modelo base.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como modelo conversacional de 9 B, es esperable, pero no hay datos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de cambios; el repositorio incluye el texto canónico de la licencia.
- Caveat de cuantización: Q4_0 pura suele degradar más la calidad que Q4_K_M u otras cuantizaciones mixtas; el autor la eligió por requisitos de hardware (NPU Hexagon y autotest de GPU), no por calidad.
- Caveat de procedencia: es una recuantización de una recuantización (Q4_K_M → Q4_0), lo que puede acumular pérdida de precisión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado ni idiomas, lo que reduce la trazabilidad para producción.
- No se documenta el modelo base (arquitectura, entrenamiento), por lo que la evaluación rigurosa requiere consultar la model card de josie-labs/JOSIE-3-9B-OSS.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/zelusmeetai/JOSIE-3-9B-OSS-Q4_0-GGUF
- Modelo base: https://huggingface.co/josie-labs/JOSIE-3-9B-OSS
- GGUF intermedio de origen: https://huggingface.co/prithivMLmods/JOSIE-3-9B-OSS-GGUF
- llama.cpp (herramienta de cuantización, release b13368): https://github.com/ggml-org/llama.cpp
