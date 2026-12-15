# NESBES/Realtime1-Mini-Thinker-NVFP4-Rhyolite

## Resumen

Realtime1-Mini-Thinker-NVFP4 (Rhyolite) es un empaquetado cuantizado del modelo base `fishaudio/realtime1-mini-thinker`, desarrollado por Fish Audio y redistribuido por el usuario NESBES. Se trata de un modelo de lenguaje y audio de tipo MoE (mezcla de expertos) orientado a razonamiento de audio y agentes de voz full-duplex, es decir, capaces de procesar y responder en tiempo real dentro de una conversacion hablada.

El empaquetado reduce el checkpoint original en BF16 de 72,34 GB a 20,26 GiB mediante cuantizacion NVFP4 aplicada a los expertos enrutados y al modulo MTP (multi-token prediction), manteniendo en Q8_0/BF16 las capas densas, compartidas, embeddings y cabeza de salida. Ademas incluye un codificador de audio causal en BF16 sin cuantizar (1,21 GiB). El modelo esta pensado para ejecutarse en GPUs de consumo, con metricas verificadas en una RTX 5060 Ti de 16 GB.

Su relevancia radica en que permite desplegar un modelo de audio-reasoning de arquitectura hibrida con 256 expertos y top-8 en hardware de gama media, manteniendo decodificacion especulativa integrada (MTP) y capacidades de agente de voz en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida `qwen35moe`: 30 capas Gated DeltaNet + 10 capas de atencion completa con compuerta, 256 expertos top-8, MTP de 1 capa integrado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE top-8 sobre 256 expertos) |
| Longitud de contexto | no disponible (se menciona prefill verificado con 4K de contexto) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y MTP), Q8_0/BF16 (densas, compartidas, embeddings y cabeza); codificador de audio en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Fish Audio Community License Agreement v1.1 (`fish-audio-community-license-1.1`) |
| Formato de pesos | Rhyolite (`.rhyolite`) y safetensors (`audio_encoder.safetensors`) |

## Arquitectura y entrenamiento

El backbone es un transformer hibrido de tipo `qwen35moe` que combina 30 capas Gated DeltaNet (mecanismo de atencion lineal/estado recurrente) con 10 capas de atencion completa con compuerta. La capa MoE cuenta con 256 expertos y enrutamiento top-8. Ademas incorpora un drafter MTP (multi-token prediction) de una capa que habilita decodificacion especulativa sin modelo auxiliar externo.

El componente de audio es un codificador causal de 32 capas con RoPE y ventana deslizante, seguido de un proyector de 2 capas que mapea de 1280 a 2048 dimensiones. El codificador se mantiene en BF16 sin cuantizar, byte a byte identico al original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Razonamiento sobre audio y generacion de respuestas en un modelo unificado de lenguaje y audio.
- Procesamiento de audio causal en streaming, apto para interacciones full-duplex.
- Inyeccion de embeddings de audio mediante el parametro `audio_embeds` en el endpoint `/v1/chat/completions`.
- Modo de razonamiento (etiquetas think) segun la denominacion "Thinker" del modelo base.
- Decodificacion especulativa integrada mediante MTP con tasas de aceptacion del 75-84 %.
- Soporte de agentes de voz y conversaciones multi-turno en tiempo real.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de voz en tiempo real: el modelo procesa audio causal en streaming y mantiene conversaciones full-duplex, lo que permite integrarlo en asistentes telefonicos o de atencion al cliente con baja latencia (TTFT de 0,3-0,6 s).
- Transcripcion y razonamiento sobre audio: al combinar el codificador de audio con el backbone MoE, puede recibir audio y generar respuestas razonadas, util en analisis de llamadas o notas de reunion.
- Asistentes embebidos en GPU de consumo: con 13,4 GiB de VRAM en una RTX 5060 Ti de 16 GB, es viable desplegarlo en estaciones de trabajo locales para prototipado de productos de voz.
- Pipelines de atencion con contexto de 4K: el prefill verificado a 2.940 tok/s permite manejar prompts largos de audio y texto en produccion interactiva.
- Evaluacion de modelos de audio-reasoning: el empaquetado cuantizado sirve como referencia para comparar calidad frente al checkpoint BF16 original en tareas de comprension de audio.
- Integracion en servidores compatibles con OpenAI: la exposicion via `/v1/chat/completions` con `audio_embeds` facilita sustituir modelos de chat existentes por uno multimodal de audio sin reescribir el cliente.
- Despliegue en entornos con memoria limitada: la reduccion de 72,34 GB a 20,26 GiB permite servir el modelo en una unica GPU de 16 GB, algo inviable con el checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas proporcionadas son de rendimiento de inferencia en una RTX 5060 Ti de 16 GB:

| Metrica | Valor |
|---|---|
| Tiempo de carga de pesos | ~6 s |
| Tiempo hasta listo | 13,6 s |
| VRAM ocupada | 13,4 GiB (2,9 GiB libres) |
| RAM fijada (pinned) | 10,6 GiB |
| Velocidad de decodificacion | 35-37 tok/s con MTP |
| Aceptacion MTP | 75-84 % |
| TTFT | 0,3-0,6 s |
| Prefill (contexto 4K) | 2.940 tok/s |

## Requisitos de hardware

- VRAM estimada: 13,4 GiB en la configuracion NVFP4 verificada, mas 10,6 GiB de RAM fijada.
- GPU recomendadas: RTX 5060 Ti 16 GB (verificada); por encima de 16 GB de VRAM deberia funcionar con mayor margen, aunque no hay datos publicados para A100, H100 u otras.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM.
- Opciones de despliegue: el empaquetado usa el formato Rhyolite (repositorio `github.com/Nesbesss/rhyolite`) y expone un endpoint compatible con `/v1/chat/completions`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35-37 tok/s de decodificacion, TTFT de 0,3-0,6 s y prefill de 2.940 tok/s con 4K de contexto en RTX 5060 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realtime1-Mini-Thinker-NVFP4 (Rhyolite) | no disponible (MoE 256 expertos top-8) | no disponible (4K verificado) | NVFP4 + Q8_0/BF16 | Fish Audio Community License v1.1 | Hugging Face (NESBES) |
| fishaudio/realtime1-mini-thinker (original) | no disponible | no disponible | BF16 (72,34 GB) | Fish Audio Community License v1.1 | Hugging Face (Fish Audio) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La licencia Fish Audio Community License Agreement v1.1 es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en produccion.
- La cuantizacion NVFP4 de los expertos enrutados y del MTP puede degradar la calidad respecto al checkpoint BF16 original; no se han publicado evaluaciones comparativas de calidad.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento en dominios fuera del audio.
- El riesgo de alucinacion en tareas de audio-reasoning no esta cuantificado en la informacion disponible.
- El empaquetado tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no cuenta con validacion comunitaria extendida.
- El rendimiento medido corresponde exclusivamente a una RTX 5060 Ti 16 GB; el comportamiento en otras GPUs no esta verificado.
- El modelo requiere el runtime Rhyolite para cargar el formato `.rhyolite`, lo que limita la portabilidad frente a formatos estandar como GGUF o safetensors completos.

## Enlaces

- Hugging Face: https://huggingface.co/NESBES/Realtime1-Mini-Thinker-NVFP4-Rhyolite
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Repositorio Rhyolite: https://github.com/Nesbesss/rhyolite
