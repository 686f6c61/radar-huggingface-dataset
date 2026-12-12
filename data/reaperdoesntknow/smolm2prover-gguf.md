# reaperdoesntknow/SMOLM2Prover-GGUF

## Resumen

SMOLM2Prover-GGUF es la version cuantizada en formato GGUF del modelo SMOLM2Prover, un ajuste fino (SFT) de SmolLM2-CoT-360M orientado a la generacion de demostraciones matematicas y razonamiento paso a paso (chain of thought). Lo desarrolla el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC: Research Division, y se distribuye con licencia Apache 2.0. El modelo resuelve el problema de disponer de un generador de pruebas y razonamiento matematico extremadamente ligero que puede ejecutarse en CPU o en GPUs de gama baja.

Tecnicamente es un transformer decoder-only con arquitectura LlamaForCausalLM, 361.821.120 parametros totales, 32 capas, dimension de embedding de 960 y atencion con GQA (15 cabezas de consulta y 5 de clave/valor). Su ventana de contexto es de 8192 tokens y esta entrenado exclusivamente en ingles. El repositorio incluye dos ficheros: una version F16 de 692 MB y una cuantizacion Q4_K_M de 258 MB (5.94 bits por peso).

Su relevancia actual radica en el tamano: con menos de 400 millones de parametros y una cuantizacion de 258 MB, es desplegable en practicamente cualquier hardware, incluyendo moviles y sistemas embebidos, manteniendo un modo de razonamiento explicito. Es un caso de estudio de la metodologia "Structure Over Scale" del autor, que prioriza la estructura del dato de entrenamiento sobre el escalado de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16 y Q4_K_M (Q4_K con fallback Q5_0, Q6_K/Q8_0 en capas criticas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo original |
| Dimension de embedding | 960 |
| Capas | 32 |
| Cabezas de atencion | 15 (Q) / 5 (KV), GQA |
| Tamano del repo | 1.0 GB |
| Tamano F16 | 692 MB |
| Tamano Q4_K_M | 258 MB |
| Bits por peso (Q4_K_M) | 5.94 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico con arquitectura Llama, 32 capas, dimension oculta de 960 y atencion con grouped-query attention (15 cabezas de consulta frente a 5 de clave/valor), lo que reduce el coste de memoria del KV cache. Deriva de SmolLM2-CoT-360M mediante ajuste fino supervisado (SFT) con la libreria TRL, segun indican las etiquetas del repositorio (sft, trl, generated_from_trainer, finetune).

El dataset de entrenamiento declarado es AI-MO/NuminaMath-1.5, un corpus de problemas matematicos con soluciones paso a paso. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona el marco teorico "Discrepancy Calculus" del autor (operador de discrepancia, jump sets, ghost imprinting) como contexto metodologico del portfolio, pero no aporta hiperparametros concretos del entrenamiento de este modelo.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento matematico paso a paso (chain of thought).
- Resolucion de problemas de matematicas, calculo y logica, orientada a la produccion de demostraciones y pruebas.
- Razonamiento multi-paso explicito, con trazas de pensamiento intermedias.
- Generacion de texto conversacional (etiqueta conversational en el repo).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni de vision o audio.
- Capacidad multilingue limitada al ingles.
- Compatible con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Tutoria matematica automatica: el modelo puede generar explicaciones paso a paso de problemas de calculo y logica, adecuado por su entrenamiento en NuminaMath y su modo CoT.
- Generacion de borradores de demostraciones en entornos educativos: util para producir esqueletos de prueba que un estudiante o docente revisa y completa.
- Asistente offline en dispositivos de bajos recursos: con 258 MB en Q4_K_M cabe en moviles, Raspberry Pi o portatiles sin GPU, lo que permite razonamiento matematico sin conexion.
- Prototipado rapido de pipelines de razonamiento: su tamano permite iterar y evaluar prompts CoT en CPU antes de escalar a modelos mayores.
- Filtrado y clasificacion de problemas matematicos: puede usarse para generar soluciones candidatas en un corpus y descartar las incoherentes en un pipeline de curacion de datos.
- Educacion embebida y demos interactivas: integrable en aplicaciones de escritorio via llama.cpp u Ollama para ejercicios de logica y calculo en tiempo real.
- Investigacion sobre destilacion y estructura de datos: sirve como referencia reproducible de la metodologia Structure Over Scale del autor para estudiar el efecto del SFT en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.7 GB en F16 y 0.3 GB en Q4_K_M (mas el KV cache, que con 8192 tokens y GQA es reducido).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 4090, A100 o H100 sin aprovechar su capacidad, por lo que no son necesarias.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna e incluso en GPUs integradas.
- Ejecucion en CPU: viable y recomendada; el modelo esta pensado para CPU segun la model card.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (via Modelfile), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SMOLM2Prover-GGUF | 361.8 M | 8192 | GGUF | Apache 2.0 | Especializado en pruebas matematicas y CoT |
| SmolLM2-CoT-360M (base) | ~360 M | no disponible | safetensors | no disponible | Modelo base del que deriva; CoT general |
| SmolLM2-360M (original) | ~360 M | no disponible | safetensors/GGUF | Apache 2.0 | Modelo generalista de Hugging Face TB |
| Qwen2.5-0.5B-Instruct | ~500 M | 32768 | safetensors/GGUF | Apache 2.0 | Alternativa generalista multilingue |

La comparativa se limita a modelos de tamano similar; no hay datos de rendimiento publicados para SMOLM2Prover-GGUF que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado solo en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo elevado de alucinacion en matematicas: con 361 M de parametros, las demostraciones pueden contener pasos incorrectos o conclusiones invalidas pese a parecer plausibles.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.
- La model card incluye un marco teorico propio (Discrepancy Calculus) sin validacion externa documentada; conviene tratar las afirmaciones metodologicas con cautela.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y del dataset NuminaMath-1.5 antes de un despliegue en produccion.
- Ventana de contexto de 8192 tokens: insuficiente para documentos largos o razonamientos muy extensos.
- El repositorio tiene 0 likes y un autor individual; no hay garantia de mantenimiento ni soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo original: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Perfil del autor: https://huggingface.co/reaperdoesntknow
