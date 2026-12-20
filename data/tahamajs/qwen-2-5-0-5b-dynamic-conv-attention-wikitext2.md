# tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` (494M parametros, 24 capas, dimension oculta 896, 14 cabezas de consulta y 2 de clave/valor) en el que el autor, tahamajs, ha sustituido 18 de las 24 capas de atencion por un operador de convolucion causal dinamica (`DynamicConvAttention`) de su libreria NeuralOps, manteniendo 6 capas con atencion GQA original como anclas. El objetivo es estudiar si un operador subcuadratico de complejidad lineal puede reemplazar la atencion softmax en un modelo causal compacto sin perder demasiada calidad tras destilacion.

Se trata de un experimento de "attention surgery" y destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), no de un modelo listo para produccion. La relevancia radica en que documenta de forma transparente el coste de la sustitucion: la perplejidad en validacion pasa de 15,38 en el profesor a 216,40 tras la destilacion (una caida de calidad de mas de un orden de magnitud), lo que convierte al checkpoint en una referencia util para investigar hibridos atencion-convolucion y para calibrar expectativas sobre operadores subcuadraticos en modelos pequenos.

El modelo se publica bajo licencia MIT, con pesos en FP16 (1035,20 MB) mas un adaptador, y la libreria `neuralops` como dependencia de ejecucion. El repositorio ocupa 1,6 GB y acumula 174 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con sustitucion hibrida 3:1: 18/24 capas con `DynamicConvAttention` (convolucion causal depthwise dinamica) y 6/24 con atencion GQA softmax nativa |
| Parametros totales | 494M (heredados de Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la evaluacion se realizo con longitud de secuencia 512 |
| Tipos de cuantizacion | no disponible; el autor publica pesos en FP16 |
| Idiomas soportados | ingles (etiqueta `en` en la model card); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | FP16 completo (1035,20 MB) mas adaptador; serializacion determinista de pesos de NeuralOps |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 bloques decodificadores, D=896, Hq=14, Hkv=2, dh=64) y aplica una cirugia de atencion determinista con ratio `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] se sustituyen por `DynamicConvAttention` envuelto en un `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA softmax preentrenada para mantener el enrutamiento contextual global y los anclajes de recuperacion. El operador `DynamicConvAttention` calcula, por token y por cabeza, un filtro de K taps mediante `w_t = softmax(MLP(x_t))` y aplica una convolucion causal depthwise sobre las proyecciones V; las proyecciones Q y K se anulan (`None`). Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica `o_proj` sin duplicados. El adaptador gestiona RoPE con theta = 1.000.000 y el despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con cacheado offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 96 pasos) congela el backbone y entrena solo los modulos de atencion y las layer norms, con pesos maestros en FP32, AMP FP16 con `GradScaler`, AdamW (lr=2.0e-4, weight decay 0.01, clipping de gradiente 1.0) y una perdida que combina MSE por capa con un termino de similitud coseno ponderado a 0,25. La etapa 2 completa la alineacion de la representacion oculta; los detalles completos de la segunda etapa no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto causal autorregresiva en ingles, heredada de Qwen2.5-0.5B.
- Modelado de lenguaje y evaluacion de perplejidad sobre corpus de dominio general (WikiText-2).
- Soporte conversacional segun la etiqueta `pipeline_tag: text-generation` y los tags `conversational`.
- Capacidad de ejecucion con atencion subcuadratica en el 75% de las capas, con despacho CUDA/Triton/PyTorch.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; estas capacidades no estan documentadas para este checkpoint.

## Casos de uso

- Investigacion en operadores subcuadraticos: el checkpoint sirve como punto de partida reproducible para medir el impacto de sustituir atencion softmax por convolucion causal dinamica en modelos de 0,5B, comparando perplejidad antes y despues de la destilacion.
- Estudio de destilacion de representaciones ocultas: la telemetria publicada (perplejidad 356.266,72 antes de destilacion y 216,40 despues) permite validar protocolos de destilacion en dos etapas con cacheado offline de representaciones del profesor.
- Experimentos de arquitecturas hibridas: la topologia 3:1 con capas ancla GQA es un diseno reutilizable para probar ratios alternativos (2:1, 4:1) en modelos compactos.
- Benchmarking de eficiencia: al reducir el coste de atencion en 18 de 24 capas, el modelo es adecuado para medir latencia y throughput frente al Qwen2.5-0.5B original en GPUs de consumo como la RTX 3090.
- Docencia y formacion: sirve como ejemplo documentado de "attention surgery" con herencia de pesos y adaptadores, util en cursos de arquitecturas de transformers.
- Base para fine-tuning posterior: al estar bajo licencia MIT y conservar el tokenizador y las capas MLP/embeddings de Qwen2.5-0.5B, puede usarse como inicializacion para tareas de dominio especifico donde se acepte la perdida de calidad inicial.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), medidos sobre la particion de validacion de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, `batch_size=8` y `grad_accum=4` en una NVIDIA GeForce RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad zero-shot del estudiante tras la cirugia | 356.266,72 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad tras destilacion (post-KD) | 216,40 | Tras destilacion en dos etapas de representaciones ocultas |
| Delta absoluto de perplejidad | -356.050,32 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,94% | Recuperacion respecto al pico posterior a la cirugia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 para los pesos (1035,20 MB) mas el adaptador y las activaciones; el modelo cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la hardware usada para la destilacion; para inferencia bastan GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM; tambien es viable en CPU con cuantizacion, aunque no se documentan pesos cuantizados.
- Opciones de despliegue: la libreria `neuralops` es la via documentada, con despacho CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2` | 494M | no disponible (evaluado a 512) | 216,40 (post-KD) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | hasta 32.768 tokens | 15,38 | Apache 2.0 | Hugging Face, amplio ecosistema (vLLM, llama.cpp, Ollama) |
| Otros modelos de ~0,5B con atencion subcuadratica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el profesor muestra una degradacion de perplejidad de 15,38 a 216,40, es decir, el estudiante no iguala al modelo original en calidad de modelado de lenguaje. No se dispone de datos de otros hibridos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad post-destilacion (216,40) es mas de 14 veces la del profesor (15,38), por lo que la generacion de texto sera notablemente peor que la de Qwen2.5-0.5B original.
- Riesgo de alucinacion elevado: al tratarse de un modelo de 0,5B con calidad reducida, la generacion de hechos y el razonamiento son poco fiables.
- Idioma: solo se declara ingles; no hay evidencia de capacidades multilingues.
- Dependencia de libreria: requiere `neuralops` para cargar la arquitectura modificada; no es un checkpoint estandar de `transformers` y puede no funcionar con herramientas convencionales de despliegue.
- Contexto: la evaluacion se hizo a 512 tokens; el comportamiento con contextos largos no esta documentado y el operador de convolucion causal dinamica no conserva la misma capacidad de recuperacion que la atencion softmax.
- Uso en produccion: no recomendado para tareas de produccion sin validacion previa; esta pensado para investigacion y experimentacion.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B tiene licencia Apache 2.0, por lo que conviene revisar las condiciones combinadas.
- Benchmarks no verificados: los resultados de perplejidad son declarados por el autor (`verified: false`) y no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `DynamicConvAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/dynamic_conv_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
