# supermind/ACE-Music-V1-Flash-BF16-comfyui

## Resumen

ACE Music V1 Flash es un modelo de generacion de musica a partir de texto desarrollado por TimeDomain (ACE Studio), distribuido originalmente en un layout de tres componentes (`lm/`, `dit/`, `decoder/`). Este repositorio, publicado por el usuario `supermind`, es una conversion no oficial del checkpoint original a un unico fichero safetensors en BF16 sin cuantizar, pensado para usarse directamente en ComfyUI mediante los nodos nativos incorporados desde ComfyUI 0.48.

La arquitectura combina un modelo de lenguaje Qwen3.5 con parametros de bucle ("looped Qwen3.5 LM"), un DiT (Diffusion Transformer) y un decoder de audio, sumando 1403 tensores en un unico checkpoint de 10,6 GB. El modelo genera audio estereo a 48 kHz con una duracion de hasta 600 segundos por pista y soporte para 30 idiomas, aceptando texto descriptivo, letras con etiquetas de estructura (`[Verse]`, `[Chorus]`) y notas de arreglo.

Su relevancia actual radica en que facilita el acceso al modelo en flujos de trabajo de ComfyUI sin necesidad de cuantizacion INT8, manteniendo los pesos originales en BF16, y en que incluye un paquete de nodos personalizados con diez workflows que cubren generacion texto-a-musica, cover, reemplazo de estilo, hum-to-song y tecnicas experimentales de edicion basadas en SDEdit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (DiT) + LM Qwen3.5 con parametros de bucle + decoder de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin cuantizar (checkpoint oficial alternativo en INT8 convrot) |
| Idiomas soportados | 30 idiomas (segun la model card) |
| Licencia | ace-music-v1-flash-community-license (other) |
| Formato de pesos | safetensors (single-file, 1403 tensores, 10,6 GB) |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques: un LM basado en Qwen3.5 con parametros de bucle (proyeccion, escala `softplus(dt_bias)`, decaimiento y tabla de estado inicial), un DiT que actua como modelo de difusion sobre latentes de audio, y un decoder VAE que reconstruye la forma de onda. En este repositorio los pesos del transformer se almacenan en BF16, mientras que el decoder VAE, el buffer `silence_latents` y los escalares `refiner_scale` se guardan en F32; los JSON del tokenizer se empaquetan como tensores uint8. La conversion se realizo con el script `convert_ace_flash_to_comfy.py` a partir del release original, sin reentrenamiento ni cuantizacion adicional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El proceso de generacion emplea un sampler KSampler con scheduler `ab3`, 15 pasos y cfg 1, y no admite prompt negativo: la estructura musical se controla mediante etiquetas de seccion y notas de arreglo en el texto. El modelo tambien soporta modos de referencia aproximada basados en SDEdit y transcripcion mediante SheetSage2 (opcional, procedente de Comfy-Org/YuE2).

## Capacidades

- Generacion de musica a partir de texto (text-to-audio) con caption, letras y duracion.
- Generacion instrumental cuando el campo de letras esta vacio.
- Audio estereo a 48 kHz con hasta 600 segundos por pista.
- Soporte de 30 idiomas en las letras.
- Control estructural mediante etiquetas `[Verse]`, `[Chorus]` y notas de arreglo como `[Chorus - Full Band, Stacked Harmonies]`.
- Workflows de hum-to-song (melodia tarareada a cancion completa), cover exacto y reemplazo de estilo.
- Modos experimentales: reemplazo de palabras, retake, reemplazo de seccion, mashup por condicionamiento, mashup latente, referencia aproximada (SDEdit) y mezcla directa de dos audios.
- Integracion nativa en ComfyUI mediante nodos `TextEncodeAceMusicFlash`, `EmptyAceMusicFlashLatentAudio`, `KSampler` y `VAEDecodeAudio`.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo generativo de audio.

## Casos de uso

