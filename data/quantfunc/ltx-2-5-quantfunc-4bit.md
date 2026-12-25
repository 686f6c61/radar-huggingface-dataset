# QuantFunc/LTX-2.5-QuantFunc-4bit

## Resumen
LTX-2.5-QuantFunc-4bit es una cuantización de 4 bits de Lightricks/LTX-2.5, un modelo conjunto de generación de vídeo y audio (22B parámetros según la model card) desarrollado por QuantFunc, que publica el checkpoint como un único fichero («all-in-one») de 11,43–12,48 GiB con los conectores de vídeo y audio embebidos. El modelo base es un DiT destilado que genera vídeo sincronizado con audio estéreo de 48 kHz y admite texto-a-vídeo, texto-a-vídeo-con-audio, imagen-a-vídeo, vídeo-a-vídeo (continuación), audio-a-vídeo, audio de referencia y keyframes de primer y último fotograma.

La cuantización está pensada para ComfyUI y para el motor QuantFunc PC Engine: incluye dos variantes de formato, INT4 v3 (`_int4`) para SM75/SM86/SM89 (Turing, Ampere y Ada) y NVFP4 (`_nvfp4`) para SM120 (Blackwell). Frente a la referencia nativa de ComfyUI con `INT8 ConvRot` (20,03 GiB de pesos), el fichero reduce el tamaño un 43,0 % con INT4 v3 y un 37,7 % con NVFP4, y aproximadamente un 4× frente a BF16 (unos 42 GB).

Su relevancia práctica es doble: por un lado, reduce la VRAM pico hasta 7,96 GiB y la carga en frío hasta 4,7×, lo que permite ejecutar un flujo de dos etapas de vídeo+audio a 1280×704 en GPUs de 16 GB; por otro, publica aceleraciones de inferencia del DiT de 1,85×–6,31× según arquitectura. La licencia es la LTX-2 Community License Agreement, no una licencia permisiva estándar.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT conjunto de vídeo y audio (distilado, según la model card del modelo base); pipeline `diffusers:LTX2VideoPipeline` con tag `custom_ltx2` |
| Parámetros totales | 22B declarados por la model card (modelo base de vídeo + audio estéreo 48 kHz) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de contexto textual) |
| Tipos de cuantización | INT4 v3 (`_int4`, para SM75/SM86/SM89) y Blackwell NVFP4 (`_nvfp4`, SM120); referencia comparada: INT8 ConvRot y BF16 |
| Idiomas soportados | No disponible |
| Licencia | LTX-2 Community License Agreement (`license: other`) |
| Formato de pesos | Checkpoint único de 11,43–12,48 GiB; formato concreto no disponible (no se indica safetensors/GGUF) |

## Arquitectura y entrenamiento
No se dispone de especificaciones de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La model card describe LTX-2.5 como un modelo «distilado» conjunto de vídeo y audio estéreo a 48 kHz con 22B parámetros, y el pipeline se expone en `diffusers` como `LTX2VideoPipeline` con el tag `custom_ltx2`.

La innovación destacable está en la cuantización, no en el entrenamiento. QuantFunc empaqueta el modelo completo en un único fichero con los conectores de vídeo y audio embebidos, sin ramas auxiliares, y ofrece dos kernels según la arquitectura de GPU: INT4 v3 para SM75/SM86/SM89 y NVFP4 para SM120. El motor declara dos modos de ejecución, «Lossless» (sin aproximación de caché) y «Default WF» (los valores por defecto del flujo de ComfyUI incluido), con diferencias de tiempo de inferencia de apenas décimas entre ambos según los benchmarks del autor.

## Capacidades
- Generación de vídeo a partir de texto (T2V) y de texto con audio sincronizado (T2AV).
- Generación imagen-a-vídeo (I2V) con primeros y últimos fotogramas.
- Continuación vídeo-a-vídeo (V2V).
- Audio-a-vídeo y uso de audio de referencia.
- Generación de audio estéreo sincronizado a 48 kHz junto al vídeo.
- Upscaling HD en dos etapas integrado en el flujo de ejemplo.
- Integración con ComfyUI mediante el nodo y flujo de ejemplo incluidos.
- Ejecución en GPUs Turing, Ampere, Ada y Blackwell mediante las variantes INT4 v3 y NVFP4.
- Tool calling, agentes, razonamiento y capacidades multilingües: no disponibles (no es un modelo de lenguaje).

