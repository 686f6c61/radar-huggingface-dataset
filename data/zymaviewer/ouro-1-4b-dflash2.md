# zyMaViewer/Ouro-1.4B-DFlash2

## Resumen

Ouro-1.4B-DFlash2 es un modelo borrador (draft model) de decodificacion especulativa entrenado especificamente para acelerar la inferencia del modelo objetivo ByteDance/Ouro-1.4B, un transformer recurrente con bucles. Lo desarrolla zyMaViewer y se publica junto al trabajo LoopAhead, descrito en el paper "Meet the Future Halfway: Foresight-Guided Speculative Decoding for Looped Transformers". No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica despues.

Tecnicamente es una red de cinco capas con tamano oculto 2048 que comparte los embeddings de tokens y la cabeza de lenguaje del modelo objetivo, y que propone siete tokens en paralelo tras un token ancla (bloque de tamano 8). Se apoya en las caracteristicas intermedias de cinco capas del objetivo desplegado a 96 capas efectivas (4 bucles sobre 24 capas). El checkpoint ocupa 0,628 GB en BF16 Safetensors y cuenta con 314.156.288 parametros.

Su relevancia es practica: la decodificacion especulativa es una de las pocas tecnicas que reduce latencia sin degradar la calidad de salida, y este borrador esta adaptado a la estructura recurrente del objetivo, un caso poco cubierto por los borradores convencionales. El autor reporta una aceleracion media de 3,20x sobre decodificacion autorregresiva en cinco benchmarks, con una media de 4,19 tokens aceptados por paso de verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa sobre transformer recurrente (looped transformer); 5 capas, hidden size 2048, kernel de convolucion 2, group size 16, selector de candidatos con rango 256 y top-k 16 |
| Parametros totales | 314.156.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como spec propia; en evaluacion se usan limites de generacion/contexto de 1.024/2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), 0,628 GB |

## Arquitectura y entrenamiento

El borrador es una red de cinco capas que opera sobre caracteristicas extraidas de cinco capas del objetivo (salidas del decodificador en indices cero-based [1, 24, 47, 70, 93] sobre las 96 capas desplegadas del modelo recurrente). Tras un token ancla propone siete tokens en paralelo (bloque de 8) y emplea un selector de candidatos de rango 256 con top-k 16. Comparte los embeddings de tokens y la cabeza de lenguaje con ByteDance/Ouro-1.4B, lo que reduce el numero de parametros propios. La verificacion la realiza el objetivo a profundidad completa mediante SGLang, con captura de las cinco capas de caracteristicas entrenadas y CUDA Graph.

El entrenamiento parte de continuaciones generadas por el objetivo congelado sobre 20.000 prompts de entrenamiento y 256 prompts de validacion disjuntos, extraidos de Alpaca, CodeAlpaca y el split de entrenamiento de GSM8K; las respuestas originales se descartan. La generacion usa temperatura 0, semilla 1234, EOS normal y limites de 1.024/2.048 tokens. SpecForge entrena el borrador durante 16.000 actualizaciones AdamW con batch efectivo 8, learning rate 0,0006, 4% de warmup, clipping de gradiente 1,0 y 512 anclas. La funcion de perdida combina la perdida de tokens `lk_lambda`, la perdida del selector (coeficiente 1) y la ponderacion D-PACE (alpha 0,5). La validacion cada 1.000 actualizaciones selecciona el paso 15.000 por maximo `eval/simulated_acc_len`.

## Capacidades

- Generacion especulativa de tokens: propone siete tokens candidatos por bloque de ocho (un ancla mas siete propuestas) para verificacion por el objetivo.
- Aceleracion de inferencia: disenado exclusivamente para reducir la latencia de decodificacion de ByteDance/Ouro-1.4B, no para generar texto de forma autonoma.
- Integracion con SGLang: el ejemplo de servicio registra el objetivo recurrente completo y el borrador, captura las cinco capas de caracteristicas y usa verificacion nativa de SGLang con CUDA Graph.
- Aprovechamiento de caracteristicas intermedias: consume las salidas de las capas [1, 24, 47, 70, 93] del objetivo desplegado, lo que le permite anticipar la trayectoria del modelo recurrente.
- Cobertura de dominios: entrenado con datos de instrucciones generales (Alpaca), codigo (CodeAlpaca) y matematicas (GSM8K), por lo que la aceleracion se ha medido en tareas de codigo, matematicas y razonamiento.
- Idioma: solo ingles.
- Sin capacidades multimodales, de tool calling ni de agentes: no disponible.

## Casos de uso

