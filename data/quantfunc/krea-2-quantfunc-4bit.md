# QuantFunc/Krea-2-QuantFunc-4bit

## Resumen

Krea-2-QuantFunc-4bit es una cuantización de 4 bits del modelo de generación de imágenes Krea-2-Turbo, desarrollada por QuantFunc. El modelo base pertenece a Krea y está diseñado para texto-a-imagen (text-to-image) mediante la librería `diffusers` y el pipeline `Krea2Pipeline`.

La relevancia de esta versión reside en su reducción de huella: los pesos cuantizados ocupan entre 7,51 y 8,21 GiB, lo que supone una reducción de aproximadamente el 40 % frente a la variante `INT8 ConvRot` nativa (12,57 GiB) y unas 4 veces menos que en 16 bits. Incluye dos formatos: INT4 v3 para GPUs NVIDIA Turing, Ampere y Ada (SM75/SM86/SM89) y NVFP4 para Blackwell (SM120).

El objetivo es habilitar inferencia rápida y con fidelidad fotorealista en GPUs de consumo, incluidas tarjetas de 8 GB, reduciendo la latencia de inferencia del DiT hasta un factor de 3,49× respecto a la línea base INT8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) del base model Krea-2-Turbo; cuantización 4-bit |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no LLM) |
| Tipos de cuantización | INT4 v3 (`SM75`/`SM86`/`SM89`) y Blackwell NVFP4 (`SM120`) |
| Idiomas soportados | no disponibles |
| Licencia | krea-2-community-license (categoría other) |
| Formato de pesos | safetensors (dos variantes: `krea2_turbo_quantfunc_int4.safetensors` de 7,51 GiB y `krea2_turbo_quantfunc_nvfp4.safetensors` de 8,21 GiB) |

## Arquitectura y entrenamiento

Krea-2-QuantFunc-4bit es una conversión cuantizada del modelo Krea-2-Turbo, etiquetado como `base_model_relation: quantized`. El pipeline declarado es `text-to-image` con `diffusers:Krea2Pipeline` y soporte de ComfyUI a través del plugin `QuantFunc PC Engine >= 0.0.30`. La arquitectura subyacente es un Diffusion Transformer (DiT) denominado en la documentación como "DiT inference", con cuantización de pesos a 4 bits.

La cuantización emplea dos formatos distintos según la arquitectura GPU: INT4 v3 para SM75/SM86/SM89 y NVFP4 nativo con Tensor Cores para SM120. Según la model card, no existe sobrecoste por ramas auxiliares ("zero auxiliary-branch overhead") y el proceso persigue una fidelidad fotorealista casi sin pérdidas, preservando composición, nitidez de textura, iluminación y color. No se dispone de datos sobre tokens de entrenamiento, dataset ni etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en resolución declarada de 1024×1024 con 8 pasos de muestreo (T2I de 8 pasos).
- Fidelidad fotorealista en composición, texturas finas, iluminación y color, según la model card.
- Inferencia optimizada por arquitectura GPU: kernels INT4 v3 en SM75–SM89 y kernels NVFP4 con Tensor Cores en SM120.
- Integración con `diffusers` (Krea2Pipeline) y con ComfyUI mediante el nodo/plugin QuantFunc.
- Compatibilidad orientada a GPUs de consumo de 8 GB, con pico de VRAM de 5,53 GiB en RTX 5060 Ti.
- No disponible: soporte de tool calling, agentes, capacidades multilingües, visión o audio (no aplicable a un modelo de texto-a-imagen).

## Casos de uso

- Generación de imágenes fotorealistas en estaciones de trabajo con GPU de consumo: el modelo cabe en tarjetas de 8 GB (pico de 5,53 GiB en RTX 5060 Ti 8 GB) con latencia de 24,31 s por imagen a 1024×1024 y 8 pasos, lo que permite crear imágenes sin depender de servicios en la nube.
- Prototipado rápido de conceptos visuales en pipelines de diseño: con 8 pasos de muestreo y latencias de 0,78 s en Blackwell SM120 o 1,25 s en Ada SM89, es apto para iterar prompts de forma interactiva.
- Automatización de contenido para marketing y publicidad: la variante NVFP4 en GPUs Blackwell reduce el tiempo de inferencia frente a INT8 (2,03 s → 0,78 s en SM120), lo que facilita lotes de generación en producción.
- Flujos de trabajo en ComfyUI para artistas y estudios: el plugin ComfyUI-QuantFunc expone los pesos cuantizados con carga en frío más rápida (por ejemplo, 4,76 s frente a 6,62 s en Ada SM89), útil en entornos colaborativos con recarga frecuente de modelos.
- Desarrollo de aplicaciones con la Python SDK de QuantFunc: permite integrar la generación de imágenes en servicios backend que corren sobre GPUs Ampere o Ada con menor consumo de VRAM (hasta 5,29 GiB menos de pico en Ada).
- Investigación en cuantización de modelos de difusión: el modelo sirve como referencia para comparar INT4 v3 frente a NVFP4 y frente a líneas base INT8 en hardware real (Turing, Ampere, Ada, Blackwell).

