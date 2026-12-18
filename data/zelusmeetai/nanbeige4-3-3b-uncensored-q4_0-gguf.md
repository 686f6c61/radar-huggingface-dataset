# zelusmeetai/Nanbeige4.3-3B-Uncensored-Q4_0-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-Q4_0-GGUF es una cuantizacion pura en formato Q4_0 del modelo Nanbeige4.3-3B-Uncensored, publicada por el usuario zelusmeetai sobre el repositorio base de barozp. Se trata de un modelo conversacional de aproximadamente 4.169.800.704 parametros (segun los metadatos del Hub) derivado de la familia Nanbeige 4.3 de 3B, en una variante "uncensored" que elimina las capas de rechazo del modelo original.

La relevancia de esta ficha concreta no esta en el modelo en si, sino en el formato de cuantizacion: el autor genera un GGUF con todos los pesos cuantizables en Q4_0, sin mezclar tipos, para satisfacer los requisitos del backend Qualcomm Hexagon (NPU) de llama.cpp y de pruebas de autodiagnostico en GPU, que necesitan bloques Q4_0 homogeneos. El archivo resultante ocupa 2.349.959.648 bytes (unos 2,3 GB) y se distribuye bajo licencia Apache-2.0.

Al estar orientado a ejecucion on-device, el modelo esta pensado para despliegues en dispositivos con recursos limitados, incluidos NPU de Qualcomm, mediante llama.cpp. No se dispone de informacion publicada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 pura (todos los bloques cuantizables en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo (tipo de transformer, atencion, normalizacion, etc.) ni sobre el proceso de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion (RLHF, DPO). El modelo base es Nanbeige4.3-3B-Uncensored, una variante sin censura de la familia Nanbeige 4.3 de 3B, pero la ficha de origen no detalla estos aspectos.

La innovacion tecnica de este repositorio es exclusivamente la cuantizacion: se parte del archivo Q8_0 de barozp/Nanbeige4.3-3B-Uncensored-GGUF (commit 94df8cf09d5d5f693c495c63ab5191dd0724bbba, SHA-256 bfd895d44d37a94c5979588716df8e17b23587936133fdffcf0c21f3edcecff1) y se aplica `llama-quantize --allow-requantize --pure` de llama.cpp release b13368 para obtener un GGUF con todos los bloques en Q4_0. El objetivo es compatibilidad con el backend Qualcomm Hexagon (NPU) y con pruebas de autodiagnostico en GPU que exigen bloques Q4_0 homogeneos.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos).
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion on-device via llama.cpp, incluyendo backend NPU Qualcomm Hexagon.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Inferencia en dispositivos moviles con NPU Qualcomm: el formato Q4_0 puro permite cargar el modelo en el backend Hexagon de llama.cpp, habilitando asistentes conversacionales locales sin conexion en smartphones y tablets con Snapdragon.
- Asistente conversacional embebido en aplicaciones de escritorio: con 2,3 GB de pesos, el modelo cabe en memoria de equipos modestos y puede integrarse en clientes de chat locales mediante llama.cpp.
- Pruebas de autodiagnostico en GPU: el autor indica que su test de GPU requiere bloques Q4_0, por lo que este archivo sirve como referencia para validar pipelines de cuantizacion e inferencia.
- Prototipado rapido de aplicaciones conversacionales: al ser un GGUF de ~2,3 GB, permite iterar en local sin infraestructura de servidor.
- Evaluacion de modelos sin censura en entornos de investigacion: la variante Uncensored permite estudiar el comportamiento del modelo sin capas de rechazo, siempre que se respete la licencia y el uso responsable.
- Despliegue en entornos con restricciones de memoria: la cuantizacion Q4_0 reduce el peso respecto a Q8_0, facilitando la ejecucion en equipos con 4-8 GB de RAM/VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,3 GB para los pesos en Q4_0, mas overhead de contexto y KV cache (dependiente de la longitud de contexto, no disponible).
- GPU recomendadas: no se especifican; el modelo esta orientado a on-device y a NPU Qualcomm Hexagon.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), asi como en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), backend Qualcomm Hexagon (NPU), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-Q4_0 (este) | ~4,17 B | no disponible | Apache-2.0 | GGUF Q4_0 puro | Cuantizacion homogenea Q4_0 para NPU Hexagon |
| barozp/Nanbeige4.3-3B-Uncensored-GGUF (Q8_0) | ~4,17 B | no disponible | Apache-2.0 | GGUF Q8_0 | Modelo fuente, mayor precision, mayor tamano |
| Nanbeige4.3-3B (base, sin uncensor) | ~3 B (nominal) | no disponible | no disponible | no disponible | Variante original con capas de rechazo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante "Uncensored", el modelo puede generar contenido sensible o inapropiado; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de 3B suelen tener mayor propension a errores factuales que modelos mayores.
- Longitud de contexto e idiomas soportados no disponibles, lo que dificulta planificar despliegues multi-turno o multilingues.
- La cuantizacion Q4_0 introduce perdida de precision frente a Q8_0 o FP16; el impacto en calidad no esta medido en la documentacion.
- Licencia Apache-2.0 permite uso comercial, pero el caracter "uncensored" puede conllevar obligaciones adicionales de moderacion segun el jurisdiccion y el caso de uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del archivo.
- No se garantiza compatibilidad con todos los runtimes GGUF; el formato Q4_0 puro esta pensado para llama.cpp y el backend Hexagon.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/Nanbeige4.3-3B-Uncensored-Q4_0-GGUF
- Modelo base: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Repositorio llama.cpp (herramienta de cuantizacion): https://github.com/ggml-org/llama.cpp
