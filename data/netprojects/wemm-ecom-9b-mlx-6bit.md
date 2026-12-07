# netprojects/WeMM-Ecom-9B-MLX-6bit

## Resumen

WeMM-Ecom-9B-MLX-6bit es una conversión a formato MLX del modelo WeMM-Ecom-9B de Tencent (WeChat Vision), una familia de modelos visión-lenguaje especializados en comercio electrónico y ajustados a partir de Qwen3.5. Esta versión concreta, publicada por NetProjects (Internet Projects Ltd), cuantiza los pesos a 6 bits con cuantización afín y tamaño de grupo 64, e incluye el codificador visual, con un tamaño de repositorio de 8,2 GB. El modelo está pensado para ejecutarse en Apple Silicon mediante la librería mlx-vlm.

El modelo resuelve tareas multimodales propias del ámbito e-commerce: lectura de imágenes de producto, comparación de varias imágenes simultáneas y comprensión de vídeo combinado con texto, en chino e inglés. Incorpora un modo de razonamiento híbrido ("thinking") activado por defecto que puede desactivarse por petición mediante el parámetro `enable_thinking`.

Con 9.409.813.744 parámetros totales y licencia Apache-2.0, esta build de 6 bits es la recomendada por el autor de la conversión como equilibrio entre tamaño y fidelidad respecto a los pesos bf16 originales: conserva el 98,0% del siguiente token idéntico y un KL medio de 0,0043 frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basado en Qwen3.5 (qwen3_5), con codificador visual incluido; no disponible el detalle interno de capas ni atención |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits afín, group size 64 (build MLX); el autor publica también builds de 4 y 8 bits |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx, mlx-vlm) |

## Arquitectura y entrenamiento

WeMM-Ecom-9B es un modelo visión-lenguaje construido sobre Qwen3.5 (Qwen Team, Alibaba Cloud) y ajustado por Tencent (WeChat Vision) para el dominio del comercio electrónico. La model card de esta conversión no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención ni composición del dataset de entrenamiento); únicamente confirma que se trata de un modelo multimodal que procesa imagen, múltiples imágenes y vídeo junto con texto, y que incluye codificador visual. La información sobre el proceso de entrenamiento, volumen de tokens y uso de RLHF o DPO no está disponible en la documentación proporcionada y debe consultarse en la model card original de Tencent.

La innovación destacable de esta publicación concreta es la conversión a MLX con cuantización de 6 bits, verificada contra los pesos bf16 originales de Tencent en la revisión `9761812`. El autor reporta que los ficheros fuente coinciden en tamaño y hash SHA-256 con el Hub, que el tokenizador, la plantilla de chat y los ficheros de procesador son los originales sin modificar, y que el codificador visual está incluido en todas las builds. La fidelidad se midió con 10 prompts cortos en inglés y chino (thinking activado en 4 y desactivado en 6) sobre 345 posiciones con teacher forcing.

## Capacidades

- Generación de texto multimodal a partir de imágenes de producto: títulos, descripciones y puntos de venta.
- Comprensión de múltiples imágenes simultáneas (por ejemplo, comparar dos listados del mismo producto).
- Comprensión de vídeo combinado con texto.
- Razonamiento híbrido: modo thinking activado por defecto y desactivable por petición mediante `enable_thinking`.
- Conversación multi-turno (pipeline image-text-to-text, etiqueta conversational).
- Capacidades multilingües limitadas a chino e inglés.
- Servido mediante `mlx_vlm.server` con API compatible con OpenAI.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Generación de fichas de producto: a partir de una foto, el modelo produce un título corto y tres puntos de venta, tal como muestra el ejemplo de la model card; es adecuado para catalogación masiva en marketplaces.
- Comparación de listados duplicados: con dos imágenes de entrada y thinking activado, el modelo explica diferencias entre dos publicaciones del mismo producto, útil para moderación de catálogo y detección de duplicados.
- Extracción de atributos visuales: identificar color, tipo de producto y precio visible en la imagen (verificado en las pruebas del autor con una camiseta azul y etiqueta de 99 yuanes).
- Análisis de vídeo de producto: al soportar vídeo junto con texto, puede resumir o describir contenido de vídeos de demostración de producto en chino o inglés.
- Asistencia a vendedores: generación de respuestas y descripciones en conversaciones multi-turno con contexto visual del artículo.
- Prototipado local en Mac: gracias a la build MLX de 8,2 GB con pico de memoria de 8,7 GB en prueba de imagen, permite desarrollar y validar flujos multimodales de e-commerce en un portátil Apple Silicon sin GPU dedicada.
- Integración en herramientas de escritorio: la etiqueta lm-studio y el servidor compatible con OpenAI facilitan su uso en aplicaciones locales de análisis de catálogo.

