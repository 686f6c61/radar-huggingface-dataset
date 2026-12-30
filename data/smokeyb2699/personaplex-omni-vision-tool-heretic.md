# smokeyb2699/personaplex-omni-vision-tool-heretic

## Resumen

PersonaPlex-Omni (variante "heretic", cuantizada a 4 bits) es un checkpoint unificado publicado por el usuario smokeyb2699 que integra cuatro subsistemas neuronales en un unico estado `safetensors` particionado en 5 fragmentos (8,29 GiB, repositorio de 11,8 GB). Combina PersonaPlex-7B (Helium-7B con un Depformer de 6 capas procedente del linaje Moshi/Mimi de Kyutai y NVIDIA), el codec de audio neuronal Mimi a 24 kHz, el backbone vision-lenguaje Qwen2.5-VL-3B-Instruct adaptado para uso agentico con 13 herramientas, y un modulo de fusion cruzada `CrossSpaceFusionProjector` de 33,6 millones de parametros. El objetivo es ofrecer un unico artefacto autocontenido que cubra vision, llamada a herramientas y voz bidireccional de baja latencia, sin dependencias de repositorios con acceso restringido en tiempo de carga.

La relevancia tecnica esta en la agregacion: el checkpoint incorpora ediciones de "ablacion direccional" (herramienta Heretic) aplicadas directamente sobre las matrices de atencion, junto con cuantizacion NF4 de 4 bits en los bloques LLM y FP16 en el codificador visual. Todo ello se expone mediante el codigo personalizado `modeling_personaplex_omni.py`, cargado con `transformers` y `local_files_only=True`.

Se trata de una publicacion experimental con 0 descargas y 0 "likes", creada el 29 de diciembre de 2026, por lo que debe tratarse como un artefacto de investigacion sin validacion comunitaria ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida multimodal: LLM transformer (Helium-7B con Depformer de 6 capas) + codec neural Mimi + backbone VLM Qwen2.5-VL-3B + proyector de fusion cruzada con atencion Perceiver |
| Parametros totales | No disponible de forma agregada; el proyector declara 33,6 M parametros y el backbone VLM es Qwen2.5-VL-3B |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (matrices Helium y LLM del VLM) y FP16 (ViT del VLM); el codec Mimi se conserva en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Other (NVIDIA Open Model License Agreement para PersonaPlex-7B/Moshi/Mimi; Apache-2.0 para Qwen2.5-VL-3B) |
| Formato de pesos | `safetensors` particionado en 5 fragmentos (8,29 GiB); se anuncian tambien tags `gguf` |

## Arquitectura y entrenamiento

El checkpoint agrupa cuatro prefijos de tensores en un unico diccionario de estados: `personaplex.*` (3295 tensores), `mimi.*` (318 tensores), `vlm.*` (2192 tensores) y `fusion_projector.*` (12 tensores). El subsistema `personaplex.*` deriva de PersonaPlex-7B, basado en Helium-7B mas un Depformer de 6 capas, e incorpora la "ablacion direccional" de Heretic Trial #3 (KL=0,0175, reduccion de separabilidad del 95,95 %) fundida en 64 matrices de Helium y cuantizacion NF4. El subsistema `mimi.*` es el codificador/decodificador neuronal Mimi a 24 kHz con tramas de 12,5 Hz, mantenido en FP32.

El subsistema `vlm.*` parte de Qwen2.5-VL-3B-Instruct, con SFT mediante LoRA registrado como una caida de 0,5202 a 0,0026 en la metrica de perdida, una edicion Heretic Trial #10 (KL=0,0746, reduccion de separabilidad del 95,31 %), una plantilla de llamada a herramientas estilo Hermes para la etiqueta tool_call, LLM cuantizado en NF4 y ViT en FP16. Por ultimo, `fusion_projector.*` implementa un `CrossSpaceFusionProjector` de 33,6 M parametros con atencion cruzada Perceiver con `K=16` y un MLP GELU `2048->4096->4096`, con la perdida de entropia cruzada descendiendo de 9,9619 a 2,8092. No se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento mediante el backbone Qwen2.5-VL-3B integrado.
- Entrada visual: el ViT en FP16 permite procesar imagenes dentro del flujo unificado.
- Llamada a herramientas y function calling con plantilla Hermes y 13 herramientas declaradas.
- Razonamiento agentico de multiples pasos entre el VLM y el modulo de fusion.
- Traduccion de la respuesta textual a voz de 24 kHz con el codec Mimi.
- Voz bidireccional (full-duplex) a 24 kHz con 12,5 tramas por segundo, caracteristica heredada de PersonaPlex/Moshi.
- Control de voz mediante "voice prompts" (el ejemplo usa `NATF2.pt`).
- Fusion multimodal: el proyector lleva la representacion del VLM al espacio del LLM de voz.
- No se documentan capacidades multilingues explicitas.

## Casos de uso

