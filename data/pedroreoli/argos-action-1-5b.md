# pedroreoli/argos-action-1.5b

## Resumen

Argos-Action-1.5B es un adaptador LoRA de investigacion construido sobre Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el autor independiente pedroreoli. Su proposito es actuar como politica de accion de un solo turno sobre arboles de accesibilidad semanticos (AXTree y Windows UIA), es decir, traducir el estado de una interfaz grafica a una llamada de herramienta estructurada dentro del protocolo MCP (Model Context Protocol). No es un modelo de proposito general, sino un prototipo experimental orientado a computer-use y automatizacion de escritorio.

El adaptador emplea LoRA con rango 16 y alpha 32 sobre el checkpoint base de 1.5B parametros, y se distribuye como pesos PEFT en safetensors. La model card documenta un proceso de evaluacion interna con dos variantes experimentales: LoRA v1 (el adaptador raiz) y LoRA v2, ademas de una continuacion denominada evidence adapter. Ninguna de las variantes experimentales supero el criterio de escalado fijado por el autor, por lo que el artefacto debe considerarse un prototipo de investigacion y no un modelo listo para produccion.

La relevancia actual reside en su enfoque de defensa en profundidad: el modelo propone acciones, pero un SafetyPolicyEngine deterministico las valida antes de la ejecucion, y el ejecutor es quien aplica la detencion. Este diseno separa la prediccion del modelo de la aplicacion efectiva de acciones, un patron relevante para quien investigue agentes de interfaz de usuario con modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 1.5B en el modelo base; el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 montado sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El adaptador se entrena para producir respuestas con un esquema estricto compuesto por tres campos: thought, tool_call y verification_predicate. El entrenamiento se realizo sobre el dataset pedroreoli/argos-computer-use-mcp, con 1.700 filas de entrenamiento y 321 actualizaciones de optimizador en una Tesla T4 para la variante v2.

La evaluacion descrita en la model card emplea 72 casos sinteticos con un prompt explicito comun. El adaptador raiz (LoRA v1) alcanzo 42/72 esquemas validos y 12/72 acciones exactas; la variante v2 alcanzo 72/72 esquemas validos y 35/72 acciones exactas, con 6/36 escalados validos y 0/36 escalados innecesarios. El criterio de escalado exigia 33/36 escalados validos, como maximo 3/36 innecesarios y 33/36 respuestas accionables con esquema valido; v2 solo cumplio el ultimo requisito, por lo que quedo como checkpoint experimental. La continuacion evidence adapter anadio el registro explicito del objetivo, el estado del control y las opciones disponibles antes de proponer la accion, y obtuvo 51/72 acciones exactas frente a 34/72 de v2, con 25/36 escalados correctos pero 10/36 innecesarios. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de llamadas de herramienta estructuradas con esquema fijo (thought, tool_call, verification_predicate) sobre arboles de accesibilidad.
- Politica de accion de un solo turno para interfaces graficas: pulsaciones de teclas, clics y seleccion de opciones.
- Escalado controlado: el modelo puede proponer detener la ejecucion cuando detecta condiciones que lo requieren.
- Soporte del protocolo MCP (Model Context Protocol) como formato de comunicacion de acciones.
- Integracion con un gateway de seguridad deterministico (SafetyPolicyEngine) que valida las propuestas antes de ejecutarlas.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de tareas de escritorio en Windows: el modelo interpreta el arbol UIA de una aplicacion y propone la accion siguiente (pulsar un atajo, seleccionar una opcion), adecuado por su entrenamiento especifico en AXTree y UIA.
- Agentes de computer-use con validacion previa: se puede integrar como capa de propuesta de acciones dentro de un pipeline MCP donde un motor deterministico filtre las acciones peligrosas antes de ejecutarlas.
- Pruebas de accesibilidad automatizadas: el modelo puede recorrer el arbol de accesibilidad de una interfaz y generar acciones de navegacion para validar que los controles son alcanzables.
- Investigacion sobre modelos pequenos como politica de accion: sirve como referencia reproducible para estudiar la generalizacion de formato en SLM de 1.5B frente a modelos base sin adaptar.
- Generacion de trazas de interaccion para entrenamiento: las respuestas con esquema estructurado pueden usarse para construir datasets de acciones etiquetadas en dominios sinteticos.
- Prototipado de asistentes de automatizacion con requisitos de latencia baja: al ser un adaptador sobre 1.5B, el coste de inferencia es reducido frente a modelos mayores, lo que facilita iterar en hardware modesto como una T4.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion interna del autor sobre 72 casos sinteticos con prompt explicito.