## Benchmarks y rendimiento

Datos de la model card medidos frente a ComfyUI `UNETLoader` nativo con `INT8 ConvRot` (12,57 GiB de pesos) en 1024×1024 y 8 pasos:

| GPU / arquitectura | Formato 4-bit | DiT INT8 nativo | DiT QuantFunc 4-bit | Aceleración | VRAM pico | Carga en frío |
|---|---|---:|---:|---:|---:|---:|
| Turing (SM75) | INT4 v3 | 31,96 s | 10,65 s | 3,00× | 14,1 → 9,95 GiB (−4,18) | 14,43 s → 8,50 s |
| Ampere (SM86) | INT4 v3 | 9,89 s | 3,97 s | 2,49× | 14,2 → 10,1 GiB (−4,11) | 7,53 s → 5,34 s |
| Ada (SM89) | INT4 v3 | 3,47 s | 1,25 s | 2,78× | 14,4 → 9,15 GiB (−5,29) | 6,62 s → 4,76 s |
| Blackwell (SM120) | NVFP4 | 2,03 s | 0,78 s | 2,61× | 14,7 → 9,61 GiB (−5,12) | no disponible |
| RTX 5060 Ti 8 GB (SM120) | NVFP4 | 84,92 s | 24,31 s | 3,49× | 6,55 → 5,53 GiB (−1,01) | no disponible |

Mejoras E2E declaradas: 2,87× (Turing), 2,40× (Ampere), 2,60× (Ada) y 2,67× (Blackwell). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 5,53 GiB en RTX 5060 Ti 8 GB (NVFP4) y entre 9,15 y 10,1 GiB en GPUs de gama más alta con INT4 v3/NVFP4, según la tabla de rendimiento.
- GPUs recomendadas: RTX 20/30/40 series, Tesla T4 15 GB, NVIDIA A10 24 GB y L40S 48 GB para INT4 v3 (SM75/SM86/SM89); RTX 50 series (5060 Ti, 5070, 5080, 5090) y RTX PRO 6000 para NVFP4 (SM120).
- Cabe en GPU de consumo de 8 GB (RTX 5060 Ti 8 GB), con 5,53 GiB de pico.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline`, ComfyUI con el plugin `QuantFunc PC Engine >= 0.0.30`, Python SDK de QuantFunc. No se menciona soporte de vLLM, llama.cpp o TGI (no aplicables a un modelo de difusión).
- Latencia y throughput estimados: latencias DiT por imagen de 0,78 s (SM120), 1,25 s (SM89), 3,97 s (SM86), 10,65 s (SM75) y 24,31 s en RTX 5060 Ti 8 GB; no se indica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo / formato | Tamaño de pesos | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Krea-2-QuantFunc-4bit (INT4 v3) | DiT cuantizado 4-bit | 7,51 GiB | krea-2-community-license | Hugging Face (QuantFunc) |
| Krea-2-QuantFunc-4bit (NVFP4) | DiT cuantizado 4-bit | 8,21 GiB | krea-2-community-license | Hugging Face (QuantFunc) |
| Krea-2-Turbo (base) | Modelo original | no disponible | no disponible | Hugging Face (krea) |
| Línea base ComfyUI INT8 ConvRot | DiT cuantizado 8-bit | 12,57 GiB | no disponible | ComfyUI nativo |

No se dispone de comparativas con otros modelos de texto-a-imagen de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia `krea-2-community-license` (categoría `other`): es necesario revisar sus términos antes de cualquier uso comercial, ya que la model card no detalla las restricciones.
- Es una cuantización del modelo base Krea-2-Turbo: los resultados dependen de las capacidades y sesgos del modelo original, que no se detallan en la información disponible.
- La documentación afirma fidelidad "near-lossless", pero no cuantifica métricas objetivas (FID, CLIP score, etc.) frente al modelo de 16 bits.
- Los benchmarks se han medido con `QuantFunc PC Engine >= 0.0.30`; el rendimiento puede variar con otras versiones del plugin o con ComfyUI sin dicho plugin.
- Requiere GPU NVIDIA de las arquitecturas indicadas (SM75 a SM120): no hay soporte declarado para GPUs AMD, Apple Silicon u otras plataformas.
- No disponibles: sesgos conocidos, riesgos específicos de alucinación visual, limitaciones de idioma de los prompts y requisitos de memoria del modelo base sin cuantizar.
- El repositorio pesa 34,1 GB en total, por lo que es necesario descargar solo el archivo safetensors correspondiente a la GPU objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuantFunc/Krea-2-QuantFunc-4bit
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Web oficial de QuantFunc: https://www.quantfunc.com/
- Plugin ComfyUI-QuantFunc: https://github.com/QuantFunc/ComfyUI-QuantFunc
- Python SDK: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Perfil de QuantFunc en Hugging Face: https://huggingface.co/QuantFunc
- Perfil en ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Perfil en Civitai: https://civitai.com/user/quantfunc
- Discord: https://discord.gg/jCp9TpFWcn
