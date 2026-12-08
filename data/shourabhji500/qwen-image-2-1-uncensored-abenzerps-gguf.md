# Shourabhji500/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-Abenzerps-GGUF es una cuantizacion no oficial del modelo de generacion de imagenes Qwen/Qwen-Image-2.1, publicada por el usuario Shourabhji500 (con enlaces a archivos alojados bajo la cuenta abenzerps). El modelo base es un sistema text-to-image desarrollado por el equipo Qwen de Alibaba, y esta variante ofrece los pesos en formato GGUF y otros formatos cuantizados para su uso local en ComfyUI mediante el nodo ComfyUI-GGUF. La etiqueta "uncensored" indica que se ha eliminado o reducido el filtrado de contenido del modelo original, lo que permite generar imagenes sin las restricciones de seguridad habituales del modelo base.

El modelo cuenta con aproximadamente 7.115 millones de parametros en el transformer de difusion (segun los datos de safetensors del repo), y se distribuye acompanado de un text encoder basado en Qwen3-VL de 8B y un VAE especifico. El repositorio completo ocupa 105,2 GB e incluye multiples cuantizaciones que van desde BF16 (14,23 GB) hasta NVFP4 (4,20 GB) y MLX de 4 bits (4,00 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de generacion de imagenes de la familia Qwen sin depender de servicios en la nube, con opciones de cuantizacion agresivas que reducen los requisitos de VRAM. No obstante, al tratarse de una publicacion no oficial con licencia qwen-research y con la etiqueta "uncensored", presenta caveats importantes de licencia y de seguridad que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (transformer de difusion, familia Qwen-Image 2.1) |
| Parametros totales | 7.115.124.736 (transformer de difusion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | BF16, FP8, INT8 ConvRot, NVFP4, MLX 4/6/8 bits, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (licencia de investigacion de Qwen) |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un sistema de generacion de imagenes text-to-image de la familia Qwen, basado en un transformer de difusion con aproximadamente 7.115 millones de parametros. La variante publicada aqui es una cuantizacion de esos pesos originales, no un reentrenamiento: el autor indica que usa "the original upstream base weights" y ofrece tanto la version estandar como una version "uncensored" (UC) en la que presumiblemente se han relajado los filtros de contenido del modelo original.

El pipeline completo incluye tres componentes: el transformer de difusion (los archivos GGUF y safetensors cuantizados), un text encoder basado en Qwen3-VL de 8B (disponible en BF16, 17,53 GB, o INT8 ConvRot, 9,35 GB) y un VAE especifico de Qwen-Image 2.1 (676 MB en BF16). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica principal de esta publicacion es la disponibilidad de cuantizaciones muy agresivas (NVFP4, MLX 4-bit) que reducen el peso del transformer a unos 4 GB, facilitando su ejecucion en hardware de consumo.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Variante "uncensored" que elimina o reduce el filtrado de contenido del modelo original, permitiendo generar imagenes sin las restricciones de seguridad habituales.
- Integracion con ComfyUI mediante el nodo Unet Loader (GGUF) y el fork ComfyUI-GGUF de leejet.
- Soporte de multiples precisiones y formatos de cuantizacion para adaptarse a distintos presupuestos de memoria.
- Uso de un text encoder Qwen3-VL de 8B, lo que aporta comprension de prompts complejos y potencialmente capacidades multimodales en la codificacion de texto.
- Compatibilidad con Apple Silicon mediante las cuantizaciones MLX (4, 6 y 8 bits).
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues explicitas, al tratarse de un modelo de generacion de imagenes.

## Casos de uso

- Generacion de arte conceptual local: artistas y disenadores pueden ejecutar el modelo en su propia maquina con la cuantizacion Q4_K_M (4,60 GB) para iterar sobre conceptos visuales sin depender de servicios en la nube ni de cuotas de API.
- Prototipado de assets para videojuegos: el modelo puede generar imagenes de referencia para texturas, personajes o escenarios, y la cuantizacion NVFP4 (4,20 GB) permite integrarlo en estaciones de trabajo con GPUs de gama media.
- Investigacion en generacion de imagenes sin censura: la variante "uncensored" es adecuada para estudios academicos sobre sesgos, seguridad y comportamiento de modelos de difusion cuando se eliminan los filtros, siempre que se respete la licencia qwen-research.
- Creacion de contenido para redes sociales y marketing: con la cuantizacion FP8 (6,63 GB) o INT8 (6,76 GB) se puede generar imagenes de alta calidad en GPUs de consumo como la RTX 4090, agilizando la produccion de borradores visuales.
- Flujos de trabajo en ComfyUI para automatizacion: al integrarse con ComfyUI-GGUF, el modelo puede encadenarse con otros nodos (upscaling, inpainting, controlnet) para construir pipelines de generacion de imagenes automatizados y reproducibles.
- Experimentacion en Apple Silicon: las cuantizaciones MLX de 4, 6 y 8 bits (4,00, 5,78 y 7,56 GB) permiten ejecutar el modelo en Macs con memoria unificada, facilitando la experimentacion local sin GPU dedicada.
- Generacion de imagenes para datasets sinteticos: investigadores pueden usar el modelo para crear datasets de imagenes sinteticas con fines de entrenamiento o evaluacion, controlando la cuantizacion segun la fidelidad requerida.

## Benchmarks y rendimiento

La model card incluye una imagen de referencia a un benchmark del modelo base Qwen-Image-2.1 (`assets/Qwen-Image-2.1-Benchmark.png`), pero no se proporcionan los valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el transformer de difusion segun cuantizacion: BF16 ~14,23 GB; FP8 ~6,63 GB; INT8 ConvRot ~6,76 GB; NVFP4 ~4,20 GB; Q8_0 ~7,59 GB; Q6_K ~5,88 GB; Q5_K_M ~5,22 GB; Q4_K_M ~4,60 GB; Q4_0 ~4,15 GB; MLX 4-bit ~4,00 GB; MLX 6-bit ~5,78 GB; MLX 8-bit ~7,56 GB.
- A esa VRAM hay que sumar el text encoder (Qwen3-VL 8B: 17,53 GB en BF16 o 9,35 GB en INT8) y el VAE (676 MB), por lo que el consumo total es considerablemente mayor que el del transformer solo.
- GPU recomendadas: para la configuracion completa en BF16 se necesitan GPUs de 40-80 GB (A100, H100). Con cuantizaciones Q4_K_M o NVFP4 y text encoder INT8 el consumo total ronda los 14-15 GB, lo que permite usar RTX 4090 (24 GB) o RTX 4080 (16 GB) con margen ajustado.
- Cabe en GPUs de consumo: si, con las cuantizaciones mas agresivas (Q4_K_M, Q4_0, NVFP4) y el text encoder en INT8, en tarjetas de 16-24 GB. En tarjetas de 12 GB o menos es probable que no quepa el pipeline completo.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-GGUF (fork de leejet), que es el metodo documentado por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo de difusion de imagenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Abenzerps-GGUF (este) | ~7,1 B (transformer) | No aplica | qwen-research | GGUF, safetensors | Hugging Face, ComfyUI |
| Qwen/Qwen-Image-2.1 (base) | ~7,1 B (transformer) | No aplica | qwen-research | safetensors | Hugging Face oficial |
| Otras cuantizaciones GGUF de Qwen-Image-2.1 | ~7,1 B (transformer) | No aplica | qwen-research | GGUF | Repos de terceros en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal de esta publicacion frente al modelo base es la disponibilidad de cuantizaciones y la etiqueta "uncensored".

## Limitaciones y advertencias

- La licencia qwen-research restringe el uso comercial: es una licencia de investigacion, por lo que el uso en produccion comercial requiere revisar los terminos exactos y posiblemente obtener permisos adicionales del titular de los derechos.
- La variante "uncensored" elimina o reduce los filtros de seguridad del modelo original, lo que puede facilitar la generacion de contenido inapropiado, ofensivo o ilegal. Su uso conlleva responsabilidad legal y etica por parte del usuario.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar imagenes incoherentes, con artefactos, anatomia incorrecta o texto ilegible, especialmente con prompts complejos o cuantizaciones muy agresivas.
- Las cuantizaciones de 4 bits (Q4_K_M, Q4_0, NVFP4, MLX 4-bit) degradan la calidad de imagen respecto a BF16; el autor recomienda Q4_K_M como equilibrio, pero para maxima fidelidad hay que usar BF16 o FP8.
- El pipeline completo requiere el text encoder Qwen3-VL 8B y el VAE ademas del transformer, lo que eleva mucho los requisitos de memoria total frente al peso aislado del GGUF.
- Es una publicacion no oficial con 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad; no hay garantia de que los pesos esten correctamente convertidos ni de que la eliminacion de censura sea completa o consistente.
- No se dispone de informacion sobre sesgos especificos, idiomas soportados ni limitaciones de contexto del modelo base en la informacion proporcionada.
- El fork de ComfyUI-GGUF requerido (leejet) es distinto del mas extendido (city96); instalar el incorrecto provoca el error "Unknown model architecture!".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shourabhji500/Qwen-Image-2.1-Uncensored-Abenzerps-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio de archivos referenciado en la model card: https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork de leejet): https://github.com/leejet/ComfyUI-GGUF
