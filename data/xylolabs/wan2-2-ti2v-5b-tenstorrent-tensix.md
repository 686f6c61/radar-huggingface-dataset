# Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix

## Resumen

Wan2.2-TI2V-5B-Tenstorrent-Tensix es un paquete de pesos publicado por Xylolabs que contiene únicamente el codificador de texto UMT5 procedente de Wan-AI/Wan2.2-TI2V-5B-Diffusers, preparado para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo generativo completo: el DiT, el VAE y el pipeline de vídeo han sido omitidos de forma explícita, por lo que el repositorio solo incluye los pesos del text encoder en la carpeta `text-encoder-bf16/`.

El objetivo del paquete es servir de componente reutilizable para adaptadores que ejecuten la codificación de prompts en NPUs de Tenstorrent, manteniendo la convención de matrices NK con transposición del operando derecho y permitiendo la carga por streaming de bloques de embeddings. El repositorio ocupa 11,4 GB y almacena los pesos en safetensors en bfloat16 y float32.

Su relevancia es acotada pero específica: facilita portar la fase de codificación de texto de Wan2.2 a hardware Tensix sin necesidad de descargar el pipeline completo, y bajo licencia Apache 2.0 compatible con uso comercial. Es un proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UMT5 (codificador de texto tipo transformer, componente de Wan2.2-TI2V-5B) |
| Parametros totales | No disponible (el repositorio solo publica el text encoder; el nombre comercial hace referencia al bundle Wan2.2-TI2V-5B de 5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 y float32 (sin cuantizaciones de menor precisión publicadas) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 11,4 GB |
| Carpeta de pesos | `text-encoder-bf16/` (11,36 GB) |
| Modelo base | Wan-AI/Wan2.2-TI2V-5B-Diffusers |
| Pipeline declarado | text-to-video (heredado del modelo base) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

El componente corresponde al codificador de texto UMT5 utilizado por Wan2.2 para transformar prompts en representaciones que alimentan al DiT del pipeline text-to-video. UMT5 es un encoder transformer multilingüe derivado de la familia T5, y en este repositorio se distribuye exclusivamente como pesos en safetensors en bfloat16 y float32, sin tokenizador ni definición de arquitectura incluidos.

No se documentan en la información disponible datos de entrenamiento propios: no hay número de tokens, composición del dataset ni detalles de RLHF/DPO. El paquete es una preparación de pesos para NPUs Tensix, no un modelo entrenado desde cero. La innovación técnica relevante es de integración: los pesos se organizan para carga por streaming (por ejemplo, las primeras 4.096 filas de la matriz de embeddings mediante `iter_component` y `embedding.000000`), y el adaptador debe concatenar los bloques en orden de filas, respetar la convención NK con transposición del operando derecho y aportar la arquitectura y el tokenizador.

## Capacidades

- Codificación de prompts de texto multilingües para pipelines de generación de vídeo (fase text encoder de Wan2.2).
- Producción de embeddings por bloques, con carga selectiva de filas de la matriz de embeddings.
- Ejecución orientada a NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante adaptadores externos.
- Compatibilidad con PyTorch y safetensors para inspección y carga de pesos.
- No incluye generación de vídeo, difusión, VAE ni decodificación de imagen: esas capacidades residen en el modelo base y no están en este repositorio.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni visión.

## Casos de uso

- Portar la codificación de texto de Wan2.2 a NPUs Tenstorrent: el paquete permite cargar solo el UMT5 en Wormhole o Blackhole y evitar descargar el pipeline completo de 5B, reduciendo el peso de la integración en entornos Tensix.
- Investigación de rendimiento en aceleradores Tensix: sirve para medir throughput y latencia de un encoder UMT5 en NPU sin la complejidad del DiT ni del VAE, aislando el cuello de botella de la fase de texto.
- Desarrollo de adaptadores personalizados: los ejemplos de carga por streaming (`iter_component`, `embedding.000000`) permiten construir cargadores que concatenen bloques en orden de filas y respeten la convención NK con transposición del operando derecho.
- Evaluación de precisión bf16 frente a fp32: al publicar ambos formatos, se pueden comparar embeddings producidos en bfloat16 y float32 para decidir la precisión de despliegue en producción.
- Integración en pipelines de vídeo ya existentes: un equipo que ya ejecute el DiT y el VAE de Wan2.2 en otro backend puede sustituir únicamente el text encoder por esta versión Tensix y mantener el resto del pipeline.
- Verificación de licencias y procedencia en entornos corporativos: el repositorio incluye `LICENSE`, `UPSTREAM_LICENSE_NOTE.txt`, `NOTICE` y `CODE_LICENSE`, lo que facilita auditorías de cumplimiento Apache 2.0 antes de desplegar.
- Docencia y experimentación con modelos de difusión: al ser un componente aislado de 11,36 GB, resulta manejable para estudiar cómo se representa un prompt antes de entrar en el denoiser.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos del text encoder ocupan 11,36 GB en el repositorio; en bfloat16 la huella en memoria es del orden de esa cifra, y en float32 aproximadamente el doble. No se publican cifras oficiales de memoria en ejecución.
- GPU recomendadas: no aplica como objetivo principal; el paquete está preparado para NPUs Tenstorrent Tensix (Wormhole, Blackhole). Para inspección o carga en PyTorch se puede usar cualquier GPU con memoria suficiente para 11,36 GB o más.
- GPU de consumo: una RTX 4090 (24 GB) o una RTX 3090 (24 GB) pueden alojar los pesos en bfloat16 para tareas de inspección; no hay datos de inferencia en GPU consumer para este paquete.
- Opciones de despliegue: carga directa con PyTorch y safetensors mediante el script `load_components.py` incluido en `text-encoder-bf16/`; descarga selectiva con `hf download --include "text-encoder-bf16/*"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix | Solo text encoder UMT5 para Tensix | No disponible (repo de 11,4 GB) | No disponible | Apache 2.0 | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | Pipeline completo text-to-video (DiT + VAE + text encoder) | 5B (según nombre del bundle) | No disponible | Apache 2.0 (según el paquete) | Hugging Face |
| google/umt5-xxl | Encoder UMT5 original | No disponible en la información | No disponible | Apache 2.0 (según la model card) | Hugging Face |

La diferencia principal frente al bundle de Wan es el alcance: este repositorio solo aporta el text encoder y añade preparación para Tensix, mientras que el original incluye el pipeline completo. Frente a google/umt5-xxl, el paquete de Xylolabs está adaptado a la convención NK y al formato de carga por bloques de Tensix.

## Limitaciones y advertencias

- No es un modelo utilizable por sí solo: sin DiT, VAE, arquitectura y tokenizador no puede generar vídeo ni texto.
- El pipeline declarado (`text-to-video`) es herencia del modelo base y puede inducir a error sobre las capacidades reales del repositorio.
- No se publican datos de sesgos, tasas de alucinación ni evaluación de calidad de los embeddings.
- La longitud de contexto y el número de parámetros del encoder no están documentados en la información disponible.
- El adaptador debe implementar correctamente la concatenación de bloques en orden de filas y la transposición del operando derecho (convención NK); un error en este punto produce embeddings incorrectos sin aviso.
- La licencia Apache 2.0 cubre los pesos y el loader, pero el uso debe respetar también las notas de licencia de Wan y de Google UMT5 incluidas en el repositorio.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio se renombró el 2026-11-27 desde Wan2.2-UMT5-Tenstorrent-Tensix-Components; enlaces o scripts antiguos pueden apuntar a rutas obsoletas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia pública de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix
- Modelo base Wan2.2-TI2V-5B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- UMT5 original de Google: https://huggingface.co/google/umt5-xxl
- Repositorio de código del loader (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Activos gráficos de marca: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
