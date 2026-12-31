# rootonchair/pi-H3-nunchaku-lite-nvfp4

## Resumen

pi-H3 Nunchaku Lite NVFP4 es una cuantización en formato NVFP4 del transformer de pi-H3 1.5, un modelo de difusión de 20.000 millones de parámetros para generación conjunta de vídeo y audio a partir de texto. Lo publica el usuario rootonchair (cuantización) sobre el modelo base Lakonik/pi-H3, derivado a su vez de MiniMaxAI/MiniMax-H3. El problema que resuelve es el coste de inferencia del transformer original: las versiones cuantizadas permiten ejecutarlo en GPUs con menos memoria y en solo 2 o 4 pasos de denoising.

La cuantización usa SVDQuant con un flujo de baja dimensión de rango 32, suavizado por rango de pesos (*weight-span smoothing*) y grupos NVFP4 de 16 elementos, sin datos de calibración. El adaptador de pi-H3 ya está fusionado en los pesos y se incluye un codificador de texto cuantizado en NF4 (Qwen3VLForConditionalGeneration). La ventana de contexto y el número de tokens de entrenamiento no se detallan en la información disponible.

Es relevante ahora por su eficiencia: el modelo genera vídeo y audio con 2 o 4 pasos en lugar de un número mayor de pasos típico en difusión, y existe una variante INT4 para GPUs anteriores a la serie RTX 50. El repositorio ocupa 66,3 GB y se ofrece en cuatro variantes según pasos (2 y 4) y uso de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer 3D de difusión para vídeo + audio (clase `_MiniMaxH3Transformer3DModelMod`, Diffusers/LakonLab) |
| Parámetros totales | 20.000 millones (según model card del transformer pi-H3 1.5) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (SVDQuant, grupos de 16, rama low-rank rango 32); codificador de texto en NF4 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (`other`) |
| Formato de pesos | safetensors (`diffusion_pytorch_model.safetensors`) |
| Pipeline | text-to-video |
| Librería | diffusers (requiere además LakonLab) |
| Variantes incluidas | 4step-dwd (raíz), 2step-dwd, 4step, 2step, text_encoder |
| Pasos de denoising | 2 o 4 |

## Arquitectura y entrenamiento

La arquitectura es un transformer 3D de difusión (`diffusers`) para generación conjunta de vídeo y audio. pi-H3 1.5 integra un *pixel head* en el propio transformer para las variantes `4step-dwd` y `2step-dwd`, mientras que las variantes `4step` y `2step` usan el VAE de vídeo original del modelo MiniMax-H3 (descarga de 9,7 GiB). La cuantización NVFP4 se aplica con SVDQuant: un flujo de baja dimensión de rango 32 que absorbe las activaciones más problemáticas, suavizado por rango de pesos y cuantización NVFP4 en grupos de 16, todo sin datos de calibración.

Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El adaptador específico de pi-H3 ya viene fusionado en los pesos cuantizados, por lo que no requiere carga separada.

## Capacidades

- Generación de vídeo a partir de texto con 2 o 4 pasos de denoising.
- Generación conjunta de audio y vídeo (prompts con descripción de escena, *soundscape* y música no diegética).
- Variantes con *pixel head* integrado (`dwd`) que evitan el VAE de vídeo original.
- Soporte de prompts estructurados mediante el formato `integrated_multimodal_description`, `overall_soundscape` y `non_diegetic_music`.
- Codificador de texto Qwen3VL cuantizado en NF4 (basado en modelo multimodal Qwen3VL), incluido en el repositorio.
- Compatibilidad de carga con Diffusers 0.40.0 y con `nunchaku-lite` 0.6.1.
- No se documentan tool calling, agentes, modo de razonamiento ni capacidades multilingües específicas.

## Casos de uso

