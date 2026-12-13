# prithivMLmods/SWE-at-Scale-SFT-GGUF

## Resumen

SWE-at-Scale-SFT-GGUF es la versión cuantizada en formato GGUF del modelo SWE-at-Scale-SFT, un agente de codigo especializado en ingenieria de software desarrollado por el equipo SWE-at-Scale y publicado en diciembre de 2026. Se trata de un ajuste fino supervisado (SFT) completo sobre Qwen3.5-9B, manteniendo congelados el codificador de vision y el alineador, entrenado sobre 2.720 trayectorias multiturno de reparacion de software extraidas de 69 repositorios. El resultado es un modelo de aproximadamente 8.950 millones de parametros orientado a tareas de resolucion automatica de incidencias (issue resolution) y parcheo de codigo.

La relevancia del modelo radica en su mejora medida sobre benchmarks de referencia: eleva SWE-bench Verified Pass@1 del 43,2% al 57,0% y SWE-bench Pro V2 del 47,98% al 55,45% respecto al modelo base, operando con llamadas nativas paralelas a la herramienta Bash a traves de mini-swe-agent. Esta distribucion GGUF de prithivMLmods facilita el despliegue en entornos con llama.cpp y llama-cli, con un abanico amplio de cuantizaciones desde 2 hasta 16 bits.

