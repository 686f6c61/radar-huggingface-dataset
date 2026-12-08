# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd880-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd880-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen. El adaptador especializa un modelo de 0,5 mil millones de parametros en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas son irrelevantes, un comportamiento critico para pipelines de agentes que no deben invocar funciones al azar.

El entrenamiento combina dos fases: 11.200 actualizaciones de supervised fine-tuning (SFT) seguidas de 880 actualizaciones de on-policy distillation (OPD) sobre el dataset uygarkurt/xlam-tool-calling-mixed. En la fase OPD el estudiante aprende de las probabilidades por token de un profesor congelado, Qwen2.5-3B-Instruct, sobre sus propias respuestas generadas. Todo el proceso se completo en 2,1 horas de entrenamiento en una GPU de consumo, segun el paper asociado.

El interes del modelo es metodologico mas que de rendimiento bruto: demuestra que un adaptador pequeno puede mejorar de forma medible la precision de llamadas a funciones (BFCL single-turn del 54,28% al 58,31%) y la deteccion de relevancia (83,33% al 94,44%) con apenas 0,3 horas adicionales de OPD, aunque a costa de degradar la deteccion de irrelevancia (del 72,91% al 35,92%). Es un artefacto de investigacion para estudiar el equilibrio entre invocar herramientas y abstenerse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango bajo, numero exacto no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el limite practico usado en evaluacion fue de 640 tokens de prompt) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El adaptador LoRA introduce matrices de bajo rango entrenables sobre las capas del modelo base, que permanece congelado. El entrenamiento se realizo con la libreria PEFT y el framework Post-Training Lab del propio autor.

La primera fase aplica 11.200 actualizaciones de SFT sobre el dataset mixto de tool calling uygarkurt/xlam-tool-calling-mixed (1,8 horas). La segunda fase aplica 880 actualizaciones de on-policy distillation (0,3 horas): el estudiante genera respuestas, y un profesor congelado Qwen2.5-3B-Instruct proporciona la distribucion de probabilidad por token que sirve de objetivo de destilacion. Esta combinacion SFT + OPD es la innovacion principal del trabajo: la destilacion on-policy alinea al estudiante con el profesor sobre su propia distribucion de estados, en lugar de sobre datos fijos. El entrenamiento completo se ejecuto en una GPU de consumo, segun el paper citado (Research Square, DOI 10.21203/rs.3.rs-11540864/v1).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado, entrenado especificamente sobre el dataset xLAM mezclado.
- Abstención ante herramientas irrelevantes: capacidad entrenada de no invocar funciones cuando ninguna de las ofrecidas es pertinente.
- Razonamiento basico y matematicas elementales, con rendimiento limitado por el tamano del modelo.
- Seguimiento de instrucciones a nivel basico (IFEval prompt-level strict del 27,91%).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado de agentes con tool calling en local: el adaptador permite experimentar con seleccion de funciones y abstención en una GPU de consumo, sin coste de API, antes de escalar a modelos mayores.
- Investigacion sobre destilacion on-policy: sirve como referencia reproducible de como la OPD afecta al equilibrio entre invocar y abstenerse en modelos pequenos.
- Enrutamiento de funciones en pipelines de bajo coste: dado un conjunto de herramientas, el modelo decide cual invocar o si no invocar ninguna, con una precision de nombre de funcion del 96,58% en el split de test del dataset.
- Filtrado de consultas fuera de dominio en asistentes: la mejora en deteccion de relevancia (94,44%) permite descartar consultas que no corresponden a ninguna herramienta disponible antes de llamar a un modelo mayor.
- Educacion y demos de fine-tuning: el par SFT/OPD publicado permite comparar ambos adaptadores y entender el impacto de la segunda fase con datos concretos.
- Generacion de esqueletos de llamadas a API en entornos de prueba: util para generar ejemplos sinteticos de tool calls que luego se validan o corrigen con modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; xLAM sobre el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt):

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 11.200 (adaptador inicial) | 38,36% | 16,20% | 27,36% | 81,46% | 96,98% | 54,28% | 83,33% | 72,91% |
| SFT + OPD 880 (este adaptador) | 38,58% | 16,40% | 27,91% | 80,91% | 96,58% | 58,31% | 94,44% | 35,92% |

La fase OPD mejora BFCL single-turn (+4,03 puntos) y relevancia (+11,11 puntos), mantiene practicamente iguales MMLU, MATH-500, IFEval y xLAM FNA, y degrada notablemente la deteccion de irrelevancia (-37 puntos). No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA el consumo adicional es minimo. En cuantizacion de 4 bits cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM y TGI para servir el modelo fusionado, llama.cpp/Ollama tras fusionar y convertir a GGUF. El adaptador debe fusionarse con el modelo base antes de usar motores que no soporten PEFT nativamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA SFT/OPD) | 0,5B | no disponible | Especializado (BFCL 58,31%) | no disponible | Hugging Face, 47 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (segun Qwen) | Generico, sin especializacion | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| Adaptador SFT 11.200 del mismo autor | 0,5B | no disponible | Especializado (BFCL 54,28%) | no disponible | Hugging Face |

La comparacion con otros adaptadores de tool calling de tamano similar no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es la especializacion en tool calling y abstención, con una ligera perdida esperable en capacidades generales (MMLU 38,58% es bajo en terminos absolutos).

## Limitaciones y advertencias

- Modelo muy pequeno (0,5B): MMLU del 38,58% y MATH-500 del 16,40% indican capacidad de razonamiento limitada; no es adecuado para tareas que requieran conocimiento amplio o matematicas complejas.
- La fase OPD reduce drasticamente la deteccion de irrelevancia (del 72,91% al 35,92%): el modelo tiende a invocar herramientas aunque no sean pertinentes, lo que puede provocar llamadas erroneas en produccion.
- Solo soporta ingles segun la model card.
- Licencia no disponible: no se puede confirmar el uso comercial; consultar con el autor antes de desplegar en produccion.
- Los benchmarks xLAM y BFCL son agregados propios del estudio, no resultados oficiales de los benchmarks, y el conjunto de evaluacion omite 743 ejemplos por el limite de 640 tokens de prompt.
- Riesgo de alucinacion en nombres de funciones y argumentos fuera de la distribucion del dataset de entrenamiento.
- El adaptador requiere cargarse sobre el modelo base Qwen2.5-0.5B-Instruct; no es un modelo autonomo.
- Sesgos: no documentados en la model card; hereda los del modelo base y del dataset xLAM mezclado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd880-lora
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper: https://doi.org/10.21203/rs.3.rs-11540864/v1
