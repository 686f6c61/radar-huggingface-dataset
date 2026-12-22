# thantzinphyo/Hey-Function-270M

## Resumen

Hey-Function-270M es un modelo de 268 millones de parámetros especializado en function calling y tool use, desarrollado por el usuario thantzinphyo y afinado a partir de google/functiongemma-270m-it. Su propósito es convertir instrucciones en birmano (unicode), inglés o mezcla de ambos (code-switching) en llamadas estructuradas a herramientas, con soporte para llamadas simples, paralelas, respuestas a resultados de herramientas, aclaraciones de información faltante, comandos de seguimiento y rechazos seguros cuando no procede invocar ninguna función.

El modelo está diseñado para ejecutarse íntegramente en dispositivo (móviles, portátiles y navegadores) sin conexión, y se distribuye en tres formatos: PyTorch safetensors, GGUF para inferencia local y ONNX para WebGPU/WASM en el navegador. Se entrenó sobre 100.705 ejemplos que cubren 96 herramientas cotidianas, con un dataset propio (90.305 de entrenamiento y 10.400 de test, sin solapamiento de conversaciones completas).

Su relevancia actual radica en que cubre un nicho poco atendido: agentes de function calling de muy bajo coste computacional con soporte nativo de birmano, un idioma con escasa representación en modelos de tool use, y con un rendimiento declarado por el autor superior al 97% en su propio conjunto de evaluación end-to-end.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3 text, base google/functiongemma-270m-it) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF de referencia); otros niveles de cuantizacion GGUF no detallados en la informacion disponible |
| Idiomas soportados | birmano (my), ingles (en) y code-switching birmano-ingles |
| Licencia | gemma |
| Formato de pesos | safetensors (PyTorch), GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/functiongemma-270m-it, un transformer decoder-only de la familia Gemma 3 en su variante de texto. El ajuste se realizó de forma completa (full fine-tuning) sobre los 268 millones de parámetros, sin LoRA, con enmascaramiento de pérdida solo en turnos del asistente (assistant-only loss masking). El entrenamiento empleó 2 épocas, batch global de 32, tasa de aprendizaje coseno de 2e-5 con un 3% de warmup y el optimizador adamw_torch_fused.

El entrenamiento de robustez incluyó entre 4 y 15 herramientas distractoras aleatorias por paso, un 40% de negativos duros basados en pares confundibles, un 20% de renombrado dinámico de herramientas (para generalizar a herramientas no vistas) y un 15% de perturbación de prompts. El dataset base es thantzinphyo/Hey-Function-Burmese, con 90.305 ejemplos de entrenamiento y 10.400 de test, sin solapamiento de conversaciones completas entre particiones. No se detalla en la información disponible si hubo fases de RLHF o DPO adicionales sobre el ajuste supervisado.

## Capacidades

- Generación de llamadas a funciones simples con nombre de herramienta y argumentos estructurados.
- Llamadas paralelas de 2 a 3 herramientas en una misma turno.
- Respuestas a resultados de herramientas (tool-result replies) en conversaciones multi-turno.
- Aclaración de información faltante antes de invocar una herramienta.
- Manejo de comandos de seguimiento (follow-up) encadenando el turno previo.
- Rechazo limpio (abstain) cuando la petición no requiere ninguna herramienta.
- Confirmaciones de seguridad para acciones sensibles (guard y cancel).
- Cambio de código (code-switching) entre birmano e inglés dentro de la misma frase.
- Generalización a herramientas nuevas mediante renombrado dinámico durante el entrenamiento.
- Ejecución en dispositivo: GGUF para CPU y ONNX para WebGPU/WASM en navegador.
- No se ha documentado soporte de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes móviles sin conexión en birmano: el modelo convierte comandos hablados o escritos en birmano (por ejemplo, "recuérdame llamar a mi madre mañana") en llamadas a herramientas del sistema (calendario, contactos, recordatorios) sin salir del dispositivo, gracias a su tamaño de 268M y a los formatos GGUF/ONNX.
- Automatización de acciones móviles en mercados birmanos: integración en aplicaciones Android o iOS para lanzar acciones sobre 96 herramientas cotidianas (mensajería, alarmas, música, mapas) con latencia baja en CPU.
- Asistentes web en el navegador: los archivos ONNX permiten ejecutar el modelo vía WebGPU/WASM y transformers.js en una página web, útil para demos, formularios inteligentes o agentes ligeros sin backend.
- Atención al cliente multi-turno en birmano e inglés: el modelo gestiona conversaciones de dos turnos con aclaraciones y seguimiento, adecuado para bots de soporte en comercios que atienden a usuarios birmanos con mezcla de idiomas.
- Automatización de flujos con confirmación de seguridad: las pruebas de guard y cancel (93,62% y 98,97% en el turno 1) permiten usar el modelo para acciones sensibles como pagos o borrado de datos, pidiendo confirmación explícita antes de ejecutar.
- Pipelines de agentes con herramientas dinámicas: el entrenamiento con renombrado de herramientas y distractores permite integrar el modelo en sistemas donde el catálogo de herramientas cambia con frecuencia, sin reentrenar.
- Filtrado de intenciones en backend: el modelo puede actuar como clasificador previo (abstain o tool call) en un pipeline mayor, reduciendo llamadas innecesarias a modelos más grandes cuando la petición no requiere herramientas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre su propio conjunto de evaluación (Hey-Function-Burmese v2.0, split validation), con do_sample=False. No son benchmarks externos oficiales.

