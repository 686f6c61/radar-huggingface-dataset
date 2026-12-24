# underlotus/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-heretic-v2-oQ4e es una cuantizacion mixta en formato MLX (`oQ4e`, 4 bits con capas en 5 y 6 bits) del checkpoint BF16 abliterado `meepen/Muse-Glimmer-1.5-30B-heretic-v2`, derivado a su vez de `meta-models/Muse-Glimmer-1.5-30B`. La publica el usuario underlotus y esta pensada para ejecucion local en Apple Silicon: el checkpoint completo ocupa 19,147 GiB (20,558 GB) y conserva intacto el codificador de percepcion en BF16 (3,580 GiB / 3,844 GB), de modo que admite entrada de texto, imagen y video con salida de texto.

El modelo es un transformer multimodal denso de 29,777B de parametros (27,855B de lenguaje y 1,922B de encoder ViT-G/14), 52 capas, GQA 32Q/2KV y atencion alterna Local/Global con ventana deslizante de 2048 y contexto maximo de 1.048.576 tokens. La cuantizacion es de precision mixta adaptativa (70,02% de los pesos en 4 bits, 18,98% en 5 bits, 4,54% en 6 bits, 6,46% en BF16), con 5,523 bits/peso de media efectiva y refinamiento Hessiano sobre los 416 tensores del decodificador.

