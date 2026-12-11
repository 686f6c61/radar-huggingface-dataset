# sky2274/LTX-2.5-uncensored-v1.1-FP8

## Resumen

LTX-2.5-uncensored-v1.1-FP8 es una compilación pre-fusionada y cuantizada del modelo de generación de vídeo Lightricks/LTX-2.5, publicada por el usuario sky2274. Se distribuye en formato GGUF y FP8 e incorpora cinco ajustes finos fusionados directamente en los pesos: el LoRA Eros10 NSFW (fuerza 0,7), el LoRA destilado DMD (fuerza 1,0), el IC-LoRA oficial de LTXV (fuerza 0,7), el IC-LoRA Detailer (fuerza 0,45) y un adaptador Img2Vid (fuerza 0,45). El objetivo declarado es ofrecer generación de vídeo sin filtros de contenido, con inferencia rápida (4-8 pasos) y soporte multimodal de texto, imagen, vídeo y audio como entrada.

El modelo resuelve el problema de tener que aplicar manualmente múltiples LoRAs sobre la base LTX-2.5: aquí vienen ya horneados en los pesos, lo que simplifica el despliegue en ComfyUI y reduce la carga de configuración. Incluye además un codificador de texto Gemma4 12B "uncensored" con las proyecciones LTX integradas y cuantizado a int8, de modo que no se necesitan archivos adicionales para el pipeline de texto.

La relevancia es doble: por un lado, demuestra el ecosistema de fine-tunes comunitarios sobre modelos de vídeo abiertos; por otro, su carácter NSFW y su licencia "unknown" lo convierten en un caso delicado para producción. El recuento de parámetros reportado en safetensors es de 21.004.025.600 (unos 21 000 millones), con un tamaño de repositorio de 166,9 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de difusión para vídeo LTX-2.5; no se detalla en la información) |
| Parámetros totales | 21 004 025 600 (según safetensors) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 (fp8_scaled), GGUF, int8 (codificador de texto) |
| Idiomas soportados | No disponible |
| Licencia | unknown |
| Formato de pesos | GGUF, FP8, safetensors |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base LTX-2.5 (difusión latente para vídeo, según la práctica habitual de la familia LTX, pero no confirmado en los datos). Lo que sí se documenta es el proceso de fusión: sobre los pesos de Lightricks/LTX-2.5 se integran cinco adaptadores con fuerzas específicas. El LoRA DMD destilado (1,0) es el responsable de la generación en pocos pasos (4 pasos mínimo, 8 recomendados) y de la mejora en preservación facial para image-to-video y en seguimiento de instrucciones. El LoRA Eros10 (0,7) aporta coherencia y contenido NSFW explícito. Los IC-LoRA oficiales y el adaptador Img2Vid añaden control de referencia visual y video-to-video.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El codificador de texto es un Gemma4 12B "uncensored" con proyecciones LTX integradas y cuantización int8, incluido en el repositorio. El modelo soporta múltiples modos de entrada (texto, imagen, vídeo, audio) y un formato de plantilla opcional con etiquetas [VISUAL], [SPEECH] y [SOUNDS] para el IC-LoRA.

## Capacidades

- Generación de vídeo texto-a-vídeo (T2V) con 4 pasos mínimos y 8 pasos para mejores resultados.
- Generación imagen-a-vídeo (I2V) con preservación facial mejorada gracias al LoRA DMD.
- Vídeo-a-vídeo (V2V) mediante el IC-LoRA Detailer.
- Audio-a-vídeo (A2V) y modos combinados FL2VA, T2VA, I2VA, REF2VA.
- Generación de voz y sonido sincronizados: el prompt admite descripción de habla con indicaciones entre corchetes ([screams], [laughs], [sighs], [grunts]) y descripción de sonidos ambientales.
- Soporte de multi-shot: permite describir cortes de cámara dentro de un mismo vídeo ("start off front view close-up, then cut to a rear wide-view").
- Control de banda sonora mediante la palabra "unscored" para forzar ausencia de música.
- Contenido NSFW explícito (etiqueta not-for-all-audiences).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo generativo de vídeo, no un LLM de agentes.

## Casos de uso

- Generación de vídeo publicitario sin filtros: el modelo permite crear clips de producto con iluminación y cámara controladas mediante prompts detallados, con la ventaja de los 4-8 pasos de inferencia que reducen el coste por clip.
- Prototipado rápido de storyboards: con T2V en 4 pasos se pueden generar borradores de escenas multi-shot para validar guion y encuadre antes de producir el vídeo final.
- Doblaje y locución sintética: el modo T2VA con etiquetas [SPEECH] y [SOUNDS] permite generar vídeos con diálogo y efectos sonoros sincronizados, útil para demos de personajes o contenido educativo.
- Animación de retratos o personajes: el modo I2V con el LoRA DMD preserva mejor el rostro, adecuado para animar fotos fijas en presentaciones o avatares.
- Edición y retoque de vídeo existente: el IC-LoRA Detailer habilita V2V para aplicar estilo o correcciones sobre metraje ya rodado sin rehacer la grabación.
- Contenido para adultos y nichos creativos: el fine-tune Eros10 está orientado explícitamente a NSFW, un segmento donde los modelos filtrados no son utilizables.
- Investigación sobre fine-tuning de modelos de vídeo: sirve como caso de estudio de fusión de múltiples LoRAs con fuerzas calibradas y su impacto en la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 21 000 millones de parámetros en FP8, el peso ronda los 21 GB, más el codificador de texto Gemma4 12B en int8 (unos 12 GB), lo que sugiere un mínimo práctico en torno a 32-40 GB de VRAM para el pipeline completo.
- GPU recomendadas: no especificadas por el autor; por tamaño, se requiere al menos una GPU de 40-48 GB (A100 40GB, L40S, RTX A6000) o superior (A100 80GB, H100) para margen de trabajo.
- En GPU de consumo: no cabe con comodidad en 24 GB (RTX 4090) si se carga el codificador de texto completo; podría intentarse con cuantizaciones GGUF más agresivas, pero no está documentado.
- Opciones de despliegue: ComfyUI (los ejemplos de la model card son de ComfyUI), GGUF y FP8; no se mencionan vLLM, llama.cpp ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles; el autor indica que FP8 se usa "for speed" y que 4 pasos es el mínimo, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LTX-2.5-uncensored-v1.1-FP8 | 21 000 M | No disponible | unknown | Vídeo NSFW, 4-8 pasos |
| Lightricks/LTX-2.5 (base) | No disponible | No disponible | No disponible | Vídeo generalista |
| TenStrip/LTX2.3-10Eros | No disponible | No disponible | No disponible | Fine-tune NSFW previo |
| TenStrip/LTX2.3_DMD_Lora | No disponible | No disponible | No disponible | LoRA de destilación |

La comparativa se limita a los modelos citados como base en la información; no se dispone de datos de rendimiento ni de especificaciones completas de las alternativas para una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia "unknown": no hay claridad legal sobre el uso comercial; conviene contactar con el autor o con Lightricks antes de producción.
- Contenido NSFW explícito: la etiqueta not-for-all-audiences implica que no es apto para entornos laborales, menores ni plataformas con políticas de contenido.
- Riesgo de alucinación visual: como modelo generativo de vídeo, puede producir artefactos, incoherencias temporales o texto ilegible en escenas complejas.
- Idiomas no documentados: no se especifica qué lenguas soporta el codificador de texto ni la calidad del habla generada en castellano.
- Dependencia de la base LTX-2.5: los fallos o sesgos del modelo original se heredan, y la fusión de LoRAs puede amplificar sesgos del fine-tune Eros10.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a la base, solo afirmaciones del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.
- El uso de "unscored" para eliminar música es una convención del prompt, no una garantía absoluta.

## Enlaces

- Hugging Face: https://huggingface.co/sky2274/LTX-2.5-uncensored-v1.1-FP8
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Modelo base (fine-tune previo): https://huggingface.co/TenStrip/LTX2.3-10Eros
- LoRA DMD: https://huggingface.co/TenStrip/LTX2.3_DMD_Lora
- Muestras de vídeo: https://huggingface.co/ChrisColeTech/LTX-2.5-uncensored-v1.1-FP8/resolve/main/samples/ComfyUI_00380_.mp4
