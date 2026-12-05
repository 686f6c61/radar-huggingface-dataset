# nvidia/Nemotron-Labs-Sigma-distill-3B-nfe16

## Resumen

Nemotron-Labs-Sigma-distill-3B-nfe16 es un modelo de lenguaje de difusion continua para generacion de texto, desarrollado por NVIDIA dentro de la familia Nemotron-Labs-Sigma. Se trata de un modelo "estudiante" obtenido mediante destilacion Phased Distribution Matching Distillation (Phased DMD) a partir de un profesor de 3B de la misma arquitectura (MS-SUSReg-3B), con el objetivo de reducir drasticamente el numero de evaluaciones de la funcion de denoising necesarias para producir texto.

La innovacion principal es que genera bloques de 32 tokens en exactamente 16 evaluaciones de la funcion de denoising (NFE) mas una lectura final, es decir, 17 llamadas al denoiser por bloque. Esto lo aleja del paradigma autoregresivo clasico y lo situa en la linea de los modelos de difusion para lenguaje, donde la latencia por token puede reducirse de forma significativa frente a la decodificacion secuencial tradicional.

El modelo tiene 4.236.704.802 parametros totales segun los pesos en safetensors (la model card lo describe como "3B"), una ventana de contexto de 4.096 tokens (prompt mas generacion), soporte unicamente para ingles y una licencia propia de NVIDIA (Nemotron Open Model License) que permite uso comercial. Esta pensado para investigadores y desarrolladores que trabajan en generacion rapida con pocos pasos, estudios de decodificacion paralela y experimentacion orientada a despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (GQA, SwiGLU, RoPE) con cabeza de difusion continua (espacio de embedding de token de 16 dimensiones) y cabeza auxiliar AR preservada |
| Parametros totales | 4.236.704.802 (segun safetensors; la model card indica "3B") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (prompt + generacion) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bfloat16 para inferencia) |
| Idiomas soportados | Ingles |
| Licencia | NVIDIA Nemotron Open Model License (permite uso comercial y no comercial) |
| Formato de pesos | safetensors (repo de 8,5 GB) |
| Capas / dimension oculta | 26 capas / 3.072 dimensiones ocultas |
| NFE por bloque | 16 (+1 lectura final); bloques de 32 tokens |
| Runtime | PyTorch >= 2.4, Transformers >= 4.55, `trust_remote_code` |
| Hardware | GPU NVIDIA Ampere, Hopper, Lovelace o Blackwell; CPU no soportada |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only de estilo Ministral con 26 capas, 3.072 dimensiones ocultas, atencion con grouped-query attention (GQA), activaciones SwiGLU y rotary position embeddings. Sobre esa columna vertebral se anade una cabeza de generacion por difusion continua que opera en un espacio de embedding de token de 16 dimensiones, junto con una cabeza auxiliar de lectura autoregresiva que se conserva del modelo profesor.

El entrenamiento se basa en destilacion Phased DMD desde un profesor multiescala regularizado con SUSReg (MS-SUSReg-3B) de la misma familia. El estudiante aprende a producir un bloque de 32 tokens en exactamente 16 NFE usando el sampler nativo `fresh_x0` con self-conditioning carry. El numero de pasos queda fijado por el entrenamiento: esta variante solo esta entrenada para NFE=16 y el codigo de inferencia incluido no expone un override arbitrario de pasos, ya que otros valores evaluarian extremos de fase no entrenados. Existen variantes hermanas publicadas para NFE = 2, 4, 8 y 16 por cada tamano de modelo. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto en ingles mediante difusion continua por bloques de 32 tokens.
- Generacion rapida con pocos pasos (16 NFE por bloque) gracias a la destilacion Phased DMD.
- Razonamiento matematico con cadena de pensamiento (CoT), segun los resultados reportados en GSM8K y MATH.
- Generacion de codigo (el ejemplo de la model card usa un prompt de tipo `def fibonacci(n):`).
- Parada por cadenas de stop a nivel de bloque (se comprueban tras cada bloque completado).
- Cabeza auxiliar autoregresiva preservada del profesor.
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documentan capacidades de agente, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en decodificacion paralela: el modelo permite estudiar como se comporta la generacion por difusion con un presupuesto fijo de 16 NFE por bloque de 32 tokens, util para comparar con decodificacion especulativa y autoregresiva clasica.
- Generacion de codigo en entornos de investigacion: con prompts tipo firma de funcion y parada por cadenas como `\nclass` o `\ndef`, se puede integrar en prototipos de autocompletado o generacion de funciones en Python.
- Razonamiento matematico asistido: los resultados reportados en GSM8K (83,42 %) y MATH (61,70 %) lo hacen adecuado para experimentos de resolucion de problemas con CoT en ingles.
- Evaluacion comparativa de familias de difusion: al existir variantes NFE = 2, 4, 8 y 16, sirve para analizar el compromiso entre calidad y numero de evaluaciones del denoiser en un mismo modelo base.
- Despliegue en hardware NVIDIA de gama alta para experimentos de baja latencia: al requerir bfloat16 y GPU CUDA, encaja en servidores con Ampere, Hopper o Blackwell para pruebas de throughput por bloque.
- Benchmarking de modelos de difusion de lenguaje: la model card esta orientada explicitamente a investigadores que necesitan evaluaciones reproducibles con multiples semillas (42-51) y estadisticas verificadas.
- Estudio de cabezas auxiliares AR: la coexistencia de la cabeza de difusion y la cabeza autoregresiva permite analizar diferencias entre ambos modos de lectura.