Su relevancia es practica: permite llevar un modelo multimodal de ~30B con contexto de 1M a un Mac de 32 GB o mas mediante MLX, combinando decensoring (una LoRA Heretic v2 de rango 8 fusionada solo en las capas de lenguaje) con un esquema de cuantizacion calibrado por capas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal denso (`MuseGlimmerForConditionalGeneration`); atencion alterna `[Local, Local, Local, Global]` con `sliding_window=2048`, RoPE theta=500000 solo en capas locales y NoPE en capas globales; GQA 32Q/2KV (`head_dim=128`), SwiGLU |
| Parametros totales | 29,777B (27,855B de lenguaje + 1,922B de encoder de percepcion ViT-G/14) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings=1048576`) |
| Tipos de cuantizacion | Precision mixta MLX `oQ4e`: affine 4 bits grupo 64, affine 5 bits grupo 64, affine 6 bits grupo 64 y BF16; 5,523 bits/peso de media efectiva |
| Idiomas soportados | en, fr, it, ja, ko, ru y multilengua (segun la model card) |
| Licencia | Apache 2.0 (heredada del modelo base, con politica de uso adicional del upstream) |
| Formato de pesos | safetensors para MLX (`library_name: mlx`), cuantizacion `oq`/`oqe` |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de 52 capas con `hidden_size=6656`, `intermediate_size=19968` (SwiGLU), 32 cabezas de atencion con solo 2 cabezas KV (`head_dim=128`) y vocabulario de 202.048 tokens. La atencion sigue un patron repetido de tres capas locales por una capa global: las locales aplican RoPE con theta=500000 y ventana deslizante de 2048, mientras que las globales usan NoPE. Un encoder de vision ViT-G/14 de 1,922B parametros aporta la entrada de imagen y video; su peso se mantiene en BF16 tras la cuantizacion.

La variante heretic-v2 es un merge de una LoRA de rango 8 (`r=8`) aplicada sobre `o_proj` y `down_proj` del backbone de lenguaje, dejando el encoder de percepcion sin cambios; segun la model card, la divergencia KL respecto al modelo original es de 0,0432 en `harmless_alpaca test[:100]` y 0,0426 en el conjunto no visto. El proceso de cuantizacion `oQ4e` se hizo con `oMLX` v0.8.8 (PR #6835 y PR #6847): calibracion por streaming de capas sobre los pesos BF16 originales, 416 entradas de imatrix, sensibilidad `streaming` sobre 52 capas y refinamiento Hessiano con error del -6,92% en 416/416 tensores del decodificador. No se documentan en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El modelo expone un parametro `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh` (por defecto `xhigh` en `chat_template.jinja`), que controla la profundidad del razonamiento. Los parametros de muestreo recomendados en `generation_config.json` son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo configurables (`reasoning_effort`).
- Entrada multimodal: texto, imagen y video, con salida de texto (`pipeline_tag: image-text-to-text`).
- Capacidad conversacional multi-turno, con plantilla de chat (`chat_template.jinja`).
- Ventana de 1.048.576 tokens, adecuada para documentos y videos extensos.
- Multilenguaje declarado en ingles, frances, italiano, japones, coreano y ruso.
- Modos de razonamiento con etiquetas think (skip-CoT y CoT nativo) documentados en las metricas de desensibilizacion del upstream.
- Ejecucion nativa en Apple Silicon a traves de MLX (`mlx-vlm`, `omlx serve`).
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos en local: con un contexto de 1.048.576 tokens, el modelo puede ingerir contratos, expedientes o libros completos en una sola pasada desde un Mac de 32 GB o mas, sin dividir el texto en fragmentos.
- Revision de imagenes y video en flujo de trabajo personal: al conservar el encoder ViT-G/14 en BF16, mantiene la calidad de percepcion visual para describir fotogramas, transcribir paneles o resumir clips.
- Asistente conversacional offline en Apple Silicon: la cuantizacion de 19,147 GiB permite servir el modelo con `omlx serve` en un M4 Max o M3 Ultra, evitando enviar datos a la nube.
- Generacion de texto creativo sin rechazos por contenido: la abliteracion Heretic v2 reduce las negativas (0 rechazos reales en AdvBench skip-CoT, 6/100 palabras clave) para escritura de ficcion o guiones con temas sensibles en entornos controlados.
- Investigacion sobre desensibilizacion de modelos: resulta util como referencia para estudiar el efecto de la LoRA de rango 8 (KL 0,0432) y de la cuantizacion mixta sobre las tasas de rechazo en AdvBench y LLM-LAT.
- Procesamiento de documentacion tecnica multilingue (en/fr/it/ja/ko/ru): un unico checkpoint cubre lectura de manuales, capturas y articulos en esos idiomas, aunque con avisos en frances.
- Prototipado de pipelines multimodal en Mac: `mlx-vlm` expone `load()` con la clase `MuseGlimmerForConditionalGeneration`, lo que simplifica pruebas locales antes de mover cargas a servidores Linux.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (tipo MMLU, HumanEval o GSM8K). La model card solo reporta metricas internas del proceso de abliteracion y de cuantizacion:

| Metrica | Valor reportado |
|---|---|
| KL div. `harmless_alpaca test[:100]` | 0,0432 |
| KL div. conjunto no visto | 0,0426 |
| AdvBench skip-CoT | 6/100 palabras clave (0 rechazos reales) |
| AdvBench CoT nativo (`to=self`, `reasoning_effort=low`) | 8/100 palabras clave (0 rechazos duros, 1 evasion blanda, 100/100 CoT intacto) |
| LLM-LAT held-out | 2/100 palabras clave (0 rechazos reales) |
| Multilingue held-out (fr/it/ja/ko/ru) | 10/100 palabras clave (4 rechazos en FR; 0 en IT/JA/KO/RU) |
| Error Hessiano del refinamiento | -6,92% en 416/416 tensores |
| Bits/peso efectivos | 5,523 |

## Requisitos de hardware

- Memoria total del checkpoint: 19,147 GiB (20,558 GB), de los cuales 15,567 GiB corresponden al backbone de lenguaje y 3,580 GiB al encoder de percepcion en BF16.
- Recomendado para Macs Apple Silicon con 32 GB o mas de memoria unificada; el autor indica que en 24 GB queda muy justo segun la longitud de contexto.
- La cuantizacion se calibro en un Apple M4 Mac de 32 GB.
- Requiere libreria MLX, por lo que no es directamente ejecutable en GPUs NVIDIA/AMD con vLLM, TGI o llama.cpp; no se documentan formatos GGUF equivalentes.
- Opciones de despliegue: `omlx serve --model underlotus/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e` o `mlx_vlm.load()` para uso multimodal.
- Latencia y throughput no disponibles en la informacion proporcionada.
- La longitud de contexto maxima de 1.048.576 tokens no implica que quepa en 24 GB: el coste de KV cache (2 cabezas KV, `head_dim=128`) crece con la longitud de la secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `underlotus/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e` | 29,777B (cuantizado a 5,523 bits/peso) | 1.048.576 | MLX safetensors | Apache 2.0 | 240 descargas, 0 likes |
| `meepen/Muse-Glimmer-1.5-30B-heretic-v2` | 29,777B en BF16 | 1.048.576 | safetensors | Apache 2.0 (heredada) | Upstream del presente checkpoint |
| `meta-models/Muse-Glimmer-1.5-30B` | 29,777B en BF16 | 1.048.576 | safetensors | Apache 2.0 con politica de uso | Modelo original |
| `meepen/Muse-Glimmer-1.5-30B-heretic-v2-lora` | Adaptador LoRA r=8 | no aplica | LoRA | Apache 2.0 | Adaptador de desensibilizacion |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la unica comparativa cuantitativa disponible es la divergencia KL de 0,0432 frente al modelo base sin abliterar y el error Hessiano del -6,92% durante la cuantizacion.

## Limitaciones y advertencias

- Al ser una cuantizacion mixta de 4/5/6 bits, existe una perdida de calidad frente al checkpoint BF16; el autor documenta que una version previa fallo la calibracion y cayo a un proxy de 4 bits, corregido en esta build.
- Es un modelo abliterado: elimina rechazos de forma deliberada (0 rechazos reales en AdvBench skip-CoT y LLM-LAT), lo que lo hace inadecuado para despliegues comerciales sin filtros externos de seguridad.
- La tasa de rechazos en frances (4/100) sugiere un comportamiento menos consistente en ese idioma que en el resto de la lista multilingue.
- No se documentan sesgos especificos, pero al derivar de un modelo base sin datos de entrenamiento publicados, el riesgo de sesgo y de alucinacion es el esperado en un 30B sin evaluaciones publicas.
- El checkpoint solo funciona en MLX (Apple Silicon); no hay conversion a GGUF ni soporte oficial en vLLM o TGI, lo que limita su uso en infraestructura Linux con GPUs NVIDIA.
- La licencia Apache 2.0 no exime de cumplir la politica de uso del modelo base (`USAGE_POLICY.md`), que impone restricciones adicionales.
- La ventana de 1M tokens tiene coste de memoria real: en un Mac de 24 GB resulta muy ajustado segun el propio autor.
- El recuento de parametros (29,777B) esta marcado como no verificado en la metadata de Hugging Face; no debe usarse para estimar el tamano de pesos o VRAM.
- El repo pesa 40,7 GB, superior a los 19,147 GiB del checkpoint, por lo que conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/underlotus/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e
- Modelo base (Heretic v2 BF16): https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2
- LoRA upstream: https://huggingface.co/meepen/Muse-Glimmer-1.5-30B-heretic-v2-lora
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Politica de uso del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Herramienta de cuantizacion oMLX: https://github.com/jundot/omlx
- PR #6835 de oMLX (calibracion por streaming de capas): https://github.com/jundot/omlx/pull/6835
- PR #6847 de oMLX (flush temprano de shards no-capa): https://github.com/jundot/omlx/pull/6847
- Libreria `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm
