# S3ckn11g0r/CROWN-H3-Niji-Semireal-Aesthetic

## Resumen

CROWN-H3-Niji-Semireal-Aesthetic es un LoRA (Low-Rank Adaptation) de estilo para el modelo de generación de vídeo MiniMax-H3, desarrollado por el creador independiente NineCrowns (S3ckn11g0r). No se trata de un modelo base autónomo, sino de un adaptador de bajo rango que modifica el comportamiento estético del modelo MiniMax-H3 en sus variantes Ref2VA, I2VA y T2VA (referencia a vídeo con audio, imagen a vídeo con audio y texto a vídeo con audio). Su función es inyectar un estilo visual concreto: retratos semirrealistas de estética Niji, estructura ósea facial estilizada, piel con efecto porcelana basado en dispersión subsuperficial (SSS) y una iluminación de estudio cinematográfica.

El adaptador tiene rango 16 y alpha 16, y se entrenó sobre un conjunto curado de 312 imágenes de alta resolución con resoluciones de 1280x1280, 1024x1792 y 1792x1024. Una decisión técnica destacable es el uso de captions sin palabras de activación (triggerless captioning), de modo que el estilo queda integrado en los pesos por defecto y se activa al cargar el LoRA sin necesidad de escribir ningún token especial en el prompt.