## Benchmarks y rendimiento

La model card de esta conversión remite a las tablas de benchmarks de la model card original de Tencent (comparativas de e-commerce y generales, en modo instruct y thinking), presentadas como imágenes, sin cifras numéricas transcritas en el texto. No se han publicado resultados numéricos de benchmarks en la información disponible.

Sí se reportan métricas de fidelidad de la cuantización frente a los pesos bf16 originales:

| Build | Tamano | Mismo siguiente token que el original bf16 | KL medio vs original | Memoria pico, prueba de imagen |
|---|---|---|---|---|
| MLX 6 bits (recomendada) | 8,2 GB | 98,0% | 0,0043 | 8,7 GB |
| MLX 8 bits | 10,4 GB | 99,1% | 0,0008 | 10,8 GB |
| MLX 4 bits | 6,0 GB | 94,2% | 0,0517 | 6,6 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,7 GB de pico en prueba de imagen para la build de 6 bits; 10,8 GB para la de 8 bits; 6,6 GB para la de 4 bits.
- Plataforma objetivo: Apple Silicon (etiqueta apple-silicon); las pruebas se realizaron en un MacBook Pro M5 Max de 128 GB con mlx 0.32.4 y mlx-vlm 0.7.11.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para este formato MLX; el modelo está empaquetado para MLX y no se documenta una build para CUDA.
- Cabe en GPU de consumo en el ecosistema Apple: sí, en equipos con memoria unificada suficiente (la build de 4 bits reduce el requisito a 6,6 GB).
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate` y API Python), `mlx_vlm.server` con API compatible con OpenAI, y LM Studio (etiqueta lm-studio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| WeMM-Ecom-9B-MLX-6bit (esta ficha) | 9,41 B | No disponible | MLX, 6 bits, Apple Silicon | Apache-2.0 | Especializado en e-commerce, imagen múltiple y vídeo, zh/en |
| netprojects/WeMM-Ecom-9B-MLX-8bit | 9,41 B | No disponible | MLX, 8 bits | Apache-2.0 | Mayor fidelidad (99,1% mismo token), 10,4 GB |
| netprojects/WeMM-Ecom-9B-MLX-4bit | 9,41 B | No disponible | MLX, 4 bits | Apache-2.0 | Menor tamaño (6,0 GB), fidelidad reducida (94,2%) |
| tencent/WeMM-Ecom-9B (original) | 9,41 B | No disponible | Pesos bf16 | Apache-2.0 | Referencia de fidelidad; requiere más memoria |

No se dispone de datos de benchmarks numéricos ni de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se documenta soporte de castellano.
- Especialización en dominio e-commerce: el rendimiento en tareas generales fuera de ese ámbito no está cuantificado en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no se documentan evaluaciones específicas de factualidad.
- La cuantización a 6 bits introduce desviación respecto al original (2,0% de divergencia en siguiente token, KL 0,0043); para máxima fidelidad debe usarse la build de 8 bits.
- Solo disponible en formato MLX para Apple Silicon; no hay build CUDA documentada en esta publicación.
- El modo thinking está activado por defecto y consume más tokens; debe desactivarse con `enable_thinking=False` para respuestas directas y para limitar coste.
- Licencia Apache-2.0, que permite uso comercial; el fichero LICENSE es el original de Tencent e incluye la sección de terceros de Qwen3.5 (Alibaba Cloud, Apache-2.0).
- NetProjects no está afiliado a Tencent ni a Alibaba; la conversión es de terceros, aunque verificada contra los pesos originales.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeMM-Ecom-9B-MLX-6bit
- Modelo base original: https://huggingface.co/tencent/WeMM-Ecom-9B
- Build de 8 bits: https://huggingface.co/netprojects/WeMM-Ecom-9B-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/WeMM-Ecom-9B-MLX-4bit
- Perfil del autor de la conversión: https://huggingface.co/netprojects
- Sitio web de NetProjects: https://netprojects.com
