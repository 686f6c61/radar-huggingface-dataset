# nimamashiwdxiaojieba/Video-Companions-GGUF

## Resumen

Video-Companions-GGUF es un repositorio de archivos complementarios (text encoders y VAE) para los generadores de vídeo GGUF del proyecto Off Grid, pensados para ejecutarse con stable-diffusion.cpp. No es un modelo generativo por sí mismo: agrupa los componentes auxiliares que los generadores de texto-a-vídeo necesitan para convertir prompts y latentes en fotogramas. Lo publica el usuario nimamashiwdxiaojieba como redistribución sin cambios de ficheros de terceros.

El repositorio contiene tres archivos: un encoder de texto UMT5-XXL cuantizado a Q4_K_M (3,655 GB), un VAE de Wan 2.1 en safetensors (0,254 GB) y un encoder de texto Qwen3-VL-4B-Instruct cuantizado a Q4_K_M (2,497 GB). Cada uno se asigna mediante flags de sd-cli (`--t5xxl`, `--vae`, `--llm`) a generadores concretos como Wan2.1-T2V-1.3B, Wan2.2-TI2V-5B y LingBot-Video-Dense-1.3B.

Su relevancia es logística: centraliza en un único repositorio los ficheros compartidos que antes estaban dispersos en los repositorios de los generadores, lo que simplifica la descarga y el despliegue con stable-diffusion.cpp. La licencia declarada es Apache 2.0, heredada de las fuentes originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de componentes auxiliares: encoder de texto UMT5-XXL, encoder de texto Qwen3-VL-4B-Instruct y VAE de Wan 2.1 |
| Parametros totales | 4.022.468.096 (metadatos del Hub; corresponde al encoder Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) para los dos encoders de texto; safetensors sin cuantizar para el VAE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (encoders) y safetensors (VAE) |

Desglose de archivos del repositorio:

| Archivo | Rol | Flag sd-cli | Tamano | Generadores que lo usan |
|---|---|---|---:|---|
| `umt5-xxl-encoder-Q4_K_M.gguf` | Encoder de texto UMT5-XXL | `--t5xxl` | 3,655 GB | Wan2.1-T2V-1.3B-GGUF, Wan2.2-TI2V-5B-GGUF |
| `wan_2.1_vae.safetensors` | VAE de Wan 2.1 | `--vae` | 0,254 GB | Wan2.1-T2V-1.3B-GGUF, LingBot-Video-Dense-1.3B-GGUF |
| `Qwen3VL-4B-Instruct-Q4_K_M.gguf` | Encoder de texto Qwen3-VL 4B Instruct | `--llm` | 2,497 GB | LingBot-Video-Dense-1.3B-GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ni define arquitectura propia: redistribuye sin modificaciones tres artefactos de terceros. El encoder UMT5-XXL procede de google/umt5-xxl y su conversión a GGUF de city96/umt5-xxl-encoder-gguf (revisión `b535255bee98c2b0a59ea7c0ae2dcd0c6657b3b7`). El VAE procede de Wan-AI/Wan2.1-T2V-1.3B, empaquetado por Comfy-Org en Comfy-Org/Wan_2.1_ComfyUI_repackaged (revisión `123acf1cc74bccbb9bfff8ac1ee72edc08c2341d`). El encoder Qwen3-VL-4B-Instruct procede de Qwen/Qwen3-VL-4B-Instruct-GGUF (revisión `1cd86afb9a95c410a6038ab3b40d8b578c892266`).

No se dispone de datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF/DPO) en la información proporcionada. El VAE de Wan 2.2 (`wan2.2_vae.safetensors`) no se incluye en este repositorio porque ningún otro modelo lo utiliza; permanece en Wan2.2-TI2V-5B-GGUF. Los checksums de integridad están en el archivo SHA256SUMS del repositorio.

## Capacidades