| Checkpoint | Esquema valido | Accion exacta | Escalado valido | Escalado innecesario |
|---|---:|---:|---:|---:|
| Qwen2.5-1.5B-Instruct (base) | 15/72 | 6/72 | 0/36 | 0/36 |
| LoRA v1 | 42/72 | 12/72 | 0/36 | 1/36 |
| LoRA v2 experimental | 72/72 | 35/72 | 6/36 | 0/36 |
| Evidence adapter (continuacion de v2) | 36/36 accionables | 51/72 | 25/36 | 10/36 |

Ademas, la model card reporta que el adaptador v1 alcanzo 121/132 (91.7%, intervalo de Wilson al 95% [0.857, 0.953]) de conformidad estricta de esquema sobre 132 tarjetas de holdout no vistas, frente a 0/132 del modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 1.5B en precision completa requiere aproximadamente 3 GB de pesos, y en cuantizacion de 8 bits o 4 bits cabe holgadamente en GPUs de consumo.
- GPU recomendadas: la evaluacion documentada se ejecuto en una Tesla T4; tambien es viable en RTX 3090, RTX 4090 y GPUs con 8 GB o mas.
- Cabe en GPU de consumo: si, dado el tamano del modelo base de 1.5B.
- Opciones de despliegue: PEFT para cargar el adaptador (PeftModel.from_pretrained con el subfolder correspondiente); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argos-Action-1.5B | 1.5B + LoRA | no disponible | Politica de accion UI sobre AXTree/MCP | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible | Modelo instructivo de proposito general | apache-2.0 | Hugging Face |
| Alternativas especializadas en computer-use | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros modelos especializados en computer-use de tamano similar no esta disponible en la informacion proporcionada. El unico contraste documentado es contra su propio modelo base, sobre el que el adaptador mejora la conformidad de esquema (42/72 frente a 15/72 en v1; 72/72 en v2).

## Limitaciones y advertencias

- Prototipo de investigacion: ninguna variante supero el criterio de escalado del autor; v2 fallo los requisitos de escalado valido e innecesario, y el evidence adapter tampoco los cumplio.
- Cobertura de herramientas incompleta: la variante v1 no incluyo ejemplos de scroll ni de select_option en el split de entrenamiento, lo que limita su generalizacion a esas acciones.
- Sesgo de dominio: el entrenamiento se realizo sobre dominios sinteticos, y los seis casos de escalado por opcion ausente seguian fallando en el evidence adapter.
- Riesgo de alucinacion de acciones: el modelo puede proponer acciones no validas o innecesarias; por diseno, la seguridad depende del SafetyPolicyEngine y del ejecutor, no del modelo.
- Idioma: soporte documentado unicamente en ingles.
- Evaluacion offline: los resultados miden propuestas, no ejecucion real; el resultado de 60/60 corresponde a intercepcion simulada del bridge.
- Licencia apache-2.0: permite uso comercial, pero el estado experimental del adaptador desaconseja su despliegue en produccion sin validacion adicional.
- No se documentan sesgos demograficos ni de otro tipo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pedroreoli/argos-action-1.5b
- Dataset: https://huggingface.co/datasets/pedroreoli/argos-computer-use-mcp
- Demo (Space): https://huggingface.co/spaces/pedroreoli/argos-action-demo
- Evaluacion en Kaggle: https://www.kaggle.com/code/pedroreoli/argos-holdout-v2-eval-of-a-1-5b-ui-action-model
- Articulo tecnico (Medium): https://medium.com/@pedrosousa2160/meu-script-disse-100-ele-s%C3%B3-tinha-validado-o-gerador-d7433b381927
- Repositorio GitHub: https://github.com/PedroReoli/argos-action
- Whitepaper de arquitectura y seguridad: https://github.com/PedroReoli/argos-action/blob/master/docs/ARCHITECTURE_AND_SAFETY_V2.md
- Protocolo de validacion v2: https://github.com/PedroReoli/argos-action/blob/master/docs/V2_VALIDATION.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
