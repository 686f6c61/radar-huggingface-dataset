# QuanshengGu/Qwen3-0.6B-DSpark

## Resumen

Qwen3-0.6B-DSpark es un modelo borrador (*draft model*) de decodificación especulativa diseñado para acelerar la inferencia de Qwen/Qwen3-0.6B. No es un modelo generativo autónomo: se trata de un *speculator* que propone varios tokens candidatos en paralelo para que el modelo objetivo los verifique en un único forward pass, reduciendo la latencia sin alterar la distribución de salida. Lo desarrolla QuanshengGu y emplea la técnica DSpark, descrita en el paper arXiv:2607.05147, que extiende el backbone DFlash con una cabeza de sesgo logit de Markov y una cabeza de confianza que puntúa cada posición del borrador.

El modelo tiene 122.796.417 parámetros en BF16 (245,6 MB) y comparte los embeddings de tokens y la proyección de salida con Qwen3-0.6B. Su arquitectura de borrador consta de 5 capas de atención completa con GQA (hidden size 1.024, 16 cabezas de consulta y 8 de clave-valor). Propone 7 tokens por ronda de verificación, lo que en la evaluación del autor se traduce en una aceleración agregada de 2,33× sobre siete benchmarks en una H100.

Su relevancia práctica es acotada pero clara: permite desplegar Qwen3-0.6B con SGLang obteniendo mejoras de throughput en cargas concurrentes, y el mismo borrador sirve tanto para el modo *thinking* como para el modo sin razonamiento del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificación especulativa (DSpark: backbone DFlash + cabeza de sesgo logit de Markov + cabeza de confianza); 5 capas de atención completa GQA |
| Parametros totales | 122.796.417 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de hasta 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, archivo único de 245,6 MB) |

## Arquitectura y entrenamiento

El borrador sigue la propuesta DSpark: un backbone de 5 capas transformer con atención completa y GQA (16 cabezas de consulta, 8 de clave-valor, hidden size 1.024) al que se añaden dos componentes. La cabeza de sesgo logit de Markov modela dependencias entre posiciones consecutivas del borrador, y la cabeza de confianza asigna una puntuación a cada posición propuesta, lo que permite decidir cuántos tokens aceptar en la verificación. El ancho de verificación es de 1 token actual más 7 tokens borrador, y el modelo consume capas auxiliares del objetivo en los índices `[1, 7, 13, 19, 25]`. Los embeddings de tokens y la proyección de salida se comparten con Qwen3-0.6B.

El entrenamiento se realizó con SpecForge usando estados ocultos de un Qwen3-0.6B congelado servido por SGLang. Para cada una de las 500.000 prompts de Open-PerfectBlend, el modelo objetivo generó una respuesta con *thinking* activado y otra desactivado. La función de pérdida combina `0.1 × CE + 0.9 × L1 distillation + 1.0 × confidence BCE`, con ponderación exponencial por posición (γ = 4) y hasta 512 anclas por secuencia. Se entrenó con secuencias de hasta 4.096 tokens, batch efectivo de 128, learning rate pico de 6e-4, warmup del 4 % y decaimiento coseno.

## Capacidades

- Decodificación especulativa: propone 7 tokens candidatos por ronda para verificación paralela por parte de Qwen3-0.6B.
- Soporte dual de modo: el mismo borrador funciona con *thinking* activado y desactivado del modelo objetivo.
- Puntuación de confianza por posición para decidir la longitud de aceptación.
- Integración nativa con SGLang mediante `--speculative-algorithm DSPARK`.
- No genera texto de forma autónoma: requiere siempre el modelo objetivo Qwen3-0.6B.
- No soporta tool calling, agentes ni capacidades multimodales por sí mismo; hereda las del objetivo solo en la medida en que este las tenga.
- Capacidades multilingües: no disponibles como dato específico del borrador.

## Casos de uso

