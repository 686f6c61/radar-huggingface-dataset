# zelusmeetai/Nanbeige4.3-3B-Chiseled-Q4_0-GGUF

## Resumen

Nanbeige4.3-3B-Chiseled-Q4_0-GGUF es una cuantización en formato GGUF de tipo Q4_0 "pura" del modelo WarCollarIndustries/Nanbeige4.3-3B-Chiseled, publicada por el usuario zelusmeetai. Se trata de una versión orientada a la ejecución en dispositivo (on-device) con llama.cpp, en la que todos los pesos cuantizables se mantienen en bloques Q4_0 en lugar de mezclar tipos de cuantización como hacen la mayoría de los GGUF publicados.

El motivo de esta cuantización es concreto: el backend Qualcomm Hexagon (NPU) de llama.cpp y los auto-tests de GPU requieren pesos en bloques Q4_0, por lo que un archivo con cuantización mixta no es utilizable en esos entornos. El repositorio ocupa 2,3 GB y contiene un único archivo de pesos de 2.349.960.096 bytes.

Con 4.169.800.704 parámetros declarados en los metadatos del Hub, el modelo es un transformer denso de aproximadamente 4,17 mil millones de parámetros que, tras la cuantización Q4_0, cabe en GPU de consumo y en dispositivos con NPU. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se detalla en la informacion disponible) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (pure Q4_0, todos los pesos cuantizables en bloques Q4_0) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo: `Nanbeige4.3-3B-Chiseled-Q4_0.gguf`, 2.349.960.096 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Nanbeige4.3-3B-Chiseled ni sus datos de entrenamiento; los metadatos del Hub indican 4.169.800.704 parametros de pesos completos y no hay referencias a mecanismos de atencion especificos, mezcla de expertos o procesos de RLHF/DPO en la model card.

Lo que si se documenta es el proceso de cuantizacion: se parte del archivo `WarCollarIndustries_Nanbeige4.3-3B-Chiseled-Q8_0.gguf` publicado por bartowski (revision `aed70c6d2bae1a050e0917a6211d17f77864abdd`, SHA-256 `86da8a749067ef221375e55ef0bfd646ffcc524def82f75e33d283062a795054`) y se recuantiza con `llama-quantize` de la release b13368 de llama.cpp mediante el comando `llama-quantize --allow-requantize --pure ... Q4_0`. La bandera `--pure` fuerza que todos los bloques cuantizables queden en Q4_0, y `--allow-requantize` permite recuantizar pesos que ya llegaban cuantizados en Q8_0. El tag `imatrix` sugiere el uso de una matriz de importancia en el proceso, aunque la model card no lo detalla en el comando mostrado. El SHA-256 del archivo resultante es `f92645e4627d6bd9506ad97f4e9629fc860ea309e54901745adb7ee2bfd569b7`.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta orientado a dialogos multi-turno.
- Ejecucion on-device mediante llama.cpp, con compatibilidad declarada con el backend Qualcomm Hexagon (NPU) gracias a la cuantizacion Q4_0 pura.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite servirlo a traves de APIs compatibles con llama.cpp.
- Razonamiento, generacion de codigo, matematicas, tool calling, uso de agentes, capacidades multilingues y modos especiales (thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos con NPU Qualcomm: el archivo es uno de los pocos GGUF con todos los bloques en Q4_0, requisito del backend Hexagon de llama.cpp, por lo que permite desplegar el modelo en portatiles o moviles con Snapdragon que no aceptan cuantizaciones mixtas.
- Auto-tests de GPU en llama.cpp: los mantenimientos del proyecto pueden usar este archivo para validar la correccion numerica de los kernels Q4_0 en GPU, ya que elimina la variabilidad introducida por tipos de cuantizacion mezclados.
- Asistente conversacional local: con 2,3 GB de pesos y el tag `conversational`, el modelo cabe en memoria de una GPU de consumo y puede ejecutar un chatbot de proposito general sin conexion a red.
- Prototipado de agentes en portatil: el formato GGUF permite arrancarlo con llama.cpp u Ollama y exponerlo como endpoint compatible para pruebas de integracion antes de mover cargas a un modelo mayor.
- Clasificacion y resumen de documentos en el borde: la cuantizacion a 4 bits reduce el ancho de banda de memoria, lo que hace viable procesar lotes pequenos de texto en equipos sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: al ser Q4_0 puro, sirve como referencia para medir la perdida de calidad frente al Q8_0 de bartowski o al modelo base sin cuantizar en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 2,3 GB (2.349.960.096 bytes), por lo que la inferencia completa en Q4_0 requiere del orden de 2,5 a 3,5 GB de memoria contando la cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU de consumo: cabe en tarjetas con 4 GB o mas de VRAM, como RTX 3050, RTX 4060, RTX 3060 o superiores; tambien en GPUs integradas con memoria unificada suficiente.
- GPU de datacenter: A100, H100 y similares son compatibles pero sobredimensionadas para un modelo de 4,17 mil millones de parametros en Q4_0.
- NPU: compatible con el backend Qualcomm Hexagon de llama.cpp segun la model card, lo que es el proposito principal de esta cuantizacion.
- Opciones de despliegue: llama.cpp (release b13368 o posterior), Ollama, y cualquier servidor que consuma GGUF; el tag `endpoints_compatible` sugiere soporte de endpoints tipo API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zelusmeetai/Nanbeige4.3-3B-Chiseled-Q4_0-GGUF | 4.169.800.704 | No disponible | Q4_0 puro | Apache-2.0 | GGUF, 2,3 GB |
| WarCollarIndustries/Nanbeige4.3-3B-Chiseled | No disponible | No disponible | Base sin cuantizar | Apache-2.0 (segun la model card fuente) | Hugging Face |
| bartowski/WarCollarIndustries_Nanbeige4.3-3B-Chiseled-GGUF | No disponible | No disponible | Q8_0 (origen de esta cuantizacion) | Apache-2.0 (segun la model card fuente) | Hugging Face |

La comparativa con modelos de otros autores de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_0 pura suele degradar la calidad respecto a Q8_0 o FP16, especialmente en tareas sensibles a precision numerica como matematicas o generacion de codigo; no hay evaluaciones publicadas que cuantifiquen esa perdida en este archivo.
- La recuantizacion se hizo desde un GGUF ya cuantizado en Q8_0, no desde los pesos originales en FP16, lo que anade una segunda etapa de perdida acumulada.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto, por lo que no puede garantizarse un comportamiento multilingue ni un contexto largo en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se hereda de la model card del modelo base; conviene verificar la licencia del modelo Nanbeige original antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no procede de un publicador verificado, por lo que se recomienda validar la integridad con el SHA-256 publicado antes de usarlo.
- La ausencia de configuracion de chat template o de parametros de inferencia recomendados en la model card obliga a consultar la documentacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/Nanbeige4.3-3B-Chiseled-Q4_0-GGUF
- Modelo base: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- GGUF Q8_0 de origen (bartowski): https://huggingface.co/bartowski/WarCollarIndustries_Nanbeige4.3-3B-Chiseled-GGUF
- Repositorio llama.cpp (release b13368): no disponible en la informacion proporcionada
