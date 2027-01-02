# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, publicada por Xylolabs el 20 de diciembre de 2026. El modelo base lo desarrolla meta-models y pertenece a la familia Muse-Glimmer, orientada a tareas de imagen-a-texto y conversación multimodal. Esta variante concreta ha sido sometida a un proceso de "abliteration" (eliminación de capas o direcciones de rechazo) para producir una versión sin censura, etiquetada como "uncensored".

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo multimodal de 30B parámetros en hardware Apple Silicon mediante el framework MLX, algo que las versiones en precisión nativa no permiten en equipos de consumo; por otro, advierte de que se trata de un derivado modificado que altera el comportamiento de seguridad del modelo original. La ventana de contexto, los idiomas soportados y los detalles de entrenamiento no están disponibles en la información proporcionada.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. El tamaño del repositorio es de 33,5 GB, coherente con un modelo de 30B parámetros cuantizado a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Muse-Glimmer, multimodal image-text-to-text) |
| Parametros totales | 30B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX, etiqueta "quantized") |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B. Se sabe que es un modelo multimodal de tipo imagen-a-texto (pipeline image-text-to-text) y que la familia se asocia a los artículos arXiv 2504.13181 y 2609.19969, cuyos contenidos no se han proporcionado. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La variante aquí documentada introduce dos transformaciones respecto al modelo base: una cuantización de 8 bits en el formato de MLX (pensado para Apple Silicon) y un proceso de abliteration que reduce la tendencia del modelo a rechazar peticiones, dando lugar a la etiqueta "uncensored". No se especifica la metodología exacta empleada en el abliteration ni el impacto que tiene sobre las capacidades del modelo.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational".
- Procesamiento multimodal de imagen y texto (entrada de imágenes, salida de texto).
- Capacidad supuestamente ampliada para responder a peticiones que el modelo original rechazaría, debido la abliteration.
- Cuantización de 8 bits optimizada para ejecución local en Apple Silicon con MLX.
- No consta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de capturas de pantalla en local: el modelo puede recibir una imagen y describir o resumir su contenido en un Mac con chip Apple Silicon, sin enviar datos a servicios en la nube, gracias a la cuantización MLX.
- Pruebas de investigación sobre alineación y seguridad: este derivado permite estudiar cómo la abliteration afecta a la tasa de rechazo y a la calidad de las respuestas en comparación con el modelo base.
- Prototipado de aplicaciones de visión por computador bajo demanda: desarrolladores que quieran validar pipelines de imagen-a-texto en equipos de consumo pueden usar el modelo como componente local antes de migrar a infraestructura mayor.
- Evaluación de cuantización a 8 bits: sirve para medir la degradación de calidad frente al modelo original en tareas de descripción de imágenes y conversación.
- Generación de descripciones de producto a partir de fotografías en flujos internos, siempre que el contenido sea apropiado y se asuma la falta de filtros de seguridad del estado del modelo.
- Docencia y talleres sobre modelos multimodales: al caber en hardware de consumo y estar bajo licencia Apache 2.0, es utilizable en entornos educativos con equipos Mac, aunque debe advertirse del comportamiento sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia mediante MLX: pensado para Apple Silicon (series M1, M2, M3, M4 y posteriores con memoria unificada suficiente).
- Tamaño del repositorio: 33,5 GB, lo que da una estimación orientativa del espacio y de la memoria unificada necesaria para cargar los pesos, sin contar caché ni estados de atención.
- GPU recomendadas: Apple Silicon con al menos 64 GB de memoria unificada para margen cómodo; con 32 GB el modelo entra justo y requiere las instrucciones específicas de la librería MLX.
- GPU discretas (NVIDIA): el formato MLX no está pensado para ejecutarse en GPUs NVIDIA; para ello sería necesario un modelo GGUF o un formato alternativo, no disponible en esta información.
- Despliegue: librería mlx (Python) sobre macOS; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit | 30B (sin verificar) | no disponible | Apache 2.0 | MLX 8-bit | Derivado abliterado, acceso restringido |
| meta-models/Muse-Glimmer-1.5-30B | 30B (sin verificar) | no disponible | no disponible | no disponible | Modelo base sin cuantizar ni modificar |
| Muse-Glimmer-1.5-30B en cuantización GGUF | no disponible | no disponible | no disponible | GGUF | No disponible en la información proporcionada |
| Otras variantes Uncensored de Muse-Glimmer | no disponible | no disponible | no disponible | no disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Al tratarse de un derivado abliterado, el modelo tiene una tasa de rechazo reducida: puede generar contenido que el modelo base rechazaría, por lo que no debe desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones que comparen la fidelidad de este derivado con el modelo original.
- El proceso de abliteration puede degradar capacidades generales; no hay datos que cuantifiquen ese impacto.
- Idiomas y longitud de contexto: no disponibles; no se debe asumir un soporte multilingüe amplio.
- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que añade una dependencia externa de aprobación.
- Uso comercial permitido por la licencia Apache 2.0, pero el cumplimiento de las condiciones de acceso al repositorio y de la licencia del modelo base no se detalla en esta información.
- Está diseñado para Apple Silicon y MLX: no es directamente desplegable en GPUs NVIDIA ni en servidores Linux sin conversión previa.
- El recuento de parámetros no está verificado por la plataforma; no conviene dimensionar infraestructura solo a partir del nombre "30B".

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Artículo arXiv 2504.13181: https://arxiv.org/abs/2504.13181
- Artículo arXiv 2609.19969: https://arxiv.org/abs/2609.19969
