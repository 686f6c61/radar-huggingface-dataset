# Olympicson/wan22-comfy-fp8

## Resumen

Olympicson/wan22-comfy-fp8 es un repositorio de pesos del modelo de generación de vídeo Wan 2.2, en su variante de 14B parámetros cuantizada a fp8 (scaled), empaquetada específicamente para su uso en ComfyUI. No se trata de un modelo entrenado por el autor del repositorio, sino de una copia sin modificar de los archivos publicados por Comfy-Org en su repositorio Wan_2.2_ComfyUI_Repackaged, reorganizada en la estructura de carpetas que espera ComfyUI.

El paquete incluye el modelo de difusión Wan 2.2 14B en fp8, los LoRAs LightX2V de 4 pasos (que permiten reducir el número de pasos de muestreo y acelerar la inferencia), el codificador de texto umT5 y el VAE de Wan 2.1. Cubre tanto la tarea de texto a vídeo como la de imagen a vídeo.

Es relevante para desarrolladores que quieran desplegar generación de vídeo de alta calidad en ComfyUI con requisitos de VRAM reducidos gracias a la cuantización fp8 y a los LoRAs de destilación de pasos. El repositorio ocupa 86,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de video, familia Wan 2.2) |
| Parametros totales | 14B (variante 14B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (scaled) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (estructura de carpetas de ComfyUI), incluye LoRAs LightX2V, codificador umT5 y VAE Wan 2.1 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo de difusión Wan 2.2 14B; únicamente indica que se trata de los archivos de texto a vídeo e imagen a vídeo en fp8 scaled, acompañados de los LoRAs LightX2V de 4 pasos, el codificador de texto umT5 y el VAE de Wan 2.1. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación destacable de este empaquetado es la combinación de cuantización fp8 con los LoRAs LightX2V, que permiten generar vídeo en 4 pasos de muestreo en lugar de las decenas habituales en modelos de difusión de vídeo, reduciendo el coste computacional de la inferencia. Los pesos son copias sin modificar del repositorio oficial de Comfy-Org, por lo que la calidad del modelo subyacente es la del Wan 2.2 original.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen de referencia (image-to-video).
- Inferencia acelerada mediante LoRAs LightX2V de 4 pasos.
- Integración directa en ComfyUI mediante la estructura de carpetas predefinida.
- Codificación de texto mediante umT5.
- Decodificación de vídeo mediante el VAE de Wan 2.1.
- No se documentan capacidades de tool calling, agentes, visión general o audio.

## Casos de uso

- Prototipado rápido de vídeo generativo en ComfyUI: el paquete ya está organizado en las carpetas que ComfyUI espera, por lo que se puede cargar sin reempaquetar pesos ni convertir formatos.
- Generación de clips cortos para redes sociales: con los LoRAs de 4 pasos, la inferencia es viable en hardware de gama alta de consumo, lo que permite iterar sobre prompts con rapidez.
- Animación de imágenes fijas (image-to-video): útil para dar movimiento a ilustraciones, fotografías de producto o conceptos de diseño.
- Creación de material de previsualización en estudios de animación y publicidad: permite generar borradores de escenas antes de la producción final.
- Investigación en modelos de difusión de vídeo: sirve como base fp8 reproducible para comparar estrategias de cuantización y destilación de pasos.
- Pruebas de pipelines de generación de vídeo en local: al ser Apache 2.0 y estar empaquetado para ComfyUI, es adecuado para validar flujos de trabajo antes de migrar a infraestructura de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 86,1 GB, pero en inferencia solo se carga el modelo de difusión en fp8 junto con el codificador de texto y el VAE; la VRAM necesaria depende de la resolución y duración del vídeo generado.
- La cuantización fp8 reduce a la mitad el peso del modelo de difusión respecto a fp16, lo que facilita su carga en GPUs con 24 GB o más de VRAM, aunque no se dispone de cifras exactas en la información proporcionada.
- GPUs recomendadas: no disponible en la información; por el tamaño del modelo, se espera que requiera GPUs de gama alta (A100, H100 o RTX 4090) para resoluciones y duraciones habituales.
- Despliegue: ComfyUI es el entorno previsto; no se documentan opciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olympicson/wan22-comfy-fp8 | 14B (fp8) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Comfy-Org/Wan_2.2_ComfyUI_Repackaged | 14B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Wan 2.1 (VAE incluido en este paquete) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al repositorio original de Comfy-Org del que este paquete es copia sin modificar; no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una copia sin modificar de Comfy-Org/Wan_2.2_ComfyUI_Repackaged; no aporta mejoras ni ajustes propios del autor.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de vídeo puede producir contenido sesgado o inapropiado según el prompt.
- Riesgo de alucinación visual: los vídeos generados pueden contener artefactos, incoherencias temporales o detalles irreales.
- No se especifican los idiomas soportados por el codificador umT5 en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo Wan 2.2 original y de los LoRAs LightX2V incluidos.
- El tamaño del repositorio (86,1 GB) implica requisitos de almacenamiento considerables y tiempos de descarga largos.
- No hay información sobre latencia, throughput ni requisitos exactos de VRAM, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Olympicson/wan22-comfy-fp8
- Repositorio original de Comfy-Org: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged
