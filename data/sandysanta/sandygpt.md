# sandysanta/sandyGPT

## Resumen

sandyGPT es un modelo de lenguaje de tipo GPT-2 entrenado desde cero por el desarrollador independiente sandysanta, publicado en Hugging Face bajo licencia MIT. Con 106,8 millones de parámetros, 12 capas, 11 cabezas de atención y una dimensión de modelo de 704, se trata de un decoder transformer de estilo GPT-2 clásico (posiciones aprendidas, LayerNorm y MLP con GELU), implementado sobre el `model.py` de nanoGPT. Su ventana de contexto es de 1024 tokens y utiliza el tokenizador BPE de GPT-2 con un vocabulario de 50.304 entradas.

El interés del modelo es fundamentalmente metodológico y educativo: demuestra que es posible preentrenar un modelo de lenguaje desde cero en una única GPU de consumo (una NVIDIA RTX 5080 de 16 GB) en aproximadamente cinco horas, alcanzando unos 110.000 tokens por segundo y un 26 % de MFU tomando como referencia una A100. El repositorio incluye varias ramas con distintas etapas de entrenamiento: el modelo base, versiones con preentrenamiento continuado, una variante orientada a STEM y dos variantes ajustadas para conversación (SFT).

No es un modelo pensado para producción ni para tareas que requieran razonamiento complejo: sus resultados en benchmarks están en su mayoría cerca del azar, y el propio autor lo advierte. Su valor reside en servir como referencia reproducible de entrenamiento a pequeña escala, en el estudio del efecto del preentrenamiento continuado y del ajuste supervisado, y como base para experimentos docentes o de investigación sobre modelos de lenguaje de tamaño reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (posiciones aprendidas, LayerNorm, MLP con GELU), implementación nanoGPT |
| Parametros totales | 107.521.216 (106,8 M; embeddings de entrada y salida atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

Detalles adicionales: 12 capas, 11 cabezas de atención, `d_model` 704, tokenizador GPT-2 BPE con vocabulario de 50.304 (50.257 redondeado a múltiplo de 64). Tamaño del repositorio: 2,2 GB.

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer denso de estilo GPT-2, sin innovaciones modernas como atención lineal, MoE o decodificación especulativa. Emplea posiciones aprendidas, LayerNorm y activación GELU, y ata los embeddings de entrada y salida. El preentrenamiento del modelo base (`main`) se realizó sobre el split `sample-10BT` de FineWeb-Edu, aproximadamente 2.000 millones de tokens en una época, con AdamW, learning rate de 6e-4 con decaimiento coseno hasta 6e-5, precisión bf16 y `torch.compile`. El run completo constó de 3.750 iteraciones con batches de 524.288 tokens (batch 16 × acumulación de gradiente 32 × 1024), a unos 4,75 segundos por iteración.

Sobre esa base se construyeron varias etapas adicionales. El preentrenamiento continuado (`base-cpt`) añadió unos 4.000 millones de tokens mezclando FineWeb-Edu, FineWeb, Wikipedia en inglés y Project Gutenberg, con un nuevo schedule de learning rate (pico 3e-4). La variante STEM (`base-stem`) partió de `base-cpt` y añadió unos 2.100 millones de tokens con un 80 % de texto científico-técnico (Cosmopedia v2 filtrado, OpenWebMath, FineMath y sitios STEM de Stack Exchange, con los conjuntos de test de benchmarks eliminados) y un 20 % de replay general. El ajuste supervisado (`chat` y `chat-cpt`) se hizo con fine-tuning completo durante 3 épocas sobre 59.521 conversaciones de SmolTalk, calculando la pérdida solo sobre los tokens del asistente. En total, unas 15 horas de GPU para preentrenamiento y preentrenamiento continuado, y menos de una hora por ejecución de SFT.

## Capacidades

- Generación de texto en inglés: continuación de texto coherente a nivel local, con fluidez superficial pero fiabilidad factual limitada.
- Razonamiento y conocimiento: capacidades muy limitadas; los resultados en MMLU están en el nivel del azar.
- Código y matemáticas: no se documentan capacidades específicas; la rama `base-stem` mejora ligeramente en tareas científicas (SciQ, ARC-Easy), pero sin resultados destacables.
- Conversación: las ramas `chat` y `chat-cpt` incorporan formato de chat multi-turno mediante SFT, con pérdida de validación de 1,82 y 1,69 respectivamente sobre tokens del asistente.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no dispone de modo de razonamiento, visión ni audio. No se mencionan etiquetas think en la model card.

## Casos de uso

- Docencia y formación en entrenamiento de LLM: el modelo sirve como ejemplo reproducible de un pipeline completo (preentrenamiento, preentrenamiento continuado, SFT) ejecutable en una GPU de consumo, con hiperparámetros y tiempos documentados.
- Investigación sobre preentrenamiento continuado: las ramas `base-cpt` y `base-stem` permiten estudiar el efecto de añadir datos y de especializar en dominios concretos, con métricas comparables (perplejidad LAMBADA de 405 a 99,6).
- Experimentos de ajuste supervisado: la rama `chat` facilita probar recetas de SFT sobre un modelo pequeño con un conjunto de datos público (SmolTalk) y medir la degradación de conocimiento asociada.
- Generación de texto creativo a pequeña escala: continuación de relatos o textos breves en inglés donde la coherencia factual no sea crítica, con contexto de 1024 tokens.
- Baseline para comparativas de eficiencia: útil como referencia de rendimiento (tokens/s, MFU) en estudios sobre optimización de entrenamiento en hardware de consumo.
- Prototipado de pipelines de inferencia: por su tamaño reducido, permite validar integraciones con frameworks de serving o scripts de generación antes de escalar a modelos mayores.
- Estudio de sesgos y alucinación en modelos pequeños: su tendencia a producir texto fluido pero factualmente incorrecto lo convierte en un caso de estudio controlado.

## Benchmarks y rendimiento

Resultados zero-shot con lm-evaluation-harness, según la model card. El propio autor advierte que las diferencias inferiores a un punto son ruido.

| Tarea | Azar | `main` | `base-cpt` | `chat` | `chat-cpt` |
|---|---|---|---|---|---|
| HellaSwag (acc_norm) | 25 | 28,4 | 29,4 | 28,3 | 28,8 |
| ARC-Easy (acc) | 25 | 46,4 | 47,7 | 44,1 | 44,7 |
| ARC-Challenge (acc_norm) | 25 | 24,1 | 23,5 | 23,9 | 24,7 |
| PIQA (acc) | 50 | 60,2 | 62,1 | 59,8 | 60,5 |
| Winogrande (acc) | 50 | 51,9 | 49,7 | 50,7 | 50,2 |
| LAMBADA (perplejidad, menor es mejor) | — | 405 | 99,6 | 980 | 311 |

Comparativa `base-stem` frente a `base-cpt` (zero-shot): SciQ 65,3 → 67,0; ARC-Easy 47,7 → 49,3; OpenBookQA 28,0 → 28,8; MMLU 23,0 → 23,3 (nivel de azar); HellaSwag 29,4 → 29,6. Costes en texto general: PIQA 62,1 → 60,8 y perplejidad LAMBADA 99,6 → 115,3.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 106,8 M de parámetros; en bf16 ocupa aproximadamente 0,2 GB de pesos, y en float32 unos 0,43 GB. Con overhead de activaciones y contexto de 1024 tokens, cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1650, RTX 3060, RTX 4090 o superiores. El entrenamiento original se hizo en una RTX 5080 de 16 GB.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo actuales, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: el repo usa PyTorch y safetensors; es compatible con scripts de generación propios basados en nanoGPT. No se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI, aunque la conversión a GGUF sería factible dado el tamaño.
- Latencia y throughput: durante el entrenamiento se alcanzaron unos 110.000 tokens/s con 26 % de MFU en una RTX 5080; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sandyGPT | 106,8 M | 1024 | MIT | Entrenado desde cero en una GPU de consumo; resultados cerca del azar en la mayoría de benchmarks |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Referencia clásica de misma escala; mayor volumen de entrenamiento y mejores resultados en tareas de lenguaje |
| SmolLM-135M (Hugging Face) | 135 M | 2048 | Apache 2.0 | Entrenado con un pipeline moderno y datos curados; rendimiento notablemente superior en benchmarks |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Escala mayor; no es comparable directamente por tamaño, pero sirve de referencia de modelos pequeños útiles |

La comparación debe tomarse con cautela: sandyGPT está entrenado con unos 2.000 millones de tokens en su versión base, muy por debajo de los volúmenes habituales en modelos de escala similar, lo que explica sus resultados limitados.

## Limitaciones y advertencias

- El modelo base no sigue instrucciones ni responde preguntas: solo continúa texto. Para conversación hay que usar las ramas `chat` o `chat-cpt`.
- Riesgo elevado de alucinación: el texto es fluido pero a menudo factualmente incorrecto, según advierte el propio autor.
- Rendimiento cerca del azar en tareas de conocimiento y razonamiento (MMLU ~23), lo que lo inhabilita para usos que requieran precisión factual.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- El SFT degrada el conocimiento del modelo base, con un aumento notable de la perplejidad en LAMBADA (de 99,6 a 311 en `chat-cpt` y a 980 en `chat`).
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre calidad ni seguridad de las salidas.
- No se documentan evaluaciones de sesgos, seguridad ni robustez; no se recomienda su uso en producción sin supervisión humana.
- Las pérdidas de validación entre ramas no son comparables entre sí, ya que se calculan sobre conjuntos distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandysanta/sandyGPT
- Rama `base-cpt`: https://huggingface.co/sandysanta/sandyGPT/tree/base-cpt
- Rama `base-stem`: https://huggingface.co/sandysanta/sandyGPT/tree/base-stem
- Repositorio nanoGPT: https://github.com/karpathy/nanoGPT
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset Wikipedia (20231101.en): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Project Gutenberg: https://huggingface.co/datasets/manu/project_gutenberg
- Corpus SmolLM (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
