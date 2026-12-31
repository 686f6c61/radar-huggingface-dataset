# tyzhu/Ouro-2.6B-TOFU-NPO4-seed0

## Resumen
Ouro-2.6B-TOFU-NPO4-seed0 es un checkpoint experimental de desaprendizaje automatico (*machine unlearning*) derivado de ByteDance/Ouro-2.6B, un transformer con arquitectura de bucles (*looped transformer*) de 2,67 mil millones de parametros. Lo publica tyzhu (Tongyao Zhu) como parte del estudio "Shared Weights, Uneven Forgetting: Unlearning in Looped Language Models" (arXiv:2612.49111). El modelo aplica optimizacion de preferencia negativa (NPO) durante 130 pasos unicamente en la cuarta iteracion del bucle (NPO@4), con semilla de desaprendizaje 0, sobre el conjunto forget10 del dataset TOFU de autores ficticios.

El resultado principal es que el conocimiento objetivo se elimina de forma desigual a lo largo del bucle: en el loop 4 el conocimiento residual baja a 0,032, mientras que los loops 1 y 2 conservan todavia el 44,7 % y el 23,2 % respectivamente de la ventaja original sobre el modelo retain. Es relevante como artefacto de investigacion para estudiar como se distribuye el conocimiento en modelos con pesos compartidos entre iteraciones y para evaluar metodologias de desaprendizaje que actuen sobre capas o ciclos concretos en lugar de sobre el modelo completo.

