# smt-shakib/Poton-v1-135M

## Resumen

Poton-v1-135M es un modelo de lenguaje pequeno (SLM) de tipo decoder-only con 136.179.456 parametros, desarrollado desde cero por smt-shakib (MD Shakib Mojumder Shuvon) dentro de la iniciativa independiente Project Galaxies. Se entrena con inicializacion aleatoria, sin pesos prestados ni destilacion, sobre GPU NVIDIA Tesla T4 accesibles, y emplea una combinacion de optimizacion hibrida Muon + AdamW, planificacion Warmup-Stable-Decay (WSD) y atencion agrupada por consultas (GQA) con atencion de ventana deslizante intercalada.

El modelo aborda un problema concreto de eficiencia: evitar el uso de clusters de datos masivos para tareas cotidianas sencillas como borradores rapidos, enrutamiento de intenciones, resumenes cortos o conversacion basica. Con aproximadamente 272 MB en FP16 y unos 20-25 tokens por segundo en una CPU de consumo, esta pensado para despliegue en el borde (edge AI) y entornos con poca VRAM.

Su relevancia actual reside en que es un punto de partida abierto y honesto (checkpoint v1) para validar empiricamente recetas de preentrenamiento y postentrenamiento de bajo presupuesto a escala 135M, con licencia Apache 2.0 y pesos en safetensors compatibles con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, atencion de ventana deslizante intercalada local/global, SwiGLU y RoPE |
| Parametros totales | 136.179.456 (136,18 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan recetas de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, ~272 MB en FP16); requiere trust_remote_code=True |

## Arquitectura y entrenamiento

Poton-v1-135M es un transformer autoregresivo decoder-only disenado especificamente para hardware de baja VRAM. Incorpora atencion agrupada por consultas (Grouped-Query Attention, GQA) con atencion de ventana deslizante intercalada entre capas locales y globales, activaciones SwiGLU y codificacion posicional rotatoria (RoPE). El codigo del modelo es personalizado (custom_code) y se carga mediante transformers con trust_remote_code=True.

El entrenamiento se realizo integramente desde cero (from-scratch) sobre GPU NVIDIA Tesla T4. Se utilizo un optimizador hibrido Muon + AdamW, un planificador de tasa de aprendizaje Warmup-Stable-Decay (WSD) con cooldown coseno y una funcion auxiliar de perdida Z-loss. Los datos de preentrenamiento provienen de HuggingFaceFW/fineweb-edu, y el postentrenamiento de instrucciones (SFT) se realizo sobre HuggingFaceTB/smol-smoltalk. No se documenta el numero exacto de tokens de entrenamiento ni el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Conversacion de un solo turno o multiturno basica, con plantilla de chat integrada.
- Ajuste por instrucciones (SFT) sobre SmolTalk, orientado a respuestas conversacionales.
- Tareas ligeras de comprension de lenguaje: completado, clasificacion de opciones multiples y sentido comun a nivel basico (segun los benchmarks declarados).
- Capacidades multilingues: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Enrutamiento de intenciones en asistentes: el modelo puede clasificar o etiquetar la intencion de una consulta corta antes de derivarla a un modelo mayor, reduciendo coste computacional en pipelines de atencion al cliente.
- Borradores rapidos y autocompletado local: generacion de textos cortos en aplicaciones de escritorio o moviles sin conexion, aprovechando su tamano de ~272 MB en FP16 y su capacidad de ejecucion en CPU.
- Resumenes breves de textos cortos: util para resumir notas, correos o mensajes en entornos con recursos limitados donde no es viable invocar un modelo de miles de millones de parametros.
- Chat conversacional de bajo coste en dispositivos de borde: asistente basico integrado en hardware embebido o Raspberry Pi para tareas triviales (recetas, recordatorios, preguntas frecuentes).
- Prototipado e investigacion en preentrenamiento: base reproducible para experimentar con recetas de optimizacion (Muon + AdamW, WSD) y arquitecturas eficientes a escala 135M.
- Filtrado y moderacion preliminar: clasificacion rapida de texto o generacion de respuestas plantilla en pipelines de moderacion de bajo presupuesto.
- Educacion y demostraciones: modelo ligero para ensenar conceptos de transformer, GQA, RoPE y SwiGLU en entornos academicos con GPU limitada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente):

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag (0-shot) | Normalized Accuracy | 30,34 |
| ARC-Easy (0-shot) | Normalized Accuracy | 41,41 |
| PIQA (0-shot) | Normalized Accuracy | 59,79 |
| WinoGrande (0-shot) | Accuracy | 53,12 |
| LAMBADA OpenAI (0-shot) | Accuracy | 24,14 |
| BoolQ (0-shot) | Accuracy | 49,57 |
| FineWeb-Edu (val, 49k tokens) | Cross-Entropy / Perplexity | 2,7791 / 16,10 |
| SmolTalk (val, SFT) | Cross-Entropy / Perplexity | 1,4187 / 4,13 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~272 MB en FP16 para los pesos; el consumo total con cache KV depende de la longitud de contexto (no documentada) y del batch.
- GPU recomendadas: NVIDIA Tesla T4 (entrenado en ella), cualquier GPU consumer con al menos 1 GB de VRAM libre.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Rendimiento en CPU: ~20-25 tokens por segundo en una CPU de consumo estandar, segun el autor.
- Opciones de despliegue: transformers con trust_remote_code=True; otros motores (vLLM, llama.cpp, Ollama, TGI) no estan documentados en la informacion disponible.
- Almacenamiento: repositorio de 0,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Poton-v1-135M | 136,18 M | No disponible | Apache 2.0 | Hugging Face (smt-shakib) | Entrenado desde cero, optimizacion Muon + AdamW |
| SmolLM-135M | 135 M | No disponible en la informacion | Apache 2.0 | Hugging Face (HuggingFaceTB) | Modelo de referencia de la misma escala; no dispone de datos comparativos aqui |
| Qwen2.5-0.5B | 0,5 B | No disponible en la informacion | Apache 2.0 | Hugging Face (Qwen) | Mayor escala y capacidades multilingues; comparacion no realizada por falta de datos |

No se dispone de resultados comparativos publicados de Poton-v1-135M frente a estos modelos en la informacion proporcionada; la comparativa se limita a escala, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Escala pequena (136M): el conocimiento del mundo, la coherencia a largo plazo y el razonamiento complejo son limitados; los benchmarks declarados muestran rendimiento cercano al azar en tareas como HellaSwag y LAMBADA.
- Riesgo alto de alucinacion en hechos, cifras y referencias, especialmente fuera de dominios vistos en FineWeb-Edu.
- Longitud de contexto no documentada, lo que impide planificar con precision casos de uso con entradas largas.
- Los benchmarks estan declarados por el autor y marcados como no verificados (verified: false).
- La model card indica expresamente que es un "foundation checkpoint prior to longer-horizon pre-training", por lo que no debe considerarse un modelo final para produccion.
- La carga requiere trust_remote_code=True, lo que implica ejecutar codigo personalizado del autor; conviene auditar el script del modelo antes de desplegarlo.
- No se documentan recetas de cuantizacion, soporte de tool calling ni integracion con motores de inferencia como vLLM o llama.cpp.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de rendimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smt-shakib/Poton-v1-135M
- Organizacion Project Galaxies: https://huggingface.co/project-galaxies
- Demo interactiva (Showcase Space): https://huggingface.co/spaces/project-galaxies/Poton-v1-Showcase
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