| Metrica | Valor |
|---|---|
| Full 10.4K E2E Overall Pass (11.735 probes) | 97,54% |
| Full 10.4K Tool Name Exact Match | 97,97% |
| Full 10.4K Full Call Exact Match | 97,35% |
| Burmese (my) E2E Pass Rate | 97,74% |
| Wild Burmese Add-On E2E (430 probes) | 99,07% |

Desglose por idioma (Full 10.4K E2E):

| Idioma | Base (1K ref) | Full 10.4K E2E | Wild Burmese Add-On |
|---|---|---|---|
| Ingles (en) | 53,09% | 96,80% (n=3.874) | — |
| Birmano (my) | 21,39% | 97,74% (n=3.976) | 98,89% (n=359) |
| Code-switch | 40,20% | 98,07% (n=3.885) | 100,00% (n=71) |

Desglose por tarea y etapa multi-turno (Full 10.4K E2E):

| Tarea / Etapa | Probes | Resultado |
|---|---|---|
| Llamada simple, un turno | 5.792 | Name 98,19%, Full 97,69%, Malformed 0,02% |
| Llamada paralela, un turno | 2.252 | Name 97,87%, Full 96,63%, Parallel F1 98,97% |
| Guardia sin llamada, un turno | 1.021 | Clean Abstain 99,41%, FP 0,59% |
| Multi-turno 2A (resumen de herramienta) | 540 | Turn-1 Full 98,52%, E2E Grounded 95,74% |
| Multi-turno 2B (aclaracion) | 384 | Turn-1 Abstain 100,00%, E2E Both-Turns 96,61% |
| Multi-turno 2C (seguimiento) | 220 | Turn-1 Full 98,18%, E2E Both-Turns 96,36% |
| Multi-turno 2D (confirmacion de seguridad) | 94 | Turn-1 Guard 93,62%, E2E Both-Turns 90,43% |
| Multi-turno 2D (cancelacion de seguridad) | 97 | Turn-1 Guard 98,97%, E2E Both-Turns 98,97% |

Comprobaciones de robustez y generalizacion (autoevaluadas):

| Comprobacion | v1.0 | v2 (publicada) |
|---|---|---|
| Fraseo no visto limpio (n=20) | 100,0% | 100,0% (20/20) |
| Fraseo mutado / jerga (n=20) | 85,0% | 100,0% (20/20) |
| Trampas de pares confundibles (n=12) | 75,0% N / 58,3% F | 100,0% N / 91,7% F |
| Escalado de herramientas (5 → 96) | 60t: 60% · 96t: 0% | 100% hasta 96 herramientas |
| Herramientas nuevas no vistas (n=10) | 40,0% N / 20,0% F | 90,0% N / 20,0% F |
| Birmano salvaje, 18 prompts (30 herramientas) | 12/18 (66,7%) | 16/18 (88,9%) |

