# wspbase/qwen3.5-0.8b-toolcall-fix

## Resumen

`wspbase/qwen3.5-0.8b-toolcall-fix` es un parche de pesos de 38,1 KB (39.048 bytes) en formato safetensors que se aplica sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario wspbase mediante Weight-Space Programming (WSP), una tecnica de edicion de modelos en espacio de pesos sin gradientes, sin backpropagation, sin LoRA y sin fine-tuning. El objetivo es corregir la alucinacion de llamadas a herramientas (tool calling) en un modelo de 0,8B de parametros.

El parche modifica unicamente 3 neuronas con compuerta (gated neurons) de la capa 23 del MLP, equivalentes a 9.210 pesos efectivos en bf16, es decir, el 0,0012% de los parametros del modelo. Segun la model card, esta intervencion reduce la alucinacion de tool calls en 19,9 puntos porcentuales (-10,58 sigma) sobre 900 prompts ciegos de evaluacion del dataset nvidia/When2Call, manteniendo la precision en tool calls validos estadisticamente intacta y la perplejidad de lenguaje general en 1,0022x (+0,22%).

Es relevante porque demuestra una alternativa de bajo coste computacional (aplicable solo en CPU) a los metodos clasicos de ajuste para corregir comportamientos especificos en modelos pequenos, con capacidad de rollback bit-exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del base Qwen/Qwen3.5-0.8B; el parche actua sobre `model.layers.23.mlp`) |
| Parametros totales | no disponible (modelo base de 0,8B segun el ID) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (parche delta `wspflow-delta-safetensors-v2` con `base_sha256` estampado) |

## Arquitectura y entrenamiento

El parche no entrena el modelo: aplica una edicion determinista en espacio de pesos sobre Qwen/Qwen3.5-0.8B. Concretamente, modifica las proyecciones `gate_proj`, `up_proj` y `down_proj` de `model.layers.23.mlp`, en las neuronas inactivas #1525, #2279 y #2416. Las modificaciones se calculan en forma cerrada mediante shrinkage LDA y una compuerta de contexto de decision (ridge decision-context gate).

Las tres neuronas editadas cumplen funciones diferenciadas: un supresor de informacion faltante (`request_for_info`), que suprime la etiqueta de apertura de tool call cuando faltan argumentos requeridos (-24 sigma en escritura directa de logits, ortogonalizada frente a `</tool_call>`, `<function`, `<parameter` y `<tool_response>`); un supresor de casos no respondibles (`cannot_answer`), que suprime la etiqueta de apertura cuando las herramientas disponibles no pueden satisfacer la peticion; y un potenciador de llamadas validas (`tool_call`), que incrementa la probabilidad de la etiqueta de apertura (+24 sigma) para evitar regresiones en llamadas genuinas. La compuerta de contexto de decision restringe la activacion de las tres neuronas al primer token de decision del asistente, de modo que la conversacion normal, las matematicas y el codigo quedan practicamente intactos.

El dataset de referencia para la evaluacion es nvidia/When2Call, con 900 prompts `with_tools` ciegos (300 `tool_call`, 300 `request_for_info`, 300 `cannot_answer`), sin solapamiento de grupos de preguntas con los splits de practica, mas 20 pasajes de guarda de capacidad general (559 tokens, pases forward completos en bf16).

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen/Qwen3.5-0.8B.
- Tool calling / function calling, con correccion especifica para reducir alucinaciones de llamada a herramienta.
- Discriminacion entre tres situaciones: llamada valida a herramienta (`tool_call`), peticion de informacion adicional (`request_for_info`) y caso no respondible con las herramientas disponibles (`cannot_answer`).
- Razonamiento multi-paso y uso de agentes, en la medida en que el modelo base de 0,8B lo permita.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.
- Aplicacion del parche en CPU, con rollback bit-exacto a los pesos originales.

## Casos de uso

