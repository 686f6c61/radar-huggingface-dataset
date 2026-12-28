# psychometrics-ai/seedling-124m-gpt2-seed2012

## Resumen

Seedling-124m-gpt2-seed2012 es un modelo de lenguaje de tipo GPT-2 decoder-only con 124,5 millones de parametros, desarrollado por psychometrics-ai como parte de la suite Seedling, un conjunto de modelos disenados para investigacion psicometrica comparada. El modelo se entrena desde cero sobre 20.000 millones de tokens de FineWeb y FineWeb-Edu (mezcla al 50 %), con el mismo orden de datos, tokenizador y configuracion que el resto de la suite, variando unicamente la semilla aleatoria de inicializacion de pesos (2012 frente a 1974, 2015 y 2026).

La relevancia del modelo es metodologica: al mantener constantes datos y hiperparametros y cambiar solo la semilla, permite estudiar la variabilidad entre ejecuciones y la emergencia de patrones de respuesta a items de tests psicometricos a lo largo del preentrenamiento. El repositorio conserva 87 checkpoints intermedios (desde inicializacion hasta 20B tokens) accesibles como ramas, lo que facilita analisis longitudinales del entrenamiento.

Es un modelo exclusivamente preentrenado, sin ajuste por instrucciones ni RLHF, orientado a investigacion y no a despliegue en produccion conversacional. Su ventana de contexto es de 1.024 tokens y su licencia MIT permite uso y redistribucion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only (transformer con embeddings posicionales aprendidos y atencion multi-cabeza) |
| Parametros totales | 124.475.904 (124,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizacion a FP16/BF16/INT8/GGUF no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 12 capas de decoder, dimension de embedding 768, 12 cabezas de atencion, 12 cabezas clave/valor, tokenizador BPE a nivel de byte entrenado sobre OpenWebText.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de GPT-2: 12 capas de decoder con atencion multi-cabeza (12 cabezas, sin atencion agrupada por consulta: 12 cabezas KV), dimension de modelo 768 y embeddings posicionales aprendidos en lugar de rotatorios. La ventana de contexto es de 1.024 tokens, coherente con el diseno original de GPT-2 pequeno.

El entrenamiento cubre 20.000 millones de tokens en 76.293 pasos de 262.144 tokens cada uno. El optimizador es AdamW con weight decay 0,1 y betas (0,9; 0,95); la tasa de aprendizaje sube linealmente hasta 0,0006 en 200 pasos y luego decae con schedule coseno hasta 0,00006. La mezcla de datos combina FineWeb y FineWeb-Edu al 50 %, ambos bajo licencia ODC-By 1.0. El tokenizador es comun a toda la suite Seedling. El entrenamiento se ejecuto en una unica NVIDIA A100-SXM4-80GB durante 29,93 horas (coste estimado de GPU: 65,54 USD). No se aplico RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste instructivo).
- Razonamiento basico de secuencias y completado de texto; en tareas de sentido fisico (PIQA) alcanza 67,0 % y en final de historia (HellaSwag) 43,0 %.
- Comprension gramatical evaluada con BLiMP: 81,6 % de precision en 3.350 items.
- Conocimiento cientifico elemental en ARC-Easy: 51,8 %.
- Capacidad aritmetica muy limitada (40,0 % en matematica graduada con opciones; 0,0 % en tabla del 9).
- No soporta tool calling, function calling ni uso como agente: la model card no documenta ninguna capacidad de este tipo ni hay plantilla de chat.
- No soporta vision, audio ni modo de razonamiento explicito (no hay etiquetas think).
- Multilingue: no; solo ingles.

## Casos de uso

- Investigacion psicometrica longitudinal: usar las 87 ramas de checkpoint para medir cuando aparecen y como evolucionan las respuestas a items de tests psicologicos durante el preentrenamiento, comparandolas con los otros tres modelos de la suite (semillas 1974, 2015 y 2026).
- Estudios de variabilidad por semilla: comparar este modelo con seedling-124m-gpt2-seed2015 y seed2026 (mismos datos y receta) para cuantificar cuanto de una metrica depende de la inicializacion y no del diseno.
- Analisis de emergencia de capacidades: cargar checkpoints intermedios (por ejemplo, ramas `1B`, `5B`, `10B`) y trazar curvas de perdida, perplejidad y precision en tareas como BLiMP o LAMBADA a lo largo del entrenamiento.
- Benchmarking de modelos pequenos: servir como linea base reproducible de 124 M parametros para comparar arquitecturas o metodos de entrenamiento bajo presupuesto de una sola A100.
- Estudio de tokenizacion: al compartir tokenizador con toda la suite Seedling, permite medir el impacto del tokenizador en metricas de bits por byte (0,956 en WikiText-2).
- Generacion de texto de completado en experimentos controlados: usar el modelo como generador de texto corto en ingles (hasta 1.024 tokens de contexto) en tareas de evaluacion de perplejidad o de sesgo, no en produccion conversacional.
- Docencia e investigacion reproducible: el coste de entrenamiento documentado (65,54 USD en una A100) y el codigo abierto permiten replicar el experimento en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

Metricas de la model card para el checkpoint final (`20B`):

