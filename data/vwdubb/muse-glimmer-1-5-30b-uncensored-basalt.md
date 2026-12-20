# vwdubb/Muse-Glimmer-1.5-30B-Uncensored-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Basalt es un paquete de pesos en formato `.basalt` del modelo multimodal Muse-Glimmer-1.5-30B en su variante sin censura (abliterated/uncensored), publicado por el usuario vwdubb. El paquete se construye a partir del checkpoint cuantizado en NVFP4 de Bzzimmy (derivado a su vez del lanzamiento NVFP4 de meta-models) y del drafter DFlash 2 de Meta para decodificacion especulativa, empaquetados con el convertidor oficial `jesdga95/basalt` (motor v0.10.0, arquitectura `museglimmer`).

El modelo es denso, con 30.000 millones de parametros nominales, y se distribuye en un unico archivo de 19,3 GB que contiene tensores de texto en NVFP4, normas en BF16 y una torre de vision ViT de 50 capas. Soporta decodificacion especulativa con drafter integrado, una ventana de contexto de hasta 1.048.576 tokens y niveles de esfuerzo de razonamiento configurables (`low`, `medium`, `high`, `xhigh`).

Su relevancia practica reside en que es una de las pocas distribuciones de este modelo en formato empaquetado listo para servir con `basalt serve`, con verificacion de integridad byte a byte de los tensores originales, y en que ofrece una variante sin rechazos para casos de uso donde los filtros de seguridad del modelo base resultan limitantes. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`museglimmer`), torre de vision ViT de 50 capas |
| Parametros totales | 30B (nominal, segun el nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (tensores de texto), BF16 (normas), KV cache en int8, fp8 o nvfp4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (7 secciones: tokenizer, gguf, meta; 17,95 GiB de gguf) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal con 30.000 millones de parametros. La torre de vision es un ViT de 50 capas que acepta entradas de texto, imagen y video con modo `--vision dynamic`. El paquete incluye un drafter DFlash 2 (`dflash.*`) que permite decodificacion especulativa con 16 tokens de borrador por defecto (`--spec 16`); el modelo objetivo verifica cada borrador, de modo que la salida greedy permanece inalterada.

El entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta documentado en la informacion disponible. La variante "uncensored" o "abliterated" implica una modificacion de los pesos orientada a eliminar los mecanismos de rechazo del modelo original, pero el procedimiento concreto de ablacion no se detalla. El empaquetado en Basalt es un movimiento de bytes sin perdida: los 2.931 tensores del lanzamiento son byte-identicos en el paquete, verificado mediante SHA-256. El convertidor rechaza checkpoints BF16, por lo que el paquete se construye necesariamente sobre el checkpoint NVFP4.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Procesamiento multimodal: entrada de texto, imagen y video mediante la torre ViT de 50 capas.
- Ventana de contexto de hasta 1.048.576 tokens, apta para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa integrada con drafter DFlash 2, activada por defecto.
- Respuestas sin rechazos (variante uncensored/abliterated) ante solicitudes que el modelo base filtraria.
- Compatibilidad con el motor Basalt v0.10.0 o superior para servicio.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno extensas gracias a su ventana de hasta 1.048.576 tokens, manteniendo el contexto de interacciones previas sin truncado.
- Analisis de documentos extensos: informes, contratos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada sin segmentacion, aprovechando el contexto de 1M.
- Procesamiento de video e imagen: la torre ViT permite describir, resumir o extraer informacion de contenido visual y audiovisual en pipelines de moderacion o catalogacion.
- Servicio de inferencia de alto rendimiento: el drafter DFlash 2 integrado acelera la generacion mediante decodificacion especulativa, adecuado para despliegues con requisitos de latencia estrictos.
- Investigacion en seguridad y alineacion: la variante abliterated permite estudiar el comportamiento del modelo sin los filtros de rechazo, util para analisis de sesgos y evaluacion de mecanismos de seguridad.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido donde los filtros del modelo base resultan demasiado conservadores.
- Despliegue en una sola GPU: el formato NVFP4 y el empaquetado en un unico archivo de 19,3 GB permiten servir el modelo en una tarjeta con suficiente VRAM, o con `--gpu-mode split` en varias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 19,3 GB (17,95 GiB de gguf); con KV cache en int8 y overhead del motor, se estima un minimo de 24 GB de VRAM para contexto corto, y bastante mas para contextos cercanos a 1M tokens.
- GPU recomendadas: tarjetas con soporte NVFP4 (generacion Blackwell) para maxima eficiencia; A100 y H100 pueden servir el modelo con las limitaciones propias de su soporte de NVFP4.
- Consumer GPU: cabe en tarjetas de 24 GB o mas (por ejemplo, RTX 4090) para contexto moderado; el contexto de 1M exige VRAM adicional considerable.
- Opciones de despliegue: `basalt serve --model Muse-Glimmer-1.5-30B-NVFP4-Uncensored.basalt` con motor Basalt >= 0.10.0; modelo denso, admite una tarjeta o `--gpu-mode split`, sin modo peer.
- KV cache: `int8` (escalas fp16 por 64 canales) recomendado; `fp8` (E4M3 unit-scale) es mas pequeno pero mas alejado de fp16; `nvfp4` es la receta propia de Meta.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash 2 (`--spec 16`) mejora el throughput frente a decodificacion autoregresiva pura.
- Muestreo recomendado por Meta: temperatura 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Basalt | 30B denso | 1.048.576 | NVFP4 | Apache-2.0 | Paquete `.basalt`, 0 descargas |
| Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored | 30B denso | No disponible | NVFP4 | Apache-2.0 | Checkpoint fuente en HF |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B denso | No disponible | NVFP4 | Apache-2.0 | Lanzamiento original de Meta en HF |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | Drafter | No aplica | NVFP4 | No disponible | Drafter DFlash 2 en HF |

Las tres variantes comparten arquitectura y tamano; la diferencia principal es el empaquetado y la modificacion uncensored. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- La variante uncensored/abliterated elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es apta para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de 30B, no mitigado por la cuantizacion.
- La cuantizacion NVFP4 introduce perdida de precision frente a BF16; el convertidor no admite checkpoints BF16, por lo que no existe una version de mayor precision en este paquete.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- No se documentan los idiomas soportados; el rendimiento multilingue es desconocido.
- Aunque la licencia es Apache-2.0, el paquete incluye `USAGE_POLICY.md` del checkpoint fuente cuyas condiciones deben revisarse antes de uso comercial.
- El autor declara no estar afiliado a OpenUncensored, Bzzimmy, Meta ni a los autores de Basalt; el soporte y mantenimiento del paquete no estan garantizados.
- El despliegue exige el motor Basalt >= 0.10.0, menos extendido que vLLM, llama.cpp u Ollama; no se documenta compatibilidad con esos motores.
- El contexto de 1.048.576 tokens es nominal; el rendimiento real a contextos extremos depende de la VRAM y de la configuracion de KV cache.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Uncensored-Basalt
- Checkpoint fuente uncensored: https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
- Lanzamiento NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Convertidor Basalt: https://github.com/jesdga95/basalt
