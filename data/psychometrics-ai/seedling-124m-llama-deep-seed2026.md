# psychometrics-ai/seedling-124m-llama-deep-seed2026

## Resumen

Seedling 124M Deep Llama-style (seed 2026) es un modelo de lenguaje de 124,6 millones de parámetros desarrollado por psychometrics-ai como parte de la suite Seedling, un conjunto de modelos entrenados de forma controlada para investigar el comportamiento de arquitecturas de lenguaje en estudios psicométricos. El modelo emplea una arquitectura decoder tipo Llama con attention de consulta agrupada (GQA), embeddings posicionales rotatorios (RoPE), RMSNorm y SwiGLU, organizada en 27 capas con dimensión de embedding de 576 y contexto de 1.024 tokens.

Su relevancia no radica en el rendimiento absoluto, sino en el diseño experimental: los cuatro modelos de la familia seedling-124m-llama-deep vieron exactamente los mismos 20.000 millones de tokens en el mismo orden con el mismo tokenizador, y solo difieren en la semilla aleatoria de inicialización (1974, 2012, 2015 y 2026). Esto permite aislar la varianza asociada a la semilla frente a la derivada de la arquitectura o los datos, algo poco habitual en la literatura abierta.

El modelo se distribuye con licencia MIT y 87 checkpoints intermedios accesibles como ramas del repositorio, lo que facilita estudiar trayectorias de aprendizaje, aparición de capacidades y dinámicas de sobreajuste a lo largo del entrenamiento sin necesidad de reproducir el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo Llama: GQA, RoPE, RMSNorm, SwiGLU |
| Parametros totales | 124.558.272 (124,6 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion aplicable a posteriori) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 27 capas de decoder, 576 dimensiones de embedding, 9 cabezas de attention y 3 cabezas de clave/valor (GQA con ratio 3:1).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder estándar de estilo Llama. Usa attention de consulta agrupada con 9 cabezas de query y 3 de key/value, lo que reduce el coste de memoria de la caché KV en un factor de 3 respecto a multi-head attention completa. Incorpora embeddings posicionales rotatorios, normalización RMSNorm y capas feed-forward con activación SwiGLU. Con 27 capas y 576 dimensiones de modelo, el checkpoint completo ocupa unos 249 MB en punto flotante de 32 bits o unos 125 MB en 16 bits.

El entrenamiento procesó 20.000 millones de tokens en 76.293 pasos de 262.144 tokens cada uno. El dataset mezcló FineWeb y FineWeb-Edu en proporciones iguales (ambos bajo licencia ODC-By 1.0), tokenizados con un BPE a nivel de byte entrenado sobre OpenWebText y compartido por toda la suite. Se usó AdamW con weight decay 0,1 y betas (0,9; 0,95), con un warmup lineal de 200 pasos hasta tasa de aprendizaje 0,0006 y decaimiento coseno posterior hasta 0,00006. No consta ninguna fase de RLHF, DPO u optimización por preferencias: es un modelo exclusivamente preentrenado.

El coste de entrenamiento registrado fue de 42,36 horas en una NVIDIA A100-SXM4-80GB, lo que supone unos 92,76 USD estimados (90,75 USD correspondientes a los pasos de entrenamiento y el resto a validación y generación). Se conservaron 87 checkpoints, desde la inicialización (rama `0`) hasta los 20.000 millones de tokens (rama `20B`, por defecto), con densidades crecientes al inicio del entrenamiento y un intervalo de 500 millones de tokens en la última fase.

## Capacidades

- Generacion de texto en ingles con ventana de 1.024 tokens.
- Capacidad limitada de razonamiento matematico basico (tablas de multiplicar, aritmetica graduada), con precision baja segun los propios benchmarks del autor.
- Completado de secuencias y continuacion de texto (90,9% de acierto en la tarea "next in a sequence" con 3 ejemplos en el prompt).
- Funciones de modelado de lenguaje: puntuacion de probabilidad, perplejidad y bits por byte (0,942 bpB en WikiText-2 zero-shot).
- Capacidad gramatical emergente: 79,6% de precision en BLiMP (67 subtests, 50 pares de frases por subtest).
- No dispone de soporte documentado de tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- No es multilingue: la model card declara exclusivamente ingles.
- No dispone de modo de razonamiento explicito, vision ni audio.
- Los checkpoints intermedios permiten analisis de trayectorias de aprendizaje, no solo inferencia final.

