# szybkie-ai/SKROOT-LM-4B

## Resumen

SKROOT-LM-4B es un fine-tune experimental de Qwen/Qwen3.5-4B publicado por szybkie-ai el 27 de diciembre de 2026. El modelo emplea una notación compacta de razonamiento antes de responder, en la línea de los modelos con modo de pensamiento, y se distribuye con pesos en 16 bits pensados para servidores GPU y para derivar cuantizaciones propias. El repositorio ocupa 9,3 GB e incluye 4.659.865.088 parámetros según los metadatos del Hub.

La propuesta es relevante porque parte de una base multimodal de Qwen (la arquitectura declarada es qwen3_5 y el pipeline de la model card es text-generation, con la etiqueta image-text-to-text en el Hub) y añade un comportamiento de razonamiento guiado mediante ajuste fino, manteniendo licencia Apache 2.0. El autor recomienda explícitamente ejecutarlo con el modo de pensamiento activado, temperatura 1.0, top-p 0.95, top-k 20 y penalización de presencia de 1.5, y advierte de que los pesos deben cargarse en bfloat16 y no en float16 porque algunos valores exceden el rango de float16.

Al tratarse de un modelo recién publicado, con 0 descargas y 0 likes en el momento de la consulta, no hay información pública sobre datos de entrenamiento, benchmarks ni evaluación independiente. Esta ficha refleja únicamente lo disponible en el Hub y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tag `qwen3_5` en transformers); transformer, puntos concretos de la arquitectura interna no disponibles |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (según el comando de ejemplo con `--max-model-len 65536`) |
| Tipos de cuantizacion | Pesos originales en 16 bits (bfloat16); GGUF y MLX 4-bit publicados por el autor como repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (enlace a la licencia de la base Qwen3.5-4B) |
| Formato de pesos | safetensors (librería transformers); GGUF y MLX 4-bit en repositorios aparte |

## Arquitectura y entrenamiento

El modelo es un fine-tune directo (`base_model:finetune:Qwen/Qwen3.5-4B`) de Qwen3.5-4B, una arquitectura de tipo transformer identificada en el Hub con el tag `qwen3_5`. Los pesos se distribuyen en precisión de 16 bits con la recomendación de usar bfloat16 de forma obligatoria, ya que el rango de representación de float16 no cubre algunos valores del modelo. El repositorio ocupa 9,3 GB, coherente con algo menos de 5.000 millones de parámetros en 16 bits más ficheros auxiliares.

El autor describe el modelo como "an experimental fine-tune" y no publica detalles sobre el corpus de ajuste, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o RL con recompensa verificable. La innovación declarada es de comportamiento, no de arquitectura: el modelo razona en una notación compacta antes de responder y requiere que el modo de pensamiento esté activado, con parámetros de muestreo específicos (temperatura 1.0, top-p 0.95, top-k 20, penalización de presencia 1.5). No se indica ninguna técnica de attention lineal, decodificación especulativa ni híbridos SSM.

## Capacidades