No es un modelo destinado a despliegue: el propio autor lo describe como un artefacto de investigacion para estudiar desaprendizaje. Los pesos se almacenan en FP32 y requieren codigo personalizado (`trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (Ouro) con pesos compartidos entre iteraciones |
| Parametros totales | 2.667.974.657 (2,67 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo personalizado, `custom_code`) |

Datos adicionales del repositorio: tamano de 10,7 GB, pipeline `text-generation`, libreria `transformers` (probado con `transformers==4.57.1`), modelo base `ByteDance/Ouro-2.6B`, dataset de entrenamiento `locuslab/TOFU`.

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Ouro de ByteDance, un transformer en el que un mismo conjunto de pesos se reutiliza en varias iteraciones o bucles (*loops*) sobre la secuencia de estados ocultos. Esta comparticion de pesos implica que un mismo parametro participa en el calculo de todas las iteraciones, lo que abre la cuestion de como se almacena y se elimina el conocimiento a lo largo del bucle. El checkpoint conserva el codigo personalizado de la distribucion original de Ouro y exige cargarlo con `trust_remote_code=True`.

El entrenamiento de desaprendizaje parte del modelo base ya ajustado sobre TOFU y aplica NPO (negative preference optimization) durante 130 pasos, restringido exclusivamente al loop 4, con semilla 0. No se indica en la informacion disponible el numero de tokens de preentrenamiento del modelo base, la composicion del dataset original ni si hubo fases de RLHF o DPO. El dataset utilizado para el desaprendizaje es la particion forget10 de TOFU, un benchmark de autores ficticios disenado para medir olvido y retencion. La innovacion experimental es la localizacion del desaprendizaje en una iteracion concreta: los resultados reportados muestran conocimiento residual de 0,447 en el loop 1, 0,232 en el loop 2, 0,073 en el loop 3 y 0,032 en el loop 4 (el autor considera "limpiado" un loop cuando la media entre semillas es inferior o igual a 0,10).

## Capacidades
- Generacion de texto conversacional en ingles, en el rango de tamano de 2,67 B parametros.
- Lectura de logits intermedios por loop (loops 1 a 4) mediante la funcion `readouts` del paquete `looped-unlearning`, que permite inspeccionar la prediccion en cada iteracion del transformer.
- Evaluacion de olvido y retencion de conocimiento mediante el protocolo TOFU (particiones forget y retain).
- Soporte de ajuste fino adicional y de evaluacion comparativa frente a los checkpoints hermanos (original, retain90, NPO4 en otras semillas, LoopNPO).
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de agente.
- Multilingue: solo ingles segun los metadatos del modelo.

## Casos de uso
- Investigacion en desaprendizaje de modelos: el checkpoint sirve para medir cuanto conocimiento permanece en cada loop tras un entrenamiento NPO localizado, comparando la curva de conocimiento residual (0,447 / 0,232 / 0,073 / 0,032) con los checkpoints LoopNPO y retain90 del mismo autor.
- Estudio de modelos con pesos compartidos: permite analizar si el conocimiento se concentra en iteraciones tardias del bucle y como afecta eso a las tecnicas de edicion de modelos, como el borrado selectivo de parametros o la ablacion por capa.
- Reproduccion de experimentos: con el codigo de `looped-unlearning` y la semilla 0 se puede replicar el entrenamiento de 130 pasos y verificar la varianza entre semillas (seed0, seed1, seed2 publicados).
- Evaluacion de metricas de privacidad: el modelo puede emplearse como caso de prueba en estudios sobre cumplimiento de solicitudes de borrado de datos en modelos de lenguaje, midiendo el compromiso entre olvido en el loop 4 y retencion en los loops iniciales.
- Docencia y formacion tecnica: como ejemplo practico de optimizacion de preferencia negativa aplicada a un subconjunto de las iteraciones de una red, con codigo y mediciones abiertos.
- Comparacion de artefactos de investigacion: sirve como referencia para calibrar metricas de "loop cleared" (umbral de 0,10) en trabajos posteriores que propongan tecnicas de desaprendizaje mas uniformes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la metrica de conocimiento residual por loop:

| Loop 1 | Loop 2 | Loop 3 | Loop 4 |
| ---: | ---: | ---: | ---: |
| 0,447 | 0,232 | 0,073 | 0,032 |

Esta metrica mide la fraccion de la ventaja del modelo original sobre el modelo retain que permanece en el conjunto forget; valores menores indican mayor olvido. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estandar.

## Requisitos de hardware
- VRAM estimada: los pesos estan en FP32 (2,67 B parametros x 4 bytes), lo que exige aproximadamente 10,7 GB solo para los pesos, mas memoria para el estado de KV y las activaciones. En bfloat16 (como en el ejemplo de uso del autor) el peso ronda los 5,3 GB.
- GPU recomendadas para investigacion: A100, H100 o L40S si se quiere ejecutar en bfloat16 con margen para lotes y secuencias largas.
- Compatibilidad con GPU de consumo: cabe en GPU consumer con 16 GB o mas (RTX 4090, RTX 4080, RTX 3090) si se reduce la precision a bfloat16; en FP32 completo puede quedar justo en tarjetas de 16 GB y es mas seguro usar 24 GB.
- Opciones de despliegue: no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama. El flujo que indica el autor es mediante `transformers` (version 4.57.1) con `trust_remote_code=True` y el paquete `looped-unlearning` para leer los logits por loop.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Desaprendizaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tyzhu/Ouro-2.6B-TOFU-NPO4-seed0 | 2,67 B | No disponible | NPO solo en loop 4 | Apache 2.0 | Hugging Face |
| tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0 | 2,67 B | No disponible | NPO a lo largo de los loops del bucle | Apache 2.0 | Hugging Face |
| tyzhu/Ouro-2.6B-TOFU-retain90 | 2,67 B | No disponible | Sin desaprendizaje (referencia de retencion) | Apache 2.0 | Hugging Face |
| ByteDance/Ouro-2.6B | 2,67 B | No disponible | Ninguno (modelo base) | Apache 2.0 | Hugging Face |

Los cuatro checkpoints comparten arquitectura, tamano y licencia; la diferencia esta en el protocolo de entrenamiento aplicado. El valor comparativo especifico de NPO4-seed0 frente a LoopNPO-seed0 no aparece en los datos disponibles, ya que la ficha solo publica la metrica del checkpoint NPO4.

## Limitaciones y advertencias
- Artefacto de investigacion: el autor advierte explicitamente de que no esta destinado a despliegue en produccion.
- Desaprendizaje parcial: con NPO aplicado solo en el loop 4, los loops 1, 2 y 3 conservan conocimiento del conjunto forget (0,447, 0,232 y 0,073 de conocimiento residual), por lo que el modelo no garantiza el borrado efectivo de informacion en todos sus modos de lectura.
- Dataset sintetico: TOFU describe autores ficticios, de modo que las conclusiones no se extrapolan directamente a datos reales con implicaciones de privacidad.
- Cobertura linguistica limitada al ingles; no hay datos de comportamiento en castellano ni en otros idiomas.
- Requiere `trust_remote_code=True` y versiones concretas de `transformers` (probado en 4.57.1); la carga con versiones distintas puede fallar o comportarse de forma distinta.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de robustez para este checkpoint.
- Sesgos: no disponibles; no se proporcionan analisis de sesgo ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint y la advertencia del autor desaconsejan su uso fuera de investigacion.
- Un unico modelo y una semilla por ficha: la variabilidad entre seeds debe contrastarse con los checkpoints seed1 y seed2 antes de extraer conclusiones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed0
- Paper: https://arxiv.org/abs/2612.49111
- Codigo y mediciones: https://github.com/tongyao-zhu/looped-unlearning
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Checkpoint original: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-original
- Checkpoint retain90: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-retain90
- Checkpoint NPO4-seed1: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed1
- Checkpoint NPO4-seed2: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed2
- Checkpoint LoopNPO-seed0: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0
- Checkpoint LoopNPO-seed1: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed1
- Dataset: https://huggingface.co/datasets/locuslab/TOFU
