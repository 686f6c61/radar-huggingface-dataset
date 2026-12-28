# psychometrics-ai/seedling-124m-mamba-seed2015

## Resumen
Seedling 124M Mamba-2 (seed 2015) es un modelo de lenguaje de 125,2 millones de parametros desarrollado por psychometrics-ai como parte de la suite Seedling, un conjunto de modelos disenados para investigacion psicometrica comparada sobre arquitecturas de lenguaje. El modelo emplea una arquitectura Mamba-2 de espacio de estados pura (sin capas de atencion ni capas feed-forward separadas) y fue entrenado sobre 20.000 millones de tokens procedentes de FineWeb y FineWeb-Edu en partes iguales.

Su relevancia no reside en su capacidad de generacion de texto en produccion, sino en su valor metodologico: forma parte de un grupo de cuatro modelos identicos en datos, orden de entrenamiento, tokenizador y configuracion, que solo difieren en la semilla aleatoria de inicializacion de pesos (1974, 2012, 2015 y 2026). Ademas, el repositorio conserva 87 checkpoints a lo largo del entrenamiento (desde la inicializacion hasta los 20.000 millones de tokens), lo que permite estudiar como evoluciona el comportamiento del modelo durante el entrenamiento.

El modelo esta orientado a investigacion en psicometria de modelos de lenguaje, analisis de trayectorias de entrenamiento y comparacion controlada de arquitecturas, y no a aplicaciones de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 (state space model), 23 bloques con RMSNorm + Mamba-2 mixer, sin atencion ni feed-forward separados |
| Parametros totales | 125,2 M (125.236.600 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones especificas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Dimension de embedding | 768 |
| Cabezas de espacio de estados | 24 |
| Dimension de cabeza | 64 |
| Dimension de estado | 128 |
| Checkpoints disponibles | 87 ramas (desde `0` hasta `20B`) |
| Tamano del repo | 43,6 GB |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Mamba-2 pura: cada uno de los 23 bloques aplica RMSNorm seguido de un mixer de espacio de estados Mamba-2. No incorpora capas de atencion ni capas feed-forward separadas, y las embeddings de entrada y salida comparten pesos. La dimension de embedding es 768, con 24 cabezas de espacio de estados de dimension 64 y dimension de estado 128. La longitud de secuencia durante el entrenamiento fue de 1.024 tokens.

El entrenamiento utilizo una mezcla al 50 % de FineWeb y FineWeb-Edu (Penedo et al., 2024), ambas bajo licencia ODC-By 1.0, con un tokenizador BPE a nivel de byte entrenado sobre OpenWebText (Gokaslan y Cohen, 2019) y compartido por toda la suite Seedling. Se realizaron 76.293 pasos de 262.144 tokens cada uno (20.000 millones de tokens en total). Se uso AdamW con weight decay de 0,1 y betas de 0,9 y 0,95; la tasa de aprendizaje subio linealmente hasta 0,0006 en 200 pasos y despues siguio un schedule coseno hasta 0,00006. No se documenta RLHF, DPO ni ajuste por instrucciones. El entrenamiento se ejecuto en una NVIDIA H100 80GB HBM3 durante 38,65 horas, con un coste estimado de 169,67 USD (164,10 USD correspondientes solo a los pasos de entrenamiento).

## Capacidades
- Generacion de texto autoregresiva en ingles, orientada a investigacion y evaluacion, no a asistencia conversacional.
- Modelado de lenguaje y calculo de perplejidad sobre corpus de evaluacion (WikiText-2 y similares).
- Capacidad limitada de razonamiento matematico elemental (resultados bajos en tareas aritmeticas segun los benchmarks publicados).
- Capacidad limitada de comprension gramatical (81,7 % en BLiMP) y de sentido fisico (67,4 % en PIQA).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking mode), vision ni audio.
- Multilingue: no; solo ingles.
- Capacidad de checkpoint intermedio: permite cargar cualquiera de las 87 revisiones para estudiar la evolucion del comportamiento durante el entrenamiento.

## Casos de uso
- Investigacion psicometrica comparada de semillas: el modelo permite comparar, junto con las semillas 1974, 2012 y 2026, cuanto varia el comportamiento de un mismo entrenamiento por el simple cambio de inicializacion aleatoria, manteniendo fijos datos y configuracion.
- Estudio de trayectorias de entrenamiento: las 87 ramas de checkpoint permiten analizar en que punto del entrenamiento emergen habilidades concretas (gramatica, sentido fisico, aritmetica) sin necesidad de reentrenar.
- Comparacion controlada de arquitecturas: al compartir tokenizador y datos con otros modelos de la suite Seedling, sirve como linea base Mamba-2 frente a arquitecturas transformer en tareas de evaluacion estandar.
- Analisis de perdida y perplejidad: util para validar metodologias de evaluacion de modelos pequenos mediante la perdida de validacion (3,099) y la perplejidad (22,168) reportadas.
- Banco de pruebas de decodificacion y evaluacion zero-shot: con 1.024 tokens de contexto, es adecuado para experimentos de prompting few-shot y evaluacion de tareas como BLiMP, LAMBADA, HellaSwag, PIQA y ARC-Easy.
- Docencia y reproduccion de experimentos: el coste documentado (menos de 200 USD en una H100) y la disponibilidad de checkpoints intermedios lo hacen adecuado para practicas de entrenamiento y evaluacion de modelos de lenguaje.
- Estudio de inicializacion y estabilidad del entrenamiento: la existencia de la rama de estado final de entrenamiento (`seedling-124m-mamba-seed2015-training`) permite continuar el entrenamiento y estudiar la sensibilidad a la semilla.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion | 3,099 |
| Perplejidad de validacion | 22,168 |
| WikiText-2 bits per byte (zero-shot) | 0,945 (menor es mejor) |