## Casos de uso

- Investigacion psicometrica comparativa: el modelo y sus tres hermanos de semilla permiten estudiar la sensibilidad de las respuestas a items de tests psicologicos a la varianza de inicializacion. Es el proposito declarado del autor y el uso principal.
- Estudio de emergencia de capacidades durante el pretraining: las 87 ramas permiten evaluar en que punto del entrenamiento aparecen la gramatica (BLiMP) o el sentido fisico (PIQA) sin entrenar modelos adicionales.
- Punto de partida para fine-tuning ligero: con 124,6 M de parametros y licencia MIT, sirve como base de bajo coste para tareas de clasificacion de texto, analisis de sentimiento o moderacion en ingles, con un coste de ajuste asumible en una sola GPU de consumo.
- Reproduccion de experimentos academicos: el detalle publicado de hiperparametros, mezcla de datos, tokenizador y coste permite reproducir el entrenamiento con presupuestos reducidos (inferiores a 100 USD) y validar metodologias de scaling o curricula.
- Modelo auxiliar de generacion de texto para tareas agenticas ligeras en entornos de investigacion, como generacion de prompts de prueba, reformulacion de texto o completado de plantillas, dado su bajo coste de inferencia.
- Generacion de datos sinteticos para destilacion o evaluacion interna: la ventana de 1.024 tokens es suficiente para generar pares de ejemplo cortos o continuaciones controladas.
- Banco de pruebas para tecnicas de cuantizacion: el tamano reducido permite comparar cuantizaciones (4, 8 bits) y medir degradacion de perplejidad con bajo coste de GPU.

## Benchmarks y rendimiento

Metricas del checkpoint final (rama `20B`), que segun el autor obtuvo la menor perdida de validacion:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 3,103 |
| Perplejidad de validacion | 22,270 |
| WikiText-2 (bits por byte, zero-shot, 62 articulos) | 0,942 (menor es mejor) |

Precision en tareas de evaluacion (mayor es mejor):

| Tarea | Shots | Items | Precision |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 8,3% |
| Matematicas graduadas (escritas) | 3 | 60 | 13,3% |
| Matematicas graduadas (opcion multiple) | 3 | 60 | 38,3% |
| Siguiente elemento de una secuencia | 3 | 33 | 90,9% |
| Siguiente numero primo | 3 | 21 | 19,0% |
| Gramatica (BLiMP) | 0 | 3.350 | 79,6% |
| Ultima palabra (LAMBADA) | 0 | 500 | 34,8% |
| Final de historia (HellaSwag) | 0 | 500 | 44,8% |
| Sentido fisico (PIQA) | 0 | 500 | 67,4% |
| Ciencias (ARC-Easy) | 0 | 500 | 53,4% |

Notas metodologicas: BLiMP cubre 50 pares de frases por subtest en 67 subtests; LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 items; HellaSwag se limita a ActivityNet; HellaSwag y PIQA usan precision normalizada por longitud.

El autor publica una comparativa con seis modelos abiertos (dos tamanos de GPT-2, SmolLM2 y Pythia) en WikiText-2 y nueve pruebas de precision, presentada unicamente como figura; los valores numericos concretos de esa comparacion no estan disponibles en el texto de la model card.

## Requisitos de hardware