- Asistente de voz en tiempo real: la ruta `respond_omni()` convierte una respuesta textual en audio WAV a 24 kHz con el codec Mimi, lo que permite construir un asistente hablado de baja latencia sobre una unica carga de modelo.
- Atencion al cliente con voz y llamada a herramientas: el VLM puede invocar las 13 herramientas declaradas y el modulo de fusion entrega la respuesta oral, de modo que el agente consulta un backend y verbaliza el resultado en una sola pila.
- Automatizacion de calculos y consultas: la propia model card demuestra el caso "Calculate 83 * 12 + 7 and speak the result", ilustrando el uso como asistente que resuelve y locuta la salida.
- Demostraciones de vision conversacional: al incluir un ViT FP16, se puede describir o razonar sobre una imagen y verbalizar la respuesta con voz.
- Prototipado de agentes integrados en un solo artefacto: para entornos con acceso restringido a Hugging Face, el checkpoint evita resolver repositorios dependientes de red al cargar (`local_files_only=True`).
- Investigacion sobre ediciones ablativas: al llevar fusionadas las ediciones Heretic Trial #3 y #10 con sus metricas de KL y separabilidad, sirve como referencia para estudiar el efecto de la ablacion direccional combinada con cuantizacion de 4 bits.
- Despliegue en infraestructura local: el repositorio de 11,8 GB y los 8,29 GiB de pesos pueden residir en un disco y cargarse en una GPU unica sin llamadas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos reportados son las metricas de entrenamiento y edicion descritas en la model card, recogidas en la tabla siguiente:

| Metrica | Valor |
|---|---|
| Heretic Trial #3 (Helium): KL | 0,0175 |
| Heretic Trial #3 (Helium): reduccion de separabilidad | 95,95 % |
| Heretic Trial #10 (VLM): KL | 0,0746 |
| Heretic Trial #10 (VLM): reduccion de separabilidad | 95,31 % |
| LoRA SFT del VLM | 0,5202 -> 0,0026 |
| Perdida de entropia cruzada (proyector) | 9,9619 -> 2,8092 |

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 8,29 GiB en safetensors; en FP16 equivaldria a un presupuesto sensiblemente mayor, por lo que se recomienda reservar al menos 12-16 GB de VRAM para inferencia con 4 bits.
- GPU recomendadas: NVIDIA A100 y H100 para uso estable en produccion; tarjetas con 16 GB o mas, como RTX 4090, pueden ser suficientes para los pesos, aunque la latencia de audio en tiempo real no esta documentada.
- GPU de consumo: cabe tecnicamente en RTX 4090 y, en el limite, en GPUs de 12-16 GB; en tarjetas de 8 GB no cabe sin descargar shards.
- Opciones de despliegue: el modelo se carga con `transformers` y el codigo personalizado `modeling_personaplex_omni.py` (etiquetado como `custom_code`). Los tags `gguf` y `endpoints_compatible` apuntan a formatos adicionales, pero no se documentan ni llama.cpp ni Ollama ni vLLM en la informacion.
- Latencia y throughput renovados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PersonaPlex-Omni (Heretic 4-bit) | Hibrida: Helium-7B + Mimi + Qwen2.5-VL-3B + proyector | No disponible en agregado (VLM de 3B + proyector de 33,6 M) | No disponible | Other (NVIDIA Open Model License + Apache-2.0) | Publico, 0 descargas |
| nvidia/personaplex-7b-v1 | Helium-7B con Depformer y Mimi | 7B | No disponible | NVIDIA Open Model License Agreement | Publico |
| Qwen/Qwen2.5-VL-3B-Instruct | Transformer vision-lenguaje | 3B | No disponible | Apache-2.0 | Publico |
| Kyutai Moshi / Mimi | LLM + codec neural para voz full-duplex | No disponible | No disponible | Apache-2.0 / CC-BY-4.0 | Publico |

## Limitaciones y advertencias

- Modelo experimental recien publicado: 0 descargas, 0 "likes" y sin validacion externa; no debe asumirse rendimiento estable.
- No se han publicado benchmarks estandar (MMLU, HumanEval, etc.), y las unicas metricas son de entrenamiento.
- La licencia "other" impone condiciones combinadas de NVIDIA Open Model License Agreement y Apache-2.0; conviene revisar las obligaciones antes de cualquier uso comercial.
- Las ediciones Heretic de ablacion direccional estan disenadas para reducir la separabilidad de representaciones, lo que puede afectar a la coherencia de la salida y no implica una mejora de rendimiento demostrada.
- La cuantizacion NF4 de 4 bits introduce perdida adicional de precision, no medida en la informacion disponible.
- No se documentan idiomas soportados, extension de contexto, sesgos conocidos ni mitigaciones.
- El checkpoint depende de codigo personalizado (`custom_code`); la carga esta ligada a la version de `transformers` y al archivo `modeling_personaplex_omni.py`.
- No se detalla si el modelo genera audio de forma estable en conversaciones largas ni si la latencia full-duplex cumple requisitos de tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/smokeyb2699/personaplex-omni-vision-tool-heretic
- Repositorio base de PersonaPlex-7B: `nvidia/personaplex-7b-v1` (referenciado en la model card, sin URL explicita)
- Repositorio base del VLM: `Qwen/Qwen2.5-VL-3B-Instruct` (referenciado en la model card, sin URL explicita)
- Moshi y Mimi de Kyutai (referenciados en la model card, sin URL explicita)
- No se encontraron en la informacion disponible papers, blogs, demos ni otros repositorios adicionales.
