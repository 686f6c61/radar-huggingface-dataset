# RunningHubAI/rh-snofsmossv1-1a-base-int8convrot.safetensors-unet

## Resumen

`rh-snofsmossv1-1a-base-int8convrot.safetensors-unet` es un archivo de pesos UNET para generación de vídeo a partir de texto (text-to-video), publicado por RunningHub en nombre del autor Farrux Ismoilov. No se trata de un modelo de lenguaje ni de un transformer de texto: es el componente UNET de un pipeline de difusión para vídeo, empaquetado en formato safetensors y cuantizado a INT8 con una variante de rotación de convoluciones (int8convrot). El repositorio contiene un único archivo de pesos de 5163 MiB (aproximadamente 5,4 GB), pensado para cargarse en ComfyUI o en la plataforma RunningHub.

El modelo se presenta como un finetune de `moss-image`, un modelo base del que no se aportan detalles técnicos en la model card. La nomenclatura del identificador sugiere una versión base v1.1a del proyecto "snofsMoss", pero no hay información publicada sobre el número de parámetros, la arquitectura interna del UNET, el número de pasos de difusión ni la resolución de vídeo soportada.

Su relevancia es limitada y muy específica: se trata de un artefacto de pesos orientado a usuarios de ComfyUI y de la plataforma RunningHub que quieran reproducir un pipeline de generación de vídeo concreto. No hay benchmarks, no hay documentación técnica más allá de la tabla de la model card y no hay datos de adopción (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNET de difusión para text-to-video (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un UNET de difusión) |
| Tipos de cuantizacion | INT8 (variante "convrot", rotación de convoluciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors (archivo `snofsMossv1_1a_base_int8ConvRot.safetensors`, 5163 MiB) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un UNET para text-to-video, finetuneado a partir de `moss-image`. No se especifica si el backbone es un transformer de difusión (DiT), un UNET convolucional clásico o una arquitectura híbrida; tampoco se detalla el número de bloques, la dimensión de los embeddings de texto, el tipo de encoder de texto asociado ni el scheduler de difusión previsto.

El único dato técnico concreto es la cuantización: el sufijo `int8convrot` sugiere pesos en INT8 con una transformación de rotación aplicada a las convoluciones, una técnica habitual para reducir el error de cuantización en capas convolucionales. No hay información sobre el dataset de entrenamiento, el número de pasos, el uso de RLHF/DPO (no aplicable en un modelo de difusión) ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de vídeo a partir de texto (pipeline `text-to-video`), presumiblemente dentro de un flujo de difusión con un encoder de texto externo no incluido en este repositorio.
- Integración con ComfyUI como nodo UNET, según las etiquetas del repositorio.
- Carga en la plataforma RunningHub, que ofrece ejecución online y API.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Generación de clips de vídeo cortos a partir de prompts textuales en ComfyUI: el archivo se carga como UNET dentro de un grafo de difusión y se combina con el encoder de texto y el VAE correspondientes al proyecto original.
- Prototipado rápido de ideas audiovisuales: al ser un peso INT8 de 5,4 GB, permite iterar en una estación de trabajo con GPU de consumo sin necesidad de infraestructura de gran escala.
- Reproducción de resultados en RunningHub: usuarios de la plataforma pueden cargar el modelo público referenciado y obtener salidas consistentes con el pipeline del autor.
- Automatización vía API de RunningHub: integración en flujos de generación de vídeo bajo demanda para marketing o contenido social, siempre que se respete la licencia upstream.
- Experimentación con cuantización INT8 en difusión de vídeo: útil para investigadores que quieran medir la degradación de calidad frente a pesos en FP16/BF16 del mismo modelo.
- Fine-tuning posterior sobre el UNET cuantizado o sobre su versión original, si el proyecto upstream lo permite, para estilos visuales concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 5163 MiB (unos 5,4 GB); en inferencia hay que sumar activaciones, encoder de texto y VAE, por lo que se recomienda al menos 12-16 GB de VRAM para resoluciones y duraciones modestas.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para mayor resolución y lotes; tarjetas de 8 GB pueden ser insuficientes según la configuración del pipeline.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070 Ti y superiores, siempre que el resto del pipeline quepa en memoria.
- Opciones de despliegue: ComfyUI (nativo), RunningHub (online y API). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un UNET de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables ni ofrece métricas que permitan una comparación rigurosa con otros UNET de text-to-video (por ejemplo, variantes de Stable Video Diffusion, AnimateDiff o modelos propietarios como Seedance). El propio autor referencia Seedance 2.5 en el contexto de la API de RunningHub, pero sin datos que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Licencia no especificada: la model card remite a la licencia del proyecto original o upstream, por lo que el uso comercial queda condicionado a verificar los términos de `moss-image` y del proyecto "snofsMoss".
- Ausencia total de documentación técnica: no hay parámetros, arquitectura, datos de entrenamiento ni evaluación, lo que dificulta la reproducibilidad.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusión: artefactos, incoherencias temporales y contenido no fiel al prompt.
- Cuantización INT8: puede degradar la calidad frente a pesos en FP16/BF16; conviene validar la salida antes de usarla en producción.
- Dependencia de un pipeline externo: el archivo UNET por sí solo no genera vídeo; requiere encoder de texto, VAE y scheduler compatibles con el proyecto original.
- Adopción nula en el momento de la consulta (0 descargas, 0 likes), lo que implica ausencia de validación comunitaria.
- Fecha de creación indicada como 2026-12-12, posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-snofsmossv1-1a-base-int8convrot.safetensors-unet
- Modelo original en RunningHub: https://www.runninghub.ai/model/public/2131755280202555393
- Página del autor: https://www.runninghub.ai/user-center/2054431968929820674
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentación API (EN): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentación API (CN): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
- Telegram del autor: https://t.me/darken_ai
