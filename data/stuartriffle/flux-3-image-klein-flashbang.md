# StuartRiffle/FLUX-3-Image-Klein-Flashbang

## Resumen

FLUX-3-Image-Klein-Flashbang es un paquete de distribución del modelo de difusión text-to-image `black-forest-labs/flux-3-image-klein`, publicado por el usuario StuartRiffle. No es un modelo nuevo ni un ajuste fino: es un reempaquetado de pesos cuantizados a GGUF (Q4 y Q8, originalmente producidos por Unsloth AI) junto con el codificador de texto (Qwen3-VL-4B-Instruct, también en GGUF), el autoencoder de imágenes (VAE de FLUX.2) y el tokenizador, todo ello dentro de un único archivo ZIP sin compresión de 19,2 GB.

Está diseñado exclusivamente para Flashbang, un servidor local de modelos compatible con la API de OpenAI para GPUs NVIDIA, desarrollado por el mismo autor. La relevancia práctica es limitada fuera de ese ecosistema: el paquete no es un GGUF estándar y otros motores de inferencia (llama.cpp, ComfyUI, diffusers) no pueden cargarlo. Para investigadores y desarrolladores que necesiten evaluar el modelo, el interés está en que documenta la composición interna del pipeline FLUX-3 Klein y una técnica experimental llamada "Residual view".

El repo incluye además archivos `residual-view-*.bin`: redes pequeñas en bf16 que traducen el estado interno de modelos de lenguaje (Qwen4 35B A3B, Qwen3.5 9B, Qwen3.8 27B, GLM 5.3 Flash, DeepSeek V4.1 Flash, entre otros) a filas del prompt proyectado del modelo, permitiendo generar imágenes a partir del estado oculto de un LLM mientras responde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (transformer FLUX-3 Klein) con codificador de texto Qwen3-VL-4B-Instruct y VAE de FLUX.2 |
| Parametros totales | no disponible (el repo pesa 19,2 GB e incluye transformer, text encoder, VAE y tokenizer) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4 (UD-Q4_K_XL) y Q8 (Q8_0) para el transformer; codificador de texto también en GGUF |
| Idiomas soportados | no disponibles |
| Licencia | FLUX Kommunity License (uso no comercial; comercial solo para "Qualifying Users") |
| Formato de pesos | ZIP sin compresión con tensores GGUF, codificador de texto GGUF, VAE y tokenizador; exclusivo de Flashbang |
| Variante | Reempaquetado de `black-forest-labs/flux-3-image-klein` |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo base es `black-forest-labs/flux-3-image-klein`, un modelo de generación de imágenes a partir de texto. El paquete expone su composición: un transformer de difusión que opera sobre representaciones latentes, un codificador de texto Qwen3-VL-4B-Instruct cuantizado a GGUF por Unsloth AI y el VAE de FLUX.2 como autoencoder de imágenes. La cuantización GGUF (Q4 y Q8) fue realizada por Unsloth AI sobre los pesos del transformer; Flashbang los empaqueta sin modificar.

No se dispone de datos de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones específicas del modelo base más allá de la integración con Flashbang. La única técnica documentada es "Residual view", un experimento del motor Flashbang que entrena redes bf16 pequeñas (entre 160 y 192 MB, alrededor de 90 millones de pesos en el caso de Qwen4 35B A3B) para mapear el estado interno de un LLM a filas del prompt proyectado de FLUX-3 Klein, calibradas frente a lo que produce el codificador de texto del propio modelo para las mismas palabras.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image).
- Generación condicionada por el estado interno de un LLM mediante "Residual view" (experimento de Flashbang, disponible a partir de la versión 0.13.0).
- Codificador de texto multimodal Qwen3-VL-4B-Instruct incluido en el paquete.
- No se documentan capacidades de tool calling, razonamiento agéntico, audio ni otras modalidades.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de FLUX-3 Klein en local: instalar Flashbang (>0.12.0), seleccionar el paquete en la página Diffusion y generar imágenes sin depender de API externas, usando cuantizaciones Q4 o Q8 según la VRAM disponible.
- Investigación sobre "Residual view": generar imágenes a partir del estado oculto de un LLM mientras responde, usando los archivos `residual-view-*.bin` correspondientes (Qwen4 35B A3B, Qwen3.5 9B, Qwen3.8 27B, GLM 5.3 Flash, DeepSeek V4.1 Flash, entre otros).
- Integración con clientes compatibles con la API de OpenAI: al ser Flashbang un servidor local compatible con OpenAI, el paquete puede servirse a aplicaciones que ya consumen ese formato de API.
- Prototipado de pipelines text-to-image en entornos con GPU NVIDIA y requisitos de privacidad (sin salida de datos a la nube).
- Comparativa de cuantizaciones: usar el paquete Q4 frente al Q8 para medir el impacto de la cuantización GGUF en calidad y velocidad dentro de Flashbang.
- Reproducción de la composición del pipeline FLUX-3 Klein: el ZIP contiene transformer, text encoder, VAE y tokenizador, lo que permite inspeccionar los componentes exactos del modelo base.
- No es adecuado para despliegue en motores distintos de Flashbang (llama.cpp, ComfyUI, diffusers, TGI), porque el formato no es GGUF estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria: Flashbang está diseñado para GPUs NVIDIA y el paquete no se carga en otros motores.
- El repositorio completo ocupa 19,2 GB e incluye las variantes Q4 y Q8; el espacio necesario en disco y VRAM depende de la cuantización elegida (Q4 inferior a Q8), pero no se publican cifras exactas de VRAM.
- No se indican GPUs recomendadas (A100, H100, RTX 4090, etc.) ni si cabe en GPUs de consumo.
- Despliegue: únicamente Flashbang (versión posterior a 0.12.0; en Windows, instalador desde su página de releases), seleccionando el modelo en la página Diffusion (página Model en versiones anteriores).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Motor compatible | Licencia | Disponibilidad |
|---|---|---|---|---|
| FLUX-3-Image-Klein-Flashbang | ZIP con GGUF + text encoder + VAE (exclusivo Flashbang) | Flashbang | FLUX Kommunity License | Hugging Face, 0 descargas, 0 likes |
| black-forest-labs/flux-3-image-klein | Pesos del modelo base | Según el repositorio oficial | FLUX Kommunity License | Hugging Face (oficial) |
| unsloth/flux-3-image-klein-GGUF | GGUF (UD-Q4_K_XL, Q8_0) | Motores GGUF compatibles | FLUX Kommunity License | Hugging Face |

No se dispone de datos de rendimiento para comparar los tres.

## Limitaciones y advertencias

- El paquete no es un GGUF estándar: no puede cargarse en llama.cpp, ComfyUI, diffusers ni otros motores; solo Flashbang.
- La licencia FLUX Kommunity License permite uso no comercial y uso comercial únicamente a los "Qualifying Users"; es responsabilidad del usuario verificar si cumple los requisitos.
- No es un producto oficial de Black Forest Labs y no está respaldado ni validado por la compañía.
- El modelo base tiene 0 descargas y 0 likes en el repositorio, y fue creado el 2026-12-12: es un artefacto reciente sin comunidad que lo valide.
- Riesgo de alucinación visual y sesgos del modelo base: no documentados en la información disponible.
- Idiomas y contexto no disponibles: no se puede evaluar su cobertura multilingüe.
- La funcionalidad "Residual view" es experimental y depende de versiones concretas de Flashbang (0.13.0, 0.14.2, 0.15.0, 0.16.2, 0.18.0 según el modelo de lenguaje).
- Requiere GPU NVIDIA y Windows o entorno compatible con Flashbang; no se documentan alternativas de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StuartRiffle/FLUX-3-Image-Klein-Flashbang
- Motor Flashbang: https://github.com/StuartRiffle/Flashbang
- Releases de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- GGUF de Unsloth: https://huggingface.co/unsloth/flux-3-image-klein-GGUF
