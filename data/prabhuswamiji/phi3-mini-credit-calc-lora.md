# prabhuswamiji/phi3-mini-credit-calc-lora

## Resumen

`prabhuswamiji/phi3-mini-credit-calc-lora` es un adaptador LoRA experimental sobre el modelo base `microsoft/Phi-3-mini-128k-instruct` (3,8 mil millones de parametros) orientado a desglosar calculos de credito corporativo paso a paso: ratio corriente, apalancamiento, cobertura de intereses, apalancamiento neto, cumplimiento de covenants y escenarios simples de estres por caida de ingresos. Lo publica el usuario de Hugging Face Prabhu Raja (Bengalauru) como investigacion, con licencia MIT.

El adaptador no es un modelo autonomo: se carga con PEFT sobre el modelo base y anade un comportamiento de formato estructurado para analisis financiero en ingles. El propio autor advierte en la model card que el entrenamiento se hizo con datos sinteticos generados programaticamente y que la aritmetica no es fiable, por lo que debe combinarse con un wrapper de verificacion basado en reglas que recalcule cada ratio. Es relevante ahora como ejemplo de adaptador de dominio muy ligero (0,1 GB) y como caso de estudio de los limites de un ajuste LoRA pequeno sobre un modelo de 3,8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only; modelo base Phi-3-mini-128k-instruct |
| Parametros totales | No disponible para el adaptador; modelo base de 3,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128k tokens en el modelo base (no confirmada para el adaptador) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el modelo base |

## Arquitectura y entrenamiento

Adaptador LoRA con rango r = 64, alpha = 128 y dropout 0,05, aplicado a todas las proyecciones de atencion y MLP del modelo base Phi-3-mini-128k-instruct. El entrenamiento se hizo con ejemplos sinteticos generados por programa (entradas aleatorias y calculos resueltos en codigo), sin datos reales de empresas ni clientes. Se entrenaron 3 epocas en 309 pasos, con una perdida de entrenamiento de aproximadamente 0,35-0,47 al final y 0,485 de perdida de evaluacion en el paso 300, usando una unica GPU NVIDIA A100 (E2E Networks).

La innovacion practica no esta en la arquitectura, sino en el enfoque de despliegue: el adaptador ensena al modelo el formato de respuesta paso a paso, y la fiabilidad numerica se delega en un wrapper de verificacion externo que recalcula cada ratio a partir de las entradas. El autor documenta una evaluacion interna de 27 preguntas (ratios, analisis de credito, prestamos privados, redaccion de memorandos, senales de alerta, casos limite y terminologia) con puntuaciones de 0,065 en una ejecucion base y 0,104 en una posterior, sin ninguna pregunta superada completamente.

## Capacidades

- Generacion de texto conversacional en ingles con formato estructurado para calculos de credito corporativo.
- Desglose paso a paso de ratios financieros: ratio corriente, apalancamiento, cobertura de intereses, apalancamiento neto.
- Evaluacion de cumplimiento de covenants y escenarios simples de estres por caida de ingresos.
- Soporte de plantilla de chat (`apply_chat_template`) y generacion autoregresiva estandar.
- Sin capacidades documentadas de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no documentada; el adaptador esta entrenado solo en ingles.

## Casos de uso

- Prototipado de asistentes de analisis de credito: se usa el adaptador para generar borradores estructurados de calculos que luego valida el wrapper de verificacion, util en entornos de investigacion sin datos reales.
- Generacion de plantillas de memorandos de credito: el modelo aprendio el formato de respuesta y puede servir de esqueleto textual para memorandos internos, siempre con recalculo posterior.
- Investigacion sobre LoRA y dominios financieros: caso de estudio reproducible (309 pasos, A100, 0,1 GB de adaptador) para estudiar cuan bien un modelo de 3,8B aprende formato frente a aritmetica.
- Educacion y demos: explicar de forma guiada la estructura de un calculo de apalancamiento o cobertura de intereses en un cuaderno interactivo, con cifras verificadas manualmente.
- Evaluacion de pipelines de verificacion: sirve para probar harnesses que comprueben consistencia numerica de modelos generativos en tareas de finanzas.
- No recomendado para decision crediticia real, puntuacion de riesgo ni cumplimiento normativo, dado el bajo rendimiento documentado (0,104 maximo en la suite interna).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente una suite interna de 27 preguntas:

| Evaluacion | Resultado |
|---|---|
| Suite interna de 27 preguntas (ejecucion base) | 0,065 |
| Suite interna de 27 preguntas (ejecucion posterior) | 0,104 |
| Preguntas superadas completamente | 0 en ambas ejecuciones |
| Perdida de entrenamiento (final) | ~0,35-0,47 |
| Perdida de evaluacion (paso 300) | 0,485 |

## Requisitos de hardware

- VRAM estimada para el adaptador: ~0,1 GB (el repositorio ocupa 0,1 GB); el coste real lo determina el modelo base Phi-3-mini de 3,8B.
- Modelo base en BF16: aproximadamente 7-8 GB de VRAM; en cuantizacion 4 bits, en torno a 2-3 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para el base en 16 bits; cabe en consumer GPU como RTX 3060 12 GB, RTX 4070 y superiores; el entrenamiento original uso una A100.
- Despliegue: PEFT + transformers (`AutoPeftModelForCausalLM`) es el modo documentado; el base puede servirse con vLLM, llama.cpp, Ollama o TGI, aunque el adaptador LoRA requiere fusionarse o soportarse via adapters.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| phi3-mini-credit-calc-lora | LoRA sobre 3,8B | 128k (base) | MIT | Adaptador experimental, rendimiento interno 0,104; requiere wrapper de verificacion |
| microsoft/Phi-3-mini-128k-instruct | 3,8B | 128k | MIT | Modelo base generalista, sin ajuste financiero |
| Otros LoRA financieros en HF | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Aritmetica no fiable: el autor advierte explicitamente que el adaptador copia el formato pero comete errores de calculo; no debe usarse sin verificacion externa.
- Rendimiento medido muy bajo: 0,104 en la suite interna de 27 preguntas y ninguna pregunta superada.
- Entrenado con datos sinteticos: no ha visto datos reales de empresas ni clientes, lo que limita su generalizacion a casos reales.
- Solo ingles: sin soporte multilingue documentado.
- Estado experimental "as-is": sin garantias, sin mantenimiento documentado y con 0 descargas y 0 likes en el momento de la ficha.
- Trazabilidad incompleta: la model card indica que los resultados guardados no registran que checkpoint produjo cada puntuacion.
- Licencia MIT permite uso comercial del adaptador, pero el modelo base tambien es MIT; aun asi, el riesgo de cifras erroneas desaconseja su uso en produccion financiera.

## Enlaces

- Hugging Face: https://huggingface.co/prabhuswamiji/phi3-mini-credit-calc-lora
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-128k-instruct
- Perfil del autor: https://huggingface.co/prabhuswamiji