## Casos de uso
- Creación de vídeo generativo en local con audio: el flujo de dos etapas produce clips de ~5 s a 768×1344, 121 fotogramas y 24 fps con audio estéreo sincronizado, y la variante de 4 bits lo mantiene por debajo de 16–17 GiB de VRAM pico.
- Publicación automatizada de contenido corto para redes: generación de clips verticales 9:16 con audio directamente desde texto, sin pipeline de audio separado, mediante T2AV.
- Animar fotografías o producto: I2V con keyframes de primer y último fotograma para crear transiciones deterministas a partir de material fijo.
- Doblaje y reanimación de material existente: combinar audio-a-vídeo y audio de referencia para ajustar el vídeo generado a una locución o pista musical concreta.
- Continuación de escenas: V2V permite extender tomas existentes manteniendo coherencia visual, útil para prototipos y storyboards animados.
- Despliegue en hardware de gama media: la variante INT4 v3 funciona en RTX 20-series y Tesla T4 de 15 GB, lo que habilita pruebas de concepto en estaciones de trabajo modestas.
- Render offline en servidores con RTX PRO 6000 o L40S: la variante NVFP4 reduce el DiT de dos etapas a 2,77–2,78 s por generación (1280×704, 97 fotogramas), adecuada para generación por lotes.

## Benchmarks y rendimiento
Los únicos datos publicados por el autor son de rendimiento de inferencia, no de calidad. Comparación frente a ComfyUI nativo `INT8 ConvRot` (referencia de 20,03 GiB de pesos) en pipeline de dos etapas vídeo+audio a 1280×704, 97 fotogramas y 24 fps:

| Arquitectura de GPU | Formato 4-bit | DiT 2 etapas nativo INT8 ConvRot | QuantFunc 4-bit (Lossless / Default WF) | Aceleración | VRAM pico (nativo → 4-bit) | Carga en frío |
|---|---|---:|---:|---:|---:|---:|
| Turing (SM75, RTX 20 / Tesla T4 15 GB) | INT4 v3 | 237,76 s | 39,10 s / 37,70 s | 6,08× / 6,31× | 14,5 → 14,9 GiB | 27,98 s → 9,68 s |
| Ampere (SM86, RTX 30 / A10 24 GB) | INT4 v3 | 25,43 s | 13,76 s / 13,13 s | 1,85× / 1,94× | 21,8 → 16,0 GiB (−5,84 GiB) | 11,61 s → 3,40 s |
| Ada (SM89, RTX 40 / L40S 48 GB) | INT4 v3 | 9,80 s | 4,54 s / 4,44 s | 2,16× / 2,21× | 24,0 → 16,0 GiB (−7,96 GiB) | 13,30 s → 2,83 s |
| Blackwell (SM120, RTX 50 / RTX PRO 6000) | NVFP4 | 6,64 s | 2,78 s / 2,77 s | 2,39× / 2,40× | 24,2 → 16,7 GiB (−7,59 GiB) | 10,12 s → 2,57 s |

Tamaño de artefacto: checkpoint de 11,43–12,48 GiB frente a 20,03 GiB de `INT8 ConvRot` (−43,0 % con INT4 v3, −37,7 % con NVFP4) y ~42 GB en BF16. No se han publicado resultados de benchmarks de calidad (FVD, CLIPScore, precisión de audio u otros) en la información disponible.