El modelo conserva la ventana de contexto de 262.144 tokens empleada durante el entrenamiento y esta orientado exclusivamente al idioma ingles. Su licencia figura como "other", sin una etiqueta de licencia explicita en la model card del repositorio original, lo que exige verificacion antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-9B, con codificador de vision y alineador congelados) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | BF16, IQ2_M, IQ2_S, IQ2_XS, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ4_NL, IQ4_XS, Q2_K, Q2_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_M (y superiores en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (sin etiqueta de licencia explicita en la model card del repositorio) |
| Formato de pesos | GGUF (repo de cuantizaciones); checkpoint original en Safetensors BF16 de 6 shards (~18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con codificador de vision y alineador. El ajuste fino se realizo mediante SFT completo de los pesos del modelo de lenguaje, manteniendo congelados el codificador de vision y el alineador. El entrenamiento se ejecuto en BF16 durante tres epocas (129 pasos, batch global de 64) con una longitud de contexto de 262.144 tokens, empleando ms-swift 4.4.2 con FSDP2, kernels de Liger y la plantilla de chat qwen3_5 con preservacion del modo de razonamiento (perdida con ignore_empty_think, es decir, ignorando los turnos de pensamiento vacios).

Los datos de entrenamiento proceden del dataset SWE-at-Scale/SWE-at-Scale-Trajectories, compuesto por 2.720 trayectorias multiturno de reparacion de software recogidas de 69 repositorios. El checkpoint por defecto es el de la epoca 3 (checkpoint-129); el repositorio archiva ademas las revisiones checkpoint-86 y checkpoint-43 junto con los artefactos completos de evaluacion. No se emplea decodificacion especulativa MTP (se indica explicitamente "No"). La innovacion principal es el ajuste sobre trayectorias reales de agente con llamadas a herramientas, que traslada al modelo la capacidad de operar de forma autonoma en tareas de reparacion de codigo.

## Capacidades

- Generacion de codigo y reparacion de software: resolucion de incidencias reales sobre repositorios, generacion de parches y edicion de multiples ficheros.
- Razonamiento multiturno con preservacion del modo de pensamiento (etiquetas think) durante el entrenamiento.
- Uso de herramientas (tool calling): llamadas nativas y paralelas a la herramienta Bash, integrable en el bucle de mini-swe-agent.
- Comportamiento de agente: razonamiento multi-paso orientado a la resolucion de tareas de ingenieria.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal, aunque el entrenamiento se centra en texto y codigo.
- Capacidades multilingues limitadas al ingles.
- Soporte de conversacion multiturno con contexto largo de hasta 262.144 tokens.

## Casos de uso

- Resolucion automatica de incidencias en repositorios: el modelo puede recibir una issue y el arbol del repositorio, ejecutar comandos Bash mediante tool calling y generar un parche verificable, apoyandose en su entrenamiento sobre trayectorias reales de reparacion.
- Integracion en pipelines de CI/CD: como agente de parcheo que propone correcciones ante fallos de tests, con validacion posterior en el propio pipeline.
- Asistente de mantenimiento de codigo legacy: analisis de repositorios de gran tamano gracias a la ventana de 262.144 tokens, permitiendo razonar sobre multiples ficheros en una sola pasada.
- Automatizacion de tareas de refactorizacion: ejecucion de cambios multi-fichero guiados por instrucciones en lenguaje natural y verificacion mediante comandos de shell.
- Agente de soporte a desarrolladores: conversaciones multiturno con contexto largo para depurar errores complejos y proponer soluciones paso a paso.
- Evaluacion y benchmarking interno: despliegue local con llama.cpp o vLLM para reproducir metricas de SWE-bench en entornos controlados.
- Entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (3,4-4,5 GB) permiten ejecutar el agente en maquinas con poca VRAM o RAM, a costa de cierta perdida de calidad.

## Benchmarks y rendimiento

| Benchmark | Instancias | Modelo base (Qwen3.5-9B) | SWE-at-Scale-SFT | Mejora |
|---|---|---|---|---|
| SWE-bench Verified (Pass@1) | 500 | 43,2% (216/500) | 57,0% (285/500) | +69 instancias |
| SWE-bench Pro V2 (Pass@1) | 642 (Python, Go, JavaScript, TypeScript) | 47,98% (308/642) | 55,45% (356/642) | +48 instancias |

Las evaluaciones se realizaron con mini-swe-agent y llamadas nativas paralelas a la herramienta Bash. No se han publicado en la informacion disponible resultados adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: BF16 ~17,9 GB; Q4_K_M ~5,68 GB; IQ4_XS ~5,26 GB; IQ3_M ~4,47 GB; IQ2_M ~3,7 GB.
- GPU recomendadas: A100 o H100 para BF16 y contextos largos; RTX 4090 (24 GB) para BF16 o cuantizaciones de 8 bits con margen; RTX 3090/4080 para cuantizaciones de 4-5 bits.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con cuantizaciones Q3/IQ3 o inferiores, y en 16-24 GB con Q4/IQ4 o BF16.
- Opciones de despliegue: llama.cpp, llama-cli, Ollama, vLLM, SGLang, Transformers y Docker Model Runner.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Formato |
|---|---|---|---|---|---|
| SWE-at-Scale-SFT | ~8,95 B | 262.144 | 57,0% | other | GGUF, Safetensors |
| Qwen3.5-9B (base) | ~9 B | 262.144 | 43,2% | no disponible | Safetensors |
| Alternativas de agente de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria para completar la comparativa.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta garantizado.
- Licencia "other" sin etiqueta explicita: es necesario verificar las condiciones de uso comercial antes de desplegarlo en produccion.
- Riesgo de alucinacion en la generacion de parches: puede proponer cambios sintacticamente validos pero semanticamente incorrectos, por lo que requiere validacion mediante tests.
- El ajuste se limita a tareas de reparacion de software; su rendimiento en dominios ajenos a la ingenieria puede degradarse respecto al modelo base.
- Las cuantizaciones de 2 y 3 bits (IQ2, IQ3, Q2_K) presentan perdida de calidad notable; para produccion se recomienda Q4_K_M o IQ4_XS.
- No emplea decodificacion especulativa MTP, lo que puede limitar el throughput frente a alternativas optimizadas.
- El repositorio GGUF no incluye resultados de benchmarks propios de las cuantizaciones; las metricas citadas corresponden al checkpoint BF16 original.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/prithivMLmods/SWE-at-Scale-SFT-GGUF
- Modelo base: https://huggingface.co/SWE-at-Scale/SWE-at-Scale-SFT
- Dataset de trayectorias: https://huggingface.co/datasets/SWE-at-Scale/SWE-at-Scale-Trajectories
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
