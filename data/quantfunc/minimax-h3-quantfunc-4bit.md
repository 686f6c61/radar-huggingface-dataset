# QuantFunc/Minimax-H3-Quantfunc-4bit

## Resumen

Minimax-H3-Quantfunc-4bit es una cuantización de 4 bits del modelo MiniMax-H3, un sistema de generación de vídeo con audio sincronizado (texto a vídeo, imagen a vídeo y audio-vídeo) desarrollado originalmente por MiniMaxAI y cuantizado por QuantFunc. El modelo base es un DiT (Diffusion Transformer) de aproximadamente 33.000 millones de parámetros que genera clips de vídeo con audio nativo sincronizado, y esta versión cuantizada lo comprime unas 4 veces respecto a los pesos en 16 bits para poder ejecutarlo en GPUs de consumo.

La relevancia de esta ficha radica en que la cuantización reduce el peso de los bloques DiT de 19,53 GiB (INT8 ConvRot) a 10,57 GiB (INT4 v3) o 11,67 GiB (NVFP4), permitiendo inferencia local del modelo completo en 13,8-14,6 GiB de VRAM. Incluye además un VAE de vídeo cuantizado a 4 bits (1,12-1,63 GiB) y pesos destilados para generación en 4 y 6 pasos, todo bajo la licencia comunitaria de MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con generación de audio-vídeo sincronizado; variantes FL2VA y Ref2VA |
| Parametros totales | ~33.000 millones (modelo base MiniMax-H3) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 v3 (SM75/SM86/SM89), NVFP4 (SM120 Blackwell), INT8 ConvRot, VAE de vídeo a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (license: other) |
| Formato de pesos | safetensors (variantes `_int4.safetensors` y `_nvfp4.safetensors`), integración vía diffusers y ComfyUI |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 emplea una arquitectura DiT (Diffusion Transformer) para generación de vídeo con audio sincronizado de forma nativa, con dos variantes de pipeline: FL2VA y Ref2VA. La cuantización de QuantFunc actúa sobre los bloques DiT y sobre el VAE de vídeo (Fast Video VAE), aplicando formatos INT4 v3 para GPUs Turing, Ampere y Ada (SM75/SM86/SM89) y NVFP4 para Blackwell (SM120). El proceso de cuantización incluye aceleración destilada para generación en 4 y 6 pasos fusionada directamente en los pesos, sin necesidad de LoRAs externas.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La cuantización reporta una compresión de ~4x respecto a 16 bits y ~2x respecto a INT8 ConvRot, con una reducción del 45,9% en el tamaño de los pesos DiT para INT4 v3 y del 40,2% para NVFP4, manteniendo una fidelidad visual y de audio cercana a la pérdida nula según el autor.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de audio-vídeo sincronizado de forma nativa.
- Generación acelerada en 4 y 6 pasos mediante destilación fusionada en los pesos cuantizados.
- Ejecución local en GPUs de consumo NVIDIA (RTX 20/30/40/50 series) y de estación de trabajo (T4, A10, L4, L40/L40S, RTX PRO 6000 Blackwell).
- Escalado multi-GPU verificado (1,85x más rápido en 2x L40S).
- Integración con ComfyUI (nodo ComfyUI-QuantFunc), diffusers (MiniMaxH3Pipeline) y Python SDK.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; el modelo es de generación de vídeo, no de texto.

## Casos de uso

- Producción de vídeo publicitario local: generar clips de ~5 segundos (896x1184, 124 frames, 24 FPS) con audio sincronizado en una RTX 40 series, aprovechando la cuantización INT4 v3 para mantener el modelo completo en 13,8-14,6 GiB de VRAM sin depender de la nube.
- Prototipado rápido de storyboards: usar image-to-video para animar fotogramas clave y evaluar secuencias antes de la producción final, con generación en 4-6 pasos que reduce el tiempo por clip.
- Creación de contenido para redes sociales: generar clips cortos con audio nativo desde prompts de texto en un flujo ComfyUI, integrando el nodo ComfyUI-QuantFunc en un pipeline de automatización.
- Investigación en generación de vídeo: comparar el rendimiento de formatos INT4 v3 y NVFP4 en distintas generaciones de GPU (Turing, Ampere, Ada, Blackwell) usando los mismos pesos base y medir el impacto de la cuantización en la fidelidad.
- Despliegue en estaciones de trabajo con múltiples GPUs: escalar la inferencia de audio-vídeo en 2x L40S (1,85x de aceleración) para servir peticiones de generación en entornos de estudio o agencia.
- Evaluación de modelos cuantizados en ComfyUI: usar los pesos INT4 v3 como alternativa ligera a INT8 ConvRot en flujos de trabajo existentes, reduciendo el espacio en disco y la huella de VRAM del VAE de vídeo (de 2,20 GiB a 1,12 GiB).
- Generación de vídeo en GPUs de consumo para educación y demos: ejecutar el modelo completo en RTX 20/30/40 series con SM75/SM86/SM89, facilitando demostraciones locales sin infraestructura de datacenter.

