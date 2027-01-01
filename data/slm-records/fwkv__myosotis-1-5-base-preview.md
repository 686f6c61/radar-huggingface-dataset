# SLM-Records/FWKV__Myosotis-1.5-base-Preview

## Resumen

Myosotis-1.5-base (Preview) es un modelo de lenguaje base de aproximadamente 112 millones de parametros desarrollado por SLM-Records (obra de Daniel B., alias FlameF0X) sobre la arquitectura FWKV, una variante del gating recurrente de estilo RWKV. Es el segundo lanzamiento insignia del autor y sustituye la atencion por pares por una recurrencia lineal con estado fijo, con el objetivo de ofrecer inferencia rapida y con memoria constante incluso en hardware sin CUDA.

El modelo resuelve un problema concreto de despliegue: los transformers clasicos requieren una cache KV que crece con la secuencia, mientras que FWKV mantiene un unico vector de estado actualizado mediante una decaimiento exponencial aprendido por canal. Al fijar el decaimiento minimo en 0,1, el autor afirma que la informacion pasada decae de forma exponencial pero nunca se anula, lo que da lugar a una ventana de contexto efectiva ilimitada en inferencia, aunque el entrenamiento se realizo con paquetes de 1024 tokens.

Su relevancia actual es fundamentalmente metodologica y practica: la recurrencia es independiente de los datos (LTI), de modo que puede entrenarse con un scan asociativo paralelo en PyTorch puro sin kernels CUDA personalizados, lo que facilita la portabilidad a NVIDIA, AMD, Apple Silicon y CPU. Es un modelo pequeno, en fase de vista previa, orientado a experimentacion y a entornos con recursos limitados mas que a uso de produccion de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrencia lineal con gating de estilo RWKV (FWKV): estado fijo, sin atencion por pares |
| Parametros totales | 111.726.720 (~110 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento (empaquetado); el autor declara contexto efectivo ilimitado en inferencia por el decaimiento acotado |
| Tipos de cuantizacion | No disponible (el repositorio solo publica pesos en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado con `trust_remote_code=True`) |

Especificaciones adicionales declaradas en la model card: dimension oculta `d_model` de 768, cuello de botella de embedding `d_emb` de 384, 13 capas, expansion del FFN de 4x con activacion GELU, vocabulario de 50.257 tokens con tokenizador GPT-2 y pesos de entrada/salida totalmente ligados y factorizados.

## Arquitectura y entrenamiento

El nucleo es una recurrencia lineal con compuerta de la forma S_t = S_{t-1} * W + k_t * v_t, donde W = clamp(sigma(w), 0.1) es un decaimiento aprendido y constante por canal. Al ser independiente de los datos, la recurrencia entra en la categoria LTI y puede entrenarse mediante un scan asociativo Hillis-Steele en PyTorch puro con coste O(log T), evitando el cuello de botella secuencial tipico de las RNN sin necesidad de kernels a medida. La inferencia se comporta como una RNN verdadera, con memoria constante de orden L x d_model y sin cache KV creciente.

La capa de embeddings utiliza una factorizacion de bajo rango con pesos ligados: se almacena una matriz V x d_emb y una proyeccion lineal aprendida lleva la representacion a d_model antes del primer bloque y de vuelta a d_emb para los logits finales. Segun el autor, esto ahorra unos 15 millones de parametros, y la cabeza de salida emplea la proyeccion transpuesta para permitir entropia cruzada por chunks sin materializar tensores de logits completos. El entrenamiento consta de una etapa de preentrenamiento general (la model card menciona dos etapas pero solo detalla la primera) con mezcla de datos al estilo SmolLM-Corpus: `HuggingFaceTB/smollm-corpus`, `mlfoundations/dclm-baseline-1.0`, `HuggingFaceFW/finepdfs-edu` y `FlameF0X/arXiv-AI-ML`. Se uso AdamW fusionado, precision mixta BF16 y gradient checkpointing. No se documentan fases de RLHF, DPO ni ajuste por instrucciones; el modelo es de tipo base.

## Capacidades

- Generacion de texto autorregresiva en ingles con tokenizador GPT-2.
- Codificacion de contexto en estado recurrente de tamano constante, sin crecimiento de memoria con la longitud de la secuencia.
- Inferencia portable en CPU, AMD, Intel, ARM y Apple Silicon con PyTorch estandar, sin kernels CUDA propios.
- Entrenamiento e inferencia con `transformers` mediante codigo personalizado (`trust_remote_code=True`).
- Utilizable como extractor de caracteristicas recurrentes segun la etiqueta `feature-extraction` del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta soporte multilingue: solo ingles.

## Casos de uso

- Experimentacion en arquitecturas recurrentes eficientes: el modelo sirve como referencia reproducible para investigar recurrencias lineales LTI con decaimiento acotado y scans asociativos en PyTorch puro, sin depender de CUDA.
- Inferencia en CPU y dispositivos edge: al no requerir kernels personalizados y mantener estado constante, puede ejecutarse en servidores sin GPU, notebooks gratuitas o hardware ARM para tareas de generacion de bajo volumen.
- Prototipado de asistentes de texto corto en ingles: con 50.257 tokens de vocabulario y generacion autoregresiva, es adecuado para completar frases, resumir fragmentos breves o generar borradores en entornos de pruebas.
- Servicios de streaming con memoria acotada: el estado fijo permite procesar secuencias muy largas con huella de memoria plana, lo que resulta util para pipelines que no pueden escalar la VRAM con el contexto.
- Investigacion sobre entrenamiento de RNN sin kernels a medida: su implementacion con scan Hillis-Steele facilita portar el entrenamiento a aceleradores no NVIDIA comparando resultados frente a transformers equivalentes.
- Base para fine-tuning posterior: al ser un modelo base de ~110 M con licencia Apache 2.0, puede ajustarse en dominios ingleses especificos y en entornos academicos con presupuesto computacional reducido.
- Evaluacion comparativa de eficiencia memoria/latencia: como punto de partida para medir throughput en CPU frente a modelos con cache KV de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card incluye una grafica comparativa (`eval-chart.svg`) entre Myosotis-1.5 y Myosotis-1 y menciona que los resultados "no son los mejores" por el coste del entrenamiento, pero no detalla metricas ni valores concretos.

Los datos de velocidad (tokens por segundo en CPU y GPU) aparecen como marcadores sin rellenar (`[...]`) en la model card, por lo que no estan disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: con 111,7 millones de parametros en BF16, los pesos ocupan aproximadamente 0,22 GB; en FP32 unos 0,45 GB. El estado recurrente es constante y anade una cantidad minima, por debajo de 0,1 GB con 1024 tokens.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor enfatiza especialmente el rendimiento en CPU.
- GPU de consumo: cabe con holgura en tarjetas como RTX 4090, RTX 3060 o incluso GPU integradas con mas de 1 GB de memoria compartida, y en Apple Silicon.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (ejemplo oficial en la model card). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles; los valores que la model card deberia reportar estan sin rellenar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Myosotis-1.5-base (Preview) | ~110 M | 1024 en entrenamiento; contexto efectivo ilimitado declarado en inferencia | Recorrencia lineal FWKV (estilo RWKV), sin atencion | Apache 2.0 | Repositorio Hugging Face propio |
| Myosotis-1 | No disponible | No disponible | FWKV (version anterior del mismo autor) | Apache 2.0 | Primer lanzamiento del autor; datos no detallados |
| RWKV (familia) | No disponible en la informacion | No disponible | Gating recurrente estilo RWKV, con token-shift y kernels CUDA | No disponible | No disponible |
| Mamba (familia) | No disponible en la informacion | No disponible | SSM selectivo, con gating dependiente de datos | No disponible | No disponible |

La model card cita explicitamente a RWKV y Mamba como referentes: frente a Mamba o RWKV-v5, el autor reconoce que FWKV sacrifica selectividad y sesgo inductivo local (no incluye token-shift) a cambio de portabilidad sin kernels. No se proporcionan cifras de rendimiento que permitan comparar con esos modelos.

## Limitaciones y advertencias

- Decaimiento no selectivo: al ser independiente de los datos, la arquitectura es menos expresiva que Mamba o RWKV-v5, segun el propio autor.
- Sin token-shift: carece del sesgo inductivo local fuerte de RWKV completo.
- Alucinacion factologica: la model card advierte que, con unos 100 M de parametros, la recuperacion de hechos es limitada.
- Capacidad de conocimiento reducida frente a modelos de escala mil millones de parametros.
- Solo ingles: el repositorio declara unicamente el idioma en; no hay evidencia de multilingue.
- Contexto de entrenamiento de 1024 tokens: aunque la inferencia mantiene estado constante, no se documenta calidad ni comportamiento mas alla de esa longitud.
- Fase de vista previa: el nombre indica Preview, sin benchmarks publicados y con metadatos de uso escasos (0 descargas y 0 likes en el momento de la ficha).
- Requiere codigo personalizado: `trust_remote_code=True` obliga a auditar el repositorio antes de ejecutarlo en produccion.
- No se incluye ROSA: el autor aclara que este es el modelo recurrente base y no el trabajo de investigacion FWKV-ROSA.
- Licencia Apache 2.0: permite uso comercial sin restricciones especificas documentadas, pero conviene revisar el aviso de licencia del propio repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/FWKV__Myosotis-1.5-base-Preview
- Paper citado (arXiv): https://arxiv.org/pdf/2305.13048
- Linea de base RWKV-4 (arXiv:2305.13048): https://arxiv.org/abs/2305.13048
- Dataset `HuggingFaceTB/smollm-corpus`: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset `mlfoundations/dclm-baseline-1.0`: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset `HuggingFaceFW/finepdfs-edu`: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset `FlameF0X/arXiv-AI-ML`: https://huggingface.co/datasets/FlameF0X/arXiv-AI-ML
