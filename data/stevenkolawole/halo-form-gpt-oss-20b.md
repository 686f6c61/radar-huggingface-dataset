# stevenkolawole/halo-form-gpt-oss-20b

## Resumen

`stevenkolawole/halo-form-gpt-oss-20b` es un ajuste fino de `openai/gpt-oss-20b`, un modelo de lenguaje de 20.914.757.184 parametros (~20,9 B) publicado por el usuario stevenkolawole en el marco de la competicion Halo (track `ft-gpt-oss`). El objetivo es especializar el modelo base en la generacion de programas en FORM, un lenguaje de algebra simbolica, de modo que resuelva tareas matematicas con menos tokens de razonamiento y mayor tasa de exito que el modelo original.

El ajuste se realizo con LoRA (rango 64, alpha 128, sobre proyecciones de atencion y de expertos) fusionado en pesos bf16, y se entreno con un guia de escritura de FORM de unas 2.800 palabras que debe colocarse en el system prompt. Segun la model card, con esa guia el modelo alcanza un 66,5 % en las 727 tareas publicas de FORM-bench frente al 49,8 % del `gpt-oss-20b` original con la misma guia, y reduce el coste a 2.615 tokens por tarea resuelta frente a 6.241.

Es relevante porque demuestra que un ajuste fino ligero sobre un modelo abierto de ~21 B puede mejorar de forma sustancial una habilidad simbolica concreta sin degradar capacidades generales (MATH, MMLU-Pro, BFCL v3 e IFEval se mantienen o mejoran ligeramente). La licencia Apache 2.0 facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), heredada de `openai/gpt-oss-20b`; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa hasta 12.288 tokens nuevos de generacion) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con mezcla de expertos de ~20,9 B de parametros totales. Sobre el se aplico un LoRA de rango 64 y alpha 128 en las proyecciones de atencion y de expertos, que posteriormente se fusiono en los pesos bf16, de modo que la inferencia no requiere adaptadores separados y se carga igual que el modelo base.

El entrenamiento fue un ajuste supervisado (SFT) con el entrenador de Halo (semilla 0), detenido tras la epoca 2 de 3 por ser la mejor puntuacion en 500 tareas reservadas mas dificiles. El dataset `stevenkolawole/halo-form-sft-gpt-oss-20b` contiene 4.987 filas: 1.530 respuestas FORM que se ejecutaron correctamente y 3.457 filas de replay general para preservar capacidades. No se menciona RLHF ni DPO. La innovacion principal es el uso de un guia de escritura de FORM en el system prompt durante el entrenamiento y la evaluacion, lo que reduce el numero de tokens de razonamiento necesarios por tarea resuelta.

## Capacidades

- Generacion de programas en FORM, lenguaje de algebra simbolica, guiada por un documento de system prompt de ~2.800 palabras.
- Razonamiento matematico simbolico: 66,5 % en FORM-bench con guia (frente a 49,8 % del base con guia); 74,1 % si se permite un mensaje de error de FORM por intento.
- Razonamiento matematico general: 95,0 % en MATH Level 5 (base: 93,1 %).
- Conocimiento general: 69,4 % en MMLU-Pro (base: 68,6 %).
- Tool calling / function calling: 92,0 % en BFCL v3 (base: 90,4 %).
- Seguimiento de instrucciones: 82,4 % en IFEval (base: 78,6 %).
- Modo de razonamiento configurable mediante "reasoning effort" (la evaluacion usa nivel medium).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Resolucion simbolica de problemas matematicos: el modelo genera programas FORM que se ejecutan con un checker (FORM 5.0.2) para obtener la respuesta; es adecuado porque la verificacion por ejecucion elimina parte de las alucinaciones numericas.
- Tutoria o asistencia matematica con verificacion: colocar el guia en el system prompt y dejar que el modelo produzca el programa FORM, que el sistema valida antes de mostrar la solucion al usuario.
- Generacion de codigo algebraico en pipelines de evaluacion automatica: integrar el modelo en un bucle que ejecute el FORM generado y reintente con el mensaje de error (hasta un reintento sube la tasa a 74,1 %).
- Agentes con tool calling: su 92,0 % en BFCL v3 permite usarlo como planificador que invoca herramientas externas, incluido un ejecutor de FORM como herramienta.
- Clasificacion y extraccion con instrucciones estrictas: el 82,4 % en IFEval lo hace apto para tareas de formato controlado en produccion.
- Razonamiento con presupuesto de tokens ajustado: al necesitar 2.615 tokens por tarea resuelta frente a 6.241 del base, reduce coste en despliegues de alto volumen.
- Investigacion en ajuste fino de modelos abiertos: sirve como referencia reproducible (codigo y config en la rama `ft-gpt-oss` del repositorio de Halo) para especializar modelos MoE en dominios simbolicos.