Rendimiento en dispositivo (GGUF, CPU Intel de 12 nucleos, 8 hilos, sin GPU):

| Formato | Tamano | RAM activa | Velocidad de decodificacion | Held-Out 100 | Trampas (12) |
|---|---|---|---|---|---|
| GGUF F16 (ref) | 517,7 MiB | 599,1 MiB | 32,3 tok/s | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en F16 ocupa aproximadamente 518 MiB de pesos y unos 599 MiB de RAM activa segun la medicion del autor en GGUF F16. Cuantizaciones menores de GGUF reducirian ese consumo, aunque no se detallan niveles concretos en la informacion disponible.
- GPU recomendadas: no se especifican en la informacion disponible. El modelo esta orientado a ejecucion en CPU y en navegador (WebGPU/WASM), por lo que cualquier GPU consumer moderna es sobrada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4090) e incluso en GPUs integradas, dado su tamano inferior a 1 GB en F16.
- Opciones de despliegue: transformers (PyTorch safetensors), llama.cpp/Ollama con los GGUF incluidos, transformers.js con los ONNX para navegador (WebGPU/WASM) y text-generation-inference segun los tags del repositorio.
- Latencia y throughput estimados: 32,3 tok/s en decodificacion sobre CPU Intel de 12 nucleos con 8 hilos y sin GPU, medido con GGUF F16. No se han publicado cifras para GPU ni para otras cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hey-Function-270M | 268M | no disponible | Function calling birmano/ingles en dispositivo | gemma | Hugging Face (safetensors, GGUF, ONNX) |
| google/functiongemma-270m-it | 270M | no disponible | Function calling en ingles, modelo base | gemma | Hugging Face |
| Hermes-2-Pro / Functionary (variantes pequenas) | 7B-8B aprox. | no disponible | Function calling generalista | variable | Hugging Face |

El modelo base google/functiongemma-270m-it es la referencia directa: Hey-Function-270M lo supera ampliamente en su propio conjunto de evaluacion (38,87% base frente a 97,54% en E2E), especialmente en birmano (21,39% frente a 97,74%). Frente a modelos de function calling de 7B-8B como las variantes de Hermes-2-Pro o Functionary, Hey-Function-270M es aproximadamente 25-30 veces mas pequeno, lo que lo hace apto para dispositivo, a costa de una cobertura de herramientas mas limitada (96 herramientas) y de un enfoque mas restringido a birmano e ingles.

## Limitaciones y advertencias

- Los benchmarks son autoevaluados por el autor sobre su propio dataset; no hay verificacion externa ni comparacion con benchmarks publicos como MMLU, HumanEval o GSM8K.
- La generalizacion a herramientas completamente nuevas es debil: 90,0% de acierto en nombre pero solo 20,0% en llamada completa en el conjunto de 10 herramientas no vistas.
- El modelo esta especializado exclusivamente en function calling; no es un modelo generalista de chat, razonamiento o generacion de codigo.
- Cobertura linguistica limitada a birmano e ingles; no se ha evaluado en otros idiomas.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas o catalogos extensos de herramientas.
- La licencia gemma impone restricciones de uso comercial segun los terminos de Google; es necesario revisar la politica de uso prohibido de Gemma antes de desplegar en produccion.
- El autor no documenta sesgos conocidos, pero al estar entrenado sobre un dataset propio de 96 herramientas cotidianas, puede presentar sesgos hacia ese dominio y fallar en dominios fuera de el.
- Riesgo de alucinacion en nombres de herramientas o argumentos cuando el catalogo es ambiguo; las pruebas de pares confundibles muestran un 91,7% de acierto completo, lo que deja un margen de error relevante en produccion.
- El repo ocupa 5,6 GB por incluir multiples formatos; conviene descargar solo el formato necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thantzinphyo/Hey-Function-270M
- Dataset: https://huggingface.co/datasets/thantzinphyo/Hey-Function-Burmese
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Demo en vivo: https://huggingface.co/spaces/thantzinphyo/Hey-Function-270M-Demo
- Repositorio GitHub: https://github.com/thantzinphyo-gg/Hey-Function-Burmese
