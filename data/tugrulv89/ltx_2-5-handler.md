# tugrulv89/LTX_2.5-handler

## Resumen

LTX 2.5 es un modelo de generacion de video a partir de imagen (image-to-video) con generacion nativa de audio, desarrollado por Lightricks. Este repositorio concreto, `tugrulv89/LTX_2.5-handler`, no es un modelo nuevo sino un espejo parcial (mirror) de `Lightricks/LTX-2.5`: contiene unicamente el subconjunto de pesos que necesitan las pipelines de `ltx-pipelines`, copiados byte a byte desde el repositorio original y sujetos a la LTX-2.x Community License.

El modelo principal es un transformer de difusion de 22.000 millones de parametros (22B) disponible en variantes destilada y dev, acompanado de un text encoder Gemma 4 de 12B, VAE de video y VAE de audio. La relevancia de este repositorio radica en su proposito operativo: permitir el cacheado de un unico repositorio en RunPod Serverless sin aprovisionar los ~299 GB completos del repositorio upstream, que incluyen variantes int8 solo compatibles con ComfyUI.

El tamano del repositorio es de 168,1 GB, con 140,75 GB de pesos efectivos. El pipeline declarado es image-to-video y la licencia es la LTX-2 Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (22B) con text encoder Gemma 4 (12B), VAE de video y VAE de audio |
| Parametros totales | 22B (transformer de difusion); 12B adicionales en el text encoder |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, nvfp4 (prequantizado, requiere Blackwell SM>=10) |
| Idiomas soportados | No disponible |
| Licencia | LTX-2 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se compone de un transformer de difusion de 22B en dos variantes: `distilled-transformer` (ruta rapida para image-to-video) y `dev-transformer` (usado por `KeyframeInterpolationPipeline` y `TI2VidTwoStages*Pipeline`). El pipeline dev requiere ademas un LoRA destilado (`ltx-2.5-22b-distilled-lora-450-bf16`, 8,90 GB). El text encoder es Gemma 4 de 12B con proyeccion (`gemma4-12b-with-proj-ltx-2.5-bf16`, 26,26 GB).

La generacion de video usa un VAE de video (1,47 GB) y un VAE de audio (0,36 GB), lo que confirma que LTX 2.5 genera audio de forma nativa junto al video. Para pipelines de dos etapas se incluye un upscaler espacial latente x2 (`ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0`, 1,00 GB). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO.

Restricciones tecnicas documentadas: la resolucion debe ser divisible por 64 en pipelines de dos etapas (la regla de divisible por 32 aplica solo a una etapa), y el numero de frames debe cumplir `num_frames % 8 == 1`. Los ficheros de LTX-2.3 no son intercambiables con estos, y cada LoRA solo funciona con el modelo con el que fue entrenado.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) en dos rutas: destilada (rapida) y dev (dos etapas).
- Generacion nativa de audio sincronizado con el video.
- Interpolacion de keyframes (`KeyframeInterpolationPipeline`).
- Text-to-image-to-video en dos etapas (`TI2VidTwoStages*Pipeline`).
- Upscaling espacial latente x2 en la segunda etapa.
- Cuantizacion nvfp4 prequantizada para GPUs Blackwell (SM>=10).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- **Generacion de video publicitario a partir de una imagen fija**: el pipeline destilado convierte una imagen de producto en un clip de video en una sola pasada, con audio generado nativamente, lo que reduce el coste frente a pipelines de dos etapas.
- **Interpolacion de keyframes para animacion**: `KeyframeInterpolationPipeline` permite generar transiciones entre fotogramas clave definidos por el usuario, util en previsualizacion de storyboards.
- **Produccion de video con audio integrado**: el VAE de audio permite obtener video con pista sonora sin un pipeline de audio separado, simplificando el despliegue.
- **Despliegue serverless con cache de modelo**: el repositorio esta disenado para RunPod Serverless, donde el cacheado de un unico repo evita aprovisionar los ~299 GB del upstream; util para endpoints con facturacion por duracion solicitada.
- **Inferencia en GPUs Blackwell con nvfp4**: la variante `nvfp4-prequant` reduce el transformer de 42,02 GB a 18,72 GB, permitiendo despliegue en GPUs SM>=10 con menor huella de memoria.
- **Upscaling de video generado**: el upscaler espacial x2 de la segunda etapa permite partir de una generacion de baja resolucion y escalarla, ahorrando computo en la primera etapa.
- **Prototipado de pipelines de video en investigacion**: el subconjunto de pesos permite reproducir las pipelines de `ltx-pipelines` sin descargar variantes ComfyUI no utilizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el transformer bf16 ocupa 42,02 GB; el text encoder Gemma 4 12B ocupa 26,26 GB; los VAE suman 1,83 GB; el LoRA destilado 8,90 GB. La variante nvfp4 reduce el transformer a 18,72 GB.
- **GPU recomendadas**: la variante nvfp4 requiere GPUs Blackwell con SM>=10; la variante bf16 requiere GPUs con al menos ~80 GB de VRAM para cargar transformer y text encoder simultaneamente (A100 80GB, H100).
- **Consumer GPU**: no cabe en GPUs de consumo (RTX 4090 con 24 GB) en bf16; la variante nvfp4 (18,72 GB) podria caber en teoria en 24 GB, pero requiere arquitectura Blackwell, no Ada.
- **Opciones de despliegue**: `ltx-pipelines` (con `--quantization nvfp4-prequant` para la variante nvfp4) y RunPod Serverless con cache de modelo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no de difusion).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio cita `Lightricks/LTX-2.5` (upstream completo, ~299 GB) y menciona la incompatibilidad con LTX-2.3. No se dispone de comparativas con otros modelos image-to-video (por ejemplo, de otros proveedores) en la informacion disponible.

## Limitaciones y advertencias

- Este repositorio es un mirror parcial, no un modelo independiente; cualquier uso debe remitirse a `Lightricks/LTX-2.5` y a la LTX-2 Community License Agreement.
- La licencia es "other" (LTX-2 Community License Agreement); no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe consultarse el enlace de licencia antes de produccion.
- La resolucion debe ser divisible por 64 en pipelines de dos etapas; el numero de frames debe cumplir `num_frames % 8 == 1`. Ignorar estas reglas provoca fallos de validacion.
- Los ficheros de LTX-2.3 no son intercambiables con estos; cada LoRA solo funciona con el modelo con el que fue entrenado.
- Se excluyen deliberadamente las variantes `*-comfy-int8-convrot`, el VAE de video `conv-bf16`, los upscalers temporales y el `duration-head`, por lo que no se dispone de auto-duracion ni de las rutas ComfyUI.
- La variante nvfp4 solo funciona en GPUs Blackwell (SM>=10); en arquitecturas anteriores debe usarse bf16.
- No se documentan sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto; no disponible.
- El repositorio tiene 0 descargas y 1 like, lo que indica que no es un artefacto validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tugrulv89/LTX_2.5-handler
- Repositorio upstream: https://huggingface.co/Lightricks/LTX-2.5
- Licencia: https://github.com/Lightricks/LTX-2/blob/main/LICENSE.md