- Produccion musical asistida: generar borradores completos de hasta 10 minutos a partir de una descripcion de estilo y letras estructuradas, utiles como maquetas antes de la grabacion real.
- Creacion de bandas sonoras para videojuegos o cortometrajes: el control de duracion exacta via el nodo `seconds` permite ajustar la pista a la longitud de la escena.
- Hum-to-song: convertir una melodia tarareada en una cancion arreglada, un flujo util para compositores que trabajan a partir de ideas vocales.
- Cover y reemplazo de estilo: transformar una pista existente manteniendo la estructura pero cambiando la instrumentacion o el genero, con palancas de precision de score/plan.
- Generacion de jingles y musica publicitaria en varios idiomas: el soporte de 30 idiomas permite adaptar letras a mercados distintos sin cambiar el pipeline.
- Prototipado rapido de ideas musicales en entornos ComfyUI: al integrarse como checkpoint unico, se puede encadenar con otros nodos de postprocesado, mezcla o transcripcion (SheetSage2) en un mismo grafo.
- Educacion musical y experimentacion: los workflows de mashup y SDEdit permiten estudiar como el modelo responde a referencias parciales y condicionamientos latentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta ejemplos de audio generados (reemplazo de estilo de 1:50, referencia aproximada de 1:55 y hum-to-song de 3:54) y una comparativa de tamano y VRAM frente al checkpoint oficial INT8, sin metricas objetivas de calidad.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 10,6 GB en disco y requiere offloading dinamico de VRAM en tarjetas de 12 GB o menos; la model card indica que funciona en una RTX 3070 Ti de 8 GB con el offloading dinamico de ComfyUI activado.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de offloading, tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100) permitirian mantener los pesos en VRAM sin descarga.
- Cabe en GPU de consumo: si, con offloading en tarjetas de 8 GB como la RTX 3070 Ti; el checkpoint oficial INT8 (6,9 GB) es la alternativa mas ligera.
- Opciones de despliegue: ComfyUI 0.48 o superior con nodos nativos de ACE Music Flash; el paquete `ComfyUI-ACE-Music-Flash-Tools` anade nodos personalizados y workflows de ejemplo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (supermind BF16) | safetensors single-file | 10,6 GB | BF16 sin cuantizar | ace-music-v1-flash-community-license | Conversion no oficial, 1403 tensores, requiere offloading en <=12 GB |
| Comfy-Org/ACE-Music-V1-Flash | safetensors | 6,9 GB | INT8 convrot + escalas | ace-music-v1-flash-community-license | Checkpoint oficial cuantizado, 2603 tensores, mas ligero |
| ACE-Music/ACE-Music-V1-Flash | layout `lm/`, `dit/`, `decoder/` | no disponible | BF16 original | ace-music-v1-flash-community-license | Release original de TimeDomain, no es single-file |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a otros modelos de generacion musical.

## Limitaciones y advertencias

- Conversion no oficial: el autor del repositorio no es TimeDomain ni Comfy-Org; la model card advierte explicitamente de que se trata de una conversion comunitaria.
- Licencia `ace-music-v1-flash-community-license` con restricciones especificas: es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- Varios modos del paquete de nodos estan marcados como experimentales o no verificados (reemplazo de palabras, retake, reemplazo de seccion, mashups, SDEdit y mezcla de audio) y pueden no funcionar o producir resultados incorrectos.
- No admite prompt negativo; el control de la salida depende de etiquetas de estructura y notas de arreglo, lo que limita el ajuste fino.
- El checkpoint BF16 exige offloading en GPU de 12 GB o menos, con la penalizacion de latencia que ello implica.
- No hay informacion sobre sesgos del modelo, riesgo de alucinacion musical ni evaluaciones de calidad objetivas.
- El campo de idiomas figura como no disponible en los metadatos de Hugging Face, aunque la model card menciona 30 idiomas.
- Los ejemplos de audio incluidos son renders de prueba y no constituyen una evaluacion sistematica de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/supermind/ACE-Music-V1-Flash-BF16-comfyui
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Checkpoint oficial cuantizado: https://huggingface.co/Comfy-Org/ACE-Music-V1-Flash
- Licencia: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
- PR de ComfyUI con soporte nativo: https://github.com/Comfy-Org/ComfyUI/pull/18379
- Paquete de nodos personalizados: https://github.com/supermind-poster/ComfyUI-ACE-Music-Flash-Tools
- SheetSage2 (audio encoder opcional): https://huggingface.co/Comfy-Org/YuE2
