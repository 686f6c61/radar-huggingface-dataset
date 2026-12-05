# nvidia/Nemotron-Labs-Sigma-distill-3B-nfe2

## Resumen

Nemotron-Labs-Sigma-distill-3B-nfe2 es un modelo de lenguaje de difusion continua desarrollado por NVIDIA a traves de Nemotron Labs. Se trata de un modelo "estudiante" destilado mediante Phased Distribution Matching Distillation (Phased DMD) a partir de un profesor de 3B de la misma familia arquitectonica (MS-SUSReg-3B), con el objetivo de generar texto en muy pocos pasos de denoising. Concretamente, este checkpoint genera bloques de 32 tokens en exactamente 2 evaluaciones de la funcion de denoising (NFE), mas una lectura final, lo que lo convierte en una alternativa de baja latencia frente a los transformers autorregresivos convencionales.

La arquitectura subyacente es un transformer decoder-only de estilo Ministral con grouped-query attention, SwiGLU y rotary position embeddings (26 capas, 3.072 dimensiones ocultas), al que se anade una cabeza de generacion por difusion continua sobre un espacio de embeddings de tokens de 16 dimensiones, ademas de una cabeza auxiliar autorregresiva preservada. El modelo cuenta con aproximadamente 4.240 millones de parametros almacenados en safetensors (etiquetado comercialmente como 3B) y un contexto maximo de 4.096 tokens.