- Generación de texto y razonamiento previo a la respuesta mediante modo de pensamiento con etiquetas think, según la model card.
- Generación conversacional multirretorno, con el pipeline declarado `text-generation` y `conversational`.
- Capacidad multimodal de entrada de imagen y texto, heredada de la base, indicada por la etiqueta `image-text-to-text` del Hub y la arquitectura Qwen3.5.
- Ventana de contexto de 65.536 tokens, adecuada para conversaciones largas y documentos extensos.
- Compatibilidad con endpoints (`endpoints_compatible`), es decir, con despliegues gestionados tipo API.
- Soporte de tool calling y function calling: no disponible (no se menciona en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente, aunque el modo de pensamiento puede habilitar cadenas de razonamiento en varios pasos.
- Capacidades de código y matemáticas: no disponible (no se evalúan ni se mencionan).
- Multilingüismo: no disponible; los idiomas del modelo no están declarados.

## Casos de uso

- Asistente técnico con razonamiento visible: el modelo expone su cadena de razonamiento en una notación compacta antes de responder, lo que resulta útil en escenarios donde se quiere auditar el proceso de decisión (soporte técnico, análisis de incidencias). Requiere activar el modo de pensamiento y los parámetros de muestreo recomendados.
- Análisis de documentos largos: con 65.536 tokens de contexto puede procesar informes, contratos o código de varios miles de líneas en una sola pasada, resumiendo o respondiendo preguntas sobre secciones concretas.
- Prototipado rápido de aplicaciones multimodales: al heredar la entrada image-text-to-text de Qwen3.5, permite construir demos que combinan una imagen con una consulta de texto, por ejemplo extracción de datos de capturas o de diagramas técnicos.
- Investigación comparativa de técnicas de razonamiento: el autor ofrece una demo en navegador con comparación frente al modelo base, lo que facilita experimentos controlados sobre el efecto de la notación compacta de pensamiento en tareas de razonamiento.
- Base para cuantizaciones propias: los pesos en 16 bits y la disponibilidad de variantes GGUF y MLX 4-bit permiten generar cuantizaciones a medida para despliegue en distintas plataformas, incluidos Apple Silicon con MLX.
- Evaluación en pipelines de desarrollo con vLLM: el comando de ejemplo con `--max-model-len 65536 --reasoning-parser qwen3` permite integrarlo en entornos de servicio que necesitan parsear separadamente el razonamiento y la respuesta final.
- Ajuste fino posterior en dominios específicos: al ser Apache 2.0 y estar en formato estándar de transformers, sirve como punto de partida para nuevas iteraciones de fine-tuning en tareas verticales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en 16 bits (bfloat16): aproximadamente 9,3 GB solo para pesos, más el overhead de la caché KV; con 65.536 tokens de contexto la exigencia se incrementa de forma apreciable.
- VRAM estimada en cuantización 4-bit (MLX 4-bit o GGUF Q4): alrededor de 3-4 GB para pesos, con margen para caché KV adicional.
- GPU recomendadas para el modelo en 16 bits: A100 40/80 GB, H100 80 GB y L40S 48 GB; una RTX 4090 de 24 GB puede albergar los pesos, pero limitará la longitud de contexto efectiva.
- Cabe en consumer GPU en formato cuantizado: sí en RTX 3090/4090 (24 GB), y en 4-bit en tarjetas de 8-12 GB con contexto reducido.
- Opciones de despliegue: vLLM (ejemplo oficial con `--reasoning-parser qwen3`), transformers, llama.cpp y Ollama a través de la variante GGUF, MLX para Apple Silicon, y TGI no confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| SKROOT-LM-4B | 4,66 B | 65.536 | Apache 2.0 | HF (safetensors, GGUF, MLX) | no disponible |
| Qwen/Qwen3.5-4B (base) | 4 B aprox. | no disponible | Apache 2.0 | HF | no disponible |
| Modelos de 4 B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de otros modelos similares en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentación de evaluación de sesgos ni alineamiento.
- Riesgo de alucinación: no evaluado; el modo de pensamiento con notación compacta podría incrementar la longitud de las respuestas y las oportunidades de error en la fase de razonamiento.
- Precisión de carga obligatoria: debe usarse bfloat16; cargar en float16 provoca desbordamiento de algunos valores, según el autor.
- Parámetros de muestreo prescritos: el comportamiento esperado depende de la configuración indicada (temperatura 1.0, top-p 0.95, top-k 20, penalización de presencia 1.5) y del modo de pensamiento activado; fuera de esos ajustes el rendimiento puede degradarse.
- Idiomas no declarados: no hay información sobre cobertura multilingüe; no se recomienda su uso en producción multilingüe sin validación previa.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios, pero el enlace de licencia remite al fichero LICENSE del modelo base Qwen3.5-4B, por lo que conviene revisar también las condiciones de la base.
- Madurez: modelo experimental con 0 descargas y 0 likes en el Hub, publicado dos días antes de la consulta; no hay evidencia de pruebas en producción ni de soporte del autor.
- Ausencia de benchmarks: no hay evaluación pública de calidad, por lo que no es posible compararlo objetivamente con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szybkie-ai/SKROOT-LM-4B
- Variante GGUF: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-GGUF
- Variante MLX 4-bit: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-MLX-4bit
- Demo en navegador con comparación frente al modelo base: https://www.szybkie.ai/en/skroot-lm/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia de la base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
