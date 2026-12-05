# taurusduan/FastVideo-FastH3-8-Step-V2-NVFP4-Comfy

## Resumen

FastVideo-FastH3-8-Step-V2-NVFP4-Comfy es un reempaquetado para ComfyUI del modelo de generación de vídeo FastH3, una destilación acelerada a 8 pasos del modelo fundacional MiniMax-H3 (MiniMaxAI/MiniMax-H3). Lo publica el usuario taurusduan y deriva directamente de FastVideo/FastVideo-FastH3-8-Step-V2, cuyo transformer se ha cuantizado a NVFP4 para GPUs NVIDIA Blackwell (RTX 50, RTX PRO 6000 y DGX Spark). El objetivo es ofrecer inferencia de vídeo con audio sincronizado en 8 pasos dentro de ComfyUI con un consumo de VRAM reducido frente a las compilaciones BF16 o INT8.

El modelo es de tipo difusión (no un LLM de texto): genera vídeo a partir de texto y admite también condicionamiento por primer y último fotograma, con pista de audio sincronizada. Emplea un text encoder Qwen3-VL de 32B (disponible en BF16, INT8 y NVFP4 AWQ), un VAE de vídeo y un VAE de audio separados. El transformer cuantizado ocupa 13,6 GB, mientras que el repositorio completo pesa 116,6 GB por incluir las distintas variantes de encoder y VAE.

