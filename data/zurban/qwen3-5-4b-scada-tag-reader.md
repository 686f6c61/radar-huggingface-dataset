# Zurban/qwen3.5-4b-scada-tag-reader

## Resumen

Qwen3.5-4B SCADA tag reader es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B por el usuario Zurban para la competición White Circle Halo (pista de post-entrenamiento ft-hf). Su tarea es muy concreta: leer los nombres crudos de etiquetas (tags) de plantas solares y eolicas y mapearlos a un catalogo fijo de pares `measure||equipment`, absteniendose cuando ningun candidato encaja. El adaptador transforma el modelo generativo en un clasificador de eleccion cerrada: dado un prompt en frances con el patron de la etiqueta, hasta tres ejemplos y 50 pares candidatos etiquetados con una letra, los logits en la posicion de respuesta restringidos a esas letras producen en un solo pase forward la eleccion, una probabilidad por opcion y una confianza.

El modelo resuelve un problema tipico de integracion de datos en el sector energetico: la normalizacion semantica de nombres de etiquetas SCADA heterogeneos hacia un referencial comun. La relevancia practica esta en el salto de rendimiento reportado: sobre 45 plantas fuera del split de entrenamiento, la precision por etiqueta pasa de 0,370 en el modelo base a 0,925 con el adaptador, y de 0,173 a 0,712 en patrones de etiqueta nunca vistos durante el entrenamiento.