## Requisitos de hardware
- VRAM pico medida en flujo de dos etapas (1280×704, 97 frames): 16,0 GiB en Ampere SM86 y Ada SM89 con INT4 v3; 16,7 GiB en Blackwell SM120 con NVFP4; 14,9 GiB en Turing SM75.
- GPUs recomendadas: RTX PRO 6000 o RTX 50-series para NVFP4; L40S o RTX 40-series para INT4 v3; A10/RTX 30-series para INT4 v3; Tesla T4 (15 GB) o RTX 20-series con INT4 v3 (nota: en Turing la VRAM pico sube a 14,9 GiB, muy cerca del límite de 15 GB).
- Cabe en GPU de consumo: sí, con 16 GB de VRAM o más para el flujo de dos etapas; en 15 GB (T4) el margen es mínimo.
- Opciones de despliegue: ComfyUI con el paquete `ComfyUI-QuantFunc` (flujo de ejemplo incluido), QuantFunc PC Engine ≥ 0.0.30, QuantFunc Python SDK y el pipeline `diffusers:LTX2VideoPipeline`.
- Latencia del DiT en dos etapas: 2,77–2,78 s (Blackwell NVFP4), 4,44–4,54 s (Ada INT4 v3), 13,13–13,76 s (Ampere INT4 v3), 37,70–39,10 s (Turing INT4 v3).
- Carga en frío del modelo: 2,57 s (Blackwell), 2,83 s (Ada), 3,40 s (Ampere), 9,68 s (Turing).
- Throughput global no disponible; los números anteriores miden solo el DiT de dos etapas, no el flujo completo con VAE y decodificación de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / tamaño de pesos | VRAM pico (1280×704, 97 frames) | Inferencia DiT 2 etapas (Ada SM89) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QuantFunc LTX-2.5-QuantFunc-4bit (INT4 v3) | 22B (base) | 11,43–12,48 GiB, checkpoint único | 16,0 GiB | 4,44–4,54 s | LTX-2 Community License | Hugging Face (QuantFunc), ComfyUI |
| ComfyUI nativo `INT8 ConvRot` (LTX-2.5) | 22B (base) | 20,03 GiB | 24,0 GiB | 9,80 s | LTX-2 Community License | ComfyUI (`comfy-kitchen`) |
| Lightricks/LTX-2.5 en BF16 | 22B | ~42 GB | No disponible | No disponible | LTX-2 Community License | Hugging Face (Lightricks) |
| QuantFunc LTX-2.5-QuantFunc-4bit (NVFP4) | 22B (base) | 11,43–12,48 GiB | 16,7 GiB | No aplica (SM120: 2,77–2,78 s) | LTX-2 Community License | Hugging Face (QuantFunc) |

No hay en la información disponible comparaciones con otros modelos de vídeo+audio (por ejemplo, de otros autores) ni datos de calidad frente a ellos.

## Limitaciones y advertencias
- Licencia restrictiva: LTX-2 Community License Agreement; hay que revisar sus términos antes de cualquier uso comercial, ya que no es una licencia permisiva tipo Apache/MIT.
- La model card oficial lista los idiomas como «no disponibles», aunque el modelo se etiqueta con `language: paraphrase`; no hay idiomas soportados documentados.
- No se publican métricas de calidad (FVD, métricas de audio, fidelidad a la instrucción): las mejoras declaradas son exclusivamente de tiempo, VRAM y tamaño, no de calidad de generación. No hay confirmación de pérdida de calidad frente a BF16 o INT8.
- La variante INT4 v3 y NVFP4 requieren el motor QuantFunc PC Engine (≥ 0.0.30) o el nodo ComfyUI específico; no funciona en `diffusers` estándar sin soporte para estos formatos.
- En Turing (T4 de 15 GB) la VRAM pico medida es de 14,9 GiB, prácticamente al límite, con riesgo de OOM si cambian resolución, número de fotogramas o el flujo.
- Los benchmarks están medidos con resolución, número de fotogramas y generador concretos; no extrapolables a otros ajustes (por ejemplo, mayor duración o 4K).
- Sesgos conocidos y riesgo de alucinación visual: no documentados en la información disponible, pero aplican los sesgos propios de un modelo generativo entrenado con datos audiovisuales.
- El repositorio ocupa 41,5 GB aunque el checkpoint int4 declarado sea de 11,43–12,48 GiB, presumiblemente por incluir ambas variantes y el material de muestra; hay que tenerlo en cuenta al descargar.
- El tag `custom_ltx2` indica que la integración en `diffusers` puede depender de código personalizado del autor, no de la librería estándar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/QuantFunc/LTX-2.5-QuantFunc-4bit
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- ComfyUI-QuantFunc: https://github.com/QuantFunc/ComfyUI-QuantFunc
- QuantFunc Python SDK: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Web oficial: https://www.quantfunc.com/
- Perfil de QuantFunc en Hugging Face: https://huggingface.co/QuantFunc
- Perfil en ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Perfil en Civitai: https://civitai.com/user/quantfunc
- Comunidad en Discord: https://discord.gg/jCp9TpFWcn
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE
- Recursos de la model card: https://huggingface.co/QuantFunc/LTX-2.5-QuantFunc-4bit/resolve/main/assets/ltx25_case1.mp4 (y case2–case4 en la misma ruta)
