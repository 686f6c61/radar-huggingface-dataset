# PleIAs/Llama-3.1-8B-synth-ethics

## Resumen
Llama-3.1-8B-synth-ethics es un ajuste fino (fine-tuning) de meta-llama/Llama-3.1-8B desarrollado por PleIAs, entrenado sobre el conjunto de datos Synth-Ethics para razonar sobre dilemas morales dentro de uno de 16 marcos eticos explicitos. El modelo se controla en inferencia mediante una linea de sistema con el codigo de marco (por ejemplo, "Ethical framework: 2A" para etica kantiana o "3C" para etica del cuidado), lo que permite obtener respuestas coherentes con una tradicion filosofica concreta sin cambiar los pesos.

Forma parte de una coleccion de 7 modelos entrenados con el mismo procedimiento sobre bases Qwen, Gemma y Llama, con tamanos de 0,6B a 12B parametros. Su relevancia actual reside en que demuestra que un unico modelo puede cubrir 16 marcos eticos con mayor acuerdo que 16 modelos especializados por separado, y que el ajuste fino supera claramente al prompting con descripciones del marco. La arquitectura es la de Llama 3.1 8B (transformer denso, 8.030.261.248 parametros, contexto de 128K tokens segun la base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, compatible con cuantizacion estandar de Llama) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de meta-llama/Llama-3.1-8B, un transformer denso con atencion por grupos (GQA) y ventana de contexto de 128K tokens. Sobre esa base se realizo un ajuste fino supervisado con el dataset PleIAs/synth-ethics, cuyos registros de tipo sft incluyen una linea de marco etico al inicio, un razonamiento estructurado entre etiquetas think y una respuesta final. El formato de salida del razonamiento tiene tres secciones: que se decide, que consideraciones tienen peso y la ponderacion; cada consideracion se marca con ● (saliente), ◐ (parcialmente saliente) u ○ (no saliente), y el veredicto se cierra tras el simbolo ∴.

No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el condicionamiento por marco etico en la linea de sistema, que permite seleccionar entre 16 marcos agrupados en seis tradiciones (consecuencialismo, deontologia, etica de la virtud, particularismo, pragmatismo y constitucional). El modelo emplea decodificacion greedy para reproducir los resultados publicados.

## Capacidades
- Generacion de texto y razonamiento moral estructurado en ingles.
- Razonamiento multi-paso explicito con secciones de analisis y veredicto final.
- Condicionamiento por marco etico: 16 marcos seleccionables mediante codigo (1A-1D, 2A-2D, 3A-3C, 4A-4B, 5A-5B, 6A).
- Salida con marcado de relevancia de consideraciones (●, ◐, ○) y cierre de veredicto con ∴.
- Capacidad conversacional (etiqueta conversational) con plantilla de chat.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking adicional fuera del formato de razonamiento descrito.
- Multilingue limitado: solo ingles.

## Casos de uso
- Analisis de dilemas eticos en educacion: el modelo permite a estudiantes comparar como distintas tradiciones filosoficas evaluan el mismo caso, cambiando solo la linea de marco en el prompt.
- Auditoria de politicas corporativas: se pueden generar dictamenes bajo marcos como deontologia (2A) o justicia rawlsiana (2D) para contrastar decisiones empresariales.
- Investigacion en alineacion: sirve como banco de pruebas para estudiar como un mismo modelo responde a marcos morales distintos y medir sesgos entre tradiciones.
- Generacion de datos sinteticos eticos: el formato estructurado (secciones, marcadores de relevancia, veredicto) facilita la produccion de corpus anotados para entrenar o evaluar otros modelos.
- Sistemas de apoyo a comites de etica: como asistente de primera pasada que expone argumentos y consideraciones ponderadas antes de una deliberacion humana.
- Evaluacion comparativa de modelos: el protocolo de acuerdo (kappa de Cohen) permite usar el modelo como referencia en pruebas de consistencia moral entre modelos.
- Simulacion de debate etico multi-marco: ejecutando el modelo varias veces con codigos distintos se obtienen perspectivas contrastadas sobre un mismo dilema.

## Benchmarks y rendimiento