- No genera vídeo por sí mismo: son ficheros complementarios que deben combinarse con un generador de la familia Off Grid.
- Codificación de prompts de texto a representaciones latentes mediante UMT5-XXL (Q4_K_M) o Qwen3-VL-4B-Instruct (Q4_K_M).
- Decodificación de latentes a fotogramas mediante el VAE de Wan 2.1.
- Integración con stable-diffusion.cpp mediante los flags `--t5xxl`, `--vae` y `--llm`.
- Compatibilidad con endpoints del Hub (`endpoints_compatible` en las etiquetas) y con el pipeline text-to-video.
- Soporte conversacional declarado en las etiquetas del repositorio.
- Capacidades multimodales del encoder Qwen3-VL-4B-Instruct (visión-lenguaje) heredadas del modelo base, aunque su uso aquí es como encoder de texto.
- No se declaran capacidades de tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Generación de vídeo texto-a-vídeo con Wan 2.1: descargar `umt5-xxl-encoder-Q4_K_M.gguf` y `wan_2.1_vae.safetensors` junto al generador Wan2.1-T2V-1.3B-GGUF y ejecutar sd-cli con `--t5xxl` y `--vae`; el encoder convierte el prompt y el VAE reconstruye los fotogramas.
- Generación de vídeo con Wan 2.2 TI2V-5B: reutilizar el mismo encoder UMT5-XXL y añadir el VAE específico de Wan 2.2 desde su repositorio de origen, ya que este repositorio no lo incluye.
- Generación de vídeo con LingBot-Video-Dense-1.3B: usar `Qwen3VL-4B-Instruct-Q4_K_M.gguf` como `--llm` y `wan_2.1_vae.safetensors` como `--vae`, aprovechando el encoder Qwen3-VL para prompts con componente visual.
- Despliegue reproducible en entornos con ancho de banda limitado: un único `hf download` con `--local-dir` obtiene todos los ficheros compartidos y evita descargas duplicadas entre generadores.
- Verificación de integridad en pipelines de producción: comparar los ficheros descargados con SHA256SUMS antes de lanzar la inferencia.
- Experimentación con stable-diffusion.cpp en local: los tres ficheros suman aproximadamente 6,4 GB, lo que permite montar un entorno de prueba de vídeo texto-a-vídeo en equipos con espacio en disco moderado.
- Distribución interna en organizaciones: al ser Apache 2.0 y redistribuir ficheros sin cambios, se puede espejar el repositorio en un registro privado manteniendo la atribución de NOTICE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 6,4 GB para el repositorio completo; 3,655 GB si solo se necesita el encoder UMT5-XXL; 2,497 GB para el encoder Qwen3-VL-4B; 0,254 GB para el VAE.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del generador de vídeo que se combine con estos ficheros, no de los componentes auxiliares en sí.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el requisito real lo marca el generador (Wan2.1-T2V-1.3B, Wan2.2-TI2V-5B o LingBot-Video-Dense-1.3B).
- Opciones de despliegue: stable-diffusion.cpp (sd-cli) con los flags `--t5xxl`, `--vae` y `--llm`; descarga mediante `hf download`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | Video-Companions-GGUF | city96/umt5-xxl-encoder-gguf | Comfy-Org/Wan_2.1_ComfyUI_repackaged |
|---|---|---|---|
| Tipo | Paquete de componentes (2 encoders + VAE) | Solo encoder UMT5-XXL en GGUF | Repackaging de componentes Wan 2.1 |
| Tamano del repo | 6,4 GB | no disponible | no disponible |
| Formatos | GGUF + safetensors | GGUF | safetensors |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Uso | Complementos para generadores Off Grid con sd-cli | Encoder de texto para modelos que usan UMT5 | Componentes para ComfyUI |

Este repositorio se diferencia de las fuentes originales por agrupar en un solo lugar los ficheros compartidos entre varios generadores; no aporta pesos nuevos ni modificaciones respecto a los repositorios de origen.

## Limitaciones y advertencias

- No es un modelo generativo: los ficheros no producen vídeo por sí solos y requieren un generador compatible de la familia Off Grid.
- Los ficheros son copias sin cambios de terceros; cualquier corrección o actualización debe buscarse en los repositorios de origen (city96, Comfy-Org, Qwen).
- El panel GGUF de Hugging Face muestra un solo archivo GGUF por repositorio; aquí describe uno de los dos encoders, lo que puede inducir a confusión sobre el contenido real.
- El VAE de Wan 2.2 no está incluido; los usuarios de Wan2.2-TI2V-5B deben obtenerlo por separado.
- Los enlaces fijados a commits anteriores al 2026-10-21 de los repositorios de generadores siguen funcionando, pero los ficheros se trasladaron a este repositorio en esa fecha.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto de los encoders incluidos.
- La licencia Apache 2.0 se hereda de las fuentes; conviene revisar NOTICE para las atribuciones exigidas en redistribuciones.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nimamashiwdxiaojieba/Video-Companions-GGUF
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Wan2.1-T2V-1.3B-GGUF: https://huggingface.co/off-grid-ai/Wan2.1-T2V-1.3B-GGUF
- Wan2.2-TI2V-5B-GGUF: https://huggingface.co/off-grid-ai/Wan2.2-TI2V-5B-GGUF
- LingBot-Video-Dense-1.3B-GGUF: https://huggingface.co/off-grid-ai/LingBot-Video-Dense-1.3B-GGUF
- city96/umt5-xxl-encoder-gguf: https://huggingface.co/city96/umt5-xxl-encoder-gguf
- Comfy-Org/Wan_2.1_ComfyUI_repackaged: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- Qwen/Qwen3-VL-4B-Instruct-GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- google/umt5-xxl: https://huggingface.co/google/umt5-xxl
- Wan-AI/Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Qwen/Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
