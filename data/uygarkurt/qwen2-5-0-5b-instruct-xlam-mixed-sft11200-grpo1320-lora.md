# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-grpo1320-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-grpo1320-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct, desarrollado por Uygar Kurt en el marco de su proyecto Post-Training Lab. Su objetivo concreto es especializar un modelo pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes. Se trata, por tanto, de un fine-tuning de proposito muy especifico orientado a agentes que invocan funciones.

El entrenamiento combina dos fases: un ajuste supervisado (SFT) de 11.200 actualizaciones seguido de 1.320 actualizaciones de Group Relative Policy Optimization (GRPO), una tecnica de aprendizaje por refuerzo que optimiza directamente la recompensa del formato de llamada a herramientas. El resultado es un adaptador que mejora ligeramente al adaptador SFT intermedio en exactitud de llamadas a herramientas (80,54 % frente a 79,49 % en xLAM ETC) y en BFCL single-turn (57,08 % frente a 54,28 %), a costa de una caida en la deteccion de irrelevancia (66,22 % frente a 72,91 %).

La relevancia del modelo es fundamentalmente metodologica: demuestra que es posible especializar un modelo de 0,5B en tool calling en 2,5 horas de entrenamiento total sobre una GPU de consumo, segun el propio autor. No obstante, sus cifras en tareas generales (MMLU 38,24 %, MATH-500 18,60 %) son muy bajas, lo que lo hace adecuado solo para su nicho especifico y no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA (PEFT) |
| Parametros totales | Aproximadamente 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con aproximadamente 0,5 mil millones de parametros. El adaptador se entrena con la libreria PEFT y se distribuye como pesos LoRA, por lo que requiere cargar el modelo base original y aplicar el adaptador encima. El autor indica explicitamente que el adaptador SFT intermedio no es necesario por separado, ya que el adaptador publicado incorpora ambas fases.

El entrenamiento se realizo en dos etapas sobre el dataset `uygarkurt/xlam-tool-calling-mixed`. La primera consistio en 11.200 actualizaciones de SFT (1,8 horas), y la segunda en 1.320 actualizaciones de GRPO (0,7 horas), sumando 2,5 horas de tiempo de bucle de entrenamiento, sin contar carga de modelo, preparacion de datos ni evaluacion externa. GRPO se emplea para optimizar la recompensa de formato y correctitud de las llamadas a herramientas, incluyendo la decision de abstenerse cuando ninguna herramienta ofrecida es pertinente. No se detalla la composicion exacta del dataset, el numero de tokens de entrenamiento ni si hubo tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado con nombre de funcion y argumentos.
- Abstención ante herramientas irrelevantes: el modelo ha sido entrenado especificamente para no invocar herramientas cuando ninguna de las ofrecidas es pertinente.
- Razonamiento basico y matematicas elementales, con rendimiento limitado (MATH-500 18,60 %, MMLU 38,24 %).
- Seguimiento de instrucciones a nivel basico (IFEval prompt-level strict 29,02 %).
- Soporte multilingue: solo ingles declarado.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso complejos.

## Casos de uso

- Enrutamiento de funciones en asistentes ligeros: el modelo puede decidir que herramienta invocar en un chatbot con un conjunto acotado de funciones, gracias a su exactitud de nombre de funcion del 97,64 % en xLAM FNA.
- Abstención en sistemas de recuperacion: util para decidir cuando no llamar a una API o herramienta porque la consulta del usuario no encaja, con una tasa de irrelevancia correcta del 66,22 %.
- Prototipado rapido en GPU de consumo: al ser un adaptador de 0,5B entrenable en 2,5 horas, sirve para validar pipelines de tool calling antes de escalar a modelos mayores.
- Educacion e investigacion en post-entrenamiento: reproduce un flujo SFT + GRPO completo sobre un modelo pequeno con fines docentes o experimentales.
- Filtrado previo en pipelines de agentes: puede actuar como primera etapa que descarta consultas sin herramienta aplicable antes de invocar un modelo mayor, reduciendo coste.
- Demos y pruebas de integracion de function calling: su tamano reducido permite desplegarlo en entornos con recursos limitados para validar el formato de llamadas antes de produccion.

## Benchmarks y rendimiento

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Adaptador SFT inicial | SFT 11.200 | 38,36 % | 16,20 % | 27,36 % | 79,49 % | 96,81 % | 54,28 % | 83,33 % | 72,91 % | 1,8 |
| SFT + GRPO (este adaptador) | GRPO 1.320 | 38,24 % | 18,60 % | 29,02 % | 80,54 % | 97,64 % | 57,08 % | 83,33 % | 66,22 % | 2,5 |

Notas del autor: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud del nombre de funcion; ambas sobre un holdout calls-only de 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 single-turn; Relevance e Irrelevance corresponden a subconjuntos seleccionados de relevancia. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM usan scripts propios de Post-Training Lab. No se dispone de comparaciones con modelos externos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,5B en precision FP16, requiere aproximadamente 1-1,5 GB para los pesos, mas overhead de activaciones y del adaptador. Cabe holgadamente en cualquier GPU de consumo moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para entrenamiento del adaptador, el autor reporta 2,5 horas de bucle en una GPU de consumo, aunque no especifica el modelo exacto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp y Ollama requieren conversion previa del adaptador a GGUF fusionado con el modelo base; vLLM y TGI son viables fusionando el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA) | ~0,5B | No disponible | Especializado (xLAM ETC 80,54 %) | No disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | ~0,5B | No disponible | Generico, sin especializacion | Apache 2.0 (segun el modelo base) | Hugging Face |
| Adaptador SFT intermedio del mismo autor | ~0,5B | No disponible | Especializado (xLAM ETC 79,49 %) | No disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Rendimiento general muy bajo: MMLU 38,24 %, MATH-500 18,60 % e IFEval 29,02 % lo inhabilitan para tareas de conocimiento, matematicas o instrucciones complejas.
- Solo ingles declarado; no hay soporte multilingue verificado.
- La deteccion de irrelevancia empeoro tras GRPO (66,22 % frente a 72,91 % del adaptador SFT), por lo que puede invocar herramientas cuando no deberia en un tercio de los casos.
- Riesgo de alucinacion en nombres de funciones o argumentos fuera del conjunto entrenado, aunque la exactitud de nombre de funcion es alta (97,64 %) en el holdout evaluado.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse antes de produccion.
- Requiere cargar el modelo base Qwen2.5-0.5B-Instruct ademas del adaptador; no es un modelo autonomo.
- Las metricas xLAM y BFCL son agregados propios del estudio, no directamente comparables con resultados publicados de terceros.
- Contexto maximo no documentado en la informacion disponible; asumir el del modelo base sin garantia.
- Modelo de investigacion con 37 descargas y 0 likes: no hay validacion independiente de su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-grpo1320-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador SFT intermedio: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-lora
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