- Servicio de chat de alto throughput: desplegar Qwen3-0.6B con SGLang y este borrador para atender muchas peticiones concurrentes con menor latencia agregada, aprovechando la aceleración de 2,33× medida en H100 con 256 peticiones concurrentes.
- Razonamiento matemático en producción: en GSM8K y MATH500 el borrador alcanza aceleraciones de 1,76×–2,66× y 2,26×–2,42× respectivamente, útil para pipelines de resolución de problemas con verificación.
- Generación de código asistida: HumanEval y LiveCodeBench muestran aceleraciones de 2,44×/2,38× y 1,93×/2,32×, adecuado para autocompletado o revisión de código en IDE con latencia reducida.
- Modo razonamiento con *thinking*: activando `chat_template_kwargs.enable_thinking=true` se obtienen las mayores ganancias en tareas de razonamiento (GPQA Main 2,57×, GSM8K 2,66×), útil en asistentes que priorizan calidad sobre latencia.
- Evaluación de dominio financiero: FinanceQA con aceleraciones de 1,65×–1,71× permite servir consultas financieras con menor coste por token generado.
- Despliegue en infraestructura con GPUs de gama alta: al ser un borrador de 245,6 MB, el coste de memoria adicional es mínimo frente al objetivo, lo que facilita incorporarlo a clústeres existentes con H100 u otras GPUs de datacenter.

## Benchmarks y rendimiento

Resultados publicados por el autor en una NVIDIA H100 80GB con 256 peticiones concurrentes y decodificación greedy. `acc_len` es la media de tokens generados por ronda de verificación; la aceleración compara el tiempo total del benchmark con Qwen3-0.6B solo frente a con DSpark.

| Dataset | Muestras | acc_len sin thinking | Aceleración sin thinking | acc_len con thinking | Aceleración con thinking |
|---|---:|---:|---:|---:|---:|
| GSM8K | 1.319 | 5,70 | 1,76× | 5,38 | 2,66× |
| MATH500 | 500 | 5,50 | 2,26× | 4,74 | 2,42× |
| MT-Bench | 80 | 3,92 | 1,52× | 3,80 | 2,19× |
| HumanEval | 164 | 5,08 | 2,44× | 4,40 | 2,38× |
| LiveCodeBench | 400 | 4,11 | 1,93× | 4,09 | 2,32× |
| FinanceQA | 148 | 3,81 | 1,71× | 3,83 | 1,65× |
| GPQA Main | 448 | 3,27 | 1,64× | 4,39 | 2,57× |

Tiempo total agregado en los siete benchmarks: de 760,51 s a 326,47 s (aceleración de 2,33×).

## Requisitos de hardware

- VRAM para el borrador: aproximadamente 0,25 GB en BF16, adicional a la memoria del modelo objetivo Qwen3-0.6B.
- VRAM total estimada: la del objetivo Qwen3-0.6B (unos 1,2 GB en BF16) más el borrador, más las cachés KV del servidor SGLang.
- GPU recomendadas: NVIDIA H100 80GB es la plataforma de referencia de la evaluación; el tamaño reducido permite usar también A100 u otras GPUs de datacenter.
- GPU de consumo: el conjunto (objetivo de 0,6B más borrador de 0,12B) es compatible con GPUs de consumo, aunque no se han publicado métricas específicas en ellas.
- Despliegue: SGLang con `--speculative-algorithm DSPARK` y `--speculative-dspark-block-size 7`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la aceleración medida es de 2,33× en tiempo total agregado con 256 peticiones concurrentes en H100; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de otros borradores de decodificación especulativa para Qwen3-0.6B en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-DSpark | Borrador especulativo DSpark | 122.796.417 | no disponible | no disponible | Hugging Face |
| Qwen3-0.6B (objetivo) | LLM generativo | 0,6B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros borradores EAGLE/Medusa para Qwen3 | Borrador especulativo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: sin Qwen3-0.6B no genera texto; su uso está ligado al servidor SGLang y al algoritmo DSPARK.
- La licencia no está declarada en la información disponible, lo que impide confirmar condiciones de uso comercial.
- Los idiomas soportados no están declarados; el rendimiento multilingüe no está evaluado.
- Las aceleraciones publicadas corresponden a una H100 80GB con 256 peticiones concurrentes y decodificación greedy; en otros entornos, cargas o parámetros de muestreo las ganancias pueden diferir.
- La aceptación media de tokens (`acc_len`) varía entre 3,27 y 5,70 según tarea y modo, por debajo del máximo de 7 tokens propuestos; en tareas con baja aceptación la ganancia se reduce.
- No se han publicado evaluaciones de sesgo, alucinación ni robustez específicas del borrador; al no generar texto de forma independiente, estos riesgos dependen del modelo objetivo.
- El contexto de entrenamiento es de 4.096 tokens; no se documenta el comportamiento con secuencias más largas.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuanshengGu/Qwen3-0.6B-DSpark
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper DSpark: https://arxiv.org/abs/2607.05147
- SGLang: https://github.com/sgl-project/sglang
- SpecForge: https://github.com/sgl-project/SpecForge
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
