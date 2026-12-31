# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF es una redistribución en formato GGUF del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), publicada por el usuario onemunanoyo. Se trata de un modelo MoE de 95.192.439.439 parámetros totales con 6.7B activos por token, que mantiene los expertos enrutados nativos en MXFP4 y la cabeza MTP (multi-token prediction) sin modificar bit a bit. La variante "Abliterated" implica una edición orientada a reducir rechazos, aunque la model card no registra qué capas o tensores se editaron.

El modelo resuelve el despliegue local de un MoE de gran tamaño en hardware de consumo o servidores modestos: ofrece dos presets con sharding y cuantización del tronco (BF16 sin pérdida o Q8_0) mientras conserva los expertos MXFP4 originales. Es relevante ahora porque Mistral 5 Nano es un checkpoint preview de referencia en el ecosistema Mistral, con soporte multimodal image-text-to-text, razonamiento configurable mediante effort y un template de chat v15 compatible con JSON Schema.

El pipeline declarado es image-text-to-text, con soporte para 46 idiomas según las etiquetas del Hub y la model card (europeos, asiáticos, árabe, persa, nepalí, etc.). La publicación tiene 13.260 descargas y 2 likes en el momento de redactar esta ficha, y el repositorio ocupa 200.8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (NemoChonk, Mistral 5 Nano Preview) con cabeza MTP |
| Parametros totales | 95.192.439.439 (según metadatos del Hub) |
| Parametros activos | 6.7B (según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: preset `BF16_MXFP4` (tronco BF16 sin pérdida + expertos MXFP4 nativos) y preset `MXFP4_MOE` (tronco Q8_0 + expertos MXFP4 nativos) |
| Idiomas soportados | 46 (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (dos presets, cada uno en 2 shards) |

## Arquitectura y entrenamiento

Se trata de un transformer de mezcla de expertos (MoE) con 95.192.439.439 parámetros totales y 6.7B activos por token. La model card indica que la cabeza MTP (multi-token prediction) se conserva intacta en los GGUF, lo que permite decodificación especulativa o predicción multi-token según el runtime. Los expertos enrutados utilizan el formato nativo MXFP4, que se copia bit a bit sin recuantización en ambos presets; la diferencia entre presets reside únicamente en el tronco (BF16 sin pérdida frente a Q8_0).

No se proporciona información de entrenamiento en la model card: no se indica número de tokens, composición del dataset, ni si hubo RLHF o DPO. Tampoco se registran las capas y tensores concretos que sufrieron la edición "abliterated": la tabla de tenores editados aparece como "Not recorded". Sí se certifica que 56 tensores congelados se verificaron con 0 bytes mutados (SHA-256 PASS). El template de chat v15 embebido soporta OpenAI `response_format` (`json_schema` / `json_object`), fallback de `message.reasoning` y normalización de marcadores multimedia. El razonamiento se controla mediante `"chat_template_kwargs": {"reasoning_effort": "low"}`, con valores `"low"`, `"high"` y `"max"`.

## Capacidades

- Generación de texto conversacional con pipeline image-text-to-text (entrada de imagen y texto).
- Razonamiento configurable por nivel de esfuerzo (`low`, `high`, `max`) mediante el template de chat.
- Predicción multi-token (cabeza MTP preservada), aprovechable por runtimes con decodificación especulativa.
- Salida estructurada compatible con `response_format` de tipo `json_schema` y `json_object`.
- Soporte multilingüe en 46 idiomas, incluyendo europeos, asiáticos, árabe, persa y lenguas de la India.
- Integración con llama.cpp (`llama-cli` y `llama-server`) con `--jinja` para activar el template embebido.
- Carga automática de shards divididos sin necesidad de merge.
- Descarga parcial de capas MoE a RAM de CPU mediante `-ncmoe N` para reducir requisitos de VRAM.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue local de un MoE de 95B en estaciones de trabajo: los presets GGUF (53-58 GB en disco) y la opción `-ncmoe 16` permiten mantener el tronco activo en GPU y offload de expertos a RAM, algo inviable con el checkpoint original en BF16.
- Inferencia estructurada en servidores ligeros: el template v15 con `json_schema` y `json_object` permite respuestas JSON validadas en endpoints HTTP con `llama-server`.
- Aplicaciones multimodales de descripción y análisis de imágenes: el pipeline image-text-to-text cubre tareas de conversación sobre imágenes con texto de apoyo en 46 idiomas.
- Atención al cliente multilingüe: el soporte de 46 idiomas permite atender consultas en europeo, asiático y árabe con un único punto de despliegue.
- Evaluación de sensibilidad y rechazos: al tratarse de una variante abliterated, es útil para estudiar cómo cambia el comportamiento ante temas sensibles respecto al checkpoint upstream.
- Experimentación con decodificación especulativa: la cabeza MTP conservada bit a bit permite probar métodos multi-token prediction en runtimes que la soporten.
- Prototipado de agentes con razonamiento graduado: el control de `reasoning_effort` entre `low`, `high` y `max` ajusta el coste de cómputo en pipelines de varias iteraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia un archivo `EVALUATION.md` con tablas completas, pero su contenido no se incluye en los datos proporcionados; la evaluación registrada utilizó `reasoning_effort="low"` sobre llama.cpp, sin valores numéricos disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los tamaños de archivo son 58.02 GB (54.04 GiB) para `BF16_MXFP4` y 53.38 GB (49.72 GiB) para `MXFP4_MOE`; la model card advierte que estas cifras no equivalen a requisitos de RAM o VRAM.
- Con `-ncmoe 16` se puede operar con GPUs de 24-48 GB de VRAM más RAM del sistema, manteniendo el tronco activo en GPU y descargando expertos enrutados de MoE a la CPU.
- GPU recomendadas: no disponibles de forma específica en la información proporcionada; el rango objetivo indicado por el autor es 24-48 GB de VRAM con offload a RAM.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`), con una build reciente que incluya el soporte de la arquitectura NemoChonk (PR #35025 o posterior) y el flag `--jinja` obligatorio. No se mencionan vLLM, Ollama ni TGI para los GGUF; para el checkpoint safetensors existe una publicación separada en formato vLLM/Mistral.
- Latencia y throughput: no disponibles; la evaluación del autor se realizó con `reasoning_effort="low"` pero sin métricas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF | 95.19B / 6.7B | no disponible | GGUF (BF16_MXFP4, MXFP4_MOE) | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | no disponible | no disponible | safetensors (checkpoint upstream) | mistral-5-ecosystem-open-weight-license (upstream) |
| onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated (safetensors) | no disponible | no disponible | safetensors (vLLM / Mistral) | mistral-5-ecosystem-open-weight-license |

No se han facilitado modelos de terceros comparables en la misma categoría; los únicos puntos de comparación disponibles son el checkpoint upstream de Mistral y la versión en safetensors del propio autor.

## Limitaciones y advertencias

- La edición "abliterated" no registra qué capas ni tensores se modificaron; no se puede saber a priori qué comportamiento se alteró, lo que introduce riesgo en entornos sujetos a políticas de contenido.
- Riesgo de alucinación inherente a modelos de lenguaje; no se aportan datos de evaluación que acoten el riesgo en esta versión editada.
- Al ser un checkpoint preview del upstream, su estabilidad y calidad final pueden cambiar en versiones posteriores.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones adicionales de la familia Mistral 5; se debe consultar el archivo `LICENSE` incluido antes de uso comercial.
- La longitud de contexto no está documentada; no debe asumirse la del checkpoint upstream sin verificación.
- Los tamaños de los shards son de disco y no de VRAM; el modelo completo no cabe en GPUs de consumo individuales sin offload `-ncmoe`.
- Requiere una build reciente de llama.cpp con soporte de la arquitectura NemoChonk (PR #35025 o posterior); versiones anteriores fallarán al cargarlo.
- No se documenta soporte de tool calling ni agentes, pese al formato estructurado JSON.
- El repositorio de 200.8 GB incluye los dos presets; descargar solo el preset necesario para evitar consumo innecesario.

## Enlaces

- [Repositorio GGUF en Hugging Face](https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF)
- [Checkpoint base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Checkpoint safetensors del autor](https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated)
- [USAGE.md](https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF/blob/main/USAGE.md)
- [EVALUATION.md](https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF/blob/main/EVALUATION.md)
- [SHA-256 checksums](https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF/blob/main/SHA256SUMS)
- [Manifest](https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF/blob/main/MANIFEST.json)
- [Licencia](https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF/blob/main/LICENSE)
- [Apoyo en Ko-fi al autor](https://ko-fi.com/onemunanoyo)
