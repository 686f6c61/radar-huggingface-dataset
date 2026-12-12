# satoyon2026/Qwen4-35B-A3B-Japanese-Tech-GGUF

## Resumen

Qwen4-35B-A3B-Japanese-Tech-GGUF es una versión afinada mediante SFT (supervised fine-tuning) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario satoyon2026. El objetivo declarado del ajuste es mejorar la calidad de la escritura en japonés y la capacidad de explicación técnica, manteniendo las capacidades generales del modelo base. Se distribuye exclusivamente en formato GGUF, pensado para inferencia local con llama.cpp.

El modelo base pertenece a la serie Qwen4 y emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con mezcla de expertos (MoE) de 256 expertos y 8+1 activados por token. Declara 35B parámetros totales con 3B activos, más 20B de embeddings n-gram y 2B del módulo MTP (Multi-Token Prediction), y una ventana de contexto nativa de 1.048.576 tokens. Incluye codificador de visión, por lo que el pipeline es image-text-to-text.

Es relevante por dos motivos: por un lado, ofrece una ventana de contexto de un millón de tokens con un coste de caché reducido gracias a la atención lineal; por otro, el ajuste específico en japonés técnico cubre un nicho poco atendido en modelos abiertos de gran contexto. La licencia Apache 2.0 facilita su uso comercial, aunque el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y codificador de visión |
| Parametros totales | 35B en el modelo base (3B activos); el checkpoint safetensors del repo registra 20.480.458.752 parámetros |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (el repo no detalla los niveles concretos publicados; la model card remite a README_jp.md) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

Otros datos técnicos del modelo base: dimensión oculta 2048, 40 capas, layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), embedding de tokens de 248.320 (con padding), embedding n-gram de 10.000.000 (bigramas/trigramas en la capa 2), Gated DeltaNet con 32 cabezas lineales para V y 16 para QK con dimensión 128, Qwen Sparse Attention con 16 cabezas Q y 2 KV de dimensión 256, RoPE de 64 dimensiones, indexador MQA con 4 cabezas de consulta y 1 de clave compartida, presupuesto de 512 bloques o 2048 tokens, expertos con dimensión intermedia 512, residual con puerta de 4 ramas y rango de cuello de botella 256, y MTP de 1 capa.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atención en un patrón repetido: tres bloques de Gated DeltaNet (atención lineal recurrente con compuertas) seguidos de un bloque de Qwen Sparse Attention, cada uno seguido de una capa MoE. Esta hibridación reduce drásticamente la huella de caché KV en secuencias largas, lo que permite sostener la ventana de 1.048.576 tokens con un coste de memoria manejable. El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido por token, lo que mantiene el coste de cómputo por token en el orden de 3B parámetros activos. Se añaden embeddings n-gram (bigramas y trigramas en la capa 2) para mejorar la calidad sin incrementar el cómputo ni la memoria del acelerador, y un módulo MTP de una capa entrenado con múltiples pasos que acelera la generación mediante decodificación especulativa.

El modelo base se entrena en dos fases, preentrenamiento y postentrenamiento, e incorpora un codificador de visión que lo habilita para tareas image-text-to-text. La model card menciona mejoras de eficiencia de tokens y un modo de razonamiento con niveles de esfuerzo diferenciados, aunque no detalla el volumen de tokens de entrenamiento ni la composición del dataset. Sobre esta base, satoyon2026 aplica un SFT orientado a calidad de redacción japonesa y explicación técnica; la model card no especifica el conjunto de datos, el número de pasos ni los hiperparámetros del ajuste. El repositorio se actualizó el 2026-12-12, el mismo día de su creación.

## Capacidades

- Generación de texto en japonés e inglés, con énfasis declarado en calidad de redacción japonesa y explicaciones técnicas.
- Razonamiento multi-paso con modo de pensamiento y niveles de esfuerzo separados (etiquetas think), según el modelo base.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador de visión.
- Capacidades de agente de horizonte largo: la model card del base destaca mejoras en tareas sostenidas y flujos de trabajo profesionales.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, según el modelo base.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Contexto extremadamente largo (1M tokens) para documentos, repositorios y conversaciones extensas.
- Decodificación especulativa mediante el módulo MTP para acelerar la generación.

## Casos de uso

