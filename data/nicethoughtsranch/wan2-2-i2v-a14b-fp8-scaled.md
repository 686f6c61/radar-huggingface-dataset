# NiceThoughtsRanch/Wan2.2-I2V-A14B-fp8-scaled

## Resumen

Wan2.2-I2V-A14B-fp8-scaled es un espejo (mirror) no oficial del checkpoint de difusion Wan2.2 Image-to-Video A14B en su variante fp8-scaled para ComfyUI. El modelo original lo desarrolla Wan-AI (equipo de Alibaba), y este repositorio lo publica la organizacion NiceThoughtsRanch el 20 de diciembre de 2026 como copia byte-identica de un banco de preservacion de ComfyUI. Incluye los dos expertos de ruido del checkpoint (high-noise y low-noise) en un unico repositorio, con un total de 28,6 GB.

El modelo resuelve la tarea de generacion de video a partir de una imagen (image-to-video, I2V) mediante un transformer de difusion de 14.000 millones de parametros en formato fp8 escalado, pensado para ejecutarse en ComfyUI. Es relevante porque permite reproducir exactamente los artefactos originales (con hashes SHA-256 verificables) y porque el reparto en dos expertos de ruido (high/low) reduce el coste de inferencia frente a un unico modelo de 14B de ruido completo.

No es un modelo de lenguaje: no genera texto ni codigo, y no dispone de ventana de contexto conversacional. Su licencia es Apache-2.0, heredada de Wan-AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para video, con dos expertos de ruido (high-noise y low-noise) |
| Parametros totales | 14.000 millones (A14B) por experto; dos ficheros de 14.294.742.832 bytes cada uno |
| Parametros activos | No aplica (no es MoE; el reparto high/low es por etapa de ruido, no por token) |
| Longitud de contexto | No disponible (modelo de difusion, sin contexto textual) |
| Tipos de cuantizacion | fp8 escalado (fp8-scaled) |
| Idiomas soportados | No disponible (el prompt de texto se procesa con el codificador UMT5-XXL, en repo hermano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors` y `wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors`) |

## Arquitectura y entrenamiento

El checkpoint es un modelo de difusion de tipo transformer (DiT) para generacion de video condicionada por imagen, con 14.000 millones de parametros por experto. La innovacion principal del linaje Wan2.2 A14B es la separacion en dos expertos de ruido: uno de ruido alto (high-noise) y otro de ruido bajo (low-noise), que se aplican en fases distintas del proceso de denoising. Esto permite que cada experto se especialice en un rango de niveles de ruido, reduciendo el coste computacional respecto a un unico modelo de 14B que cubra todo el rango.

El modelo necesita componentes auxiliares que no estan en este repositorio: el codificador de texto UMT5-XXL en fp8 y el VAE de Wan 2.1, ambos en repositorios hermanos de la misma organizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF/DPO o tecnicas de alineacion. El repo es una copia de preservacion de los artefactos de Comfy-Org (linea de repack fp8-scaled), no un entrenamiento nuevo.

## Capacidades

- Generacion de video a partir de una imagen (image-to-video, I2V).
- Condicionamiento por prompt de texto mediante el codificador UMT5-XXL (repo hermano).
- Dos expertos de ruido (high-noise y low-noise) para cubrir el rango completo de denoising.
- Ejecucion en ComfyUI en formato fp8 escalado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingue de texto: el soporte de idiomas depende del codificador UMT5-XXL, no disponible en esta ficha.
- No dispone de modo thinking, vision por imagen estatica ni audio.

## Casos de uso

- Animacion de imagenes fijas para contenido editorial: a partir de una fotografia o ilustracion se genera un clip de video con movimiento, usando el experto high-noise para la estructura inicial y el low-noise para el refinado.
- Prototipado de storyboards en produccion audiovisual: convertir keyframes en clips cortos para validar ritmo y composicion antes de rodar.
- Generacion de video para redes sociales: clips cortos a partir de una imagen de producto o personaje, ejecutados en ComfyUI con fp8 para reducir VRAM.
- Efectos de transicion y motion graphics: animar logotipos o graficos a partir de una imagen base, integrando el modelo en un pipeline de ComfyUI.
- Restauracion de material historico: animar fotografias antiguas o ilustraciones para documentales, con control del prompt de texto.
- Investigacion en difusion de video: reproducir exactamente los artefactos originales gracias a los hashes SHA-256 verificables, util para experimentos comparativos.
- Pipelines de preservacion digital: servir como copia de referencia byte-identica de los checkpoints de Comfy-Org para auditoria y replicabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo pesa 28,6 GB en fp8 (dos ficheros de ~14,3 GB), por lo que se requiere al menos esa cantidad de VRAM para cargar ambos expertos, mas el VAE y el codificador UMT5-XXL en repos hermanos.
- GPU recomendadas: no disponible; por tamano en fp8, se orienta a GPUs de datacenter (A100, H100) o consumer de gama alta con 24 GB o mas.
- Cabe en consumer GPU: no confirmado; con 28,6 GB de pesos en fp8 no cabe en GPUs de 24 GB sin offload o carga secuencial de expertos.
- Opciones de despliegue: ComfyUI (formato nativo del repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-fp8-scaled (este repo) | 14B por experto (high/low) | No aplica | No disponible | Apache-2.0 | Hugging Face (mirror) |
| Wan2.2-I2V-A14B original (Wan-AI) | 14B | No aplica | No disponible | Apache-2.0 | Hugging Face (upstream) |
| Wan 2.1 I2V (VAE referenciado) | No disponible | No aplica | No disponible | No disponible | Repos hermanos de la org |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un mirror no oficial: la autoria real corresponde a Wan-AI y el repack fp8-scaled a Comfy-Org; la organizacion NiceThoughtsRanch solo replica los artefactos.
- Requiere componentes auxiliares (UMT5-XXL fp8 y VAE de Wan 2.1) en repositorios hermanos; sin ellos el checkpoint no es funcional.
- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales.
- Riesgo de alucinacion visual: como todo modelo de difusion de video, puede generar movimiento o detalles inexistentes respecto a la imagen de entrada.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre idiomas soportados por el codificador de texto.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del linaje upstream de Wan-AI y del repack de Comfy-Org.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del mirror.
- No se han publicado benchmarks ni requisitos de hardware en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/NiceThoughtsRanch/Wan2.2-I2V-A14B-fp8-scaled
- Upstream Wan-AI (Wan2.2): no disponible en la informacion proporcionada
- Repos hermanos (UMT5-XXL fp8 y VAE Wan 2.1): referenciados en la model card bajo la misma organizacion, sin URL explicita
- Paper, blog o demo: no disponible en la informacion proporcionada
