# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd1760-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd1760-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador especializa al modelo base en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la peticion del usuario. Se entrena en dos fases: primero 8.400 actualizaciones de supervised fine-tuning (SFT) y despues 1.760 actualizaciones de on-policy distillation (OPD) usando como profesor congelado Qwen/Qwen2.5-3B-Instruct.

El modelo resuelve un problema concreto: que un modelo pequeno de 0,5B parametros genere llamadas a funciones con el formato correcto y, al mismo tiempo, no invente llamadas cuando ninguna herramienta disponible encaja. La evaluacion del autor muestra que la fase OPD mejora la precision de llamada exacta (BFCL single-turn del 46,24% al 58,95%) y lleva la relevancia al 100%, aunque a costa de una caida fuerte en la deteccion de irrelevancia (del 88,59% al 15,68%).

Es relevante porque demuestra que es posible especializar un modelo de 0,5B en una tarea de agentes con hardware de consumo y en menos de 2 horas de entrenamiento. El adaptador se distribuye como pesos PEFT (safetensors) y requiere cargarse sobre el modelo base original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5B (modelo base) + adaptador LoRA (tamano no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens; la evaluacion usa un limite de prompt de 640 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros. La innovacion no esta en la arquitectura sino en el procedimiento de post-entrenamiento: una primera fase de SFT con 8.400 actualizaciones sobre el dataset uygarkurt/xlam-tool-calling-mixed, seguida de una fase de on-policy distillation con 1.760 actualizaciones. En la fase OPD, el estudiante (el adaptador SFT) genera sus propias respuestas y aprende de las probabilidades por token que produce el profesor congelado Qwen2.5-3B-Instruct sobre esas mismas respuestas.

El tiempo total de entrenamiento reportado es de 1,9 horas (1,3 horas para SFT y 0,6 horas para OPD), excluyendo carga de modelos, preparacion de datos y evaluacion externa. El dataset mezcla ejemplos de tool calling con ejemplos de abstención, lo que explica el objetivo dual del adaptador. No se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de llamadas a funciones en formato estructurado (tool calling / function calling).
- Abstención explicita cuando las herramientas ofrecidas no son relevantes para la peticion.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y matematicas elementales, limitados por el tamano del modelo base.
- Soporte de conversaciones multi-turno segun las capacidades del modelo base.
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso complejos.

## Casos de uso

- Enrutamiento de herramientas en asistentes: el adaptador puede decidir que funcion invocar entre un conjunto ofrecido y abstenerse si ninguna encaja, lo que resulta util en pipelines de agentes con catalogos de herramientas cambiantes.
- Clasificacion de intenciones con salida estructurada: al generar llamadas a funciones en formato JSON, se puede usar como primer eslabon de un pipeline que derive la peticion al servicio adecuado.
- Filtrado de peticiones fuera de dominio: la capacidad de abstención permite descartar consultas que no corresponden a ninguna herramienta disponible antes de invocar sistemas costosos.
- Prototipado rapido en hardware de consumo: al partir de un modelo de 0,5B, cabe en GPUs modestas y permite iterar sobre esquemas de tool calling sin infraestructura dedicada.
- Extraccion de parametros de consultas de usuario: el modelo puede mapear lenguaje natural a argumentos de funciones, util para formularios o APIs internas.
- Educacion e investigacion en post-entrenamiento: sirve como caso de estudio reproducible de SFT + OPD sobre un modelo pequeno, con codigo en Post-Training Lab.
- Evaluacion de robustez de esquemas de herramientas: permite comparar como responde un modelo pequeno ante herramientas relevantes e irrelevantes en pruebas de regresion.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentajes; la primera fila es el adaptador SFT inicial y la segunda el adaptador SFT + OPD final):

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 8.400 | 37,91% | 18,00% | 29,21% | 74,51% | 88,18% | 46,24% | 55,56% | 88,59% |
| SFT + OPD 1.760 | 38,46% | 18,40% | 30,31% | 73,53% | 90,49% | 58,95% | 100,00% | 15,68% |

Notas del autor: xLAM ETC es exactitud exacta de llamada; xLAM FNA es exactitud del nombre de funcion. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 descartados por el limite de 640 tokens de prompt. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a subconjuntos seleccionados. IFEval usa exactitud estricta a nivel de prompt. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B ocupa aproximadamente 1 GB en FP16; con cuantizacion de 4 bits puede bajar de 0,5 GB. El adaptador LoRA anade un consumo marginal no cuantificado en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente para el modelo base en FP16; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI son viables tras la fusion, aunque no se documentan configuraciones especificas.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo se realizo en 1,9 horas, lo que sugiere que la inferencia es viable en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | no disponible (base: 32.768) | Tool calling + abstención via SFT + OPD | no disponible | Hugging Face (PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Modelo generalista | Apache 2.0 (segun el modelo base) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Modelo generalista, usado como profesor | Apache 2.0 (segun el modelo base) | Hugging Face |
| Adaptador SFT previo del mismo autor | 0,5B | no disponible | Tool calling sin OPD | no disponible | Hugging Face (PEFT) |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada mas alla de las cifras del adaptador SFT previo incluidas en la tabla de benchmarks.

## Limitaciones y advertencias

- La fase OPD mejora la relevancia (100%) pero degrada gravemente la deteccion de irrelevancia (del 88,59% al 15,68%), lo que indica un sesgo hacia invocar herramientas aunque no proceda.
- El modelo base de 0,5B tiene capacidad limitada de razonamiento: MMLU del 38,46% y MATH-500 del 18,40%.
- Riesgo de alucinacion en argumentos de funciones y en texto generado, acentuado por el tamano reducido del modelo.
- Idioma declarado unicamente ingles; el rendimiento en castellano no esta documentado.
- La licencia no esta disponible en la informacion proporcionada, por lo que el uso comercial debe verificarse antes de desplegar.
- El limite de prompt usado en la evaluacion es de 640 tokens, lo que descarta 743 ejemplos del split de test; el comportamiento con prompts mas largos no esta evaluado.
- Las metricas de BFCL y xLAM son agregados propios del estudio, no resultados oficiales de los benchmarks.
- El adaptador requiere cargarse sobre el modelo base Qwen2.5-0.5B-Instruct original; no es un modelo autonomo.
- El repositorio tiene un tamano reportado de 0,0 GB, lo que puede indicar que los pesos no estan completamente subidos o que el tamano no se ha actualizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd1760-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor usado en OPD: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-lora
- Repositorio de codigo Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
