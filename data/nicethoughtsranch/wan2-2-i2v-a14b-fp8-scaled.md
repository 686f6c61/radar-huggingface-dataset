# NiceThoughtsRanch/Wan2.2-I2V-A14B-fp8-scaled

## Resumen

Wan2.2-I2V-A14B-fp8-scaled es un espejo (mirror) del checkpoint de generacion de video a partir de imagen (image-to-video) Wan 2.2 A14B en su variante fp8-scaled para ComfyUI, subido por NiceThoughtsRanch el 20 de diciembre de 2026 desde un banco de preservacion propio. El paquete incluye los dos expertos de ruido del modelo (high-noise y low-noise) que conforman el checkpoint MoE original de 14.000 millones de parametros.

El modelo original lo desarrolla Wan-AI y la conversion a fp8-scaled procede de la linea de repack de Comfy-Org. Se trata de un modelo de difusion destinado a animar imagenes fijas generando secuencias de video; la version fp8 reduce el peso en disco y en VRAM respecto al checkpoint en fp16, facilitando su ejecucion en GPU de gama alta para consumidores y en entornos ComfyUI.

El repo ocupa 28,6 GB (dos ficheros safetensors de 14.294.742.832 bytes cada uno), no registra descargas ni likes, y la model card no incluye informacion sobre contexto, idiomas, benchmarks ni datos de entrenamiento. Su relevancia radica en ser una copia verificable (hashes SHA-256 publicados) de un artefacto de difusion de video de uso practico en pipelines ComfyUI bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (image-to-video) con mezcla de expertos de ruido (MoE), dos expertos: high-noise y low-noise |
| Parametros totales | A14B (aproximadamente 14.000 millones, segun denominacion del checkpoint) |
| Parametros activos | No disponible (la denominacion A14B sugiere activacion parcial, pero la model card no detalla el numero exacto) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; no aplica ventana de contexto) |
| Tipos de cuantizacion | fp8-scaled (unica variante distribuida en este repo) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ComfyUI diffusion_models), dos ficheros: `wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors` y `wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors` |

## Arquitectura y entrenamiento

La model card describe unicamente la estructura de distribucion: un checkpoint image-to-video A14B dividido en dos expertos de ruido (high-noise y low-noise) empaquetados para ComfyUI en formato fp8-scaled. El prefijo "A14B" y la existencia de dos expertos indican una arquitectura de difusion con mezcla de expertos en la que cada experto opera en una fase distinta del proceso de denoising; no se ofrece informacion sobre el numero de capas, el mecanismo de atencion, el tokenizador de texto, el VAE de video ni el scheduler.

No hay datos sobre volumen de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas. La model card se limita a documentar la procedencia (un banco de preservacion de ComfyUI, `p-home-phaedrus-comfyui`), los hashes SHA-256 y los tamanos de cada fichero, y clasifica el artefacto como "COMFYUI-REFERENCE". Los ficheros fp8-scaled proceden del repack de Comfy-Org a partir del modelo original de Wan-AI.

## Capacidades

- Generacion de video a partir de una imagen fija (image-to-video): anima una imagen de entrada produciendo una secuencia de video.
- Dos expertos de ruido (high-noise y low-noise) que se aplican en fases complementarias del proceso de difusion segun indica la model card.
- Integracion directa en ComfyUI como diffusion_model (etiqueta `comfyui` en el repo).
- Capacidades de generacion de texto, razonamiento, codigo, matematicas o vision: no disponibles (no es un modelo multimodal de lenguaje; es un modelo de difusion de video).
- Tool calling / function calling, modo agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles.
- Modo thinking o audio: no disponibles.

## Casos de uso

