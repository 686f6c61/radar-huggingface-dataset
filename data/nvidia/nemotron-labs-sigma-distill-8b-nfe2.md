# nvidia/Nemotron-Labs-Sigma-distill-8B-nfe2

## Resumen

Nemotron-Labs-Sigma-distill-8B-nfe2 es un modelo de lenguaje de difusion continua para generacion de texto, desarrollado por NVIDIA dentro de la familia Nemotron-Labs-Sigma. Se trata de un estudiante destilado mediante Phased Distribution Matching Distillation (Phased DMD) a partir de un profesor de 8B de la misma familia arquitectonica (MS-SUSReg-8B), regularizado con SUSReg multiescala. El objetivo es claro: reducir el coste de inferencia de los modelos de difusion de lenguaje a un numero fijo y minimo de evaluaciones de la funcion de denoising (NFE), en este caso exactamente 2 NFE por bloque de 32 tokens.

El modelo resuelve el problema de la latencia en la generacion con modelos de difusion de texto, que tradicionalmente requieren decenas o cientos de pasos de denoising. Aqui cada bloque de 32 tokens se genera con 2 NFE mas una lectura final, es decir, 3 llamadas al denoiser por bloque. Esto lo situa en un regimen de generacion por bloques paralelos, interesante para investigacion en decodificacion especulativa, decodificacion paralela y despliegues sensibles a latencia.