- Servicio de inferencia de baja latencia con Ouro-1.4B: desplegar objetivo y borrador juntos en SGLang para reducir el tiempo por token en produccion; el borrador propone y el objetivo verifica, manteniendo la distribucion de salida del modelo original.
- Generacion de codigo asistida: en tareas tipo HumanEval+ y MBPP+ el autor reporta aceleraciones de 3,70x y 3,05x respectivamente, por lo que encaja en asistentes de codigo que necesitan respuestas rapidas con verificacion estricta.
- Razonamiento matematico interactivo: con 2,94x en MATH500 y 2,78x en GSM8K, es adecuado para entornos de tutoria o resolucion de problemas donde el usuario espera respuestas casi inmediatas.
- Evaluacion por lotes de razonamiento: en BBH la aceleracion es de 3,52x, util para pipelines de evaluacion o generacion masiva de trazas de razonamiento con el objetivo Ouro-1.4B.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para estudiar borradores adaptados a transformers recurrentes, con receta de entrenamiento y guia de evaluacion publicadas.
- Despliegue en GPU de consumo: el checkpoint de 0,628 GB se suma al objetivo de 1,4B, de modo que el conjunto cabe en una unica RTX 3090, la GPU usada en la evaluacion del autor, lo que facilita prototipado local.
- Reduccion de coste en infraestructura: al disminuir el numero de pasos de decodificacion (MAT medio de 4,19 tokens por verificacion), se reduce el uso de GPU por peticion en servicios con alto volumen.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy en RTX 3090, EOS normal y paradas por tarea, limites de generacion/contexto de 1.024/2.048 tokens. HumanEval+ usa 164 prompts; el resto, 128. La referencia autorregresiva usa cinco prompts en el mismo backend y GPU. MAT es el numero de tokens decodificados dividido por pasos de verificacion.

| Benchmark | Aceleracion sobre AR | MAT |
|---|---:|---:|
| HumanEval+ | 3,70x | 5,15 |
| MBPP+ | 3,05x | 4,28 |
| MATH500 | 2,94x | 3,46 |
| BBH | 3,52x | 4,54 |
| GSM8K | 2,78x | 3,52 |
| **Media** | **3,20x** | **4,19** |

No se han publicado resultados de benchmarks de calidad propios del borrador (MMLU, etc.) en la informacion disponible; por construccion, la calidad de salida es la del objetivo verificado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El borrador pesa 0,628 GB en BF16; debe sumarse el objetivo ByteDance/Ouro-1.4B (aproximadamente 2,8 GB en BF16 para 1,4B parametros) mas el coste de KV cache y de las caracteristicas intermedias capturadas.
- GPU recomendadas: RTX 3090 es la GPU usada en la evaluacion del autor; por tamano, el conjunto es viable en GPUs consumer con suficiente VRAM (no disponible la cifra exacta minima).
- Cabe en GPU consumer: si, segun la evaluacion publicada en RTX 3090.
- Opciones de despliegue: SGLang, mediante el ejemplo `examples/dflash2/serve.py` del repositorio loopahead, que registra el objetivo recurrente y el borrador y usa verificacion nativa con CUDA Graph. No se documentan otras opciones (llama.cpp, vLLM, TGI) en la informacion disponible.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo aceleraciones relativas (media 3,20x) y MAT (media 4,19).

## Comparativa con modelos similares

No se dispone de datos de otros borradores de decodificacion especulativa para Ouro-1.4B ni de comparativas publicadas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B-DFlash2 | 314 M (borrador) | no disponible (eval. 2.048) | 3,20x media sobre AR | Apache 2.0 | Hugging Face |
| Borradores EAGLE/Medusa para Ouro-1.4B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Borradores DFlash2 para otros objetivos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargarse junto a ByteDance/Ouro-1.4B y un runtime compatible (SGLang con el ejemplo de loopahead); no genera texto por si solo.
- Solo ingles: el tag de idioma es `en`; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Aceleracion dependiente de la tarea: el rango observado va de 2,78x (GSM8K) a 3,70x (HumanEval+); en dominios distintos a los de entrenamiento (Alpaca, CodeAlpaca, GSM8K) el ratio de aceptacion puede caer.
- Entrenamiento acotado: 20.000 prompts y 16.000 actualizaciones; no se documenta cobertura de conversaciones multi-turno largas ni de contextos proximos al limite.
- Sin datos de sesgos: no se han publicado analisis de sesgo; al heredar la distribucion del objetivo verificado, los sesgos del objetivo se mantienen.
- Riesgo de alucinacion: equivalente al del objetivo, ya que la verificacion preserva su distribucion; el borrador no corrige errores del objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del objetivo ByteDance/Ouro-1.4B por separado.
- Madurez: 38 descargas y 0 likes en el momento de la consulta; ecosistema de tooling limitado al ejemplo oficial de SGLang.
- Reproducibilidad: las cifras de aceleracion dependen de la GPU (RTX 3090), del backend y de los limites de generacion; no se garantizan en otro hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyMaViewer/Ouro-1.4B-DFlash2
- Modelo objetivo: https://huggingface.co/ByteDance/Ouro-1.4B
- Paper (arXiv 2611.40037): https://arxiv.org/abs/2611.40037
- Codigo LoopAhead: https://github.com/whucs21Mzy/loopahead
- Guia de entrenamiento y evaluacion DFlash2: https://github.com/whucs21Mzy/loopahead/blob/main/docs/dflash2.md
- Ejemplo de servicio SGLang: https://github.com/whucs21Mzy/loopahead/tree/main/examples/dflash2
- Blog DFlash 2 (Inco AI): https://inco.ai/blog/dflash2/
