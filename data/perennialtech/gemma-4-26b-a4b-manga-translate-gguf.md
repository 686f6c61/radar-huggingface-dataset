# perennialtech/gemma-4-26b-a4b-manga-translate-gguf

## Resumen

Gemma 4 26B A4B Manga Translate (GGUF) es un ajuste fino del checkpoint `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` publicado por perennialtech, orientado exclusivamente a la traduccion de paginas de manga y comic de japones, chino y coreano al ingles. El modelo se distribuye en formato GGUF Q4_0 (con embeddings de tokens en Q6_K) y se integra en Koharu, la herramienta de traduccion del mismo autor, mediante un contrato de mensajes JSON estricto.

Su relevancia radica en que combina un modelo multimodal de gran tamano (25.233.142.046 parametros totales segun los metadatos del Hub) con un formato de salida estructurado y decodificacion greedy sin razonamiento, lo que permite traducir paginas completas con segmentos indexados en una sola pasada. No esta pensado como modelo de chat generalista, sino como un componente especializado de un pipeline de traduccion visual.

El checkpoint conserva el torre de vision y el proyector multimodal del modelo base sin modificar, e incluye un `mmproj-BF16.gguf` (1,11 GiB) identico al publicado por Google. El repositorio completo ocupa 15,6 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4) con mezcla de expertos; torre de vision y proyector multimodal heredados del modelo base |
| Parametros totales | 25.233.142.046 (metadatos del Hub) |
| Parametros activos | 4B (segun la nomenclatura A4B del checkpoint base) |
| Longitud de contexto | No disponible en la informacion proporcionada; la configuracion de ejemplo de `llama-server` usa `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_0 (embeddings de tokens en Q6_K); proyector multimodal en BF16 |
| Idiomas soportados | Ingles, japones, chino y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-26b-a4b-manga-translate-q4_0.gguf` y `mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, un checkpoint multimodal con cuantizacion consciente del entrenamiento (QAT) y una nomenclatura que indica 26B de parametros totales con 4B activos, lo que corresponde a una arquitectura de mezcla de expertos (MoE). El proceso de ajuste fino del autor no se detalla en la model card: no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable esta en el postprocesado y exportacion: los pesos se exportaron a Q4_0 GGUF con 658 tensores y embeddings de tokens en Q6_K, y se mantuvo el proyector multimodal upstream en BF16 porque, segun el autor, cuantizarlo (por ejemplo a Q8_0) degrada la precision del texto visual y de la escena. El modelo esta especializado en generar JSON estructurado para traduccion de paginas, con decodificacion greedy y sin modo de razonamiento (`--temp 0 --reasoning off --reasoning-budget 0`).

## Capacidades

- Traduccion de paginas de manga y comic de japones, chino y coreano al ingles con salida en JSON indexado por segmentos.
- Comprension multimodal de imagen y texto (pipeline `image-text-to-text`): recibe la imagen de la pagina y un mensaje JSON con los segmentos a traducir.
- Generacion de JSON estricto compatible con `json_schema` en `llama.cpp`.
- Conversacion multi-turno segun los tags del repositorio, aunque el autor advierte que no es un modelo de chat de proposito general.
- Capacidad de ahorro de VRAM en GPUs de 10-12 GB mediante offload de expertos MoE a RAM del sistema (`-ncmoe 30 --moe-cache-mib`).
- Compatibilidad con decodificacion especulativa usando el modelo borrador MTP Q4_0 de Gemma 4 26B-A4B de Google.
- Soporte multilingue en ingles, japones, chino y coreano (los cuatro idiomas declarados en los metadatos).

## Casos de uso

- Traduccion automatizada de paginas de manga en Koharu: el modelo recibe la imagen de la pagina y un JSON con los segmentos numerados, y devuelve un objeto `translations` con las traducciones al ingles; es el caso de uso principal para el que fue ajustado.
- Localizacion de comics de origen japones, chino o coreano al mercado angloparlante: el formato JSON indexado facilita reconstruir el texto en las bocadillos y cartelas sin perder la correspondencia con el segmento original.
- Integracion en pipelines editoriales de referencia de tipos: la salida JSON con claves numeradas se puede mapear directamente a las cajas de texto detectadas por un OCR previo.
- Servicio OpenAI-compatible de traduccion visual: desplegado con `llama-server` y `KOHARU_TRANSLATORS=openai-compatible`, expone un endpoint multimodal consumible por otras herramientas.
- Traduccion asistida con contexto: el campo `context` del mensaje JSON permite pasar contexto adicional de la pagina o de capitulos previos para mejorar la coherencia terminologica.
- Investigacion sobre traduccion visual con modelos MoE cuantizados: sirve como referencia de un pipeline completo (deteccion de texto, JSON estricto, decodificacion greedy) en entornos con VRAM limitada gracias al offload de expertos.
- Procesado por lotes en CPU/GPU mixta: con `-ncmoe 30` y cache de expertos en RAM, se pueden servir paginas en equipos de 10-12 GB de VRAM sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_0 pesa 13,45 GiB y el proyector BF16 1,11 GiB, por lo que la carga completa de pesos y proyector ronda los 14,5-15 GB; con KV cache y buffers de contexto el consumo efectivo es mayor.
- GPU recomendadas: no especificadas por el autor; por tamano, GPUs con 24 GB o mas (RTX 4090, A10G, L4 de 24 GB, A100, H100) pueden alojar el modelo completo con `-ngl 999`.
- Cabe en GPU de consumo con 24 GB (RTX 4090) de forma holgada; en GPUs de 10-12 GB es posible mediante offload de expertos MoE a RAM del sistema con `-ncmoe 30 --moe-cache-mib <MiB>`, manteniendo atencion, capas densas, KV cache y proyector en GPU.
- Opciones de despliegue: `llama.cpp` / `llama-server` (documentado por el autor con flags concretos), `-fa on` para flash attention, `-ctk f16 -ctv f16` para KV cache; no se mencionan vLLM, Ollama ni TGI como soportados.
- Decodificacion especulativa opcional con el borrador MTP `mtp-gemma-4-26B-A4B-it.gguf` (`--spec-draft-n-max 2 --spec-draft-p-min 0.20`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B A4B Manga Translate (este) | 25.233.142.046 totales, 4B activos | No disponible (ejemplo con 8192) | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized (base) | 26B totales, 4B activos | No disponible | Sin datos en esta ficha | Apache 2.0 | Hugging Face (checkpoint base) |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf (upstream GGUF) | 26B totales, 4B activos | No disponible | Sin datos en esta ficha | Apache 2.0 | GGUF en Hugging Face |

La comparativa se limita al modelo base y su exportacion GGUF upstream, ya que no se dispone de datos de otros modelos de traduccion de manga en la informacion proporcionada. La diferencia clave de este checkpoint es el ajuste fino para el contrato JSON de Koharu y la configuracion de decodificacion greedy sin razonamiento.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo esta especializado en traduccion de paginas con JSON estructurado y no debe usarse como modelo de chat de proposito general.
- Requiere decodificacion greedy sin modo de razonamiento (`--temp 0 --reasoning off --reasoning-budget 0`); otros ajustes de muestreo pueden degradar la calidad.
- El proyector multimodal debe mantenerse en BF16: cuantizarlo a Q8_0 o similar reduce la precision en texto visual y escena.
- Los tokens 623, 885, 6791, 4119 y 11058 terminan en comilla doble ASCII sin escapar y pueden truncar prematuramente las cadenas JSON bajo `json_schema`; el autor los sesga a `-inf` como medida correctiva, lo que es un caveat de robustez del pipeline.
- Solo traduce al ingles desde japones, chino y coreano; no cubre otros pares de idiomas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad de traduccion frente a alternativas.
- Riesgo de alucinacion en la reconstruccion de texto de bocadillos, comun en modelos multimodales de este tipo; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no se documentan sesgos conocidos en la model card.
- La licencia es Apache 2.0, lo que permite uso comercial, pero el modelo deriva de los checkpoints de Google y se incluye un fichero NOTICE con atribuciones que deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/gemma-4-26b-a4b-manga-translate-gguf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- GGUF upstream: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Repositorio Koharu: https://github.com/perennialtech/koharu
- Licencia del modelo: https://ai.google.dev/gemma/docs/gemma_4_license