Arquitectonicamente es un transformer decoder-only de estilo Ministral con grouped-query attention, SwiGLU y rotary position embeddings (34 capas, 4.096 de dimension oculta), al que se anade una cabeza de generacion por difusion continua en un espacio de embeddings de token de 16 dimensiones y una cabeza auxiliar de lectura autoregresiva preservada. Cuenta con 9.028.915.234 parametros reales en safetensors (etiquetado comercialmente como 8B), contexto maximo de 4.096 tokens y soporte unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (GQA, SwiGLU, RoPE; 34 capas, 4.096 hidden) con cabeza de difusion continua (embedding de token de 16 dimensiones) y cabeza auxiliar AR |
| Parametros totales | 9.028.915.234 (etiquetado como 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (prompt + generacion) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bfloat16 para inferencia) |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License (license: other) |
| Formato de pesos | safetensors; requiere `trust_remote_code` (custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 34 capas y 4.096 dimensiones ocultas, con grouped-query attention, activacion SwiGLU y rotary position embeddings, siguiendo el diseno Ministral. Sobre esa columna vertebral se anade una cabeza de generacion por difusion continua que opera en un espacio de embedding de token de 16 dimensiones, y se conserva una cabeza auxiliar de lectura autoregresiva. La generacion se realiza por bloques de 32 tokens con el sampler nativo `fresh_x0` y self-conditioning carry.

El entrenamiento parte de un profesor MS-SUSReg-8B de la misma familia, regularizado con SUSReg multiescala, y aplica Phased Distribution Matching Distillation (Phased DMD) para producir el estudiante. El numero de pasos de denoising queda fijado por el entrenamiento: esta variante solo esta entrenada para NFE=2, y el codigo de inferencia incluido no expone un override arbitrario de pasos porque otros valores evaluarian puntos finales de fase no entrenados. Existen variantes hermanas publicadas para NFE = 2, 4, 8 y 16 por cada tamano de modelo. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles mediante difusion continua por bloques de 32 tokens, con 2 NFE mas una lectura final por bloque.
- Razonamiento matematico con cadena de pensamiento (evaluado en GSM8K CoT y MATH Minerva).
- Generacion de codigo (el ejemplo de la model card usa un prompt de definicion de funcion Python).
- Generacion few-shot y orientada a benchmarks: la model card indica que funciona mejor con prompting few-shot o estilo benchmark.
- Parada por cadenas de stop a nivel de bloque (se comprueban tras cada bloque completado); no hay parada por token EOS.
- Cabeza auxiliar autoregresiva preservada, ademas de la cabeza de difusion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en decodificacion paralela y especulativa: el modelo genera bloques de 32 tokens con un numero fijo y minimo de NFE, lo que lo convierte en un banco de pruebas controlado para estudiar el equilibrio entre calidad y latencia en modelos de difusion de lenguaje.
- Generacion sensible a latencia en entornos de investigacion: al fijar 3 llamadas al denoiser por bloque, el coste computacional por bloque es predecible, lo que facilita planificar presupuestos de inferencia en experimentos de despliegue.
- Generacion de codigo en pipelines de evaluacion: admite prompts de definicion de funciones y parada por cadenas como `\nclass` o `\ndef`, lo que permite integrarlo en harnesses de generacion de codigo con delimitadores explicitos.
- Razonamiento matematico con CoT en entornos de benchmark: sus resultados en GSM8K CoT y MATH Minerva lo hacen util para reproducir experimentos de razonamiento con modelos de difusion y comparar con baselines autoregresivos.
- Estudio de destilacion de modelos de difusion: al ser un estudiante Phased DMD de un profesor MS-SUSReg-8B, sirve para analizar el impacto de la destilacion few-step en la calidad por tarea y semilla.
- Experimentacion con prompting few-shot en ingles: la model card recomienda este regimen, por lo que encaja en tareas de clasificacion, extraccion o respuesta a preguntas con ejemplos en el prompt dentro de la ventana de 4.096 tokens.
- Despliegue offline en hardware propio: el modelo corre en GPU NVIDIA con PyTorch y Transformers, sin servicio alojado por NVIDIA, adecuado para laboratorios con requisitos de confidencialidad.

## Benchmarks y rendimiento

Resultados en porcentaje, media +/- 2 errores estandar sobre 10 semillas de generacion, a NFE nativo, CFG 1, temperatura de score 1 y bloques de 32 tokens. Fuente: estadisticas verificadas de diez semillas y seis tareas del handoff de release restringido del 10 de noviembre.

| Benchmark | Resultado (%) |
|---|---|
| GSM8K (CoT) | 80,17 +/- 0,55 |
| MATH (Minerva) | 55,72 (dato truncado en la informacion disponible) |

No se han publicado en la informacion disponible resultados completos de las seis tareas ni comparaciones con modelos similares.

## Requisitos de hardware

- Inferencia en bfloat16 sobre GPU NVIDIA con CUDA; la inferencia en CPU no esta soportada (el sampler de difusion se degrada numericamente y produce salida inutilizable).
- VRAM estimada: no disponible de forma explicita; con 9.028.915.234 parametros en bfloat16 (2 bytes por parametro) los pesos ocupan aproximadamente 18 GB, a lo que hay que sumar activaciones y cache, por lo que se recomienda una GPU con al menos 24 GB para margen comodo.
- GPU recomendadas: arquitecturas NVIDIA Ampere, Hopper, Blackwell y Lovelace segun la model card; encajan A100, H100 y RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas como la RTX 4090, siempre que el margen de activaciones lo permita; no se documenta cuantizacion para reducir huella.
- Opciones de despliegue: PyTorch >= 2.4 con Hugging Face Transformers >= 4.55 cargando el codigo de inferencia del repositorio mediante `trust_remote_code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste por bloque es fijo en 3 llamadas al denoiser (NFE+1) para bloques de 32 tokens.
- Sistema operativo: Linux.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (modelos de difusion de lenguaje de ~8B) ni resultados de benchmarks de alternativas. Como referencia interna de la propia familia, existen variantes hermanas de este mismo modelo para NFE = 2, 4, 8 y 16 por cada tamano, pero no se aportan sus especificaciones ni resultados.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto maximo de 4.096 tokens incluyendo prompt y generacion, lo que limita tareas de contexto largo.
- El numero de pasos de denoising esta fijado por entrenamiento en NFE=2; no se puede sobreescribir sin evaluar puntos finales de fase no entrenados.
- No hay parada por token EOS: la generacion solo se detiene por cadenas de stop proporcionadas por el llamador (comprobadas tras cada bloque) o al agotar el presupuesto de tokens.
- Inferencia en CPU no soportada; el sampler se degrada numericamente y produce salida inutilizable.
- Requiere `trust_remote_code`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegar.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia NVIDIA Nemotron Open Model License: permite uso comercial y no comercial segun la model card, pero es una licencia propia con terminos especificos que deben revisarse antes de produccion.
- La model card advierte que la integracion en sistemas de IA requiere pruebas adicionales con datos especificos del caso de uso y validacion siguiendo la metodologia V-model.
- El modelo esta pensado para investigacion y experimentacion de despliegue; NVIDIA no aloja ningun servicio.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-distill-8B-nfe2
- Paper: https://arxiv.org/abs/2610.02665 (Large Language Continuous Diffusion Models, 2026)
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Web de NVIDIA: https://www.nvidia.com/