El adaptador se distribuye como pesos PEFT (safetensors) de 0,3 GB, con licencia Apache 2.0, y esta pensado exclusivamente para esta tarea de lectura de eleccion cerrada, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen/Qwen3.5-4B |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un subconjunto no especificado (r 32, alpha 64, todas las capas lineales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales del modelo base Qwen3.5-4B. El entrenamiento se realizo con Halo SFT (configuracion `qwen3.5-4b-scada-jev-lora.yaml`), con learning rate 2e-4, scheduler coseno, 16 filas por paso, 2.300 pasos y semilla 2, sobre una unica GPU RTX PRO 6000 durante 81 minutos.

El dataset de entrenamiento es Zurban/scada-tag-reader-train: 40.617 familias de etiquetas anonimizadas mas 6.000 filas de auto-replay (prompts generales respondidos por el modelo base) para preservar las capacidades generales del modelo. El formato de prompt en frances incluye el patron de la etiqueta (digitos reemplazados), hasta tres etiquetas de ejemplo y 50 pares candidatos, cada uno con una letra de un solo token; la letra `Z` representa "ninguno de ellos". La innovacion clave es el uso de los logits restringidos a las letras de opcion en la posicion de respuesta, lo que convierte un modelo generativo en un clasificador calibrado en un solo pase forward, siguiendo el diseno de Jev, el modelo de decision System One de TypeSafe AI.

## Capacidades

- Lectura y normalizacion de nombres de etiquetas SCADA de plantas solares y eolicas hacia pares `measure||equipment` de un catalogo fijo.
- Abtencion explicita cuando ningun candidato del catalogo encaja (opcion `Z`).
- Salida de eleccion cerrada con probabilidad por opcion y confianza en un unico pase forward.
- Procesamiento de familias de etiquetas que comparten patron (digitos reemplazados).
- Capacidades generales del modelo base preservadas parcialmente mediante auto-replay (razonamiento, conocimiento general, matematicas basicas).
- Soporte de tool calling / function calling: no disponible como capacidad especifica del adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador esta disenado para una unica decision de eleccion cerrada.
- Capacidades multilingues: limitadas al frances en la tarea objetivo.
- Capacidades especiales: modo de decision calibrado con abtencion, no un modo de razonamiento extendido.

## Casos de uso

- Normalizacion de inventarios SCADA en plantas solares y eolicas: el adaptador mapea nombres de etiqueta heterogeneos a un referencial comun `measure||equipment`, lo que permite consolidar datos de multiples plantas en un unico modelo de datos.
- Integracion de sistemas de monitorizacion energetica: al leer etiquetas crudas y devolver pares normalizados con confianza, facilita la ingesta automatica en plataformas de historizacion y analitica.
- Migracion de referenciales de etiquetas: durante una actualizacion del catalogo de una planta, el adaptador puede proponer el mapeo de etiquetas existentes al nuevo referencial y marcar con abtencion las que requieren revision manual.
- Validacion y control de calidad de datos: la probabilidad por opcion y la confianza permiten filtrar automaticamente los mapeos de baja certeza y derivarlos a un operador humano.
- Deteccion de etiquetas fuera de catalogo: la opcion de abtencion (`Z`) senala etiquetas que no encajan en el referencial, lo que ayuda a identificar sensores o equipos no documentados.
- Procesamiento por lotes de familias de etiquetas: al agrupar etiquetas por patron, el adaptador puede procesar grandes volumenes de etiquetas de una planta en un solo pase por familia, con un coste de inferencia bajo sobre una GPU consumer o profesional.
- Asistencia a ingenieros de datos en el sector energetico: como componente de un pipeline de preprocesamiento que sugiere mapeos y confianzas antes de la revision humana.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 45 plantas fuera del split de entrenamiento (precision por etiqueta; la abtencion cuenta como acierto en etiquetas fuera del catalogo):

| Metrica | Modelo base | Adaptador |
|---|---|---|
| Patrones de etiqueta nunca vistos en entrenamiento (11.977 etiquetas) | 0,173 | 0,712 |
| Todas las familias de las 45 plantas (62.235 etiquetas) | 0,370 | 0,925 |
| MMLU (lm-evaluation-harness) | 76,0 | 75,2 |
| GSM8K (lm-evaluation-harness) | 90,8 | 91,2 |
| IFEval (lm-evaluation-harness) | 80,2 | 78,7 |

El rendimiento en tareas generales se mantiene practicamente intacto tras el ajuste, con una ligera caida en MMLU e IFEval y una ligera mejora en GSM8K. No se han publicado en la informacion disponible resultados comparativos con sistemas de produccion del operador ni con modelos generalistas grandes en los mismos prompts, aunque la model card menciona que el writeup incluye esa comparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros, por lo que en fp16 requiere aproximadamente 8 GB solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se realizo en una RTX PRO 6000; para inferencia, una GPU con al menos 16 GB de VRAM es un punto de partida razonable para el modelo base en fp16, y menos si se cuantiza.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 16-24 GB (RTX 4090, RTX 3090) en fp16, y en tarjetas de 8-12 GB con cuantizacion del modelo base; no se especifican requisitos exactos en la model card.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el modelo base; el script de evaluacion `competition/scada/eval/eval_scada_jev.py` de la rama de submission es la via documentada. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el diseno de eleccion cerrada en un unico pase forward sugiere una latencia baja por familia de etiquetas, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con modelos de la misma categoria (adaptadores de normalizacion de etiquetas SCADA u otros clasificadores de eleccion cerrada). La model card menciona una comparacion con los sistemas de produccion del operador y con modelos generalistas grandes en los mismos prompts, pero no se incluyen los datos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B SCADA tag reader (este adaptador) | 4B base + LoRA | no disponible | 0,925 en 45 plantas; 0,712 en patrones no vistos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 0,370 en 45 plantas; 0,173 en patrones no vistos | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los patrones de etiqueta solar no vistos en entrenamiento siguen siendo dificiles: precision de 0,690 en ese subconjunto.
- Las etiquetas siguen el referencial de un unico operador y una convencion de etiquetado fijada para la competicion; la generalizacion a otros operadores o referenciales no esta garantizada.
- El adaptador esta pensado exclusivamente para esta lectura de eleccion cerrada; no debe usarse como modelo generativo general.
- Idioma limitado al frances en la tarea objetivo; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: mitigado por el diseno de eleccion cerrada y la opcion de abtencion, pero la confianza calibrada debe validarse en el dominio de despliegue.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5-4B y de los datasets utilizados.
- Para produccion, se recomienda umbralizar la confianza y derivar a revision humana los mapeos de baja certeza, especialmente en plantas solares con nomenclatura no vista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zurban/qwen3.5-4b-scada-tag-reader
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Zurban/scada-tag-reader-train
- Dataset de evaluacion: https://huggingface.co/datasets/Zurban/scada-tag-reader-eval
- Script de evaluacion: `competition/scada/eval/eval_scada_jev.py` (rama de submission del repositorio de la competicion)
- Configuracion de entrenamiento: `examples/sft/qwen3_5/qwen3.5-4b-scada-jev-lora.yaml` (Halo)
- Referencia de diseno: Jev, modelo de decision System One de TypeSafe AI (mencionado en la model card; enlace no disponible)
