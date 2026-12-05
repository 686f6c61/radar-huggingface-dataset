# nvidia/Nemotron-Labs-Sigma-distill-8B-nfe8

## Resumen

Nemotron-Labs-Sigma-distill-8B-nfe8 es un modelo de lenguaje de difusión continua para texto, desarrollado por NVIDIA dentro de la familia Nemotron-Labs-Sigma. Se trata de un estudiante de 8 mil millones de parámetros destilado mediante Phased Distribution Matching Distillation (Phased DMD) a partir de un profesor de la misma arquitectura (MS-SUSReg-8B). El objetivo es acelerar la generación: el modelo produce bloques de 32 tokens con exactamente 8 evaluaciones de la función de denoising (NFE) más una lectura final, lo que reduce drásticamente el coste computacional frente a los muestreadores de difusión iterativos.

La arquitectura es un transformer decoder-only de estilo Ministral (34 capas, 4.096 de dimensión oculta, grouped-query attention, SwiGLU y RoPE) con una cabeza de generación por difusión continua sobre un espacio de embeddings de 16 dimensiones y una cabeza auxiliar autorregresiva preservada. El contexto máximo es de 4.096 tokens (prompt más generación) y el modelo solo soporta inglés. Es relevante ahora porque ofrece una alternativa de baja latencia a los LLM autorregresivos en escenarios de investigación sobre decodificación paralela y especulativa, con licencia open model de NVIDIA que permite uso comercial.