- Documentación técnica en japonés: el ajuste SFT está orientado a explicaciones técnicas, por lo que resulta adecuado para redactar manuales, guías de API y notas de versión en japonés a partir de especificaciones en inglés, con revisión humana posterior.
- Atención al cliente en japonés: la ventana de 1M tokens permite mantener historiales de conversación muy largos y adjuntar bases de conocimiento completas sin truncar, manteniendo coherencia multi-turno.
- Análisis de repositorios y codebases extensas: con contexto de un millón de tokens se pueden cargar varios ficheros o un repositorio mediano y pedir refactorizaciones, explicaciones o detección de inconsistencias entre módulos.
- Asistente de desarrollo frontend y 3D: el modelo base declara capacidades en interfaces, modelado 3D y desarrollo de juegos con herramientas profesionales; combinado con el ajuste japonés, sirve para equipos nipones que documentan y generan código en su idioma.
- Procesamiento de documentación técnica con imágenes: al aceptar entrada image-text-to-text, puede extraer y explicar diagramas de arquitectura, capturas de paneles y esquemas incluidos en manuales.
- Despliegue local y autoalojado: al publicarse en GGUF para llama.cpp, encaja en entornos con requisitos de soberanía de datos o sin conectividad, ejecutando inferencia en hardware propio con cuantización.
- Traducción técnica inglés-japonés: el par de idiomas declarado y el enfoque en terminología técnica lo hacen utilizable para localizar documentación, con glosarios controlados y revisión por especialista.

## Benchmarks y rendimiento

La model card del modelo base incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en el texto proporcionado y no se reproducen aquí para no inventar cifras. El ajuste japonés de satoyon2026 no publica resultados de evaluación propios.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 190,3 GB, lo que sugiere la publicación de varias cuantizaciones GGUF; el tamaño concreto de cada fichero no está disponible en la información proporcionada.
- VRAM estimada: no disponible con precisión sin conocer los niveles de cuantización publicados. Como referencia, un modelo MoE de 35B totales y 3B activos requiere cargar todos los pesos en memoria, de modo que las cuantizaciones de 4 bits rondarían decenas de GB y las de 8 bits se acercarían al tamaño casi completo del modelo.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño, un despliegue completo requiere GPUs de 80 GB (A100/H100) o múltiples GPUs; las cuantizaciones bajas podrían caber en configuraciones de consumo de gama alta con suficiente VRAM, pero no hay confirmación del autor.
- Despliegue: llama.cpp es el runtime objetivo declarado (tags gguf y llama-cpp); la model card menciona instrucciones de carga por fragmentos con la opción `--shard` en README_jp.md. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles. El módulo MTP y la atención lineal del base están diseñados para reducir el coste de decodificación y la caché KV, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Japanese-Tech-GGUF | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | GGUF | Ajuste SFT en japonés técnico, solo GGUF |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | safetensors | Modelo original, multilingüe general, compatible con vLLM/SGLang |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El ajuste se limita a japonés e inglés; el rendimiento en castellano u otros idiomas no está evaluado y podría degradarse respecto al modelo base.
- No se documentan los datos de SFT, por lo que se desconoce el posible sobreajuste al dominio técnico y el impacto en capacidades generales.
- Riesgo de alucinación inherente a los modelos generativos, agravado en explicaciones técnicas donde una terminología incorrecta puede pasar desapercibida.
- El repositorio no registra descargas ni valoraciones, y no hay benchmarks del ajuste: la calidad real del fine-tuning no está verificada de forma independiente.
- El pipeline declarado es image-text-to-text, pero no se detalla si el ajuste conserva íntegras las capacidades de visión del base.
- Solo se distribuye en GGUF; quien necesite safetensors o integración con vLLM/SGLang debe usar el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento no documentados.
- El contexto de 1M tokens exige hardware y configuración adecuados; en la práctica, la ventana efectiva puede ser menor según la cuantización y la memoria disponible.
- No hay información sobre sesgos específicos introducidos por el corpus japonés de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satoyon2026/Qwen4-35B-A3B-Japanese-Tech-GGUF
- README en japonés con instrucciones de carga GGUF: https://huggingface.co/satoyon2026/Qwen4-35B-A3B-Japanese-Tech-GGUF/blob/main/README_jp.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
