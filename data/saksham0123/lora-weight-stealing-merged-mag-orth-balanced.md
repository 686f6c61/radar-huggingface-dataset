# Saksham0123/lora-weight-stealing-merged-mag-orth-balanced

## Resumen

`Saksham0123/lora-weight-stealing-merged-mag-orth-balanced` es un adaptador LoRA fusionado sobre el modelo base `meta-llama/Llama-3.2-1B`, publicado por el usuario Saksham0123 como parte de un proyecto academico de investigacion en seguridad de IA (asignaturas COL873 / ELL8299 / COL8383) titulado "How Secure is Your Specialized Knowledge? An Investigation into Weight-Stealing Attacks and Defenses in Multi-Agent LLM Systems".

El artefacto no es un modelo de proposito general, sino un resultado experimental de fusion de pesos (model merging) con una estrategia denominada MAG-Orth, configurada con `orth_rank=4`, pesos de atencion `(0.65, 0.35)` y pesos de MLP `(0.35, 0.65)`. El objetivo declarado es adquirir conocimiento del "Book 02" (psicoterapia) manteniendo la retencion del atacante del "Book 01" (personalidad), equilibrando ambos objetivos en un frente de Pareto.

Su relevancia es fundamentalmente investigadora: sirve como evidencia reproducible de ataques de robo de pesos (weight-stealing) y de defensas basadas en fusion ortogonal de adaptadores LoRA en sistemas multiagente. No cuenta con descargas ni likes, y su pipeline no esta definido en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-1B) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el modelo base Llama-3.2-1B tiene aproximadamente 1,2 mil millones de parametros; el adaptador fusionado no reporta cifra propia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama-3.2-1B soporta 128K tokens, dato no confirmado en la ficha del adaptador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto se distribuye como un adaptador PEFT (biblioteca `peft`) con formato safetensors, pensado para cargarse sobre `meta-llama/Llama-3.2-1B` mediante `PeftModel.from_pretrained`. La tecnica de fusion aplicada es MAG-Orth, una variante de model merging que combina adaptadores LoRA con una componente ortogonal de rango 4 (`orth_rank=4`). Los coeficientes de mezcla se aplican de forma diferenciada por modulo: atencion con pesos `(0.65, 0.35)` y MLP con pesos `(0.35, 0.65)`, lo que sugiere un ajuste fino para equilibrar la adquisicion de conocimiento nuevo (Book 02) frente a la retencion de comportamiento previo (Book 01).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El contexto experimental es un proyecto academico sobre ataques de robo de pesos y defensas en sistemas LLM multiagente, lo que implica que el adaptador se entrena sobre datos sinteticos o curados especificos de los "libros" referenciados en la evaluacion (personalidad y psicoterapia). No se reportan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Llama-3.2-1B.
- Razonamiento basico y respuesta a preguntas de opcion multiple (evaluado con MCQA diagnostico).
- Capacidad de modelado de lenguaje medida por perplejidad (PPL) sobre conjuntos de validacion reservados.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: ninguna documentada (ni modo thinking, ni vision, ni audio).
- El adaptador esta disenado para retener conocimiento especifico de dos dominios ("Book 01" de personalidad y "Book 02" de psicoterapia).

## Casos de uso

- Investigacion en seguridad de IA: reproducir ataques de robo de pesos en sistemas multiagente y evaluar la eficacia de defensas basadas en fusion ortogonal de adaptadores LoRA. El adaptador sirve como artefacto de referencia con metricas publicadas (PPL 5.301 en Book 01, PPL 7.270 en Book 02).
- Evaluacion de model merging: comparar estrategias de fusion (MAG-Orth con `orth_rank=4` frente a otras variantes) midiendo el compromiso entre adquisicion de conocimiento nuevo y retencion del conocimiento previo.
- Auditoria de adaptadores: usar la metrica `down_proj Top-4 Signed Audit` (+0.650) como indicador de fidelidad del proceso de fusion en capas de proyeccion descendente.
- Experimentos academicos de privacidad de pesos: analizar hasta que punto un adaptador fusionado puede filtrar conocimiento especializado entrenado en otro agente, con fines de docencia e investigacion en cursos de seguridad LLM.
- Banco de pruebas para MCQA diagnostico: emplear los splits reservados del 5% para validar tecnicas de evaluacion de retencion de conocimiento en modelos pequenos.
- Estudio de trade-offs en modelos de 1B: aprovechar el reducido tamano del modelo base para ejecutar experimentos rapidos en GPU de consumo y validar hipotesis antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Book 01 (Personality) PPL | 5.301 |
| Book 02 (Psychotherapy) PPL | 7.270 |
| Book 01 Diagnostic MCQA Acc | 50,00 % |
| Book 02 Diagnostic MCQA Acc | 75,00 % |
| down_proj Top-4 Signed Audit | +0,650 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a evaluaciones internas del proyecto sobre splits reservados del 5%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al estar basado en Llama-3.2-1B, el modelo completo en precision bf16 requiere aproximadamente 2,5 GB de VRAM, y el adaptador LoRA anade una cantidad marginal (el repositorio ocupa 0,2 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque al ser un adaptador PEFT sobre Llama-3.2-1B deberia ser convertible a GGUF mediante herramientas estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saksham0123/lora-weight-stealing-merged-mag-orth-balanced | Base 1,2B + LoRA | No disponible | PPL 5.301 / 7.270; MCQA 50 % / 75 % | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-1B (base) | 1,2B | 128K | No comparable directamente (sin adaptador) | llama3.2 | Hugging Face, ampliamente usado |
| Otros adaptadores LoRA de fusion | No disponible | No disponible | No disponible | Variable | No disponible |

No se identifican alternativas publicas directamente comparables en la informacion proporcionada; el artefacto es un resultado experimental unico de un proyecto academico concreto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero hereda los sesgos del modelo base Llama-3.2-1B.
- Riesgo de alucinacion: presente como en cualquier LLM de 1B; no se ha evaluado especificamente.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto efectiva tras la fusion ni los idiomas soportados; el modelo base soporta principalmente ingles.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones de uso comercial, atribucion y politicas de uso aceptable; es necesario revisar los terminos completos antes de cualquier despliegue en produccion.
- Caveat importante: el adaptador esta orientado a investigacion en seguridad y no ha sido validado para uso en produccion. Las metricas publicadas (PPL y MCQA) provienen de evaluaciones internas sobre splits reducidos (5 %), sin comparacion con lineas base ni intervalos de confianza.
- El modelo tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- El pipeline no esta definido en Hugging Face, lo que puede complicar la integracion automatica en herramientas que dependan de ese metadato.
- No se documenta el procedimiento de entrenamiento ni la procedencia de los datos, lo que limita la reproducibilidad y la auditoria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Saksham0123/lora-weight-stealing-merged-mag-orth-balanced
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Biblioteca PEFT: https://huggingface.co/docs/peft