Es relevante ahora porque explora una via distinta a la decodificacion autorregresiva token a token: la generacion por bloques con un numero fijo y minimo de pasos, lo que abre lineas de investigacion en decodificacion especulativa, decodificacion paralela y despliegue de baja latencia. El modelo esta pensado para investigadores y desarrolladores, se distribuye bajo la NVIDIA Nemotron Open Model License y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (GQA, SwiGLU, RoPE; 26 capas, 3.072 ocultas) con cabeza de difusion continua (espacio de embedding de tokens de 16 dimensiones) y cabeza AR auxiliar |
| Parametros totales | 4.236.704.802 (etiquetado como 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (prompt + generacion) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bfloat16) |
| Idiomas soportados | Ingles |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | Safetensors (libreria transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion de consultas agrupadas (GQA), activacion SwiGLU y embeddings posicionales rotatorios, de 26 capas y 3.072 dimensiones ocultas. Sobre esa columna vertebral se anade una cabeza de generacion por difusion continua que opera en un espacio de embedding de tokens de 16 dimensiones, y se conserva una cabeza auxiliar autorregresiva (AR). La generacion se realiza por bloques de 32 tokens mediante el sampler nativo `fresh_x0` con self-conditioning carry, y cada bloque cuesta exactamente NFE+1 = 3 llamadas al denoiser.

El entrenamiento se basa en Phased Distribution Matching Distillation (Phased DMD) aplicado sobre un profesor de 3B de la misma familia, regularizado con SUSReg multiescala (MS-SUSReg-3B). El numero de pasos de denoising queda fijado por el entrenamiento: esta variante solo esta entrenada para NFE=2, y el codigo de inferencia incluido no expone una sobrescritura arbitraria de pasos porque otros valores evaluarian extremos de fase no entrenados. Existen variantes hermanas publicadas para NFE = 2, 4, 8 y 16 por cada tamano de modelo. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto en ingles mediante difusion continua por bloques de 32 tokens.
- Generacion en muy pocos pasos: exactamente 2 NFE por bloque mas una lectura final (3 llamadas al denoiser por bloque).
- Razonamiento matematico con cadena de pensamiento (evaluado en GSM8K y MATH).
- Generacion de codigo (evaluado en HumanEval).
- Parada a nivel de bloque mediante cadenas de stop proporcionadas por el llamador (no hay parada por token EOS).
- Cabeza autorregresiva auxiliar preservada del modelo base.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en decodificacion paralela y especulativa: el modelo permite estudiar como se comporta la generacion por bloques con un presupuesto fijo de NFE, comparandolo con la decodificacion autorregresiva clasica en terminos de latencia y calidad.
- Generacion de codigo de baja latencia en entornos controlados: con prompts de estilo few-shot y cadenas de parada por bloque (`\nclass`, `\ndef`), puede integrarse en prototipos de autocompletado donde prima el tiempo de respuesta sobre la flexibilidad.
- Experimentos de razonamiento matematico: su rendimiento en GSM8K (74,42 %) y MATH (49,71 %) lo hace util para comparar estrategias de prompting CoT en modelos de difusion frente a AR.
- Evaluacion comparativa de familias de modelos: al existir variantes NFE = 2, 4, 8 y 16, sirve para trazar curvas de calidad frente a coste computacional en un mismo tamano.
- Despliegue en hardware NVIDIA de gama alta para pruebas de latencia: pensado para GPUs Ampere, Hopper, Lovelace y Blackwell en bfloat16, permite medir throughput de generacion por bloques en pipelines propios.
- Reproduccion de resultados academicos: util para replicar los numeros del paper arXiv:2610.02665 y validar la estadistica multi-semilla publicada por el autor.

## Benchmarks y rendimiento

Resultados en porcentaje, media +/- 2 errores estandar sobre 10 semillas de generacion (42-51), a NFE nativo, CFG 1, temperatura de score 1 y bloques de 32 tokens.

| Benchmark | Resultado (%) |
|---|---|
| GSM8K (CoT) | 74,42 +/- 0,46 |
| MATH (Minerva) | 49,71 +/- 0,30 |
| HumanEval | No disponible (truncado en la informacion proporcionada) |

No se han publicado en la informacion disponible resultados de MMLU ni comparaciones directas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,5 GB solo para pesos, mas memoria para activaciones y cache; se recomienda al menos 16 GB para margen operativo.
- GPU recomendadas: NVIDIA Ampere (A100, A10), Hopper (H100), Lovelace (RTX 4090, L40S) y Blackwell. La model card declara compatibilidad con estas microarquitecturas.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bfloat16 (por ejemplo RTX 4090, RTX 4080 Super). No se documentan cuantizaciones oficiales.
- Inferencia en CPU no soportada: el sampler de difusion se degrada numericamente y produce salidas inutilizables.
- Despliegue: PyTorch >= 2.4 con Hugging Face Transformers >= 4.55, cargando el codigo de inferencia del repositorio mediante `trust_remote_code`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; por diseno, cada bloque de 32 tokens requiere 3 llamadas al denoiser, lo que fija el coste por bloque independientemente de la longitud generada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Sigma-distill-3B-nfe2 | 4.236 M (etiquetado 3B) | 4.096 | Difusion continua, NFE=2 | NVIDIA Nemotron Open Model License | Hugging Face |
| Nemotron-Labs-Sigma-3B (base) | 3B | No disponible | Difusion continua (base) | NVIDIA Nemotron Open Model License | Hugging Face |
| Variantes NFE = 4, 8, 16 de la misma familia | 3B | No disponible | Difusion continua, mas pasos | NVIDIA Nemotron Open Model License | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos autorregresivos de tamano similar (por ejemplo, familias Ministral o Llama de 3B), por lo que no se incluyen datos de rendimiento cruzado.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta multilinguismo.
- Contexto maximo de 4.096 tokens, inferior al de muchos modelos actuales.
- El numero de pasos de denoising esta fijado por entrenamiento (NFE=2); no se puede sobrescribir sin evaluar extremos de fase no entrenados.
- No hay parada por token EOS: la generacion se detiene por cadenas de stop comprobadas tras cada bloque o por presupuesto de tokens.
- Inferencia en CPU no soportada; el sampler se degrada numericamente.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido facticamente incorrecto.
- Sesgos conocidos: no documentados en la model card.
- Licencia NVIDIA Nemotron Open Model License: permite uso comercial y no comercial segun la model card, pero conviene revisar los terminos completos del acuerdo antes de desplegar en produccion.
- Requiere `trust_remote_code`, lo que implica ejecutar codigo del repositorio; auditar antes de usar en entornos sensibles.
- Pensado para investigacion y experimentacion; la propia model card recomienda pruebas adicionales especificas del caso de uso antes de desplegar en sistemas de IA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-distill-3B-nfe2
- Paper: https://arxiv.org/abs/2610.02665
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Web de NVIDIA: https://www.nvidia.com/