| Tarea | Shots | Items | Precision |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0 % |
| Matematicas graduadas, escritas | 3 | 60 | 8,3 % |
| Matematicas graduadas, opcion multiple | 3 | 60 | 30,0 % |
| Siguiente en una secuencia | 3 | 33 | 87,9 % |
| Siguiente primo | 3 | 21 | 4,8 % |
| Gramatica (BLiMP) | 0 | 3.350 | 81,7 % |
| Ultima palabra (LAMBADA) | 0 | 500 | 28,2 % |
| Final de historia (HellaSwag) | 0 | 500 | 43,4 % |
| Sentido fisico (PIQA) | 0 | 500 | 67,4 % |
| Ciencia (ARC-Easy) | 0 | 500 | 50,0 % |

Notas de evaluacion: BLiMP cubre 50 pares de frases por subtest en 67 subtests; LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 items de cada uno; HellaSwag cubre solo ActivityNet; HellaSwag y PIQA usan precision normalizada por longitud. El autor publica una figura comparativa frente a dos tamanos de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve pruebas de precision, pero los valores numericos de esa comparativa no estan disponibles en el texto de la ficha.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 (125,2 M de parametros), unos 0,25 GB en fp16/bf16 y menos de 0,15 GB en cuantizacion de 8 bits. Valores estimados a partir del numero de parametros; no se documentan medidas concretas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; incluso CPU es viable para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en iGPU modestas.
- Opciones de despliegue: transformers (libreria documentada por el autor con `AutoModelForCausalLM` y `AutoTokenizer`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el soporte de Mamba-2 en esos motores depende de la version y no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Entrenamiento: el autor reporta 38,65 horas en 1 x NVIDIA H100 80GB HBM3 para los 20.000 millones de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-mamba-seed2015 | 125,2 M | 1.024 | Mamba-2 | MIT | Hugging Face |
| seedling-124m-mamba (seed 1974) | 125,2 M | 1.024 | Mamba-2 | MIT | Hugging Face |
| seedling-124m-mamba-seed2012 | 125,2 M | 1.024 | Mamba-2 | MIT | Hugging Face |
| seedling-124m-mamba-seed2026 | 125,2 M | 1.024 | Mamba-2 | MIT | Hugging Face |

El autor compara el modelo con dos tamanos de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve pruebas de precision, pero los resultados numericos de esa comparativa no estan disponibles en el texto proporcionado. Los modelos directamente comparables son las otras tres semillas de la misma suite, que comparten arquitectura, datos y configuracion y solo difieren en la semilla de inicializacion.

## Limitaciones y advertencias
- Orientado a investigacion: los propios metadatos y la model card lo enmarcan en investigacion psicometrica; no esta ajustado por instrucciones ni por RLHF/DPO, por lo que no es adecuado como asistente conversacional.
- Contexto muy corto: 1.024 tokens de longitud de entrenamiento, insuficiente para tareas que requieran contexto largo.
- Solo ingles: no hay soporte multilingue.
- Riesgo de alucinacion alto en generacion libre: al ser un modelo base pequeno (125 M) entrenado sin alineacion, es propenso a generar texto incoherente o inventado fuera de distribucion.
- Rendimiento pobre en matematicas y tareas de razonamiento: 0,0 % en la tabla del 9, 4,8 % en siguiente primo, 8,3 % en matematicas graduadas escritas.
- Rendimiento moderado en comprension: 28,2 % en LAMBADA, 43,4 % en HellaSwag y 50,0 % en ARC-Easy.
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre FineWeb y FineWeb-Edu hereda los sesgos de esos corpus web.
- Restricciones de licencia: licencia MIT para el modelo; los datasets FineWeb y FineWeb-Edu estan bajo ODC-By 1.0, lo que exige atribucion si se redistribuyen los datos.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido.
- Tamano del repositorio: 43,6 GB debido a las 87 ramas de checkpoint; descargar el repo completo requiere espacio considerable, aunque cada revision individual es pequena.
- El uso en produccion no esta recomendado por el autor; las capacidades de generacion son limitadas en comparacion con modelos alineados del mismo tamano.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2015
- Repositorio de estado final de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2015-training
- Seed 1974: https://huggingface.co/psychometrics-ai/seedling-124m-mamba
- Seed 2012: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2012
- Seed 2026: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2026
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de referencia (arxiv:2406.17557): https://arxiv.org/abs/2406.17557
- Corpus OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
