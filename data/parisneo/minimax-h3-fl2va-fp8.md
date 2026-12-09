# ParisNeo/MiniMax-H3-FL2VA-FP8

## Resumen

MiniMax-H3-FL2VA-FP8 es una version cuantizada en FP8 del modelo MiniMax-H3 en su particion `FL2VA` (first-last-frame-to-video-audio) y `T2VA` (text-to-video-audio), publicada por ParisNeo. El modelo original lo desarrolla MiniMaxAI y se trata de un Diffusion Transformer denso de 33.000 millones de parametros orientado a la generacion de video, con un encoder de texto y vision basado en Qwen3-VL, componentes VAE visuales y caching AdaLN. La version FP8 esta empaquetada de forma nativa para servirse con vLLM-Omni (`vllm serve --omni`), lo que permite ejecutarla en una unica GPU empresarial como una A100 de 40 GB mediante offloading por capas.

La relevancia de esta ficha radica en que reduce el coste de despliegue de un modelo de video de 33B a un formato servible en produccion con APIs sincronas y asincronas, manteniendo las capacidades multimodales del modelo base. El repositorio ocupa 154,7 GB y esta pensado para flujos de generacion de video de hasta 15 segundos a 24 FPS fijos, con soporte de text-to-video, image-to-video y interpolacion entre primer y ultimo fotograma.

Se distribuye bajo la MiniMax H3 Community License, con uso comercial libre de royalties por debajo de 20 millones de dolares de ingresos anuales y con obligacion de mostrar "MiniMax H3" en la interfaz de cualquier producto que lo utilice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer denso (33B) con caching AdaLN, encoder Qwen3-VL y VAE visual |
| Parametros totales | 33.000 millones |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (`--max-model-len 4096` en el ejemplo de servicio) |
| Tipos de cuantizacion | FP8 (unica variante publicada en este repo) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MiniMax H3 Community License (uso comercial hasta 20 M USD de ingresos anuales) |
| Formato de pesos | safetensors (compatible con diffusers y vLLM-Omni) |
| Pipeline diffusers | `MiniMaxH3ModularPipeline` |
| Tarea | image-to-video (tags: text-to-video, image-to-video) |
| FPS | 24 fijos |
| Duracion de video | 4,0 a 15,0 segundos (hasta 360 fotogramas a 24 FPS) |
| Relaciones de aspecto | 16:9, 9:16, 1:1, 4:3, 21:9 |
| Requisitos de software | vllm >= 0.32.0 y vllm-omni >= 0.32.0 |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 emplea una arquitectura Omni multimodal compuesta por un Diffusion Transformer denso de 33.000 millones de parametros con caching AdaLN, un encoder de texto y vision Qwen3-VL como backend y componentes VAE visuales. La particion `FL2VA`/`T2VA` esta especializada en la generacion de video y audio condicionada por texto o por imagenes de referencia (primer y ultimo fotograma). El autor de esta version no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

La innovacion tecnica de esta publicacion es la cuantizacion FP8 con empaquetado nativo para vLLM-Omni, que combina pesos FP8 con offloading por capas (`--enable-layerwise-offload`), slicing y tiling de VAE (`--vae-use-slicing`, `--vae-use-tiling`) y un backend de cache (`--cache-backend cache_dit`). Esto permite ajustar un modelo de 33B en una sola A100 de 40 GB, algo inviable con pesos en BF16. El pipeline de diffusers asociado es `MiniMaxH3ModularPipeline`.

## Capacidades

