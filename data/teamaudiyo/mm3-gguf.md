# TeamAudiyo/MM3-GGUF

## Resumen

MM3-GGUF es un repositorio de pesos cuantizados en formato GGUF del backbone DiT (Diffusion Transformer) del modelo MiniMax-Music-3, desarrollado originalmente por MiniMaxAI y cuantizado por TeamAudiyo (la model card atribuye la cuantización a chainlabs). El modelo resuelve la generación de música y audio a partir de texto (text-to-music / text-to-audio), produciendo canciones estructuradas de hasta 5 minutos a 32 kHz en estéreo. Su relevancia radica en que permite ejecutar un modelo de difusión de audio de alta fidelidad en hardware de consumo, reduciendo drásticamente los requisitos de VRAM gracias a la integración con llama.cpp a través de la extensión ComfyUI-GGUF.

El repositorio contiene únicamente los pesos cuantizados del DiT; para generar audio es necesario descargar además el text encoder y el VAE desde el repositorio Comfy-Org/MiniMax-Music-3. El modelo base tiene 2.457.073.817 parámetros en sus pesos completos y el repositorio ocupa 14,2 GB en total, con variantes de cuantización desde F16 (4,98 GB) hasta Q3_K_M (1,16 GB). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para generacion de audio/musica |
| Parametros totales | 2.457.073.817 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (text encoder y VAE en safetensors) |

## Arquitectura y entrenamiento

El modelo base MiniMax-Music-3 emplea un Diffusion Transformer (DiT) como backbone para la generación de audio, un enfoque que aplica los principios de los modelos de difusión utilizados en generación de imagen al dominio del audio y la música. El repositorio MM3-GGUF cuantiza únicamente este backbone DiT a formato GGUF, de modo que pueda ejecutarse mediante llama.cpp a través de la extensión ComfyUI-GGUF.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. La model card no documenta innovaciones técnicas específicas del entrenamiento más allá de la propia arquitectura DiT y el pipeline de cuantización. El pipeline completo requiere tres componentes: el DiT cuantizado, un text encoder (minimax_music3_text_encoder_bf16.safetensors) y un VAE (minimax_music3_dav.safetensors), estos dos últimos distribuidos en formato safetensors por Comfy-Org.

## Capacidades

- Generación de música a partir de texto (text-to-music) con estructura de canción completa.
- Generación de audio a partir de texto (text-to-audio) en general.
- Producción de audio de hasta 5 minutos de duración a 32 kHz en estéreo.
- Integración con ComfyUI mediante nodos específicos (Unet Loader GGUF, CLIP Text Encode, VAE Loader).
- Ejecución local en hardware de consumo gracias a la cuantización GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación de música de fondo para vídeo y contenido audiovisual: el modelo produce pistas de hasta 5 minutos a 32 kHz estéreo, adecuadas para bandas sonoras de vídeos de YouTube, podcasts o presentaciones, ejecutándose localmente sin depender de servicios en la nube.
- Prototipado musical en estudios de producción: compositores pueden generar borradores rápidos de canciones completas a partir de descripciones textuales antes de llevar la idea a un DAW, con la ventaja de que el modelo corre en una GPU de consumo.
- Creación de contenido para videojuegos independientes: desarrolladores pueden generar música adaptativa o ambiental para niveles y menús dentro del propio pipeline de assets, usando la variante Q4_K_M en GPUs de 8 GB.
- Integración en flujos de trabajo de ComfyUI para artistas digitales: al estar diseñado para ComfyUI-GGUF, el modelo se inserta en grafos de nodos junto con otros modelos de generación, permitiendo combinar generación de imagen y audio en un mismo pipeline.
- Generación de jingles y sintonías para proyectos personales o pequeños negocios: la licencia Apache-2.0 permite uso comercial, y la generación local evita costes por llamada de APIs de terceros.
- Experimentación e investigación en generación de audio: investigadores pueden ejecutar el modelo en una sola GPU consumer para estudiar el comportamiento de modelos de difusión de audio, comparar cuantizaciones (F16 frente a Q8_0, Q4_K_M, etc.) y medir el impacto de la cuantización en la calidad del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según la model card (incluye overhead de text encoder y VAE):
  - F16: ~16 GB o más (tamaño del fichero 4,98 GB)
  - Q8_0: ~12 GB (2,70 GB)
  - Q6_K: ~10 GB (2,12 GB)
  - Q5_K_M: ~8 GB (1,79 GB)
  - Q4_K_M: ~6 GB (1,49 GB)
  - Q3_K_M: ~4 GB (1,16 GB)
- GPU recomendadas: no se especifican modelos concretos; por los requisitos de VRAM, la variante Q4_K_M es apta para GPUs de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060) y Q8_0 para GPUs de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, desde la variante Q3_K_M (~4 GB) hasta Q8_0 (~12 GB).
- Opciones de despliegue: ComfyUI con la extensión ComfyUI-GGUF (método documentado); llama.cpp como backend subyacente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. La model card únicamente referencia el modelo base MiniMaxAI/MiniMax-Music3, del cual este repositorio es una versión cuantizada:

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| MM3-GGUF (este repo) | 2.457.073.817 | GGUF (F16 a Q3_K_M) | Apache-2.0 | Hugging Face, integracion ComfyUI |
| MiniMaxAI/MiniMax-Music3 (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El repositorio solo contiene el backbone DiT cuantizado; es imprescindible descargar el text encoder y el VAE desde Comfy-Org/MiniMax-Music-3 para poder generar audio.
- La cuantización introduce pérdida de calidad: la model card califica Q3_K_M como "Fair" y Q4_K_M como "Good", frente a "Near-Lossless" en Q8_0 y "Reference" en F16. Para producción con requisitos de fidelidad alta se recomienda Q8_0 o superior.
- Las estimaciones de VRAM de la model card incluyen el overhead de text encoder y VAE, pero pueden variar según el grafo de ComfyUI y la resolución/duración del audio generado.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación en la generación de audio.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base MiniMaxAI/MiniMax-Music3.
- La model card menciona un enlace de descarga con el identificador chainlabs/MiniMax-Music3-GGUF, distinto del ID del repositorio (TeamAudiyo/MM3-GGUF); conviene verificar qué repositorio contiene los ficheros referenciados antes de automatizar descargas.
- No se documentan límites de longitud de contexto del text encoder ni restricciones sobre la longitud o estructura de los prompts.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeamAudiyo/MM3-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3
- Integración ComfyUI (text encoder y VAE): https://huggingface.co/Comfy-Org/MiniMax-Music-3
- Extensión ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Perfil del cuantizador (chainlabs): https://huggingface.co/chainlabs
- Model Pulse (badge de la model card): https://huggingface.co/spaces/tardellirs/model-pulse?model=chainlabs/Minimax-Music3-GGUF
