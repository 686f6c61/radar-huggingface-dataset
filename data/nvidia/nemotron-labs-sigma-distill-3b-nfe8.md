# nvidia/Nemotron-Labs-Sigma-distill-3B-nfe8

## Resumen

Nemotron-Labs-Sigma-distill-3B-nfe8 es un modelo de lenguaje de difusion continua para generacion de texto, desarrollado por NVIDIA Labs dentro de la familia Nemotron-Labs-Sigma. Se trata de un modelo destilado mediante Phased Distribution Matching Distillation (Phased DMD) a partir de un profesor de 3B de la misma arquitectura (MS-SUSReg-3B), con el objetivo de reducir el coste de inferencia a un numero fijo y muy bajo de evaluaciones de la funcion de denoising (NFE). El resultado es un estudiante que genera bloques de 32 tokens con exactamente 8 NFE mas una lectura final.

La arquitectura subyacente es un transformer decoder-only de estilo Ministral con grouped-query attention, SwiGLU y rotary position embeddings, de 26 capas y 3.072 dimensiones ocultas, sobre el que se injerta una cabeza de generacion por difusion continua en un espacio de embeddings de token de 16 dimensiones, conservando ademas una cabeza auxiliar autorregresiva. El checkpoint declara 3B de parametros, aunque el recuento real de safetensors asciende a 4.236.704.802 parametros, y el repositorio ocupa 8,5 GB.

