# psychometrics-ai/seedling-124m-llama-seed2026

## Resumen

Seedling-124m-llama-seed2026 es un modelo de lenguaje de tipo Llama, con 124,8 millones de parametros, desarrollado por psychometrics-ai como parte de la suite Seedling. Se trata de un experimento controlado de investigacion psicometrica: todos los modelos de la suite vieron exactamente los mismos 20.000 millones de tokens en el mismo orden y con el mismo tokenizador. Este checkpoint concreto se distingue unicamente por la semilla aleatoria (2026) empleada para inicializar los pesos, lo que permite aislar el efecto de la inicializacion frente a otras variables de entrenamiento.

El modelo es relevante por su caracter metodologico mas que por su rendimiento absoluto. Al conservar 87 checkpoints intermedios a lo largo del entrenamiento (ademas de la revision final en la rama `main`), permite estudiar como emergen patrones de respuesta a items de tests psicologicos durante el preentrenamiento. Su arquitectura es un decoder transformer clasico con atencion de consulta agrupada (GQA), embeddings posicionales rotatorios (RoPE), RMSNorm y SwiGLU, con 12 capas, dimension de embedding 768 y una ventana de contexto de 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo Llama (GQA, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 124.766.976 (124,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

Decoder transformer estilo Llama con 12 capas de decoder, dimension de embedding de 768, 12 cabezas de atencion y 4 cabezas de clave/valor (GQA). Usa RoPE para posiciones, RMSNorm y activaciones SwiGLU. La ventana de contexto es de 1.024 tokens.

El entrenamiento consumio 20.000 millones de tokens mezclados a partes iguales entre FineWeb y FineWeb-Edu (Penedo et al., 2024), ambos bajo licencia ODC-By 1.0. El tokenizador, compartido por toda la suite Seedling, es un BPE a nivel de byte entrenado sobre OpenWebText. Se ejecutaron 76.293 pasos de 262.144 tokens cada uno con AdamW (weight decay 0,1; betas 0,9 y 0,95), con warmup lineal hasta 0,0006 durante 200 pasos y decaimiento coseno hasta 0,00006. El entrenamiento completo se realizo en una unica NVIDIA A100-SXM4-80GB durante 30,85 horas, con un coste estimado de 67,56 USD (65,80 USD en pasos de entrenamiento). No se documenta fine-tuning posterior con RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico de secuencia y completado de texto (84,8% de acierto en "Next in a sequence"; 81,4% en gramatica BLiMP).
- Capacidades matematicas muy limitadas: 8,3% en matematicas escritas y 33,3% en opcion multiple con 3 ejemplos; 0,0% en la tabla del 9.
- Comprension lectora basica (32,4% en LAMBADA) y sentido fisico elemental (67,4% en PIQA).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue: solo ingles.
- Capacidad especial destacable: checkpoints intermedios exhaustivos (87 revisiones) para analisis del aprendizaje durante el preentrenamiento.

## Casos de uso

- Investigacion psicometrica sobre el aprendizaje: cargar checkpoints intermedios por revision (`10M`, `100M`, `1B`, `5B`, etc.) para analizar en que punto del preentrenamiento emergen patrones de respuesta a items de test y como varian entre semillas.
- Estudios de reproducibilidad e inicializacion: comparar los cuatro modelos de semilla (1974, 2012, 2015 y 2026) con identico presupuesto de datos y pasos para aislar el efecto de la semilla inicial sobre la perdida de validacion y las respuestas.
- Analisis de dinamica de entrenamiento: usar la densidad de checkpoints (cada 10M-500M tokens segun la fase) para trazar curvas de rendimiento por tarea y detectar transiciones de comportamiento.
- Linea base de referencia en ablaciones arquitectonicas: al ser un decoder Llama minimalista de 124M con datos y tokenizador documentados, sirve como control frente a otras arquitecturas de la suite Seedling con el mismo presupuesto de 20B tokens.
- Experimentos de interpretabilidad a pequena escala: el modelo cabe en una GPU de consumo y permite estudios de activaciones o de atencion con coste minimo en comparacion con modelos de miles de millones de parametros.
- Validacion de pipelines de evaluacion: su puntuacion publicada en WikiText-2 (0,951 bits por byte) y en diez pruebas de precision ofrece un punto de calibracion reproducible para verificar que un harness de evaluacion funciona correctamente.

## Benchmarks y rendimiento

Perdida de validacion de 3,125 y perplejidad de validacion de 22,769. En WikiText-2 (62 articulos del conjunto de test, zero-shot) obtiene 0,951 bits por byte (menor es mejor). Precision en tareas (mayor es mejor):

| Tarea | Shots | Items | Precision |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matematicas con puntuacion, escritas | 3 | 60 | 8,3% |
| Matematicas con puntuacion, opcion multiple | 3 | 60 | 33,3% |
| Siguiente elemento en una secuencia | 3 | 33 | 84,8% |
| Siguiente numero primo | 3 | 21 | 9,5% |
| Gramatica (BLiMP) | 0 | 3.350 | 81,4% |
| Ultima palabra (LAMBADA) | 0 | 500 | 32,4% |
| Final de historia (HellaSwag) | 0 | 500 | 44,4% |
| Sentido fisico (PIQA) | 0 | 500 | 67,4% |
| Ciencia (ARC-Easy) | 0 | 500 | 50,6% |

La model card indica una comparacion grafica frente a dos tamanos de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve pruebas de precision, pero los valores numericos de esa comparacion no se detallan en el texto; la figura redondea la precision a porcentajes enteros y omite la tabla del 9.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 (5 bytes por parametro aprox.) alrededor de 500 MB; en fp16/bf16 unos 250 MB. Cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: cualquier NVIDIA con al menos 1 GB de VRAM; sobredimensionada en A100 u H100. Una RTX 4090 o incluso una GTX 1660 es suficiente.
- Cabe en GPU de consumo: si, en practicamente todas las tarjetas actuales y en portatiles con graficos integrados de gama media-alta.
- Opciones de despliegue: `transformers` (biblioteca documentada), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles (`endpoints_compatible`). No se documentan instrucciones para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles. El aviso de la tarjeta de modelo del Hub aplica al modelo, no a su velocidad.
- Dispatch alto: `seedling-124m-llama-seed2026` se distingue por su dispatch relativamente alto (308 descargas) frente a otras variantes de la suite, lo que sugiere uso activo en experimentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| seedling-124m-llama-seed2026 | 124,8M | 1.024 | MIT | Hugging Face (este repo) | Semilla 2026; 87 checkpoints; perdida de validacion 3,125 |
| seedling-124m-llama (seed 1974) | 124,8M | 1.024 | MIT | Hugging Face | Misma arquitectura y datos; 11 checkpoints |
| seedling-124m-llama-seed2012 | 124,8M | 1.024 | MIT | Hugging Face | Semilla 2012; 87 checkpoints |
| seedling-124m-llama-seed2015 | 124,8M | 1.024 | MIT | Hugging Face | Semilla 2015; 87 checkpoints |

Frente a GPT-2, SmolLM2 y Pythia (dos tamanos cada uno), la model card solo aporta una comparacion grafica sin cifras en el texto; no se dispone de valores numericos para construir una tabla cuantitativa.

## Limitaciones y advertencias

- Es un modelo de preentrenamiento (pretrained) sin ajuste de instrucciones; no esta alineado para seguir ordenes ni para conversar de forma fiable.
- Capacidad matematica y de razonamiento practicamente nula: 0,0% en la tabla del 9 y 9,5% en siguiente numero primo con 3 ejemplos.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos y para conversaciones multi-turno extensas.
- Solo entrenado en ingles; cualquier uso en castellano queda fuera del dominio de entrenamiento.
- Riesgo alto de alucinacion y de generacion de texto incoherente dado su tamano (124,8M) y su presupuesto de entrenamiento de 20B tokens (unas 160 veces los parametros).
- Sesgos: no se han publicado analisis de sesgo en la informacion disponible; el entrenamiento con datos web (FineWeb) hereda los sesgos de esas fuentes.
- La licencia MIT permite uso comercial, pero el modelo no esta pensado para aplicaciones en produccion: su proposito declarado es la investigacion psicometrica y el analisis de comportamiento durante el preentrenamiento.
- La comparativa con otros modelos abiertos solo esta disponible en forma de figura, sin cifras en el texto.
- El repositorio ocupa 43,4 GB debido a los 87 checkpoints; descargarlo completo no es necesario para usar una revision concreta.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2026
- Estado final para continuar entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2026-training
- Variante semilla 1974: https://huggingface.co/psychometrics-ai/seedling-124m-llama
- Variante semilla 2012: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2012
- Variante semilla 2015: https://huggingface.co/psychometrics-ai/seedling-124m-llama-seed2015
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Referencia arXiv citada en el repo (arxiv:2406.17557): https://arxiv.org/abs/2406.17557 (FineWeb-Edu, Penedo et al., 2024)