Es relevante ahora porque el ecosistema de generación de vídeo con audio nativo está madurando y los LoRA de estilo permiten a estudios pequeños y creadores individuales obtener una identidad visual consistente sin reentrenar el modelo base. El adaptador está entrenado en modo video-only con aislamiento de la capa de audio, de forma que no interfiere con la generación de audio estéreo nativa de MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3; rango 16, alpha 16 |
| Parametros totales | no disponible (el adaptador pesa 142,26 MB en safetensors) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en BF16; el modelo base se usa en BF16 o FP32 segun componente) |
| Idiomas soportados | no disponible |
| Licencia | bespoke-lora-license (licencia personalizada del autor, enlazada a su perfil de Civitai) |
| Formato de pesos | safetensors (CROWN_H3_Niji_Semireal_Aesthetic_V2_r16.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre MiniMax-H3, un modelo de generación de vídeo con audio nativo. El entrenamiento se realizó sobre 312 imágenes de alta resolución con estética Niji semirrealista, en tres relaciones de aspecto (cuadrada, vertical y horizontal), y con las palabras de activación eliminadas de los captions para que el estilo quede horneado en los pesos por defecto. Según la model card, se entrenó con `video_only: True` y aislamiento de imagen fija silenciosa, de modo que la capa de audio del modelo base permanece intacta.

La model card documenta un flujo de producción concreto: modelo base `minimax_h3_ref2va_bf16.safetensors` (37,5 GB en BF16), codificador de texto `qwen3vl_32b_minimax_h3_bf16.safetensors`, VAE de vídeo en FP32 y VAE de audio en FP32. El muestreo recomendado es de 20 a 24 pasos con sampler euler y `ManualSigmas`, aplicando `MiniMaxH3SigmaShift` con `shift_video: 12.0` y `shift_audio: 3.0`. El LoRA se apila junto a un refinador de detalle 2K y un LoRA de aceleración de pasos, con pesos de 1,00-1,10, 0,35 y 0,45 respectivamente.

## Capacidades

- Generación de vídeo a partir de texto, imagen o referencia (T2VA, I2VA, Ref2VA) heredada del modelo base MiniMax-H3.
- Aplicación de un estilo visual semirrealista Niji con estructura facial estilizada y piel de porcelana con dispersión subsuperficial.
- Iluminación de estudio cinematográfica con rim lighting y maquillaje sutil de rubor en el párpado inferior.
- Activación inmediata sin palabra de activación: el estilo se aplica al cargar el LoRA.
- Preservación del audio estéreo nativo del modelo base gracias al entrenamiento video-only.
- Compatibilidad con ComfyUI y con el ecosistema de workflows de MiniMax-H3.
- Apilamiento con otros LoRA (refinador 2K, acelerador de pasos) según la configuración documentada.

## Casos de uso

- Retratos cinematográficos para publicidad: el LoRA permite generar planos cortos de personajes con piel de porcelana e iluminación de estudio sin escribir prompts de estilo, lo que acelera la iteración en campañas de imagen de marca.
- Creación de contenido para redes sociales: generación de clips verticales (1024x1792) con estética Niji consistente para cuentas de moda, belleza o lifestyle, usando T2VA para producir vídeo con audio en una sola pasada.
- Previsualización de personajes en producción audiovisual: a partir de una imagen de referencia (I2VA o Ref2VA), el LoRA mantiene una identidad visual coherente entre planos para moodboards y animáticas.
- Videojuegos y animación: generación de retratos y close-ups de personajes con un estilo semirrealista uniforme para fichas de personaje, cinemáticas preliminares o material promocional.
- Flujos de trabajo en ComfyUI: integración en pipelines nodales donde se apila con el refinador 2K y el acelerador de pasos para producir clips de hasta 15 segundos con audio sincronizado.
- Pruebas de concepto estéticas: evaluación rápida de una dirección de arte Niji semirrealista antes de invertir en un modelo o LoRA propio, gracias a que el estilo se activa sin trigger words.
- Demostraciones técnicas y portafolios: creadores que quieran mostrar capacidad de generación de vídeo con audio nativo y estética controlada en plataformas como RunningHub o Civitai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en sí ocupa 142,26 MB, pero requiere cargar el modelo base MiniMax-H3 completo: `minimax_h3_ref2va_bf16.safetensors` pesa 37,5 GB en BF16, más el codificador de texto Qwen3-VL 32B y los VAE de vídeo y audio en FP32.
- VRAM estimada: no disponible de forma exacta; por el tamaño del modelo base en BF16 y el codificador de 32B, se requiere un entorno de múltiples GPU o GPU de数据中心 (A100 80 GB, H100 80 GB) para ejecución local completa.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) en su configuración BF16 completa; la model card menciona explícitamente que el modelo original H3 no corre en tarjetas domésticas y ofrece alternativas en la nube.
- Opciones de despliegue: ComfyUI (flujo principal documentado), workflows en la nube de RunningHub (versiones .ai y .cn) y aplicaciones web de un clic del mismo proveedor.
- Latencia y throughput: no disponibles; el muestreo recomendado es de 20 a 24 pasos con euler y ManualSigmas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CROWN-H3-Niji-Semireal-Aesthetic | LoRA de estilo sobre MiniMax-H3 | Rango 16 (142,26 MB) | no disponible | bespoke-lora-license | Hugging Face, Civitai, RunningHub |
| MiniMax-H3 (base) | Modelo de vídeo con audio | no disponible | no disponible | no disponible | MiniMaxAI en Hugging Face |
| Refinador 2K de MiniMax-H3 | LoRA de detalle | Rango 16 | no disponible | no disponible | Ecosistema ComfyUI |
| Acelerador de pasos DMAD | LoRA de aceleración | no disponible | no disponible | no disponible | Ecosistema ComfyUI |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría con métricas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador de estilo, no un modelo autónomo: sin el modelo base MiniMax-H3 no genera nada.
- La licencia es una licencia personalizada (bespoke-lora-license) enlazada al perfil de Civitai del autor; es imprescindible revisar sus términos antes de cualquier uso comercial.
- El entrenamiento se realizó sobre retratos y close-ups, por lo que el estilo puede no generalizar bien a escenas de cuerpo completo, paisajes o composiciones de acción.
- Al estar entrenado con captions sin trigger words, no es posible desactivar el estilo mediante prompts negativos; su influencia se controla únicamente con el peso del LoRA (rango recomendado 0,85-1,20).
- Riesgo de alucinación y artefactos visuales inherente a los modelos de difusión de vídeo, especialmente en manos, ojos y coherencia temporal en clips largos.
- No hay información sobre sesgos demográficos del dataset de entrenamiento; al ser un dataset de retratos estilizados, puede reproducir cánones de belleza limitados.
- El modelo base requiere hardware de数据中心; el uso local en GPU de consumo no está soportado en la configuración documentada.
- La fecha de creación del repositorio (2026) y el bajo número de descargas (233) y likes (0) sugieren un adaptador reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/S3ckn11g0r/CROWN-H3-Niji-Semireal-Aesthetic
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Civitai oficial: https://civitai.com/models/3042857
- Perfil del autor en Civitai: https://civitai.com/user/NineCrowns
- RunningHub Global (LoRA): https://www.runninghub.ai/model/public/2120439540841451522
- RunningHub Global (workflow ComfyUI): https://www.runninghub.ai/workflow/2120529909202722818
- RunningHub Global (webapp): https://www.runninghub.ai/ai-detail/2120529922149093378
- RunningHub China (LoRA): https://www.runninghub.cn/model/public/2120452363856211970
- RunningHub China (workflow): https://www.runninghub.cn/workflow/2120527457513197570
- RunningHub China (webapp): https://www.runninghub.cn/ai-detail/2120527482129575938
- Plataforma de inferencia mencionada por el autor: https://h3xron.xyz