La relevancia actual radica en que combina tres tendencias: destilación de pasos (8 pasos frente a las decenas habituales en difusión de vídeo), cuantización de precisión ultra baja (NVFP4) para hardware Blackwell y empaquetado listo para ComfyUI. La licencia es la MiniMax-H3 Community License Agreement, no una licencia open source estándar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de vídeo con audio (derivado de MiniMax-H3); transformer cuantizado a NVFP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (transformer); text encoder en BF16, INT8 convrot y NVFP4 AWQ; VAE de vídeo en FP16 e INT8 convrot; VAE de audio en FP32 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia comunitaria, no open source estándar) |
| Formato de pesos | safetensors (diffusion-single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión para vídeo con audio sincronizado, construido sobre MiniMax-H3 y destilado por FastVideo a 8 pasos de muestreo. El componente principal es un transformer de difusión cuantizado a NVFP4 (formato de coma flotante de 4 bits con escalas por bloque, nativo de Blackwell), que reduce el peso del UNET a 13,6 GB. El text encoder es un Qwen3-VL de 32B en variantes BF16, INT8 convrot y NVFP4 AWQ; la generación de píxeles usa un VAE de vídeo (FP16 o INT8) y un VAE de audio en FP32.

El muestreo está fijado por el flujo de ComfyUI: 8 pasos con sampler `res_multistep`, scheduler `simple` y el nodo `MiniMaxH3SigmaShift` configurado a 10 para vídeo y 3 para audio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o preferencias; la model card solo documenta el reempaquetado y la procedencia desde `fastvideo_fasth3_8step_v2_pruned_bf16.safetensors`. La innovación destacable es la combinación de destilación a 8 pasos con cuantización NVFP4, que permite ejecutar generación de vídeo con audio en GPUs de consumo Blackwell.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Condicionamiento por primer y último fotograma (first/last-frame), según la documentación de ComfyUI.
- Generación de audio asociada al vídeo mediante VAE de audio dedicado.
- Inferencia acelerada en 8 pasos de muestreo con sampler `res_multistep`.
- Integración nativa con ComfyUI mediante plantilla "FastVideo FastH3: Text to Video" (ComfyUI 0.36.0 o superior).
- Cuantización NVFP4 optimizada para GPUs NVIDIA Blackwell (RTX 50, RTX PRO 6000, DGX Spark).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeo con audio sincronizado en 8 pasos, adecuado para iterar rápidamente sobre storyboards y variaciones creativas en ComfyUI.
- Prototipado de escenas para cine o animación: el condicionamiento por primer y último fotograma permite definir la evolución de una toma entre dos imágenes de referencia.
- Creación de contenido para redes sociales: la baja latencia de 8 pasos y el peso reducido del UNET (13,6 GB) facilitan la generación por lotes en estaciones de trabajo con RTX 50.
- Doblaje y sincronización audiovisual: el VAE de audio integrado genera pista sonora alineada con el vídeo, útil para demos de locución o efectos.
- Pruebas de concepto en investigación de difusión de vídeo: sirve como referencia de destilación a 8 pasos y cuantización NVFP4 para comparar calidad frente a BF16 e INT8.
- Despliegue local en DGX Spark o RTX PRO 6000: pensado para entornos sin clúster GPU donde se necesita generación de vídeo con audio sin depender de la nube.
- Automatización de pipelines creativos en ComfyUI: al ser un single-file con plantilla oficial, se puede encadenar con nodos de upscaling, interpolación o postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU con soporte NVFP4: NVIDIA Blackwell, es decir, RTX 50 series, RTX PRO 6000 y DGX Spark. No es compatible con arquitecturas anteriores (Ampere, Ada) para esta variante cuantizada.
- VRAM estimada: el UNET cuantizado pesa 13,6 GB; a ello se suma el text encoder Qwen3-VL 32B (BF16, INT8 o NVFP4 AWQ) y los VAE de vídeo y audio, por lo que el consumo total supera ampliamente el del UNET y exige GPUs de gama alta o profesional. No se dispone de cifra exacta de VRAM total.
- Alternativas para otras GPUs: el repositorio FastVideo/FastVideo-FastH3-Comfy incluye compilaciones BF16 e INT8 para hardware no Blackwell.
- Despliegue: ComfyUI 0.36.0 o superior con la plantilla "FastVideo FastH3: Text to Video"; los ficheros se colocan en `models/diffusion_models`, `models/text_encoders` y `models/vae`.
- Latencia y throughput: no disponibles; dependen del hardware y de la resolución y duración del clip.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Pasos | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| FastVideo-FastH3-8-Step-V2-NVFP4-Comfy (este) | Difusión vídeo+audio | NVFP4 | 8 | NVIDIA Blackwell | MiniMax-H3 Community License |
| FastVideo/FastVideo-FastH3-8-Step-V2 (BF16) | Difusión vídeo+audio | BF16 | 8 | GPUs con más VRAM | MiniMax-H3 Community License |
| FastVideo/FastVideo-FastH3-8-Step-V2 (INT8 convrot) | Difusión vídeo+audio | INT8 | 8 | GPUs no Blackwell | MiniMax-H3 Community License |
| MiniMaxAI/MiniMax-H3 (base) | Difusión vídeo+audio | BF16 | no disponible | Clúster GPU | MiniMax-H3 Community License |

No se dispone de datos de rendimiento comparativo (calidad, FVD, latencia) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia MiniMax-H3 Community License Agreement: no es una licencia open source estándar; es imprescindible revisar sus términos antes de cualquier uso comercial.
- Restricción de hardware: la variante NVFP4 solo funciona en GPUs NVIDIA Blackwell; en otras arquitecturas hay que usar las compilaciones BF16 o INT8 del repositorio original.
- El repositorio es un reempaquetado de terceros (taurusduan) sin descargas ni likes registrados; conviene verificar la integridad de los ficheros frente al repositorio oficial de FastVideo.
- Los parámetros de muestreo están fijados por la plantilla (8 pasos, `res_multistep`, `simple`, sigma shift 10/3); desviarse de ellos puede degradar la calidad.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones idiomáticas del text encoder; al ser un modelo de vídeo, los riesgos incluyen contenido sintético engañoso y sesgos en los datos de entrenamiento originales.
- El tamaño del repo (116,6 GB) exige espacio de almacenamiento considerable y descarga de múltiples variantes de encoder y VAE.
- No hay información sobre idiomas soportados en prompts ni sobre límites de duración o resolución de los clips.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taurusduan/FastVideo-FastH3-8-Step-V2-NVFP4-Comfy
- Repositorio oficial de la variante NVFP4: https://huggingface.co/FastVideo/FastVideo-FastH3-8-Step-V2-NVFP4-Comfy
- Modelo base FastVideo: https://huggingface.co/FastVideo/FastVideo-FastH3-8-Step-V2
- Repositorio ComfyUI con BF16/INT8: https://huggingface.co/FastVideo/FastVideo-FastH3-Comfy
- Modelo fundacional: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Tutorial de ComfyUI: https://docs.comfy.org/tutorials/video/minimax/minimax-h3-fastvideo
- Ficha del INT8 en Comfy Hub: https://comfy.org/hub/models/local/fastvideo-fasth3-8step-v2-pruned-int8-convrot/
- Referencia en Hugging Peers: https://huggingpeers.co/models/taurusduan/FastVideo-FastH3-8-Step-V2-NVFP4-Comfy