El checkpoint está fijado a NFE=8 por entrenamiento: el código de inferencia incluido no expone un override de pasos, ya que otros valores evaluarían extremos de fase no entrenados. Existen variantes hermanas publicadas para NFE = 2, 4, 8 y 16 por cada tamaño de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral con cabeza de difusion continua (16-D) y cabeza auxiliar AR; 34 capas, 4.096 hidden, GQA, SwiGLU, RoPE |
| Parametros totales | 9.028.915.234 (~8B nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (prompt + generacion) |
| Tipos de cuantizacion | No disponible (solo se documenta bfloat16) |
| Idiomas soportados | Ingles |
| Licencia | NVIDIA Nemotron Open Model License (uso comercial y no comercial) |
| Formato de pesos | safetensors (repo de 36,1 GB), carga via transformers con `trust_remote_code` |
| NFE de entrenamiento | 8 (+1 lectura final = 9 llamadas al denoiser por bloque de 32 tokens) |
| Version | v1.0 |
| Fecha de publicacion | 12/11/2026 en Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only de 34 capas y 4.096 dimensiones ocultas con grouped-query attention, SwiGLU y rotary position embeddings, siguiendo el patron Ministral. Sobre esa columna vertebral se anade una cabeza de difusion continua que opera en un espacio de embeddings de token de 16 dimensiones, junto con una cabeza auxiliar autorregresiva que se conserva del profesor. La generacion se realiza por bloques de 32 tokens mediante el muestreador nativo `fresh_x0` con self-conditioning carry.

El entrenamiento emplea Phased Distribution Matching Distillation (Phased DMD) a partir de un profesor multiescala regularizado con SUSReg (MS-SUSReg-8B), de la misma estirpe que el modelo base Nemotron-Labs-Sigma-8B. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion principal es la distillation por fases que fija el numero de pasos de denoising a 8, permitiendo generacion en pocos pasos sin el coste de un muestreador iterativo completo.

## Capacidades

- Generacion de texto en ingles mediante difusion continua por bloques de 32 tokens.
- Generacion en pocos pasos (8 NFE + 1 lectura) con latencia reducida frente a muestreadores iterativos.
- Razonamiento matematico con cadena de pensamiento (evaluado en GSM8K CoT y MATH Minerva).
- Generacion de codigo (el ejemplo de la model card muestra completado de funciones Python).
- Parada a nivel de bloque mediante cadenas de stop proporcionadas por el llamador (no hay parada por token EOS).
- Extraccion de caracteristicas (tag `feature-extraction` en el repo).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en decodificacion paralela y especulativa: el modelo genera bloques de 32 tokens con un numero fijo de llamadas al denoiser, lo que lo convierte en un banco de pruebas controlado para estudiar trade-offs entre NFE y calidad.
- Generacion de codigo de baja latencia en entornos interactivos: con NFE=8 y bloques de 32 tokens, encaja en autocompletado o asistentes de edicion donde la latencia por token es critica, siempre en ingles y con prompts de estilo few-shot.
- Razonamiento matematico asistido: sus resultados en GSM8K CoT (88,44 %) y MATH Minerva lo hacen util para prototipos de resolucion de problemas paso a paso en investigacion educativa.
- Experimentacion con destilacion de modelos de difusion: sirve como referencia para comparar Phased DMD frente a otros esquemas de destilacion en la misma familia (variantes NFE 2, 4, 8, 16).
- Evaluacion de pipelines de inferencia en GPU NVIDIA: al requerir CUDA y bfloat16, es adecuado para validar integraciones con PyTorch >= 2.4 y Transformers >= 4.55 en Ampere, Hopper, Lovelace y Blackwell.
- Generacion de texto offline en hardware propio: al no existir servicio alojado por NVIDIA, encaja en despliegues on-premise donde se controle la GPU y se requiera confidencialidad de los prompts.
- Benchmarking de modelos de difusion para texto: util como linea base en estudios comparativos frente a LLM autorregresivos de tamano similar en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card (precision en porcentaje, media +/- 2 errores estandar sobre 10 semillas de generacion, NFE nativo, CFG 1, temperatura de score 1, bloques de 32 tokens):

| Benchmark | Resultado (%) |
|---|---|
| GSM8K (CoT) | 88,44 +/- 0,22 |
| MATH (Minerva) | 64,40 (dato truncado en la informacion disponible) |

No se han publicado en la informacion disponible resultados para MMLU, HumanEval ni otros benchmarks adicionales, ni comparaciones directas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos (9.028.915.234 parametros x 2 bytes), mas overhead de activaciones y cache; se recomienda un minimo de 24 GB.
- GPU recomendadas: NVIDIA Ampere (A100, A10), Hopper (H100), Lovelace (RTX 4090, L40S) y Blackwell. La model card declara compatibilidad con estas microarquitecturas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16, con margen ajustado; no se documentan cuantizaciones alternativas.
- Inferencia en CPU no soportada: el muestreador de difusion se degrada numericamente y produce salidas inutilizables.
- Opciones de despliegue: PyTorch >= 2.4 con Transformers >= 4.55 cargando el codigo del repo via `trust_remote_code`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; por diseno, cada bloque de 32 tokens cuesta exactamente 9 llamadas al denoiser.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Sigma-distill-8B-nfe8 | ~8B (9,03B reales) | 4.096 | Difusion continua, NFE=8 | NVIDIA Nemotron Open Model | Hugging Face |
| Nemotron-Labs-Sigma-8B (base) | ~8B | No disponible | Difusion continua (modelo base) | NVIDIA Nemotron Open Model | Hugging Face |
| Variantes hermanas NFE=2/4/16 | ~8B | 4.096 | Difusion continua destilada | NVIDIA Nemotron Open Model | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con LLM autorregresivos de tamano similar (por ejemplo, modelos de 7-9B de otras familias) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Contexto limitado a 4.096 tokens en total (prompt mas generacion), inferior al de muchos LLM contemporaneos.
- El numero de pasos esta fijado a NFE=8 por entrenamiento; no se puede sobrescribir sin evaluar extremos de fase no entrenados.
- No hay parada por token EOS: la generacion termina por cadenas de stop comprobadas tras cada bloque o por agotamiento del presupuesto de tokens.
- Inferencia en CPU no soportada; requiere GPU NVIDIA con CUDA y bfloat16.
- Riesgo de alucinacion inherente a los modelos generativos; la model card no documenta evaluaciones de seguridad ni de sesgo.
- La model card recomienda pruebas especificas del caso de uso (metodologia V-model) antes de desplegar en produccion.
- La licencia NVIDIA Nemotron Open Model permite uso comercial, pero conviene revisar sus terminos completos para obligaciones de atribucion y redistribucion.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware con menos VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-distill-8B-nfe8
- Paper de referencia (arXiv:2610.02665): https://arxiv.org/abs/2610.02665
- Licencia NVIDIA Nemotron Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Sitio de NVIDIA: https://www.nvidia.com/
- Controladores NVIDIA: https://www.nvidia.com/fr-fr/drivers/