- Animacion de fotos de producto para comercio electronico: a partir de una imagen fija de catalogo se genera un clip corto que muestra el producto en movimiento; el modelo encaja porque su tarea nativa es image-to-video.
- Creacion de contenido para redes sociales: convertir una ilustracion o fotografia en un video de corta duracion para publicar; el repo incluye las dos fases de ruido listas para ComfyUI, sin necesidad de recomponerlas manualmente.
- Prototipado de storyboards: animar keyframes dibujados a mano para previsualizar secuencias antes de producir; el formato fp8-scaled reduce el coste de iteracion frente al checkpoint fp16.
- Produccion audiovisual en estudio con ComfyUI: el artefacto esta clasificado como COMFYUI-REFERENCE y puede cargarse directamente en la carpeta `models/diffusion_models` del flujo de trabajo.
- Preservacion y archivo de modelos: el espejo publica hashes SHA-256 y tamanos verificables de cada fichero, lo que permite comprobar integridad al restaurar el modelo en otra maquina.
- Investigacion sobre arquitecturas MoE en difusion de video: al separar y distribuir los dos expertos de ruido, permite estudiar el impacto de cada fase de denoising de forma independiente.
- Reproducibilidad de resultados: cualquier equipo puede descargar el mismo artefacto (licencia Apache-2.0) y verificar por hash que coincide con el checkpoint usado en un experimento previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con dos ficheros fp8 de aproximadamente 14,3 GB cada uno, el conjunto completo ronda 28,6 GB en disco, por lo que la VRAM necesaria para cargar ambos expertos a la vez sera del orden de decenas de GB (no confirmado por el autor).
- GPU recomendadas: no disponibles (el autor no indica GPU objetivo). La carga en memoria de dos ficheros de ~14 GB sugiere GPU de datacenter (A100, H100) o GPU de gama alta con suficiente VRAM si se cargan los expertos secuencialmente.
- Cabezo en GPU de consumidor: no disponible; dos ficheros de 14,3 GB cada uno exceden la VRAM de tarjetas de 24 GB si se cargan simultaneamente, pero podria ser viable con carga secuencial de expertos (no documentado).
- Opciones de despliegue: ComfyUI (etiqueta `comfyui`, ruta `models/diffusion_models`); el formato es safetensors pensado para el nodo de diffusion models de ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

En la informacion disponible no se identifican modelos comparables con datos verificables. La model card solo menciona dos referencias: el modelo upstream de Wan-AI (Wan 2.2 I2V A14B) y la linea de repack de Comfy-Org (fp8-scaled), de la que este repo es un espejo. No hay tablas comparativas con otros modelos de image-to-video.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-fp8-scaled (este repo) | A14B (~14B) | No aplica | No disponible | Apache-2.0 | Repo en Hugging Face, 28,6 GB |
| Wan 2.2 I2V A14B upstream (Wan-AI) | A14B (~14B) | No aplica | No disponible | Apache-2.0 | Referenciado en la model card |
| Repack fp8-scaled Comfy-Org | A14B (~14B) | No aplica | No disponible | Apache-2.0 | Referenciado como origen de los fp8 |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinacion, limitaciones de idioma ni datos de entrenamiento, por lo que no es posible evaluar su comportamiento en dominios sensibles.
- El repositorio es un espejo (mirror) sin descargas ni likes; no cuenta con aval de la comunidad ni con soporte del autor original.
- El artefacto se clasifica como COMFYUI-REFERENCE, lo que sugiere uso de referencia o archivo mas que despliegue productivo; el autor no proporciona documentacion de uso ni criterios de calidad.
- Los pesos estan en fp8-scaled: aunque reducen el peso respecto a fp16, no se ofrece informacion sobre perdida de calidad frente al modelo original.
- Requiere dos ficheros de ~14,3 GB para funcionar con ambos expertos de ruido; la memoria necesaria puede ser un cuello de botella en hardware de consumo.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del upstream de Wan-AI y del repack de Comfy-Org para confirmar que la cadena de redistribucion es correcta.
- El repo se creo el 20 de diciembre de 2026 y no muestra actualizaciones posteriores ademas de la creacion; no hay garantia de mantenimiento.
- Al no tratarse de un modelo de lenguaje, no dispone de ventana de contexto, soporte multilingue ni tool calling; no debe usarse para tareas de texto, codigo o razonamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NiceThoughtsRanch/Wan2.2-I2V-A14B-fp8-scaled
- Upstream de Wan 2.2 (referenciado en la model card): no disponible como URL en la informacion proporcionada
- Repack fp8-scaled de Comfy-Org (referenciado en la model card): no disponible como URL en la informacion proporcionada
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada
