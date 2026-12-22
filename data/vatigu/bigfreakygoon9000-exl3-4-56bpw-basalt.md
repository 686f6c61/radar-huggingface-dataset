# Vatigu/BigFreakyGoon9000-EXL3-4.56bpw-Basalt

## Resumen

BigFreakyGoon9000-EXL3-4.56bpw-Basalt es un empaquetado en un unico archivo `.basalt` de 121 GiB del finetune BigFreakyGoon-9000 de UltimateIntent, derivado a su vez del modelo base Qwen/Qwen3.8-Flash-Next. El repositorio no entrena ni ajusta el modelo: solo cuantiza y reempaqueta los pesos originales (GGUF) en el formato de la libreria Basalt con cuantizacion EXL3 de 4,56 bits por peso (bpw), conservando el drafter MTP, la torre de vision y la tabla de n-gramas tal como se distribuyen en la release original.

El modelo esta orientado a generacion creativa, roleplay y conversacion multilingue (solo ingles declarado), con etiquetas de contenido para adultos (`nsfw`, `erp`) y marcado como experimental. La relevancia practica del paquete esta en las mediciones publicadas: con un unico RTX PRO 6000 Blackwell de 96 GB y decodificacion especulativa con ventana 8 alcanza 609 tokens/s en decodificacion estructurada y 418 tokens/s en conversacional, con una aceptacion de borradores del 98,2 % en estructurado y del 81,0 % en conversacional.

La arquitectura es de tipo MoE con torre de vision (pipeline `image-text-to-text`), pero el autor no publica el numero de parametros totales ni activos, ni la longitud de contexto nativa; estos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y drafter MTP (según estructura de secciones del pack: dense, experts, mtp, vision, hc8) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el pack incluye expertos enrutados: `experts` + `experts.layout`) |
| Longitud de contexto | no disponible (se midio prefill de 16k tokens) |
| Tipos de cuantizacion | EXL3 a 4,56 bpw (proyecciones dense y expertos); embedding, head y norms en GGUF |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | `.basalt` (pack unico de 121 GiB); repositorio hermano en formato EXL3 para exllamav3/TabbyAPI; GGUF upstream |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Finetune de origen | UltimateIntent/BigFreakyGoon9000-GGUF |
| Libreria de inferencia | basalt |
| Pipeline | image-text-to-text |
| Tamano del pack | 121 GiB |
| VRAM + RAM host medida | 75,4-76,2 GiB en carga |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con mezcla de expertos (MoE) enrutados, segun la propia estructura del pack: proyecciones densas (`dense` + `dense.index`), expertos enrutados (`experts` + `experts.layout`), embedding, head y normas en GGUF, un drafter MTP para decodificacion especulativa (`mtp/*`, con `draft_vocab`), una torre de vision (`vision/mmproj`, `vision/text_vocab`) y coeficientes de hiperconexion (`hc8`). El modelo base es Qwen/Qwen3.8-Flash-Next, de la familia Qwen.

Sobre el entrenamiento no hay informacion detallada en la documentacion disponible: no se publican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Lo que si se indica es que el finetune incorpora abliteracion (eliminacion de direcciones de rechazo) y modulos LoRA, y que el autor original lo etiqueta como `experimental`, `erp` y `not-for-all-audiences`. La cuantizacion EXL3 a 4,56 bpw es responsabilidad del repositorio actual, no del finetune upstream.

## Capacidades

- Generacion de texto conversacional y de prosa creativa, con enfasis declarado en roleplay y storytelling.
- Capacidad imagen-texto: el pack incluye torre de vision (`vision/mmproj`, `vision/text_vocab`) y el pipeline es `image-text-to-text`.
- Decodificacion especulativa mediante drafter MTP integrado, con aceptacion medida del 98,2 % (estructurado), 81,0 % (conversacional) y 66,6 % (prosa).
- Salida estructurada de alto rendimiento: 609 tokens/s con ventana de especulacion 8.
- Conversacion multi-turno (etiqueta `conversational`).
- Finetune con abliteracion: el autor advierte que no se ejecuto ninguna evaluacion de rechazo ni de capacidades, por lo que no hay garantia sobre su comportamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado (`en`).

## Casos de uso

- Roleplay y escritura creativa interactiva: el finetune esta explicitamente orientado a `roleplay`, `creative-writing` y `storytelling`, y la decodificacion conversacional alcanza 418 tokens/s con ventana 8, lo que permite respuestas largas en tiempo real en una sola GPU de 96 GB.
- Generacion de prosa a gran volumen: con 324 tokens/s en decodificacion de prosa y 66,6 % de aceptacion de borradores, es adecuado para pipelines de generacion masiva de texto narrativo donde el coste por token importa.
- Salida estructurada (JSON, plantillas, formatos fijos): es el escenario donde el modelo rinde mejor, con 609 tokens/s y 98,2 % de aceptacion; util para rellenar formularios o generar registros estructurados en lote.
- Asistente conversacional con entrada de imagen: al incluir torre de vision y pipeline `image-text-to-text`, puede describir imagenes dentro de una conversacion, aunque no hay evaluaciones publicadas de calidad multimodal.
- Despliegue en un unico nodo de 96 GB: el pack carga en 75,4-76,2 GiB de VRAM mas RAM host, sin necesidad de descargar expertos a SSD, lo que simplifica la infraestructura frente a despliegues MoE multi-GPU.
- Experimentacion en investigacion sobre abliteracion y cuantizacion: el paquete permite reproducir las mediciones de throughput y aceptacion de especulacion publicadas, con la advertencia de que no se han medido capacidades ni rechazo.
- Integracion en exllamav3 o TabbyAPI: el autor remite al repositorio hermano `-EXL3-4.56bpw` para esos motores, por lo que este pack `.basalt` queda para el runtime basalt.

## Benchmarks y rendimiento

Mediciones publicadas por el autor del repositorio en basalt, con una RTX PRO 6000 Blackwell (96 GB), 125,6 GiB de RAM host, 600 W, build `basalt-bench` `1b7ed2f163`, `--seed 1 -r 3`:

| Test | `--spec 0` | `--spec 6` | `--spec 8` |
|---|---|---|---|
| Decodificacion estructurada (tokens/s) | 188 ± 1 | 550 ± 4 | 609 ± 2 |
| Decodificacion conversacional (tokens/s) | 187 ± 5 | 411 ± 19 | 418 ± 24 |
| Decodificacion de prosa (tokens/s) | 187 ± 5 | 324 ± 13 | 324 ± 14 |
| Prefill 16k (tokens/s) | 5.513 ± 463 | 5.509 ± 512 | 5.506 ± 450 |
| Aceptacion struct / conv / prose (%) | — | 98,1 / 80,5 / 66,7 | 98,2 / 81,0 / 66,6 |
| Tokens por ventana struct / conv / prose | — | 5,06 / 3,02 / 2,11 | 6,93 / 3,20 / 2,14 |

Lectura practica del autor: ventana 8 para trabajo estructurado (la longitud de borrador crece de 5,06 a 6,93, +11 % de throughput) y ventana 6 suficiente para prosa y conversacion, donde 8 no aporta porque los borradores extra se desperdician en la verificacion.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no se ejecuto ninguna evaluacion de rechazo, suavizado ni capacidad.

## Requisitos de hardware

- VRAM estimada: 75,4-76,2 GiB medidos en carga, mas RAM host (125,6 GiB en el equipo de prueba). El pack pesa 121 GiB en disco.
- GPU recomendada: una RTX PRO 6000 Blackwell de 96 GB es la configuracion medida y validada; cabe con holgura en una tarjeta de 96 GB y no requiere descargar expertos a SSD.
- GPU consumer: no cabe en tarjetas consumer actuales (24 GB o menos) por el tamano del pack y la carga de expertos en VRAM.
- Sensibilidad a ancho de banda de RAM host: el autor advierte que el modelo es sensible a la velocidad de la RAM host porque los expertos se transmiten en streaming.
- Opciones de despliegue: runtime basalt (formato `.basalt`); para exllamav3 o TabbyAPI el autor remite al repositorio hermano `-EXL3-4.56bpw`; el finetune upstream esta en GGUF.
- Latencia y throughput: 609 tokens/s en estructurado, 418 en conversacional y 324 en prosa con ventana 8; prefill de 16k a ~5.500 tokens/s.
- Ventana de especulacion recomendada: 8 para estructurado, 6 para prosa y conversacion.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar parametros, contexto o rendimiento con alternativas concretas. Se indica a continuacion lo que si se conoce:

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BigFreakyGoon9000-EXL3-4.56bpw-Basalt | Este modelo (pack basalt) | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face, 0 descargas, 0 likes |
| UltimateIntent/BigFreakyGoon9000-GGUF | Finetune de origen en GGUF | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | Modelo base | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face |

No se dispone de datos de modelos comparables de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado `nsfw`, `erp` y `not-for-all-audiences`; el autor pide uso legal.
- Experimental: la etiqueta `experimental` figura en el modelo upstream; no hay garantia de estabilidad ni de calidad.
- Sin evaluaciones de comportamiento: no se ejecuto evaluacion de rechazo, de suavizado ni de capacidad, por lo que no existe evidencia publicada sobre sesgos, alucinacion o calidad real.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no medido; no hay datos publicados.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta verificado.
- Contexto: la longitud de contexto nativa no se publica; solo hay medicion de prefill a 16k.
- Licencia: Qwen Community License 1.0, no MIT; las obras derivadas heredan la licencia y sus condiciones deben revisarse antes de uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; el mantenimiento y soporte no estan garantizados.
- Rendimiento dependiente de hardware: las cifras de throughput y aceptacion corresponden a una unica maquina (RTX PRO 6000 Blackwell, 125,6 GiB de RAM host); no son una garantia en otro hardware.
- Sensibilidad al ancho de banda de RAM host por el streaming de expertos.
- Formato propietario del runtime basalt: no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI; para exllamav3/TabbyAPI hay que usar el repositorio hermano EXL3.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vatigu/BigFreakyGoon9000-EXL3-4.56bpw-Basalt
- Finetune de origen (GGUF): https://huggingface.co/UltimateIntent/BigFreakyGoon9000-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/UltimateIntent/BigFreakyGoon9000-GGUF/blob/main/LICENSE
