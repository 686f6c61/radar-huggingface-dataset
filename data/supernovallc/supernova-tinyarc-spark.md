# Supernovallc/Supernova-TinyArc-Spark

## Resumen

Supernova TinyArc Spark es un modelo de lenguaje autoregresivo de pequeno tamano (9.506.048 parametros) desarrollado por Supernova AI and Software Foundation, concebido especificamente para generacion de texto creativo y narracion corta de cuentos. Se trata de un fine-tuning supervisado (SFT) del modelo base Supernova TinyArc Base v1, entrenado sobre el dataset `0rn0/tinystories-instruct-balanced`. El modelo no esta disenado como asistente conversacional de proposito general, sino como un generador de historias breves en ingles.

Tecnicamente, es un transformer decoder-only de estilo LLaMA con 6 capas, 8 cabezas de atencion, tamano oculto de 256 y tamano intermedio de 832. Emplea RoPE, RMSNorm, SwiGLU y embeddings atados, con un vocabulario de 16.000 tokens y una ventana de contexto maxima de 512 tokens. Su reducido tamano lo situa en la categoria de modelos "tiny", aptos para experimentacion, prototipado rapido y despliegue en entornos con recursos muy limitados.

Su relevancia actual es limitada pero concreta: sirve como ejemplo de pipeline completo de fine-tuning sobre datasets sinteticos de cuentos (TinyStories), como banco de pruebas para tecnicas de generacion especulativa o para validar infraestructura de despliegue (text-generation-inference, transformers) con un coste computacional minimo. No compite con modelos de gran escala en capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (RoPE, RMSNorm, SwiGLU, embeddings atados) |
| Parametros totales | 9.506.048 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | supernova-horizon (licencia propia, `license: other`) |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo LLaMA con 6 capas, 8 cabezas de atencion, dimension oculta de 256 y dimension intermedia de 832. Incorpora RoPE (Rotary Positional Embeddings) para la codificacion posicional, RMSNorm para la normalizacion, activacion SwiGLU en las capas feed-forward y embeddings atados entre la capa de entrada y la de salida. El vocabulario consta de 16.000 tokens, con tokens especiales `[PAD]` (0), `[UNK]` (1), `[BOS]` (2) y `[EOS]` (3).

El entrenamiento consistio en un fine-tuning supervisado (SFT) sobre el modelo base Supernova TinyArc Base v1, utilizando el dataset `0rn0/tinystories-instruct-balanced`. Se realizaron 3 epocas con un tamano de batch efectivo de 32 y una tasa de aprendizaje de 2e-5. La perdida de entrenamiento final fue de 1,2968 y la de validacion de 1,3177. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el numero total de tokens de entrenamiento. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto creativo en ingles, orientada a cuentos cortos y narracion breve.
- Generacion autoregresiva condicionada por prompt (instruccion de historia).
- Seguimiento basico de instrucciones de estilo "escribe un cuento sobre...", derivado del dataset de instrucciones balanceado.
- Capacidad limitada de continuacion coherente dentro de la ventana de 512 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- No dispone de modo "thinking", vision, audio ni capacidades multimodales.

## Casos de uso

- Generacion de cuentos infantiles sinteticos: el modelo produce historias cortas en ingles adecuadas para prototipar generadores de contenido educativo o corpus sinteticos de narracion, gracias a su entrenamiento sobre TinyStories.
- Banco de pruebas para pipelines de fine-tuning: util para validar flujos completos de SFT (preparacion de dataset, entrenamiento, evaluacion de perdida) con un coste computacional minimo.
- Test de infraestructura de despliegue: sirve para verificar integraciones con transformers y text-generation-inference antes de escalar a modelos mayores, dado su reducido tamano (9,5 M de parametros).
- Experimentacion con decodificacion y sampling: su bajo coste permite iterar rapidamente sobre estrategias de muestreo (temperature, top-k, top-p) y medir su efecto en la coherencia narrativa.
- Educacion y demos: adecuado para talleres o articulos que expliquen el funcionamiento interno de un transformer generativo, ya que cabe en CPU y en GPUs de gama baja.
- Generacion de prompts de ejemplo o datos de relleno: puede emplearse para producir textos cortos de muestra en tareas de maquetacion o pruebas de interfaz donde no se requiera calidad de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) dado el tamano de 9,5 M de parametros; en fp16 o bf16, por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona en CPU sin problemas. GPUs como RTX 3060, RTX 4090, A100 o H100 son innecesarias pero compatibles.
- Cabe en cualquier GPU de consumo, e incluso en entornos sin GPU (CPU, Raspberry Pi en inferencia lenta).
- Opciones de despliegue: transformers (pytorch), text-generation-inference (segun tags del repo). No se documentan variantes GGUF ni soporte explicito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia muy baja en CPU y practicamente despreciable en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, se trata de un modelo de la familia "tiny" (del orden de 10 M de parametros) entrenado sobre datos tipo TinyStories, categoria en la que existen otros modelos pequenos de narracion, pero no se aportan datos concretos de comparacion.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supernova TinyArc Spark | 9,5 M | 512 | supernova-horizon | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de muy pequeno tamano: los outputs pueden contener alucinaciones, repeticiones y adherencia imperfecta a las instrucciones, tal como advierte el propio autor.
- Capacidad de contexto muy limitada (512 tokens), lo que restringe la coherencia en textos largos.
- Solo soporta ingles; no hay capacidades multilingues.
- No es un asistente conversacional de proposito general; su uso esta acotado a narracion corta.
- Licencia "supernova-horizon" (`license: other`): es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones de uso comercial, que no se detallan en la informacion disponible.
- No se documentan sesgos especificos, pero al entrenarse sobre un dataset sintetico de cuentos puede reflejar las limitaciones y sesgos de dicho corpus.
- Recomendacion del autor: revisar siempre el texto generado antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernovallc/Supernova-TinyArc-Spark
- Modelo base: https://huggingface.co/Supernovallc/Supernova-tinyArc
- Perfil del desarrollador: https://huggingface.co/Supernovallc
- Demo: https://supernova-tinyarc-spark.vercel.app/
- Dataset de entrenamiento: `0rn0/tinystories-instruct-balanced` (referenciado en la model card; no se proporciona URL directa)