Su relevancia actual reside en explorar la decodificacion paralela por difusion como alternativa a la generacion autorregresiva token a token: al fijar el coste por bloque en 9 llamadas al denoiser, ofrece un perfil de latencia predecible para investigacion en decodificacion especulativa y paralela. La ventana de contexto es de 4.096 tokens (prompt mas generacion), solo soporta ingles y se distribuye bajo la licencia NVIDIA Nemotron Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (GQA, SwiGLU, RoPE; 26 capas, 3.072 ocultas) con cabeza de difusion continua (espacio de embedding de token de 16 dimensiones) y cabeza AR auxiliar |
| Parametros totales | 3B declarados por el autor; 4.236.704.802 segun safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (prompt mas tokens generados) |
| Tipos de cuantizacion | no disponible (la model card solo documenta bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License (license: other) |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only con grouped-query attention, activaciones SwiGLU y rotary position embeddings, de 26 capas y 3.072 dimensiones ocultas. Sobre esa columna vertebral se anade una cabeza de generacion por difusion continua que opera en un espacio de embedding de token de 16 dimensiones, manteniendo una cabeza autorregresiva auxiliar. La generacion se realiza en bloques de 32 tokens mediante el sampler nativo `fresh_x0` con self-conditioning carry, y el numero de pasos de denoising queda fijado por el entrenamiento: esta variante esta entrenada exclusivamente para NFE=8, y el codigo de inferencia incluido no permite sobrescribir el numero de pasos, ya que otros valores evaluarian extremos de fase no entrenados.

El entrenamiento del estudiante se llevo a cabo mediante Phased Distribution Matching Distillation (Phased DMD) a partir de un profesor de 3B regularizado con SUSReg multiescala (MS-SUSReg-3B), de la misma estirpe que el modelo base Nemotron-Labs-Sigma-3B. Existen variantes hermanas publicadas para NFE = 2, 4, 8 y 16 por cada tamano de modelo. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO. La referencia tecnica del linaje es el paper "Large Language Continuous Diffusion Models" (arXiv:2610.02665).

## Capacidades

- Generacion de texto en ingles mediante difusion continua por bloques de 32 tokens, con coste fijo de 9 llamadas al denoiser por bloque (NFE+1).
- Razonamiento matematico con cadena de pensamiento (CoT), evaluado en GSM8K y MATH.
- Generacion de codigo, evaluada en HumanEval y con ejemplos de prompt de tipo `def fibonacci(n):`.
- Generacion paralela por bloques, adecuada para estudios de decodificacion especulativa y paralela.
- Parada controlada por cadenas de stop a nivel de bloque (`stop_strings`), comprobadas tras cada bloque completado; no existe parada por token EOS.
- Capacidad de extraccion de caracteristicas declarada en los tags del repositorio (feature-extraction), ademas de text-generation y conversational.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Investigacion en decodificacion paralela: el modelo permite estudiar el compromiso entre calidad y numero de evaluaciones del denoiser gracias a su coste fijo por bloque y a la existencia de variantes NFE=2, 4, 8 y 16 para comparar.
- Estudios de decodificacion especulativa: la generacion por bloques de 32 tokens con self-conditioning carry sirve como banco de pruebas para medir solapamiento y aceptacion frente a un modelo autorregresivo de referencia.
- Evaluacion comparativa de modelos de difusion para texto: sus resultados en GSM8K (84,62 %) y MATH (61,17 %) permiten situarlo frente a modelos AR de tamano similar en tareas de razonamiento.
- Generacion de codigo en experimentos controlados: con prompts de continuacion de funciones y parada por cadenas como `\nclass` o `\ndef`, es util para medir la calidad de bloques generados en paralelo.
- Despliegue en hardware NVIDIA para experimentacion offline: al ejecutarse en local sobre GPU Ampere, Hopper, Lovelace o Blackwell en bfloat16, encaja en entornos de laboratorio sin dependencia de servicios externos.
- Pruebas de latencia en pipelines de investigacion: el perfil predecible de 9 llamadas al denoiser por bloque de 32 tokens facilita modelar tiempos de respuesta antes de integrar el modelo en prototipos.
- Experimentos de destilacion: sirve como referencia de estudiante Phased DMD para comparar tecnicas de destilacion de profesores de difusion a pocos pasos.

## Benchmarks y rendimiento

Resultados en porcentaje, media +/- 2 errores estandar sobre 10 semillas de generacion (42-51), a NFE nativo, CFG 1, temperatura de score 1 y bloques de 32 tokens, segun las estadisticas verificadas del release.

| Benchmark | Resultado (%) |
|---|---|
| GSM8K (CoT) | 84,62 +/- 0,44 |
| MATH (Minerva) | 61,17 +/- 0,22 |
| HumanEval | no disponible (truncado en la informacion proporcionada) |

No se han publicado en la informacion disponible resultados de MMLU ni comparativas directas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa aproximadamente 8,5 GB, por lo que se necesitan al menos unos 10-12 GB de VRAM contando activaciones y cache; no se documentan estimaciones oficiales para cuantizaciones.
- GPU recomendadas: arquitecturas NVIDIA Ampere, Hopper, Lovelace y Blackwell; el autor no especifica modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM en bfloat16 (por ejemplo, gamas RTX 4080/4090), aunque no hay confirmacion oficial.
- Inferencia en CPU: no soportada; el sampler de difusion se degrada numericamente en CPU y produce salidas inutilizables.
- Opciones de despliegue: PyTorch >= 2.4 con Hugging Face Transformers >= 4.55 mediante `trust_remote_code`, sobre Linux y CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste se fija en 9 llamadas al denoiser por bloque de 32 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Sigma-distill-3B-nfe8 | 3B declarados (4,24B en safetensors) | 4.096 | Difusion continua, 8 NFE | NVIDIA Nemotron Open Model License | Hugging Face |
| Nemotron-Labs-Sigma-3B (base) | 3B | no disponible | Difusion continua, mismo linaje MS-SUSReg | no disponible | Hugging Face |
| Variantes hermanas NFE=2, 4, 16 | 3B | no disponible | Difusion continua con distinto numero de pasos | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables ni de alternativas autorregresivas equivalentes con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- El numero de pasos de denoising esta fijado por entrenamiento en NFE=8; no puede modificarse sin evaluar extremos de fase no entrenados.
- No existe parada por token EOS: la generacion solo termina por cadenas de stop comprobadas por bloque o por agotar el presupuesto de tokens.
- Inferencia en CPU no soportada y salida degradada fuera de GPU NVIDIA con CUDA en bfloat16.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad ni de sesgos.
- La licencia NVIDIA Nemotron Open Model License permite uso comercial, pero impone terminos especificos que deben revisarse antes de un despliegue en produccion.
- El autor recomienda pruebas adicionales con datos propios del caso de uso siguiendo la metodologia V-model antes de integrar el modelo en sistemas de IA.
- El modelo esta orientado a investigacion en generacion de pocos pasos; no se documenta soporte de tool calling ni de flujos de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-distill-3B-nfe8
- Paper "Large Language Continuous Diffusion Models": https://arxiv.org/abs/2610.02665
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Pagina corporativa de NVIDIA: https://www.nvidia.com/
