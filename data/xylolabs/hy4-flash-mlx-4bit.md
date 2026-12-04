# Xylolabs/Hy4-flash-MLX-4bit

## Resumen

Hy4-flash-MLX-4bit es una conversión al formato MLX de 4 bits del modelo tencent/Hy4-flash, un transformer multimodal de tipo MoE (mezcla de expertos) desarrollado por Tencent. La conversión la firma Xylolabs, que publica los pesos cuantizados y adaptados para su ejecución nativa en Apple Silicon mediante la librería mlx-lm. El modelo resultante ocupa 160,18 GB en disco y mantiene una ventana de contexto de hasta 1 millón de tokens, lo que lo sitúa en la categoría de modelos de contexto largo con capacidad de procesamiento de imagen y texto.

El modelo base declara 220.000 millones de parámetros totales con 12.000 millones activos por token, aunque el recuento real de safetensors del repositorio cuantizado refleja 155.578.270.229 parámetros almacenados. Esta discrepancia es habitual en repositorios MoE cuantizados, donde los pesos se empaquetan en formatos de baja precisión y el recuento se realiza sobre los tensores efectivamente guardados. La relevancia actual del modelo radica en que permite ejecutar un MoE multimodal de gran escala en hardware de consumo de gama alta de Apple, algo impensable con los pesos en BF16.

La ficha se centra en la versión cuantizada MLX 4-bit, pero incluye referencias al modelo base cuando la información lo permite. No se dispone de datos de entrenamiento detallados ni de benchmarks estándar en la información proporcionada, por lo que esas secciones se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parámetros totales | 220.000 millones (según model card); 155.578.270.229 en safetensors del repo cuantizado |
| Parámetros activos | 12.000 millones (según model card) |
| Longitud de contexto | Hasta 1.000.000 tokens (según tabla de hardware) |
| Tipos de cuantización | MLX 4-bit (esta versión); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (license: other) |
| Formato de pesos | safetensors en formato MLX (mlx-lm 0.32.2) |
| Tamaño del repositorio | 163,5 GB |
| Tamaño de los pesos 4-bit | 160,18 GB |
| Pipeline | image-text-to-text |
| Librería | mlx |

## Arquitectura y entrenamiento

