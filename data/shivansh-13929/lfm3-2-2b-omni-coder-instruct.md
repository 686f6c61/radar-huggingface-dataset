# Shivansh-13929/LFM3-2.2B-Omni-Coder-Instruct

## Resumen

LFM3-2.2B-Omni-Coder-Instruct es un modelo multimodal de tipo "omni" creado por Shivansh Kokate (usuario Shivansh-13929 en el Hub) mediante la fusión personalizada de dos modelos de LiquidAI: el backbone LFM3-1.7B, orientado a código e instrucciones, y los componentes de visión, imagen, audio y vídeo de LFM3-Omni-2B. El resultado es un checkpoint único en safetensors de algo más de 2.160 millones de parámetros (el autor declara 2.240.487.474) que acepta texto, imágenes, vídeo —con o sin pista de sonido— y audio a 16 kHz, y devuelve texto, llamadas a herramientas y código.

El objetivo declarado es cubrir un hueco: no existía un modelo de aproximadamente 2B de parámetros que combinara capacidades decentes de programación, tool calling y comprensión multimodal completa. Con una ventana de contexto declarada de 262.000 tokens y 22 idiomas listados, está pensado para despliegue en el borde (edge) y en entornos con presupuesto de VRAM ajustado, donde modelos multimodales de mayor tamaño no son viables.

Su relevancia actual radica en que demuestra una vía de bajo coste para obtener capacidades multimodales y de código en un modelo compacto, aunque se trata de un merge experimental: el autor indica que los benchmarks formales están pendientes y que las capacidades se heredan de los modelos base. El repositorio ocupa 4,5 GB y la licencia es LFM Open License v1.0, heredada de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone LFM3-1.7B con componentes de visión, audio, imagen y vídeo de LFM3-Omni-2B |
| Parametros totales | 2.166.928.384 según metadatos del Hub; 2.240.487.474 según la model card |
| Parametros activos | No disponible |
| Longitud de contexto | 262K tokens (entrada más salida) |
| Tipos de cuantizacion | No disponible en el repo; GGUF Q4_K_M anunciado como "próximamente" |
| Idiomas soportados | 22: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr |
| Licencia | LFM Open License v1.0 (licencia "other" en el Hub) |
| Formato de pesos | safetensors; requiere código personalizado (`custom_code`) |

Otros datos de la ficha del Hub: librería `transformers`, pipeline `text-generation`, tamaño del repo 4,5 GB, modelos base LiquidAI/LFM3-1.7B y LiquidAI/LFM3-Omni-2B, 339 descargas y 5 likes en la fecha de consulta.

## Arquitectura y entrenamiento

La arquitectura es un híbrido resultante de una fusión ("custom merge") de pesos: el backbone de lenguaje y código de LFM3-1.7B se combina con los módulos de visión, imagen, audio y vídeo de LFM3-Omni-2B en un único checkpoint safetensors. El tag `lfm3_omni` y la necesidad de `custom_code` indican que se admite la arquitectura multimodal de la familia LFM3-Omni de LiquidAI, no una arquitectura estándar de la librería `transformers`. El modelo acepta como entrada texto, imágenes, vídeo con o sin banda sonora y audio de 16 kHz, y produce texto, llamadas a herramientas y código.

No se han publicado detalles sobre el proceso de entrenamiento: no consta número de tokens, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO específicas para este merge. Tampoco se documenta la innovación técnica concreta de los modelos base (tipo de atención, estrategia de decodificación o mecanismos de voz/multimodalidad). Las dependencias listadas en la sección de inferencia (`torchvision`, `soundfile`, `librosa`, `accelerate`) confirman el soporte de entradas de imagen y audio mediante el procesador correspondiente.

## Capacidades

- Generación de texto y conversación instructiva, con etiquetas de formato conversacional propias de un modelo "Instruct".
- Generación de código, depuración y explicación de fragmentos de código (capacidad heredada de LFM3-1.7B).
- Tool calling y function calling estructurado para integrar la salida del modelo con APIs y sistemas externos.
- Comprensión de imágenes (imagen a texto y razonamiento sobre contenido visual).
- Comprensión de vídeo, incluido vídeo con pista de audio.
- Comprensión de audio a 16 kHz (entrada de audio, salida textual).
- Razonamiento multi-modal: combinación de texto, imagen, vídeo y audio en una misma petición.
- Soporte multilingüe en 22 idiomas listados, entre ellos castellano, inglés, árabe, chino, francés, alemán, japonés, coreano, portugués, hindi, ruso, turco, vietnamita, tailandés e indonesio.
- Razonamiento multi-paso y uso como base para agentes con llamada a herramientas (declarado por el autor; sin evaluación pública).

## Casos de uso