## Benchmarks y rendimiento

El autor publica benchmarks de velocidad de bloques DiT frente a la línea base INT8 ConvRot, medidos en silicio real (T4, A10G, L40S, RTX PRO 6000 Blackwell):

| Arquitectura GPU (silicio de referencia) | Formato 4-bit | Aceleración de bloques DiT vs INT8 ConvRot | Tamano de pesos (INT8 ConvRot → 4-bit) |
|---|---|---:|---:|
| Turing (SM75, RTX 20 / T4) | INT4 v3 (`_int4`) | 1,53x – 2,12x | 19,53 GiB → 10,57 GiB (-45,9%) |
| Ampere (SM86, RTX 30 / A10) | INT4 v3 (`_int4`) | 1,41x – 1,93x | 19,53 GiB → 10,57 GiB (-45,9%) |
| Ada (SM89, RTX 40 / L4 / L40S) | INT4 v3 (`_int4`) | 1,47x – 1,80x | 19,53 GiB → 10,57 GiB (-45,9%) |
| Blackwell (SM120, RTX 50 / PRO 6000) | NVFP4 (`_nvfp4`) | 1,49x – 1,84x | 19,53 GiB → 11,67 GiB (-40,2%) |

No se han publicado resultados de benchmarks de calidad (FVD, CLIP score, etc.) en la información disponible. El autor afirma fidelidad visual y de audio cercana a la pérdida nula respecto a INT8 ConvRot, pero no aporta métricas objetivas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,8-14,6 GiB para el modelo completo de audio-vídeo con pesos de 4 bits, sin sobrecarga de ramas auxiliares.
- Tamaño de pesos DiT: 10,57 GiB (INT4 v3) o 11,67 GiB (NVFP4); VAE de vídeo a 4 bits: 1,12-1,63 GiB.
- GPUs recomendadas: RTX 20/30/40 series, T4, A10, L4, L40/L40S, RTX 6000 Ada para INT4 v3 (SM75/SM86/SM89); RTX 50 series y RTX PRO 6000 Blackwell para NVFP4 (SM120).
- Cabe en GPU de consumo: sí, en RTX 20/30/40 series con al menos ~14-15 GiB de VRAM; en RTX 50 series usar la variante NVFP4.
- Opciones de despliegue: diffusers (MiniMaxH3Pipeline), ComfyUI (nodo ComfyUI-QuantFunc), Python SDK de QuantFunc; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: inferencia de audio-vídeo en 2x L40S de 9,01 s a 4,87 s (1,85x de aceleración); no se aportan cifras de latencia para una sola GPU.
- Repositorio: 460,6 GB de tamaño total (incluye múltiples variantes de pesos y assets).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minimax-H3-Quantfunc-4bit | ~33.000 M (base) | no disponible | INT4 v3, NVFP4, INT8 ConvRot, VAE 4-bit | minimax-h3-community-license | Hugging Face (QuantFunc) |
| MiniMax-H3 (base) | ~33.000 M | no disponible | 16-bit (safetensors) | minimax-h3-community-license | Hugging Face (MiniMaxAI) |
| INT8 ConvRot (QuantFunc) | ~33.000 M (base) | no disponible | INT8 | minimax-h3-community-license | Hugging Face (QuantFunc) |

No se dispone de datos de otros modelos de generación de vídeo comparables en la información proporcionada. La comparativa se limita a las variantes del mismo modelo base publicadas por QuantFunc y MiniMaxAI.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de generación de vídeo, puede heredar sesgos de sus datos de entrenamiento no documentados.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la generación de vídeo puede producir contenido visual o audio incoherente con el prompt; no se aportan métricas de fidelidad objetivas.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados ni longitud de contexto; los prompts de texto pueden estar sujetos a limitaciones no especificadas.
- Restricciones de licencia: licencia minimax-h3-community-license (license: other); es necesario revisar los términos completos antes de uso comercial, ya que no es una licencia permisiva estándar.
- Caveat para producción: el repositorio ocupa 460,6 GB, por lo que la descarga y el almacenamiento requieren planificación; la cuantización a 4 bits puede introducir degradaciones de calidad no cuantificadas en los benchmarks publicados.
- La aceleración de 4 y 6 pasos está fusionada en los pesos; no se recomienda apilar LoRAs de aceleración externas según el autor.
- Compatibilidad de formatos: INT4 v3 requiere SM75/SM86/SM89; NVFP4 requiere SM120 (Blackwell); usar el formato incorrecto puede impedir la ejecución o degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/QuantFunc/Minimax-H3-Quantfunc-4bit
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Web oficial: https://www.quantfunc.com/
- ComfyUI-QuantFunc: https://github.com/QuantFunc/ComfyUI-QuantFunc
- Python SDK: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Perfil Hugging Face: https://huggingface.co/QuantFunc
- ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Civitai: https://civitai.com/user/quantfunc
- Discord: https://discord.gg/jCp9TpFWcn