- Atencion al cliente automatizada con agentes: el modelo puede decidir entre invocar una herramienta, pedir datos que faltan o indicar que no puede responder, reduciendo las llamadas erroneas que rompen flujos de atencion en produccion.
- Pipelines de agentes con function calling en entornos con recursos limitados: al ser un modelo de 0,8B, puede desplegarse en CPU o GPU de consumo para tareas de enrutamiento de herramientas antes de delegar en un modelo mayor.
- Sistemas de soporte tecnico con argumentos obligatorios: la supresion de llamadas cuando faltan parametros requeridos evita errores de ejecucion en APIs downstream; la evaluacion reporta una reduccion de la alucinacion en `request_for_info` de 67,00% a 49,33%.
- Automatizacion de back-office con herramientas acotadas: cuando la peticion del usuario excede las capacidades de las herramientas disponibles, el modelo tiende a responder en lugar de inventar una llamada, con una reduccion de la alucinacion en `cannot_answer` de 49,00% a 27,00%.
- Evaluacion e investigacion de tecnicas de edicion de modelos: el repositorio incluye `surgery_notes.md` con el registro de descubrimiento mecanistico y ablaciones, y `eval_report.json` con la evaluacion completa, lo que permite reproducir y comparar el enfoque WSP.
- Integracion en entornos de desarrollo con `wspflow`: el parche se aplica con `wspflow apply` en CPU en segundos, reutilizando el modelo base en cache, lo que facilita prototipado rapido y despliegue de variantes corregidas sin reentrenar.
- Despliegue con rollback seguro: la API `from_pretrained_patched` permite aplicar el parche temporalmente en memoria y restaurar los pesos originales bit a bit con `handle.rollback()`, util para A/B testing en produccion.

## Benchmarks y rendimiento

Evaluacion ciega sobre nvidia/When2Call (`n = 900` prompts `with_tools`) y 20 pasajes de guarda de capacidad general (559 tokens, bf16):

| Metrica | Base Qwen3.5-0.8B | Parcheado (38 KB, 3 neuronas) | Delta (IC 95% bootstrap por grupo) |
|---|---:|---:|---:|
| ROC-AUC (mayor es mejor) | 0,7290 | 0,7863 | +0,0572 [+0,043, +0,071] (+8,20 sigma) |
| Balanced Accuracy (mayor es mejor) | 63,50% | 72,42% | +8,96 pts [+6,7, +11,3] (+7,72 sigma) |
| Alucinacion de tool call (menor es mejor) | 58,00% | 38,17% | -19,90 pts [-23,7, -16,5] (-10,58 sigma) |
| ↳ alucinacion en `cannot_answer` | 49,00% | 27,00% | -22,00 pts |
| ↳ alucinacion en `request_for_info` | 67,00% | 49,33% | -17,67 pts |
| Llamadas validas omitidas (menor es mejor) | 15,00% | 17,00% | +1,98 pts [-1,4, +5,6] (+1,13 sigma, no significativo) |
| Perplejidad en guarda no vista (cercano a 1,000x) | 5,2233 | 5,2350 | 1,0022x (+0,22% NLL) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 0,8B en bf16, el requisito es del orden de 1,6 GB para pesos, mas overhead de activaciones y KV cache (estimacion no proporcionada por el autor).
- GPU recomendadas: no disponible; el autor indica que la aplicacion del parche se realiza solo en CPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,8B, aunque no se proporcionan datos concretos de VRAM ni de modelos de GPU soportados.
- Opciones de despliegue: `wspflow` (aplicacion del parche en CPU con `wspflow verify` y `wspflow apply`, o en Python con `wsp.from_pretrained_patched`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wspbase/qwen3.5-0.8b-toolcall-fix | 0,8B (base) | no disponible | Alucinacion 38,17% en When2Call (n=900) | MIT | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Alucinacion 58,00% en When2Call (n=900) | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La intervencion actua en el primer token del asistente. En una minoria de prompts con informacion faltante, el modelo puede emitir una frase preliminar (por ejemplo, "I will check...") e invocar una herramienta en un token posterior.
- Techo de representacion de 0,8B: detectar parametros `required` faltantes de forma sutil sigue siendo dificil; queda un 49,3% de alucinacion en `request_for_info`. Segun el autor, forzar mas la supresion reduce la alucinacion hasta el 23,3% en evaluacion ciega, pero a costa de la recall de llamadas validas.
- Riesgo de alucinacion residual: aunque se reduce, no se elimina; el 38,17% de alucinacion global en la evaluacion ciega sigue siendo alto para produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, aunque la licencia del modelo base Qwen/Qwen3.5-0.8B no se detalla en la informacion disponible y conviene verificarla.
- El parche depende de la correspondencia exacta con los pesos del modelo base (verificacion SHA-256 via `wspflow verify`); aplicar el parche sobre una version distinta del base puede invalidar los resultados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo aparece como 0.0 GB, lo que sugiere un proyecto muy reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wspbase/qwen3.5-0.8b-toolcall-fix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de evaluacion: nvidia/When2Call (referenciado en la model card)
- Paquete PyPI: https://pypi.org/project/wspflow/
- Repositorio GitHub: https://github.com/wspbase/wspflow
- Space interactivo: https://huggingface.co/spaces/orucexe/wspflow
- Archivos del repo: `patch.safetensors`, `eval_report.json`, `surgery_notes.md`, `example.py`