| Metrica | Valor |
|---|---|
| Perdida de validacion | 3,153 |
| Perplejidad de validacion | 23,397 |
| WikiText-2 (bits por byte, zero-shot) | 0,956 (menor es mejor) |

Precision en tareas (mayor es mejor):

| Tarea | Shots | Items | Precision |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0 % |
| Matematica graduada, escrita | 3 | 60 | 13,3 % |
| Matematica graduada, opcion multiple | 3 | 60 | 40,0 % |
| Siguiente en una secuencia | 3 | 33 | 75,8 % |
| Siguiente primo | 3 | 21 | 19,0 % |
| Gramatica (BLiMP) | 0 | 3.350 | 81,6 % |
| Ultima palabra (LAMBADA) | 0 | 500 | 32,2 % |
| Final de historia (HellaSwag) | 0 | 500 | 43,0 % |
| Sentido fisico (PIQA) | 0 | 500 | 67,0 % |
| Ciencia (ARC-Easy) | 0 | 500 | 51,8 % |

La model card incluye una figura comparativa frente a dos tamanos de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve pruebas de precision, pero no se proporcionan los valores numericos de esos modelos en el texto, por lo que no se reproducen aqui. BLiMP cubre 67 subtest con 50 pares de frases cada uno; HellaSwag solo cubre ActivityNet y usa precision normalizada por longitud junto con PIQA.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (124,5 M parametros x 4 bytes) y unos 250 MB en FP16/BF16, mas la memoria del contexto (1.024 tokens) y overhead del runtime.
- Cabe en cualquier GPU consumer: desde una GTX 1060 6 GB o RTX 3050 hacia arriba; tambien en CPU y en Apple Silicon.
- GPU recomendadas para entrenamiento o evaluacion masiva: NVIDIA A100-SXM4-80GB (la usada por el autor), aunque el modelo es lo bastante pequeno como para ejecutarse en RTX 4090, RTX 3090 o incluso en una T4.
- Opciones de despliegue: transformers (libreria oficial del repo), text-generation-inference (la model card declara endpoints compatibles con TGI) y, en funcion de la disponibilidad de conversiones, llama.cpp u Ollama; la model card no publica pesos GGUF ni cuantizaciones listas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El coste de entrenamiento documentado (29,93 horas en una A100-80GB para 20B tokens) da una referencia orientativa del orden de magnitud del coste computacional del preentrenamiento, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento de referencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-gpt2-seed2012 | 124,5 M | 1.024 | MIT | Perplejidad validacion 23,397; BLiMP 81,6 %; PIQA 67,0 %; ARC-Easy 51,8 % | Hugging Face, 87 checkpoints |
| seedling-124m-gpt2-seed2015 | 124,5 M | 1.024 | MIT | No disponible en esta informacion (misma receta, distinta semilla) | Hugging Face |
| seedling-124m-gpt2-seed2026 | 124,5 M | 1.024 | MIT | No disponible en esta informacion (misma receta, distinta semilla) | Hugging Face |
| seedling-124m-gpt2 (semilla 1974) | 124,5 M | 1.024 | MIT | No disponible en esta informacion (11 checkpoints) | Hugging Face |
| GPT-2 (dos tamanos), SmolLM2 (dos tamanos), Pythia (dos tamanos) | no disponible | no disponible | no disponible | Aparecen en la figura comparativa de la model card sin valores numericos en texto | Hugging Face |

Los unicos modelos directamente comparables con datos completos son los otros miembros de la suite Seedling, ya que comparten arquitectura, tokenizador, datos y orden de entrenamiento.

## Limitaciones y advertencias

- Modelo base sin ajuste instruccional: no sigue instrucciones ni mantiene formato de chat; su uso en aplicaciones conversacionales requiere ajuste adicional.
- Ventana de contexto reducida (1.024 tokens), lo que limita tareas que exijan contexto largo o recuperacion de informacion extensa.
- Solo ingles: no se reporta soporte multilingue ni evaluacion en castellano.
- Riesgo de alucinacion alto por su escala (124,5 M parametros) y por tratarse de un modelo preentrenado sobre texto web; no es fiable para tareas factuales.
- Rendimiento bajo en aritmetica (0,0 % en tabla del 9; 19,0 % en siguiente primo) y en tareas de razonamiento complejo.
- Sesgos: al entrenarse sobre FineWeb y FineWeb-Edu, hereda sesgos y contenido de texto web en ingles; la model card no documenta evaluaciones de sesgo especificas.
- Licencia MIT: permite uso comercial y redistribucion sin restricciones, pero los datasets fuente (FineWeb, FineWeb-Edu) estan bajo ODC-By 1.0 y el tokenizador deriva de OpenWebText.
- El repositorio ocupa 43,3 GB debido a los 87 checkpoints en ramas; descargar el repo completo es innecesario si solo se necesita el checkpoint final.
- Uso previsto en la model card: investigacion psicometrica y estudio de la dinamica de entrenamiento; no se declara uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2012
- Modelo semilla 1974: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2
- Modelo semilla 2015: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2015
- Modelo semilla 2026: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2026
- Estado final de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2012-training
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenWebText Corpus: http://Skylion007.github.io/OpenWebTextCorpus
- arXiv referenciado en los tags (2406.17557): https://arxiv.org/abs/2406.17557