- Inferencia en fp32: aproximadamente 500 MB de VRAM para los pesos, mas la cache KV, que con 1.024 tokens de contexto, 3 cabezas KV y 27 capas es marginal.
- Inferencia en fp16/bf16: unos 250 MB de VRAM para pesos; cabe con holgura en cualquier GPU de consumo moderna, incluidas integradas con 4 GB o menos.
- Cuantizado a 8 bits o 4 bits: el modelo queda por debajo de los 150 MB, ejecutable en CPU y en dispositivos embebidos.
- GPUs recomendadas: no requiere aceleracion de datacenter; funciona en RTX 3060, RTX 4090, Apple Silicon y CPU. El autor uso una A100-SXM4-80GB solo para entrenar el modelo completo, no para inferencia.
- Opciones de despliegue: transformers (formato nativo safetensors), text-generation-inference (etiqueta presente en el repo) y endpoints compatibles. La informacion no detalla conversiones a GGUF u otras herramientas, aunque son viables por el formato estandar.
- Latencia y throughput: no disponibles. El coste estimado de entrenamiento fue de 42,36 horas en una A100-80GB para 20.000 millones de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| seedling-124m-llama-deep-seed2026 | 124,6 M | 1.024 | Ingles | MIT | WikiText-2 0,942 bpB; BLiMP 79,6%; PIQA 67,4% |
| seedling-124m-llama-deep-seed1974 | 124,6 M | 1.024 | Ingles | MIT | No disponible en esta ficha |
| seedling-124m-llama-deep-seed2012 | 124,6 M | 1.024 | Ingles | MIT | No disponible en esta ficha |
| seedling-124m-llama-deep-seed2015 | 124,6 M | 1.024 | Ingles | MIT | No disponible en esta ficha |
| GPT-2, SmolLM2 y Pythia (varios tamanos) | No disponible | No disponible | Ingles | No disponible | Comparativa publicada solo como figura; cifras no disponibles |

Los tres modelos hermanos de la suite comparten arquitectura, datos, orden de entrenamiento y tokenizador, y difieren exclusivamente en la semilla de inicializacion. Esto los convierte en la comparativa mas directa disponible, aunque sus resultados numericos no aparecen en la informacion proporcionada. Para arquitecturas y modelos de GPT-2, SmolLM2 y Pythia la model card remite a una imagen sin valores textuales.

## Limitaciones y advertencias

- Es un modelo de 124,6 M de parametros: la precision en matematicas (8,3% en la tabla del 9, 13,3% en matematicas escritas) y en comprension lectora (34,8% en LAMBADA, 44,8% en HellaSwag) es muy baja. No es apto para tareas de razonamiento o de generacion fiable en produccion.
- Riesgo alto de alucinacion: al ser un modelo solo preentrenado, sin RLHF ni DPO, no esta alineado ni calibrado para mantener hechos ni para rechazar peticiones.
- Contexto de solo 1.024 tokens: no soporta conversaciones multi-turno largas, documentos extensos ni agentes con historial.
- Solo ingles: no debe usarse para castellano ni otros idiomas.
- Sesgos: no se documenta analisis de sesgos ni filtrado del dataset mas alla del uso de FineWeb y FineWeb-Edu; cabe esperar sesgos heredados de datos web en ingles.
- Licencia MIT, permisiva para uso comercial; los datasets subyacentes estan bajo ODC-By 1.0.
- La model card esta orientada a investigacion psicometrica; no se declara validacion para casos de uso por parte de terceros.
- El repositorio pesa 43,3 GB, por lo que descargar todas las ramas (87 checkpoints) exige espacio significativo; la rama `main` contiene solo el checkpoint final.
- El contenido del argumento de la funcion de generacion y la temperatura recomendados no se documentan en la informacion disponible.
- El nombre del autor, psychometrics-ai, no permite verificar afiliacion institucional; el valor de los benchmarks depende de la reproducibilidad de sus evaluaciones, que el autor detalla parcialmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2026
- Checkpoint para continuar entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2026-training
- Modelo hermano seed 1974: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep
- Modelo hermano seed 2012: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2012
- Modelo hermano seed 2015: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2015
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus OpenWebText (tokenizador): http://Skylion007.github.io/OpenWebTextCorpus
- Paper de referencia (Penedo et al., 2024, FineWeb): https://arxiv.org/abs/2406.17557