- **Generación rápida de clips de vídeo con audio en producción local**: con 2 o 4 pasos y cuantización NVFP4, el transformer de 20B se puede ejecutar reduciendo el tiempo de denoising frente a modelos de vídeo sin destilación por pasos.
- **Prototipado de vídeo publicitario o de redes sociales**: el pipeline text-to-video acepta prompts estructurados con descripción de escena, sonido y música, lo que permite generar borradores con pista de audio sin ensamblar clips por separado.
- **Investigación en cuantización de modelos de difusión**: el repositorio sirve como referencia de una receta SVDQuant NVFP4 sin calibración, con grupos de 16 y rama low-rank rango 32, replicable sobre otros transformers de vídeo.
- **Despliegue en estaciones de trabajo con RTX 50**: la variante NVFP4 está pensada para GPUs que soportan este formato; se reduce el pico de VRAM a aproximadamente 21 GiB liberando el codificador de texto antes de cargar el transformer.
- **Renderizado en GPUs anteriores a la serie 50**: el autor ofrece el modelo hermano INT4 (`rootonchair/pi-H3-nunchaku-lite-int4`) para equipos con arquitecturas Ampere/Ada sin NVFP4 nativo.
- **Evaluación comparativa de variantes de pasos**: el repositorio incluye 2step, 4step y sus variantes `dwd`, lo que permite comparar calidad, tiempo de inferencia y memoria con y sin el VAE de vídeo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pico de VRAM documentado en el código de ejemplo: aproximadamente 21 GiB, liberando el codificador de texto (`del text`) y vaciando caché antes de cargar el transformer.
- El VAE de vídeo original (variantes `4step` y `2step`) requiere una descarga adicional de 9,7 GiB desde MiniMaxAI/MiniMax-H3.
- GPU recomendadas: tarjetas serie RTX 50 para NVFP4; para GPUs anteriores el autor redirige a la variante INT4.
- Cabe en GPUs de consumo de gama alta con 24 GiB o más (p. ej. RTX 4090/5090), según el pico de 21 GiB declarado.
- Opciones de despliegue: Diffusers 0.40.0 con LakonLab, o `nunchaku-lite` 0.6.1 con `accelerate`; dependencias adicionales `kernels` y `bitsandbytes`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi-H3 Nunchaku Lite NVFP4 (este) | 20B | 2 o 4 | NVFP4 SVDQuant + NF4 text encoder | MiniMax H3 Community | Hugging Face |
| rootonchair/pi-H3-nunchaku-lite-int4 | 20B | 2 o 4 | INT4 | MiniMax H3 Community | Hugging Face |
| Lakonik/pi-H3 | no disponible | 2 o 4 | original (sin cuantizar) | no disponible en la info | Hugging Face |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | original | MiniMax H3 Community | Hugging Face |

No se dispone de datos de benchmarks para establecer una comparación de rendimiento numérica.

## Limitaciones y advertencias

- **Licencia restrictiva y territorial**: las instrucciones del autor advierten de que estos pesos son derivados de MiniMax H3 y que su aceptación de la MiniMax H3 Community License Agreement no concede derechos en la Unión Europea, el Reino Unido, la República de Corea ni Estados Unidos. Verificación legal obligatoria antes de cualquier uso comercial.
- **Formato NVFP4 específico**: requiere GPUs compatibles (serie RTX 50); en otras arquitecturas hay que usar la variante INT4.
- **Dependencia de LakonLab**: Diffusers no incluye la clase de modelo pi-H3, por lo que la carga estándar no funciona sin ese repositorio.
- **Bug conocido de slicing**: LakonLab pasa a algunas capas vistas con *stride*, que `nunchaku-lite` 0.6.1 y Diffusers 0.40.0 interpretan mal sin error; el autor incluye un *forward pre hook* para forzar `.contiguous()`.
- **Riesgo de alucinación y sesgos**: no se documentan en la información disponible; aplican los del modelo base MiniMax-H3.
- **Idiomas y contexto**: no disponibles, por lo que no se puede garantizar cobertura multilingüe.
- **Versiones fijadas**: el ejemplo fija `diffusers==0.40.0` y `nunchaku-lite==0.6.1`; versiones distintas pueden romper la carga.
- **Descarga total**: 66,3 GB de repositorio más 9,7 GiB del VAE de vídeo si se usan las variantes con VAE original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rootonchair/pi-H3-nunchaku-lite-nvfp4
- Modelo base pi-H3: https://huggingface.co/Lakonik/pi-H3
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Variante INT4 para GPUs anteriores a RTX 50: https://huggingface.co/rootonchair/pi-H3-nunchaku-lite-int4
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Guía de prompts de vídeo: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md
- Repositorio LakonLab: https://github.com/Lakonik/LakonLab#installation