- Generacion de video a partir de texto (modo `t2va`) con relaciones de aspecto 16:9, 9:16, 1:1, 4:3 y 21:9.
- Generacion de video a partir de una imagen de referencia (modo `fl2va` con `input_reference`).
- Interpolacion entre primer y ultimo fotograma mediante multiples imagenes (`input_references`) y anclaje explicito con `frame_indices: [0, -1]`.
- Generacion de audio asociada al video (la particion se denomina `T2VA`/`FL2VA`, con sufijo A de audio).
- Control de duracion entre 4 y 15 segundos con FPS fijo a 24.
- Servicio mediante API sincrona (`/v1/videos/sync`) y asincrona con cola de trabajos (`/v1/videos`).
- Integracion con LoLLMs para consumir el endpoint desplegado.
- Soporte de `num_inference_steps` configurable (ejemplo con 30 pasos).
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Generacion de clips publicitarios cortos: el modelo produce videos de hasta 15 segundos a 24 FPS en 16:9 a partir de un prompt de texto, adecuado para anuncios de redes sociales y banners animados sin necesidad de rodaje.
- Interpolacion de fotogramas en postproduccion: usando `input_references` con primer y ultimo fotograma y `frame_indices: [0, -1]`, se pueden generar transiciones fluidas entre dos imagenes clave para animaticos o storyboards.
- Creacion de contenido vertical para redes: la relacion de aspecto 9:16 nativa permite generar reels y shorts directamente, sin recortes posteriores.
- Prototipado rapido de escenas cinematograficas: con la API asincrona (`/v1/videos`) se pueden encolar varias generaciones de 15 segundos en paralelo, lo que encaja en pipelines de previsualizacion para direccion de arte.
- Automatizacion de catalogos de producto: a partir de una imagen de referencia del producto (modo `fl2va`) se generan videos demostrativos con movimiento de camara controlado por prompt, reduciendo coste de produccion en e-commerce.
- Integracion en asistentes conversacionales con LoLLMs: el endpoint de vLLM-Omni se conecta a LoLLMs para que un agente genere video bajo demanda desde una interfaz de chat, util en herramientas de creacion asistida.
- Generacion de material educativo animado: prompts de texto con relaciones 4:3 o 16:9 permiten producir explicaciones visuales de conceptos en clips de 4 a 15 segundos, con audio asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el modelo esta disenado para caber en una unica NVIDIA A100 de 40 GB gracias a pesos FP8 y offloading por capas; el repo completo ocupa 154,7 GB en disco.
- GPU recomendadas: NVIDIA A100 40 GB (objetivo declarado); previsiblemente tambien A100 80 GB, H100 y H200 con mayor holgura, aunque no se documentan explicitamente.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU consumer; el requisito de vLLM-Omni y el tamano del modelo lo hacen inviable en configuraciones de 24 GB sin cuantizaciones adicionales no publicadas.
- Opciones de despliegue: vLLM con backend Omni (`vllm serve --omni --task-type fl2va`), con flags `--vae-use-slicing`, `--vae-use-tiling`, `--enable-layerwise-offload` y `--cache-backend cache_dit`. Tambien es compatible con diffusers mediante `MiniMaxH3ModularPipeline`.
- Parametros de servicio sugeridos por el autor: `--tensor-parallel-size 1`, `--max-model-len 4096`, `--gpu-memory-utilization 0.90`, `--init-timeout 1200`, `--stage-init-timeout 1200`.
- Latencia y throughput: no se proporcionan cifras concretas; el autor advierte que las generaciones de 15 segundos requieren timeouts extendidos (por ejemplo `--max-time 900` en curl) para evitar cortes de socket.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Se indica "no disponible" para los campos de rendimiento comparado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-FL2VA-FP8 | 33B (denso) | 4096 tokens | MiniMax H3 Community License | Hugging Face, vLLM-Omni |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles como idioma declarado; no se documenta cobertura multilingue.
- FPS fijo a 24: no es configurable, lo que limita la integracion con flujos que requieran otras tasas de fotogramas.
- Duracion maxima de 15 segundos por generacion; no se documenta extension mediante concatenacion.
- Requiere vllm >= 0.32.0 y vllm-omni >= 0.32.0; el autor advierte que vllm-omni puede estar en estado pre-release y requerir instalacion desde fuente.
- Licencia con umbral comercial: uso libre de royalties solo si los ingresos anuales del producto no superan 20 millones de dolares; por encima se requiere licencia adicional.
- Obligacion de atribucion: toda aplicacion o servicio publico debe mostrar "MiniMax H3" de forma prominente en la interfaz (seccion IV de la licencia).
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion: no se documentan evaluaciones de fidelidad al prompt ni metricas de calidad.
- El repositorio es una cuantizacion de terceros (ParisNeo), no una publicacion oficial de MiniMaxAI; la responsabilidad de validacion en produccion recae en el integrador.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- El uso de `--trust-remote-code` en el ejemplo de servicio implica ejecutar codigo del repositorio, con el riesgo de seguridad asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ParisNeo/MiniMax-H3-FL2VA-FP8
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