## Benchmarks y rendimiento

Datos de la model card: una pasada sobre las 727 tareas publicas de FORM-bench, 3 intentos muestreados por tarea (2.181 respuestas), reasoning effort medium, FORM 5.0.2 como checker, vLLM 0.32, temperatura 1,0 y maximo de 12.288 tokens nuevos.

| Benchmark | gpt-oss-20b sin guia | gpt-oss-20b con guia | Este modelo con guia |
|---|---|---|---|
| FORM-bench (727 tareas) | 19,3 % | 49,8 % | 66,5 % |
| FORM-bench con 1 reintento por error | no disponible | no disponible | 74,1 % |
| Tareas reservadas (500, mas dificiles) | no disponible | no disponible | 22,8 % (base: 8,3 %) |
| Tokens por tarea resuelta | no disponible | no disponible | 2.615 (base: 6.241) |
| MATH Level 5 | no disponible | no disponible | 95,0 % (base: 93,1 %) |
| MMLU-Pro | no disponible | no disponible | 69,4 % (base: 68,6 %) |
| BFCL v3 | no disponible | no disponible | 92,0 % (base: 90,4 %) |
| IFEval | no disponible | no disponible | 82,4 % (base: 78,6 %) |

La mejora en FORM-bench es de +16,7 puntos sobre el base con guia, con intervalo de confianza del 95 % emparejado de +14,1 a +19,3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de ~20,9 B en bf16 requiere del orden de 42 GB de pesos mas KV cache; el tamano del repositorio es de 41,9 GB.
- GPU recomendadas: no disponible. Por tamano de pesos, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU; en consumer GPU solo cabria con cuantizacion, que no esta documentada en la model card.
- Opciones de despliegue: la evaluacion oficial usa vLLM 0.32; al cargarse como `openai/gpt-oss-20b` con transformers, en principio es compatible con cualquier runtime que soporte ese modelo base (llama.cpp, Ollama, TGI), aunque no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles. Si se conoce el coste en tokens por tarea resuelta (2.615 frente a 6.241 del base), lo que implica aproximadamente un 58 % menos de tokens generados por tarea resuelta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FORM-bench con guia | MATH L5 | BFCL v3 | Licencia |
|---|---|---|---|---|---|---|
| halo-form-gpt-oss-20b | ~20,9 B | no disponible | 66,5 % | 95,0 % | 92,0 % | Apache 2.0 |
| openai/gpt-oss-20b | ~20,9 B | no disponible | 49,8 % | 93,1 % | 90,4 % | Apache 2.0 |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es contra su modelo base; no hay datos de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el guia de escritura de FORM (~2.800 palabras) en el system prompt; sin el, el rendimiento cae drasticamente (49,8 % del base sin guia frente a 19,3 %).
- El 66,5 % en FORM-bench implica que aproximadamente un tercio de las tareas no se resuelven en un intento; en tareas reservadas mas dificiles la tasa baja al 22,8 %.
- Riesgo de alucinacion en la generacion de programas FORM: se mitiga ejecutando el programa con el checker, no confiando solo en el texto generado.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue especifico.
- Longitud de contexto no documentada; la evaluacion limita la generacion a 12.288 tokens nuevos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/gpt-oss-20b` y del dataset de entrenamiento.
- El modelo se publico en el marco de una competicion (Halo, track `ft-gpt-oss`); no hay evidencia de validacion en produccion ni de mantenimiento continuado.
- El repositorio ocupa 41,9 GB en bf16, lo que exige infraestructura de GPU de gama alta para inferencia sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stevenkolawole/halo-form-gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de SFT: https://huggingface.co/datasets/stevenkolawole/halo-form-sft-gpt-oss-20b
- Dataset FORM-bench: https://huggingface.co/datasets/rakab/FORM-bench
- Guia de escritura de FORM (`long_guide.md`): https://github.com/stevenkolawole/halo/blob/ft-gpt-oss/runs/form_test/guides/long_guide.md
- Repositorio de Halo (rama `ft-gpt-oss`): https://github.com/stevenkolawole/halo
- Writeup del proyecto: https://huggingface.co/spaces/stevenkolawole/halo-writeup
