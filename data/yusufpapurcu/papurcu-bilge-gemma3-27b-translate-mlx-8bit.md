# yusufpapurcu/papurcu-Bilge-gemma3-27b-translate-mlx-8bit

## Resumen

`papurcu-Bilge-gemma3-27b-translate-mlx-8bit` es una cuantizacion en 8 bits, en formato MLX, del modelo `BILGEM-AI/Bilge-gemma3-27b-translate`, un modelo de traduccion derivado de la familia Gemma 3 de 27.000 millones de parametros y ajustado por BILGEM-AI para tareas de traduccion entre turco e ingles. Lo publica el usuario `yusufpapurcu` en Hugging Face y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX.

El modelo hereda la arquitectura Gemma 3 (transformer decoder-only con atencion local/global intercalada) y la licencia Gemma. Su relevancia radica en ofrecer una version cuantizada a 8 bits que reduce el peso del repositorio a unos 28,7 GB, facilitando la inferencia local en equipos con memoria unificada de Apple. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3) |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3, un transformer decoder-only con atencion por ventanas locales y globales, normalizacion RMSNorm y activaciones GeGLU. Sobre esa base, `BILGEM-AI/Bilge-gemma3-27b-translate` fue ajustado especificamente para traduccion turco-ingles, segun indican los tags del repositorio (`translation`, `tr`, `en`).

La version aqui descrita es una cuantizacion post-entrenamiento a 8 bits realizada con MLX, orientada a reducir huella de memoria en Apple Silicon. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el ajuste del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Traduccion entre turco e ingles, tarea principal para la que fue ajustado.
- Razonamiento y comprension de texto en los dos idiomas soportados.
- Capacidades heredadas de Gemma 3 (generacion general, codigo, matematicas) aunque no verificadas en esta variante de traduccion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Traduccion automatica turco-ingles en local: el modelo puede traducir documentos, correos o contenido web en equipos Apple Silicon sin depender de APIs externas, gracias a su cuantizacion MLX de 8 bits.
- Traduccion en pipelines editoriales: integracion en flujos de localizacion de contenido donde se requiera traducir lotes de texto entre turco e ingles manteniendo coherencia terminologica.
- Atencion al cliente bilingue: generacion de respuestas en turco e ingles para soporte tecnico o comercial, aprovechando el formato conversacional del modelo.
- Preprocesado de datos multilingues: traduccion de datasets turcos a ingles para alimentar modelos de analisis o entrenamiento posteriores.
- Prototipado en investigacion NLP: evaluacion local de sistemas de traduccion neuronal sin infraestructura de GPU dedicada, usando MLX en macOS.
- Generacion de contenido bilingue: redaccion de articulos, fichas de producto o documentacion tecnica en ambos idiomas con un unico modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 28,7 GB en formato MLX 8 bits; se necesita memoria unificada suficiente para cargar los pesos mas el overhead de inferencia (aproximadamente 30-35 GB).
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio o MacBook Pro con 36 GB o mas). No esta pensado para GPUs NVIDIA al usar el formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 36 GB o mas de memoria unificada. En GPUs NVIDIA consumer no es directamente compatible sin reconversion.
- Opciones de despliegue: MLX (libreria nativa del formato). Otras opciones como vLLM, llama.cpp, Ollama o TGI no son compatibles directamente con pesos MLX sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| papurcu-Bilge-gemma3-27b-translate-mlx-8bit | 27B (8-bit) | No disponible | tr, en | Gemma | MLX safetensors |
| BILGEM-AI/Bilge-gemma3-27b-translate | 27B | No disponible | tr, en | Gemma | safetensors (original) |
| Gemma 3 27B (Google) | 27B | No disponible | multilingue | Gemma | safetensors, GGUF |

La diferencia principal frente al modelo base es la cuantizacion a 8 bits en MLX, que reduce el peso a 28,7 GB y permite inferencia en Apple Silicon. Frente a Gemma 3 27B original, esta variante esta especializada en traduccion turco-ingles.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma, que incluyen condiciones y restricciones de uso aceptable.
- Ambito linguistico limitado: solo turco e ingles; no se garantiza calidad en otros idiomas.
- Cuantizacion a 8 bits: puede implicar una ligera perdida de calidad frente al modelo original en precision completa.
- Formato MLX: no es portable a entornos CUDA sin conversion previa.
- Riesgo de alucinacion: como todo modelo generativo, puede producir traducciones inexactas o contenido inventado, especialmente en textos tecnicos o ambiguos.
- Sin datos de benchmarks publicados: no es posible verificar el rendimiento frente a alternativas con cifras objetivas.
- Recuento de parametros no verificado: el tamano de 27B se infiere del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/yusufpapurcu/papurcu-Bilge-gemma3-27b-translate-mlx-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
