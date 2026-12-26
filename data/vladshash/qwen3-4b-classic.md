# VladShash/qwen3-4b-classic

## Resumen

qwen3-4b-classic es un ajuste fino completo (full fine-tuning) de Qwen/Qwen3-4B, publicado por el usuario VladShash el 26 de diciembre de 2026 en Hugging Face. El modelo parte de la familia Qwen3 de Alibaba y se ha entrenado mediante LLaMA-Factory sobre un conjunto de datos de SFT (supervised fine-tuning) cuyo contenido no se detalla en la model card. El repo ocupa 8,8 GB en formato safetensors y declara 4.411.424.256 parámetros en los metadatos del Hub.

El interés de esta ficha es acotado: se trata de un experimento de ajuste fino recién publicado, con cero descargas y cero likes en el momento de la consulta, sin benchmarks declarados en el model-index (la lista de resultados está vacía) y con secciones de descripción, usos previstos y datos de entrenamiento marcadas como "More information needed". No es, por tanto, un modelo listo para producción, sino una base para evaluar el efecto de un SFT de bajo learning rate sobre Qwen3-4B.

Al no haber documentación propia del autor, las capacidades y especificaciones heredadas (arquitectura, contexto, multilingüismo) se infieren del modelo base Qwen/Qwen3-4B y se marcan como no verificadas en este ajuste concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B); detalles de capas y atención no disponibles en la model card |
| Parametros totales | 4.411.424.256 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; heredada del modelo base Qwen3-4B (no verificada en este ajuste) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni AWQ en el repo) |
| Idiomas soportados | No disponible |
| Licencia | other (heredada de Qwen/Qwen3-4B; condiciones no detalladas en la model card) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3-4B, es decir, se actualizaron todos los pesos del transformer base, no solo adaptadores. El entrenamiento se ejecutó con LLaMA-Factory en configuración `full` sobre un dataset de SFT no identificado, distribuido en 8 dispositivos GPU (multi-GPU) con batch total de 8 y batch de evaluación de 64. Se usó el optimizador AdamW fused (betas 0,9 y 0,999, epsilon 1e-08), learning rate de 1e-05, scheduler coseno con 5 % de pasos de warmup, semilla 42 y 3 épocas completas.

Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.23.3. La model card no incluye resultados de entrenamiento (la sección "Training results" está vacía) ni información sobre número de tokens, composición del dataset, técnicas de alineación posteriores (RLHF, DPO) o innovaciones técnicas específicas. Tampoco se documenta el uso de modo thinking ni de decodificación especulativa en este ajuste.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` y los tags incluyen `conversational`, coherente con un SFT orientado a diálogo.
- Razonamiento, matemáticas y generación de código: capacidades esperables del modelo base Qwen3-4B, pero no verificadas ni documentadas en este ajuste.
- Soporte multilingüe: no disponible en la model card; depende de lo que conserve el ajuste respecto al base.
- Tool calling y function calling: no documentado en la model card; el base Qwen3 lo soporta, pero no hay confirmación de que el SFT lo preserve.
- Uso en agentes y razonamiento multi-paso: no documentado.
- Modo thinking: no documentado. Si el modelo base lo emplea, la model card no indica si este ajuste mantiene las etiquetas think.
- Compatibilidad con text-generation-inference y endpoints: los tags `text-generation-inference` y `endpoints_compatible` indican que el repo es desplegable en infraestructura compatible con TGI.

## Casos de uso

- Evaluación de recetas de SFT: reproducir el ajuste con LLaMA-Factory (lr 1e-05, 3 épocas, batch 8) para medir el impacto de un full fine-tuning de bajo learning rate sobre Qwen3-4B en una tarea concreta.
- Prototipado de asistentes conversacionales de dominio: partir de este checkpoint para continuar el ajuste con datos propios de un sector (soporte, documentación interna) antes de validar calidad con evaluaciones manuales.
- Investigación sobre olvido catastrófico: comparar las respuestas del base Qwen3-4B y de este ajuste en tareas de código, matemáticas y multilingüismo para cuantificar qué capacidades se degradan tras el SFT.
- Base para cuantización y despliegue ligero: al estar en safetensors estándar, se puede convertir a GGUF o AWQ y servir en una GPU de consumo para pruebas de concepto.
- Generación de respuestas en pipelines de texto: integrarlo vía transformers o TGI como generador conversacional en un servicio interno, siempre con validación previa de calidad.
- Estudio de licencias y trazabilidad: servir como caso práctico para analizar cómo se propaga la licencia `other` del modelo base a los derivados en un flujo de publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una entrada para `qwen3-4b-classic` con la lista `results` vacía, y la sección "Training results" del README está en blanco.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 9 GB de pesos (4,41 mil millones de parámetros) más overhead de KV cache; el repo ocupa 8,8 GB en safetensors.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,5-3 GB de pesos, aunque el repo no publica versiones cuantizadas y habría que generarlas.
- GPU recomendadas para fp16: A100 40/80 GB, H100, L40S o A10G; el entrenamiento se realizó en 8 GPU, pero la inferencia cabe en una sola unidad.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en bf16 con margen amplio, y en tarjetas de 12-16 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp u Ollama requerirían conversión previa a GGUF.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VladShash/qwen3-4b-classic | 4.411.424.256 | no disponible | ninguno | other | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (base) | ~4 mil millones | no disponible en esta ficha | no consultados en esta fuente | no disponible en esta fuente | Hugging Face |
| Otros ajustes de Qwen3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con alternativas; la única referencia fiable es el propio modelo base Qwen/Qwen3-4B, del que este checkpoint es un derivado directo.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluación; cualquier afirmación sobre calidad es especulativa.
- Riesgo de alucinación no cuantificado: al no haber benchmarks ni evaluación, no se puede estimar la fiabilidad de las respuestas.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos de los del dataset de SFT, que se desconoce.
- Licencia `other`: las condiciones concretas no están detalladas en la model card; hay que revisar la licencia del modelo base Qwen/Qwen3-4B antes de cualquier uso comercial.
- Contexto no documentado en este ajuste: no se confirma que la ventana de contexto del base se mantenga intacta tras el SFT.
- Cero descargas y cero likes: no hay evidencia comunitaria de funcionamiento ni de calidad.
- Secciones vacías o con "More information needed" en el README: descripción, usos previstos y datos de entrenamiento sin completar.
- Sin versiones cuantizadas publicadas: el despliegue en hardware limitado exige conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/VladShash/qwen3-4b-classic
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- LLaMA-Factory (herramienta de entrenamiento declarada en los tags): no se incluye enlace en la información proporcionada.
