# Solomiia2/mamaylm-4b-school-math-lora

## Resumen

El modelo `Solomiia2/mamaylm-4b-school-math-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, una variante de Gemma 3 de 4.000 millones de parámetros ajustada para ucraniano. El adaptador especializa al modelo en la resolución paso a paso de problemas de matemáticas de quinto grado del sistema educativo ucraniano, con un formato de respuesta estricto que termina en la línea `Відповідь: <número>`. Lo desarrolla la usuaria Solomiia2 en el contexto de la asignatura de Inteligencia Artificial de la Universidad Católica Ucraniana (UCU) durante 2026.

El problema que resuelve es muy concreto: mejorar la precisión de un modelo generalista de 4B en un dominio acotado (29 tipos de problemas de quinto grado) mediante ajuste supervisado con datos de destilación generados por Qwen3-8B. El adaptador añade solo 29,8 millones de parámetros entrenables (0,69 % del total) y se entrenó en una única GPU Tesla T4 en unos 17 minutos, lo que lo convierte en un ejemplo de especialización eficiente y de bajo coste.

Su relevancia radica en el salto de rendimiento documentado: la precisión exacta en validación pasa del 81,4 % del modelo base con prompt chain-of-thought al 95,8 % con el adaptador, y en la competición de Kaggle alcanza 0,9491 en el conjunto privado. Es, por tanto, una ficha útil para quienes evalúan técnicas de LoRA/QLoRA aplicadas a dominios educativos y a idiomas de bajos recursos como el ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4B en el modelo base; 29,8 M entrenables en el adaptador (0,69 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B; no especificada en la informacion) |
| Tipos de cuantizacion | Base en 4-bit para entrenamiento (solo capas de lenguaje); inferencia recomendada en float32 o bfloat16 (float16 desborda en Gemma 3) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parámetros, ajustado al ucraniano por INSAIT-Institute. El adaptador LoRA tiene rango 16, alpha 32 y dropout 0, y se entrena únicamente sobre las capas de lenguaje del modelo base, que se mantiene cuantizado en 4-bit (QLoRA). El entrenamiento se realizó con Unsloth en una sola Tesla T4 durante aproximadamente 17 minutos, con 2 épocas (150 pasos), batch size 4 con acumulación de gradiente de 4, optimizador AdamW de 8 bits, learning rate 1e-4 con schedule coseno y 5 % de warmup. La pérdida se calcula solo sobre la respuesta del modelo.

Los datos de entrenamiento son 1.186 soluciones paso a paso generadas por Qwen3-8B en modo no-thinking para los 1.220 problemas de entrenamiento de la competición. Solo se conservaron las soluciones cuya respuesta final coincidía con la referencia: 1.160 provinieron de decodificación greedy y 26 de hasta cuatro reintentos con muestreo (temperatura 0,7, top-p 0,95). Se trata, por tanto, de una destilación de un modelo mayor (Qwen3-8B) hacia un adaptador pequeño sobre un modelo de 4B, con filtrado por exactitud de la respuesta final. El conjunto de datos pertenece a la competición y no se publica en el repositorio.

## Capacidades

- Resolución paso a paso de problemas de matemáticas de quinto grado en ucraniano, con formato de respuesta controlado que termina en `Відповідь: <número>`.
- Generación de cadenas de razonamiento breves que incluyen cada operación y su cálculo.
- Formateo numérico específico: enteros sin espacios (por ejemplo, 1220), decimales con punto (17.7) y fracciones irreducibles en forma a/b (9/10).
- Especialización en 29 tipos de problemas de quinto grado (operaciones con decimales, fracciones, divisibilidad, redondeo, entre otros).
- Generación de texto conversacional en ucraniano (heredada del modelo base).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Corrección automática de deberes de matemáticas: el adaptador devuelve una respuesta numérica en un formato estricto y parseable, lo que permite comparar directamente con la solución de referencia en una plataforma educativa.
- Tutor de refuerzo para alumnos de quinto grado: el modelo muestra cada paso del cálculo en ucraniano, de modo que el estudiante puede seguir el razonamiento y no solo el resultado final.
- Generación de soluciones de referencia a escala: dado un banco de problemas de quinto grado, el adaptador produce soluciones paso a paso que un docente puede revisar y reutilizar en materiales didácticos.
- Evaluación comparativa de técnicas de ajuste: sirve como caso de estudio reproducible de QLoRA con destilación filtrada por exactitud, útil para investigadores que comparan estrategias de especialización en dominios acotados.
- Despliegue en infraestructura modesta: al ser un adaptador de 0,2 GB sobre un base de 4B, puede servirse en una GPU de gama media o incluso en T4, lo que facilita pilotos educativos con presupuesto limitado.
- Procesamiento por lotes de exámenes: integrado en un pipeline de evaluación, el modelo resuelve cada problema y emite una línea final parseable, lo que simplifica la extracción automática de respuestas y la puntuación.
- Soporte a comunidades de habla ucraniana: al estar especializado en ucraniano, cubre un nicho lingüístico poco atendido por los modelos generalistas, útil para plataformas educativas locales.

## Benchmarks y rendimiento

Exact-match accuracy con decodificación greedy, según la model card:

| Modelo | Validación (306 problemas) | Kaggle público | Kaggle privado |
|---|---|---|---|
| Gemma-3-4B-it (copia Unsloth), prompt program-of-thought | 88,9 % | – | – |
| MamayLM, prompt chain-of-thought | 81,4 % | 0,8165 | 0,7946 |
| MamayLM + este adaptador, mismo prompt | 95,8 % | 0,9494 | 0,9491 |

El conjunto de validación es un 20 % de los datos de entrenamiento de la competición, estratificado por tipo de problema y no usado en entrenamiento. Los temas con peor rendimiento en validación son multiplicar y dividir decimales por 10/100/1000 (67 %), reducción de fracciones (82 %) y tests de divisibilidad y redondeo (83 % cada uno), con un máximo de 12 problemas por tema, por lo que estas cifras son aproximadas. Cuatro de los trece errores de validación son valores correctos en otro formato (por ejemplo, el modelo escribe 0.926 cuando la referencia espera 463/500).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade solo 29,8 M de parámetros; el grueso corresponde al base de 4B. En bfloat16 el base ocupa aproximadamente 8 GB, más overhead de activaciones y caché KV; en float32, unos 16 GB. La model card advierte de que float16 desborda en Gemma 3, por lo que debe usarse float32 o bfloat16.
- GPU recomendadas: el entrenamiento se hizo en una Tesla T4; para inferencia cabe en GPUs con 16-24 GB (RTX 4090, A10, L4) en bfloat16, y en A100/H100 para mayor throughput o lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB en bfloat16 (por ejemplo, RTX 4090); en configuraciones de 8-12 GB requeriría cuantización adicional del base, no documentada en la información disponible.
- Opciones de despliegue: la model card proporciona código con `transformers` y `peft` (`PeftModel.from_pretrained`). No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT sobre safetensors, su uso con esos motores requeriría conversión o soporte de adaptadores, no confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles. Solo se documenta el tiempo de entrenamiento (unos 17 minutos en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-4B + LoRA) | 4B base + 29,8 M adaptador | no disponible | 95,8 % validación; 0,9491 Kaggle privado | Gemma Terms of Use | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base, sin adaptador) | 4B | no disponible | 81,4 % validación; 0,7946 Kaggle privado | Gemma Terms of Use | Hugging Face |
| Gemma-3-4B-it (copia Unsloth) con prompt program-of-thought | 4B | no disponible | 88,9 % validación | Gemma Terms of Use | Hugging Face |
| Qwen3-8B (generador de los datos de destilación) | 8B | no disponible | no evaluado en esta tarea | Apache 2.0 (según el modelo original) | Hugging Face |

## Limitaciones y advertencias

- El adaptador está pensado para los 29 tipos de problemas de quinto grado de la competición; otros temas y cursos no se han probado.
- Los temas con peor precisión en validación son multiplicar y dividir decimales por 10/100/1000 (67 %), reducción de fracciones (82 %) y divisibilidad y redondeo (83 %), con muestras de validación muy pequeñas (máximo 12 problemas), por lo que las cifras son aproximadas.
- Cuatro de los trece errores de validación corresponden a valores correctos expresados en otro formato (por ejemplo, 0.926 frente a 463/500), lo que indica fragilidad en el formato de salida exigido.
- El modelo puede afirmar un resultado erróneo con seguridad; la model card recomienda verificar las respuestas antes de usarlas con alumnos.
- Solo soporta ucraniano; no se documenta rendimiento en otros idiomas.
- Es un derivado de Gemma y está sujeto a los Gemma Terms of Use; el uso comercial está condicionado por dichos términos.
- Requiere float32 o bfloat16 en inferencia; float16 produce desbordamiento en Gemma 3.
- El adaptador depende del prompt exacto con el que se entrenó (system prompt e instrucción concretos); desviarse de ese formato puede degradar el rendimiento.
- Los datos de entrenamiento no se publican, lo que limita la reproducibilidad completa del ajuste.
- Riesgo de sesgos y alucinaciones heredado del modelo base y de los datos generados por Qwen3-8B, no evaluado de forma específica en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solomiia2/mamaylm-4b-school-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Qwen3-8B (generador de los datos de destilación): https://huggingface.co/Qwen/Qwen3-8B
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