La información disponible confirma que Hy4-flash es un modelo MoE multimodal con capacidad de entrada de imagen y texto, con 220.000 millones de parámetros totales y 12.000 millones activos. La model card menciona la existencia de archivos "Engram" que se leen de forma aleatoria durante la generación, lo que sugiere un mecanismo de memoria o recuperación de conocimiento externo integrado en el modelo, aunque no se detalla su funcionamiento técnico. También se menciona un "DFly2 drafter" para decodificación especulativa, incluido en el directorio `hy4_mlx/` y adaptado de código Apache-2.0 de transformers. El modelo soporta tres niveles de esfuerzo de razonamiento: `no_think`, `high` y `max`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card no incluye detalles sobre la arquitectura interna del MoE (número de expertos, estrategia de enrutamiento) ni sobre el codificador visual. Estos datos se marcan como no disponibles.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de imagen y texto combinados (image-text-to-text), lo que permite tareas de descripción, razonamiento visual y respuesta a preguntas sobre imágenes.
- Razonamiento con niveles de esfuerzo configurables (`no_think`, `high`, `max`), lo que permite ajustar el coste computacional a la complejidad de la tarea.
- Decodificación especulativa mediante el drafter DFly2, incluido en el paquete de conversión, para acelerar la generación.
- Soporte de contexto largo de hasta 1 millón de tokens en configuraciones de hardware con suficiente memoria unificada.
- Ejecución nativa en Apple Silicon mediante mlx-lm 0.32.2.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o capacidades de audio en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar entradas de hasta 1 millón de tokens, lo que permite cargar informes anuales, expedientes o manuales técnicos con figuras y tablas, y formular preguntas sobre su contenido sin fragmentación.
- Asistencia en investigación sobre Apple Silicon: investigadores que trabajan en Mac Studio M5 Ultra pueden ejecutar un MoE multimodal de 220B parámetros en local, sin depender de servicios en la nube, para experimentos de razonamiento visual y generación de texto.
- Prototipado de aplicaciones multimodales en local: desarrolladores que necesitan validar pipelines image-text-to-text pueden usar esta conversión MLX para iterar rápidamente en hardware Apple antes de desplegar en infraestructura CUDA con el modelo base.
- Generación de descripciones técnicas de imágenes: en entornos de documentación técnica o catalogación de activos visuales, el modelo puede generar descripciones detalladas en inglés o chino a partir de capturas, diagramas o fotografías.
- Razonamiento de alto esfuerzo bajo demanda: con el nivel `max` de esfuerzo de razonamiento, el modelo es adecuado para tareas de análisis complejo donde se prioriza la calidad de la respuesta sobre la latencia, como revisión de código o diagnóstico de problemas técnicos.
- Conversación multi-turno con contexto largo: en aplicaciones de atención al cliente o asistentes técnicos donde el historial de conversación es extenso, la ventana de 1M tokens permite mantener todo el contexto sin resúmenes intermedios.
- Experimentación con cuantización y decodificación especulativa: el repositorio incluye métricas de divergencia KL y acuerdos top-1 frente a BF16, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización 4-bit en modelos MoE multimodales.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación:

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,256439 | 83,608% |
| Chat | 0,397236 | 83,821% |
| Held-out | 0,184808 | 86,922% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de MLX sobre Apple Silicon, se usa memoria unificada. Los pesos 4-bit ocupan 160,18 GB, por lo que se necesita un equipo con al menos 256 GB de memoria unificada para cargar el modelo con contexto completo.
- La tabla de hardware de la model card indica que configuraciones de 36 GB, 48 GB, 64 GB, 96 GB y 128 GB de memoria unificada no pueden alojar el modelo (columna "File" vacía).
- Configuraciones compatibles según la model card: Mac Studio M5 Ultra con 256 GB de memoria unificada y Mac Studio M5 Ultra de 80 núcleos GPU con 512 GB de memoria unificada, ambas con contexto de 1M tokens.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) ni en A100 (80 GB) en esta cuantización; se requeriría el modelo base en una cuantización más agresiva o sharding multi-GPU, datos no disponibles.
- Opciones de despliegue: mlx-lm 0.32.2 con el comando `python -m hy4_mlx.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Se recomienda mantener la carpeta en un SSD local, ya que los archivos Engram se leen de forma aleatoria durante la generación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otros modelos de la misma categoría (MoE multimodal de gran escala). Se indica "no disponible".

## Limitaciones y advertencias

- La licencia Tencent Hy License, Version 1.0, es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- El modelo solo declara soporte para inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- La cuantización 4-bit introduce divergencia respecto a BF16 (KL de hasta 0,397 en el conjunto Chat, con un acuerdo top-1 del 83,8%), lo que puede degradar la calidad en tareas sensibles.
- El requisito de 256 GB de memoria unificada limita su uso a hardware Apple de gama muy alta, lo que reduce su aplicabilidad práctica.
- La dependencia de archivos Engram leídos de forma aleatoria implica que el almacenamiento debe ser SSD local; el uso en almacenamiento en red puede degradar gravemente el rendimiento.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluaciones de seguridad del modelo base o de la conversión.
- El drafter DFly2 adapta código Apache-2.0 de transformers; su licencia se documenta por separado en `hy4_mlx/LICENSE.transformers`.
- El recuento de parámetros en safetensors (155.578.270.229) difiere del declarado en la model card (220B totales, 12B activos); conviene verificar el comportamiento real del modelo empaquetado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit/blob/main/LICENSE
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico de divergencia KL: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit/resolve/main/accuracy-by-size-dark.png
- Gráfico de acuerdo top-1: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit/resolve/main/top1-by-size-dark.png
