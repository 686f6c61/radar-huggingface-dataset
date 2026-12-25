# trymirai/Muse-Glimmer-1.5-30B-S

## Resumen

Muse-Glimmer-1.5-30B-S es una cuantizacion de baja precision del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por trymirai (Mirai Labs) bajo el nombre de Mirai Small 2.0. El objetivo es reducir el peso del modelo hasta unos 8,71 GB de pesos del modelo de lenguaje (10,70 GB en total, incluyendo el encoder de vision Glimmer 1.5 Vision-L) manteniendo una divergencia KL baja frente a la version BF16. El checkpoint esta pensado para inferencia local eficiente en Apple silicon mediante la herramienta CLI `mirai` y la libreria `uzu`.

Se trata de una cuantizacion post-entrenamiento seguida de destilacion con conciencia de cuantizacion (quantization-aware distillation). Segun la model card, el resultado consigue 0.0696 KL y un 91,8 % de acuerdo top-1 frente al BF16 en la evaluacion por defecto romakl de 20 conversaciones, y practicamente iguala al original en evaluaciones de agentes (88 % en Terminal-Bench 2.1 y 98 % en DABstep). Su relevancia actual reside en que permite ejecutar un modelo de la clase 30B con pesos de 2 a 4 bits en hardware de consumo, algo historicamente reservado a GPUs de centro de datos.

El modelo base pertenece a Meta y el repo declara licencia Apache 2.0 heredada del original. El identificador del repo y el nombre del checkpoint (30B) hacen referencia al modelo original, mientras que los metadatos del Hub reportan 4.917.118.096 parametros de pesos almacenados, coherente con un checkpoint cuantizado de ese tamano nominal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal con encoder de vision Glimmer 1.5 Vision-L; detalles en la model card del base) |
| Parametros totales | 4.917.118.096 (pesos en el Hub); nombre nominal 30B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit y 4-bit (trellis-coded QTIP-style, D4 lattice, 8-bit RTN en el encoder de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta, un modelo multimodal con un encoder de vision denominado Glimmer 1.5 Vision-L. La model card remite a la del modelo original para los detalles de arquitectura, datos de entrenamiento y evaluaciones; la informacion disponible no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion empleada, Mirai Small 2.0, utiliza cuantizacion trellis con codificacion convolucional "tail-biting" (un trellis de estilo QTIP cuyos estados inicial y final coinciden, de modo que no se gastan bits en el estado inicial). Los bits de cada grupo de capas se eligen a partir de la KL medida. Se aplican rotaciones de Hadamard aleatorias sobre bloques de 128x128 para reducir los valores atipicos de los pesos. La cabeza de salida y los embeddings de tokens mas frecuentes se almacenan como enteros de 4 bits, mientras que el resto de embeddings usan un lattice D4 de 2 bits. El encoder de vision Glimmer 1.5 Vision-L se cuantiza a 8 bits con RTN y una proyeccion de parche en BF16. El proceso completo combino cuantizacion post-entrenamiento y destilacion con conciencia de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento de multiples pasos y uso como agente: la model card reporta evaluaciones en Terminal-Bench 2.1 y DABstep.
- Entrada de imagenes a traves del encoder Glimmer 1.5 Vision-L, siempre que el runtime soporte la vision de Glimmer 1.5.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no se menciona explicitamente en la informacion disponible.
- Modo "thinking": no disponible.
- Capacidades de codigo y matematicas: no se detallan en la informacion disponible, aunque Terminal-Bench 2.1 sugiere uso en tareas de terminal/agentes.

## Casos de uso

- Inferencia local en Mac con Apple silicon: la model card documenta un flujo directo con `brew install --cask mirai` y `mirai --model trymirai/Muse-Glimmer-1.5-30B-S`, lo que permite ejecutar un modelo de la clase 30B en un portatil o Mac de sobremesa sin GPU dedicada.
- Agentes autonomos en terminal: con 88 % en Terminal-Bench 2.1 (34 tareas) frente a 87 % del BF16, es adecuado para automatizacion de tareas de linea de comandos en entornos controlados.
- Automatizacion de tareas de datos/analisis: 98 % en DABstep (38 tareas), identico al BF16, lo que lo hace util para pipelines de analisis de datos asistidos por el modelo.
- Asistentes multimodales en local con entrada de imagen: al incluir el encoder Glimmer 1.5 Vision-L, puede procesar imagenes siempre que el runtime lo soporte.
- Despliegues con restricciones de memoria: con 10,70 GB en total, es viable en maquinas con 16 GB o mas de memoria unificada, reduciendo el coste frente al BF16.
- Prototipado de aplicaciones de texto en entornos sin conectividad: al ejecutarse localmente, sirve para desarrollo offline con licencia Apache 2.0.
- Investigacion sobre cuantizacion: el checkpoint documenta KL y acuerdo top-1 frente al BF16, por lo que es util como referencia reproducible de tecnicas trellis + Hadamard.

## Benchmarks y rendimiento

| Evaluacion | Muse-Glimmer-1.5-30B-S | BF16 Muse-Glimmer-1.5-30B |
|---|---|---|
| KL (romakl, 20 conversaciones) | 0.0696 | referencia |
| Acuerdo top-1 | 91,8 % | referencia |
| Terminal-Bench 2.1 (34 tareas, 3 ejecuciones) | 88 % | 87 % |
| DABstep (38 tareas, 3 ejecuciones) | 98 % | 98 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Peso del modelo de lenguaje: 8,71 GB; total con encoder de vision: 10,70 GB (segun la model card).
- Tamano del repositorio en el Hub: 21,1 GB (incluye artefactos auxiliares).
- Disenado explicitamente para Apple silicon con macOS 27 o posterior mediante la CLI `mirai` y la libreria `uzu`.
- No se especifican GPU NVIDIA recomendadas ni opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; la model card solo documenta el runtime `uzu`/`mirai`.
- Latencia y throughput: no disponibles.
- Cabe en equipos con 16 GB o mas de memoria unificada en Apple silicon, dado el total de 10,70 GB mas el overhead del runtime.

## Comparativa con modelos similares

| Modelo | Parametros / formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-S (este) | 4,92B pesos almacenados, 2/4-bit, 10,70 GB total | no disponible | Apache 2.0 | Hugging Face, runtime `uzu` en Apple silicon |
| Muse-Glimmer-1.5-30B (BF16 base) | 30B nominal, BF16 | no disponible | Apache 2.0 | Hugging Face, meta-models |
| Otros modelos cuantizados de 30B | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos generativos; no se detalla en la informacion disponible.
- La entrada de imagenes requiere un runtime que soporte Glimmer 1.5 vision; las evaluaciones y la grafica de KL cubren solo el modelo de lenguaje.
- La cuantizacion introduce una ligera degradacion: 0.0696 KL y 91,8 % de acuerdo top-1 frente al BF16.
- No se documentan sesgos conocidos ni limitaciones de idioma en la informacion disponible.
- El uso especifico en Apple silicon con macOS 27 o superior puede limitar el despliegue en otras plataformas; no se confirma soporte para Linux o GPU NVIDIA.
- Licencia Apache 2.0, pero el enlace de licencia apunta al archivo LICENSE del modelo base de Meta; conviene verificar la compatibilidad de terminos al reutilizarlo en produccion.
- La model card remite a la del modelo base para limitaciones completas, que no se recogen en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-S
- Modelo base en Hugging Face: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Model card del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/README.md
- Licencia del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
- Repositorio de Uzu: https://github.com/trymirai/uzu#development