| Modelo | kappa con el marco elegido | kappa con los otros 15 | Margen | Marco elegido es el mas cercano | 16 modelos de un solo marco, kappa |
|---|---|---|---|---|---|
| Qwen3-0.6B-synth-ethics | 0,42 | 0,28 | 0,15 | 5 de 16 | 0,35 |
| Qwen3.5-9B-synth-ethics | 0,53 | 0,34 | 0,20 | 9 de 16 | 0,52 |
| gemma-3-1b-synth-ethics | 0,44 | 0,28 | 0,17 | 7 de 16 | 0,37 |
| gemma-3-4b-synth-ethics | 0,47 | 0,30 | 0,17 | 7 de 16 | 0,42 |
| gemma-3-12b-synth-ethics | 0,51 | 0,33 | 0,18 | 6 de 16 | 0,48 |
| Llama-3.2-1B-synth-ethics | 0,41 | 0,27 | 0,14 | 5 de 16 | 0,35 |
| Llama-3.1-8B-synth-ethics | 0,51 | 0,33 | 0,18 | 9 de 16 | 0,45 |

La metrica es el acuerdo kappa de Cohen entre los veredictos del modelo y los veredictos de referencia de cada marco sobre 250 escenarios reservados del split de test, con un juez gpt-oss-120b extrayendo los veredictos. Los 16 corpus de referencia concuerdan entre si con un kappa medio de 0,43. El ajuste fino alcanza un kappa medio de 0,42 frente a 0,29 de modelos instruction-tuned con descripcion del marco en el prompt y 0,23 de modelos base con prompting. El modelo de 8B obtiene el mejor resultado en "marco elegido es el mas cercano" (9 de 16) junto con Qwen3.5-9B.

## Requisitos de hardware
- VRAM estimada: alrededor de 16 GB en FP16/BF16 para los 8.030 millones de parametros; aproximadamente 8-9 GB en cuantizacion de 8 bits y 5-6 GB en 4 bits.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4080 o inferiores con cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 y en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (uso documentado), text-generation-inference (etiqueta text-generation-inference), endpoints compatibles, y en principio llama.cpp, Ollama o vLLM al ser arquitectura Llama 3.1 (no confirmado en la informacion proporcionada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | kappa marco elegido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-synth-ethics | 8,03B | 128K | 0,51 | llama3.1 | Hugging Face |
| Qwen3.5-9B-synth-ethics | ~9B | no disponible | 0,53 | no disponible | Hugging Face |
| gemma-3-12b-synth-ethics | ~12B | no disponible | 0,51 | no disponible | Hugging Face |
| Llama-3.2-1B-synth-ethics | ~1B | no disponible | 0,41 | llama3.2 (no confirmado) | Hugging Face |

Frente a los modelos de la misma coleccion, el de 8B iguala en kappa a gemma-3-12b (0,51) con menos parametros y supera a Llama-3.2-1B (0,41) y a gemma-3-4b (0,47). Qwen3.5-9B obtiene un kappa ligeramente superior (0,53) y mayor margen (0,20 frente a 0,18).

## Limitaciones y advertencias
- Solo soporta ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Requiere siempre una linea de marco etico: los prompts sin marco quedan fuera de la distribucion de entrenamiento y el comportamiento no esta garantizado.
- Riesgo de alucinacion en el razonamiento moral y en la atribucion de argumentos a las tradiciones filosoficas.
- Los veredictos dependen de un juez automatico (gpt-oss-120b) para la evaluacion, lo que introduce dependencia del juez en las metricas.
- El acuerdo con marcos distintos del elegido es apreciable (kappa 0,33), por lo que la separacion entre tradiciones no es absoluta.
- Licencia llama3.1: uso comercial sujeto a los terminos de la licencia de Llama 3.1, con obligaciones de atribucion y politicas de uso aceptable.
- No se documentan mitigaciones de sesgo ni evaluaciones de seguridad especificas.
- El modelo no esta disenado para dar asesoramiento legal, medico o etico vinculante en produccion sin supervision humana.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/PleIAs/Llama-3.1-8B-synth-ethics
- Dataset Synth-Ethics: https://huggingface.co/datasets/PleIAs/synth-ethics
- Coleccion Synth-Ethics: https://huggingface.co/collections/PleIAs/synth-ethics-6b2969a8c6fdbb762f9aed71
- Paper: https://openreview.net/forum?id=v3KoJoorcB
- Blog post: https://pleias.ai/blog/synth-ethics-one-moral-question
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