## Benchmarks y rendimiento

Resultados reportados en la model card: precision en porcentaje, media +/- 2 errores estandar sobre 10 semillas de generacion (42-51), NFE nativo, CFG 1, temperatura de score 1 y bloques de 32 tokens.

| Benchmark | Resultado (%) |
|---|---|
| GSM8K (CoT) | 83,42 +/- 0,27 |
| MATH (Minerva) | 61,70 +/- 0,21 |
| HumanEval | no disponible (el dato aparece truncado en la informacion proporcionada) |

No se han publicado en la informacion disponible resultados de MMLU ni comparativas directas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 4.236.704.802 parametros en bfloat16 (2 bytes por parametro) se requieren aproximadamente 8,5 GB solo para pesos, mas memoria para activaciones y cache.
- GPU recomendadas: NVIDIA Ampere, Hopper, Lovelace o Blackwell (la model card las lista como compatibles). Ejemplos concretos: A100, H100, L40S, RTX 4090.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 (24 GB) y modelos con 16 GB o mas, aunque la model card no lo confirma.
- CPU: no soportada; el sampler de difusion se degrada numericamente y produce salidas inutilizables.
- Opciones de despliegue: PyTorch >= 2.4 con Transformers >= 4.55 y `trust_remote_code`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste por bloque es fijo en 17 llamadas al denoiser (16 NFE + lectura final) para 32 tokens.
- Sistema operativo: Linux.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (difusion de lenguaje con pocos pasos) ni de sus resultados de benchmarks. La propia familia Nemotron-Labs-Sigma incluye variantes NFE = 2, 4, 8 y 16 por tamano, que serian las alternativas mas directas, pero no se aportan sus especificaciones ni metricas.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nemotron-Labs-Sigma-distill-3B-nfe16 | 4,24 B (safetensors) | 4.096 | NVIDIA Nemotron Open Model License | Objeto de esta ficha |
| Variantes NFE = 2, 4, 8 | no disponible | no disponible | no disponible | Misma familia, no documentadas aqui |
| Modelos AR de ~3B | no disponible | no disponible | no disponible | No se aportan datos comparativos |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Ventana de contexto limitada a 4.096 tokens en total (prompt mas generacion).
- El numero de pasos esta fijado en NFE=16 por entrenamiento; no se puede sobreescribir sin evaluar extremos de fase no entrenados.
- No hay parada por token EOS: la generacion solo se detiene por cadenas de stop proporcionadas por el usuario o al agotar el presupuesto de tokens.
- Inferencia en CPU no soportada: el sampler se degrada numericamente y produce salidas inutilizables.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegar.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion proporcionada.
- La licencia NVIDIA Nemotron Open Model License permite uso comercial, pero impone terminos que deben revisarse antes de un despliegue en produccion.
- El modelo esta orientado a investigacion y experimentacion; la model card recomienda pruebas iterativas especificas del caso de uso antes de integrarlo en sistemas de IA.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-distill-3B-nfe16
- Paper: https://arxiv.org/abs/2610.02665 (Large Language Continuous Diffusion Models, 2026)
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