- Asistentes de programación en el borde: con 2,2B de parámetros y cuantización futura en GGUF, el modelo puede ejecutarse en estaciones de trabajo o dispositivos con GPU modesta para autocompletado, explicación de código y generación de pruebas sin depender de la nube.
- Agentes de automatización con tool calling: el soporte de function calling permite conectarlo a APIs internas (gestión de tickets, consultas a bases de datos) y orquestar varios pasos en un flujo de trabajo.
- Análisis de capturas de pantalla y documentación técnica: al aceptar imágenes, puede extraer información de diagramas, capturas de error o apuntes manuscritos y devolver código o explicaciones en texto.
- Transcripción y análisis de audio: la entrada de audio a 16 kHz permite procesar grabaciones de reuniones o notas de voz y resumirlas o responder preguntas sobre ellas, siempre que el audio venga en ese formato.
- Revisión de vídeo con sonido: útil para señalización automática o descripción de clips cortos (por ejemplo, material de formación o grabaciones de interfaz) donde se necesita texto y audio conjuntamente.
- Atención al cliente multimodal: conversaciones multi-turno con contexto de hasta 262K tokens, donde el usuario puede adjuntar una imagen o un audio y el modelo responde en castellano u otro de los idiomas soportados.
- Clasificación y etiquetado de contenido multimedia en pipelines de datos: etiquetado automático de imágenes, audio y vídeo para conjuntos de entrenamiento o moderación, con la ventaja de un modelo compacto desplegable en local.
- Prototipado rápido de aplicaciones multimodales: servir como modelo de referencia en demos que requieran entrada de texto, imagen y audio con un único checkpoint, sin necesidad de ensamblar varios modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los benchmarks formales de este merge están pendientes y que las capacidades se heredan de LFM3-1.7B y LFM3-Omni-2B; no se aportan cifras de MMLU, HumanEval, GSM8K ni de evaluación multimodal.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 4,5 GB solo de pesos, más memoria para el procesador multimodal y las cachés de contexto; en la práctica se necesitan del orden de 5-6 GB con contexto corto.
- En cuantización de 8 bits: aproximadamente 2,5-3 GB de pesos. En 4 bits: aproximadamente 1,2-1,8 GB. Las cuantizaciones GGUF aún no están publicadas (Q4_K_M anunciado como "próximamente").
- GPU recomendadas para fp16: A100, H100, L40S, RTX 4090 o RTX 3090 (24 GB). Para cuantizaciones 4/8 bits, GPU consumer como RTX 3060/4070 con 8-12 GB deberían ser suficientes una vez disponibles las versiones GGUF.
- Cabe en GPU consumer: sí en el rango de 8-24 GB, dependiendo de la cuantización y de la longitud de contexto; con la ventana completa de 262K tokens la memoria de la caché KV crece de forma significativa y puede exceder presupuestos consumer.
- Opciones de despliegue: `transformers` con `torch`, `torchvision`, `accelerate`, `pillow`, `librosa` y `soundfile` (dependencias indicadas en la model card); requiere `trust_remote_code` o código personalizado del repositorio. vLLM, TGI, llama.cpp y Ollama no están confirmados para esta arquitectura; llama.cpp/Ollama dependerían de las cuantizaciones GGUF anunciadas.
- Latencia y throughput: no disponible. No se han publicado medidas.

## Comparativa con modelos similares

No se dispone de comparativas publicadas específicas para este merge. La comparación más directa es con sus modelos base, a partir de los datos del Hub:

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-2.2B-Omni-Coder-Instruct | 2,17B (2,24B según la card) | 262K | texto, imagen, vídeo, audio | LFM Open License v1.0 | Hugging Face (Shivansh-13929) |
| LiquidAI/LFM3-1.7B | no disponible en la informacion | no disponible | texto | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| LiquidAI/LFM3-Omni-2B | no disponible en la informacion | no disponible | texto, imagen, vídeo, audio | LFM Open License v1.0 | Hugging Face (LiquidAI) |

No se dispone de datos de benchmarks para comparar el rendimiento de este merge frente a los modelos base ni frente a alternativas de tamaño similar. El tamaño de parámetros del merge (2,17B según el Hub) está en línea con la suma de los componentes, pero el autor no documenta la ponderación ni el método exacto de fusión.

## Limitaciones y advertencias

- Modelo experimental: es un merge personalizado de dos modelos, sin evaluación publicada. El autor reconoce que los benchmarks están pendientes y que las capacidades se heredan de los modelos base, por lo que el rendimiento real puede variar.
- Riesgo de alucinación: como cualquier modelo pequeño de 2B, puede generar contenido plausible pero incorrecto, especialmente en tareas de código y en consultas sobre datos no representados en sus modelos base.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad. Al heredar los modelos de LiquidAI y el proceso de fusión, los sesgos ni se han medido ni se han corregido explícitamente.
- Limitaciones de contexto: aunque la ventana declarada es de 262K tokens, no hay evidencia publicada de que el merged mantenga el rendimiento de atención larga de los modelos base; además, el uso de contexto largo multiplica los requisitos de memoria.
- Limitaciones multimodales: el audio se especifica a 16 kHz; la card no detalla si se aceptan otros formatos, la duración máxima de vídeo ni la resolución máxima de imagen. El rendimiento en vídeo y audio no está validado de forma independiente.
- Licencia: LFM Open License v1.0 (heredada de los modelos base). Puede imponer condiciones de uso comercial, atribución o restricciones de redistribución; conviene revisar el archivo LICENSE del repositorio antes de usarlo en producción y confirmar que el merge cumple los términos.
- Soporte de ecosistema: requiere `transformers` con código personalizado (`trust_remote_code`); no es un modelo de arquitectura estándar. No hay versiones GGUF disponibles aún, por lo que el despliegue en CPU o en motores como llama.cpp no es posible de forma inmediata.
- Fecha de referencia: los datos de descargas y likes (339 y 5) corresponden al momento de consulta (diciembre de 2026) y pueden cambiar.
- Reproducibilidad: no se especifican los pesos, las tasas ni el procedimiento exacto de fusión, lo que dificulta reproducir el merge y evaluar si los cambios alteran la calibración de los modelos base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shivansh-13929/LFM3-2.2B-Omni-Coder-Instruct
- Modelo base LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base LFM3-Omni-2B: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia: archivo `LICENSE` en el repositorio (LFM Open License v1.0; enlace directo no incluido en la información disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
