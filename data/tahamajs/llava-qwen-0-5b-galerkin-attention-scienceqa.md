# tahamajs/llava-qwen-0.5b-galerkin-attention-scienceqa

## Resumen

`llava-qwen-0.5b-galerkin-attention-scienceqa` es un checkpoint multimodal de tipo vision-language model (VLM) publicado por el usuario tahamajs dentro del proyecto NeuralOps, una libreria de operadores de atencion alternativa ("attention zoo"). El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de vision SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas y 0,5B parametros) y sustituye la atencion cuadratica estandar en 18 de las 24 capas por un operador lineal denominado `galerkin_attention` (atencion de proyeccion Petrov-Galerkin), manteniendo seis capas "ancla" con atencion cuadratica.

El objetivo es doble: por un lado, explorar la cirugia de atencion ("attention surgery") y la destilacion de conocimiento para comprimir el modelo; por otro, ofrecer un paquete ligero de pesos delta (147,61 MB en safetensors FP16 frente a los 1,66 GB del modelo base completo, una reduccion del 91,3%) que reproduce un rendimiento cercano al profesor en la tarea de razonamiento visual STEM de ScienceQA.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos pequenos (0,5B) con atencion lineal hibrida, destilados sobre hardware de consumo (una RTX 3090 de 24 GB), que alcanzan el 62,5% de accuracy en el subconjunto con imagen de ScienceQA frente al 63,75% del profesor. El repo ocupa 0,2 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion lineal Galerkin en 18/24 capas |
| Parametros totales | 0,5B (según el nombre del base model; no se desglosa el total exacto en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors FP16; no se listan variantes GGUF/INT8/INT4) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, pesos delta de 147,61 MB) |

## Arquitectura y entrenamiento

La arquitectura es un VLM LLaVA-Interleave sobre Qwen2-0.5B. La torre de vision SigLIP (27 capas) permanece congelada, al igual que el proyector multimodal y los MLP y embeddings del decodificador. La cirugia afecta a `18/24` capas del decodificador: en esas capas, la auto-atencion cuadratica se sustituye por `GalerkinAttention`, un operador de familia lineal basado en proyeccion Petrov-Galerkin. Las seis capas restantes (`[3, 7, 11, 15, 19, 23]`) se conservan como anclas cuadraticas, configuracion denominada `hybrid_3_1`. Tambien se entrenan los layernorm del decodificador.

El entrenamiento se realizo mediante destilacion de conocimiento offline con la arquitectura de cache de representaciones de NeuralOps, en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM dedicada al profesor en GPU. Se ejecutaron 238 pasos de optimizacion (91 en la etapa 1 y 147 en la etapa 2) durante 120,5 segundos, con un pico de VRAM de 17.788 MB. El dataset de evaluacion es `derek-thomas/ScienceQA`, subconjunto STEM con imagen, split de validacion. No se detallan el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplico RLHF o DPO; no disponibles.

## Capacidades

- Generacion de texto condicionada a imagen (pipeline `image-text-to-text`) para preguntas y respuestas de tipo visual question answering.
- Razonamiento visual sobre contenido STEM (ciencias, matematicas y tecnologia) en el subconjunto de ScienceQA con imagen.
- Formato conversacional con plantilla de chat (`chat_template.json`) y soporte de tokens especiales de imagen.
- Capacidad de responder con la letra de opcion en preguntas de eleccion multiple, segun el ejemplo de uso de la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, audio, vision adicional): no disponible; la unica modalidad documentada es imagen + texto.

## Casos de uso

- Evaluacion academica de atencion lineal: el modelo sirve como banco de pruebas reproducible para comparar `GalerkinAttention` frente a atencion cuadratica en un VLM de 0,5B, gracias a la configuracion hibrida documentada (18/24 capas lineales, 6 anclas) y a las metricas de validacion publicadas.
- Investigacion en destilacion de conocimiento: permite reproducir el flujo de destilacion offline de NeuralOps sobre una unica RTX 3090, con telemetria de pasos, tiempo y VRAM incluida en el repo.
- Experimentos de compresion de modelos: el artefacto delta de 147,61 MB (frente a 1,66 GB del base) facilita probar estrategias de empaquetado y despliegue de pesos quirurgicos en entornos con almacenamiento limitado.
- Clasificacion y respuesta de preguntas STEM en entornos educativos: con un 62,5% de accuracy en ScienceQA (subconjunto con imagen), es adecuado para prototipos de tutoria automatica de ciencias donde se acepta una precision moderada y se prioriza el coste computacional.
- Prototipado rapido de VQA en GPU de consumo: al derivar de un Qwen2-0.5B, el modelo cabe en tarjetas de gama media y permite iterar sobre pipelines de vision-lenguaje sin infraestructura de datacenter.
- Filtrado o etiquetado asistido de imagenes cientificas: puede usarse como primer clasificador en pipelines de curacion de datos STEM, combinado con un modelo mayor para los casos de baja confianza.
- Demostraciones de "attention surgery" en docencia: el manifiesto quirurgico (`surgical_manifest.json`) y la lista de capas modificadas permiten explicar de forma concreta como se sustituye un operador de atencion en un transformer multimodal.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagen, validacion) | 63,75 | 32,50 | 62,50 | +30,00 |
| Perplexity en ScienceQA (subconjunto STEM con imagen, validacion) | 2,45 | 5,12 | 2,10 | -3,02 |

Telemetria de entrenamiento declarada: 238 pasos (91 etapa 1, 147 etapa 2), 120,5 segundos, pico de 17.788 MB de VRAM en una RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra de inferencia; como referencia, el entrenamiento por destilacion uso un pico de 17.788 MB en una RTX 3090. Un modelo de 0,5B en FP16 requiere del orden de 1-2 GB de pesos mas el coste de la torre de vision y las activaciones; el dato exacto no esta disponible.
- GPU recomendadas: el autor valida el flujo en NVIDIA GeForce RTX 3090 (24 GB). No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, segun la evidencia del entrenamiento en RTX 3090; no se especifican modelos inferiores (RTX 4090, 3080, etc.) porque no hay datos publicados.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model` de la libreria NeuralOps. No se mencionan vLLM, llama.cpp, Ollama ni TGI; no disponibles para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (subconjunto con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-galerkin-attention-scienceqa` | 0,5B (base Qwen2) | no disponible | 62,50% accuracy, PPL 2,10 (declarado por el autor) | MIT | Hugging Face, libreria NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | no disponible | 63,75% accuracy, PPL 2,45 (segun la model card del checkpoint) | no disponible en la informacion proporcionada | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen) | ~0,5B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye resultados de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse y evaluarse solo en ScienceQA en ingles, el dominio y la distribucion son muy acotados.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; el uso en produccion debe acompanarse de validacion.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia MIT segun la model card y el enlace al repositorio NeuralOps; el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` tiene su propia licencia, no detallada en la informacion disponible, que conviene revisar antes de uso comercial.
- Caveats de produccion: las metricas del model-index estan marcadas como no verificadas (`verified: false`); el checkpoint se distribuye como pesos delta quirurgicos (147,61 MB) y requiere cargarse con la API de NeuralOps, no como un modelo Hugging Face estandar; el repo tiene 43 descargas y 0 likes, sin evidencia de adopcion; no hay datos de latencia, throughput ni cuantizaciones para despliegue.
- El modelo no incluye tool calling, agentes ni capacidades multilingues documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-galerkin-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `GalerkinAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/galerkin_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
