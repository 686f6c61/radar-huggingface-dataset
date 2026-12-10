# noffy/hastejev-2m

## Resumen

Haste Jev 2m (Small) es un modelo de pesos abiertos de tipo "decision engine" System-1 desarrollado por el usuario noffy, pensado para rutas de software que necesitan decisiones tipadas bajo un presupuesto de tiempo estricto. No es un modelo generativo ni un chatbot: su funcion es clasificar y enrutar, es decir, elegir entre un conjunto cerrado de opciones (rutas de agente, herramientas, intenciones, acciones de navegador o guardrails previos a la ejecucion). Se publica con licencia Apache-2.0 y pipeline de feature-extraction en Hugging Face.

Tecnicamente es un modelo muy pequeno: 1.826.275 parametros totales, de los cuales 1.416.675 son entrenables y 409.600 corresponden a buffers de tabla hash. Usa una arquitectura de 4 capas con d_model 160 y 4 cabezas de atencion. Su relevancia actual reside en la tendencia a desplegar "kernels" ligeros de enrutamiento junto a modelos grandes, donde la latencia y el coste importan mas que la fluidez del texto generado.

Conviene advertir desde el principio que la propia model card califica los pesos como prototipos posiblemente poco o nada entrenados segun la exportacion, y que las metricas de latencia y precision citadas en la descripcion no estan verificadas. El modelo debe evaluarse sobre datos etiquetados propios antes de considerarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeno (4 capas, d_model 160, 4 cabezas) con buffers de tabla hash |
| Parametros totales | 1.826.275 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, FP16, int8 (weight-only), int4 (packed) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, pytorch_model.bin |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 4 capas con dimension de modelo 160 y 4 cabezas de atencion, complementado con buffers de tabla hash de 409.600 parametros. El total de parametros es 1.826.275, de los cuales 1.416.675 son entrenables. El modelo opera como motor de decision System-1: recibe una peticion y una lista de opciones, y devuelve una decision con una puntuacion de confianza, sin generar texto libre. La model card menciona una propiedad PICA (bias de orden de opciones) del 0,0 %, verificada arquitectonicamente, lo que implica que el orden en que se presentan las opciones no deberia influir en la eleccion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que los pesos pueden ser prototipos ligeramente entrenados o sin entrenar segun la exportacion, y que la precision de comportamiento es desconocida hasta evaluarla sobre datos etiquetados. No se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion y enrutamiento de intenciones: selecciona una opcion entre un conjunto cerrado de candidatas.
- Enrutamiento de herramientas (tool routing) en pipelines de agentes.
- Enrutamiento de agentes y seleccion de rutas de ejecucion.
- Guardrails previos a la ejecucion (pre-flight guardrails).
- Seleccion de acciones de navegador en agentes de UI.
- Salida tipada con decision y puntuacion de confianza.
- Propiedad PICA verificada: sesgo de orden de opciones del 0,0 %.
- No soporta generacion de texto libre, tool calling generativo ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Enrutamiento de peticiones en atencion al cliente: dado un mensaje como "reset password for user@corp.example" y una lista de rutas (auth_self_service, billing, security_review), el modelo devuelve la ruta adecuada con confianza, lo que permite derivar el ticket sin invocar un modelo generativo.
- Enrutamiento de herramientas en agentes: antes de decidir que herramienta invocar, el motor clasifica la intencion del usuario y reduce el espacio de busqueda, lo que ahorra llamadas a modelos mayores y latencia.
- Guardrails previos a la ejecucion: clasificar una peticion como segura o sensible antes de que un agente ejecute una accion irreversible, usando la puntuacion de confianza como umbral.
- Seleccion de acciones de navegador: en agentes de UI, elegir entre acciones como click, scroll o type segun el estado de la pagina y la instruccion.
- Clasificacion de intenciones en asistentes de voz o texto: decidir si la consulta corresponde a una accion del sistema, una pregunta informativa o una peticion de soporte.
- Despliegue en el borde o en navegador: con 1,8 M de parametros y cuantizacion int4, el modelo es candidato a ejecutarse en dispositivos con recursos muy limitados, como extensiones de navegador o funciones serverless.
- Filtrado previo en pipelines de moderacion: clasificar rapidamente contenido en categorias cerradas antes de un analisis mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cifras de p99 < 15 ms, ECE < 0,009 y 99,4 % en aritmetica, pero las marca explicitamente como no verificadas y pide no citarlas desde la tarjeta. Tampoco se aportan resultados de MMLU, HumanEval, GSM8K ni de tareas de clasificacion.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en FP32 (0,4 MB solo para el almacenamiento de pesos de 100k pesos segun la model card), y aun menor en int8 e int4; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna, incluida una RTX 4090, una RTX 3060 o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: la model card documenta el paquete `hastejev` (`pip install git+https://github.com/racstan/hastejev.git`) con `HasteJevEngine.from_pretrained`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma verificada; las cifras de la model card no deben citarse.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, los modelos de enrutamiento y clasificacion suelen ser encoders pequenos (por ejemplo, variantes de BERT o MiniLM) o clasificadores lineales; sin embargo, no se aportan datos verificables de parametros, contexto o rendimiento de alternativas concretas, por lo que la comparativa se deja como no disponible.

## Limitaciones y advertencias

- Pesos posiblemente poco o nada entrenados: la model card advierte que la precision de comportamiento es desconocida hasta evaluar sobre datos etiquetados.
- Metricas no verificadas: latencia p99, ECE y precision aritmetica citadas en la descripcion no deben usarse como referencia.
- Solo ingles: el modelo no soporta castellano ni otros idiomas.
- No es un modelo generativo: no sirve para chat, generacion de texto, codigo ni razonamiento abierto.
- Riesgo de etiquetado incorrecto en exportaciones antiguas: las revisiones previas de `model_int8`/`model_int4` pueden estar mal etiquetadas como FP32; es necesario reexportar o volver a descargar.
- Contexto maximo no documentado: se desconoce la longitud de entrada soportada.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo.
- Descargas y adopcion muy bajas (7 descargas, 0 likes), lo que limita la evidencia externa sobre su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noffy/hastejev-2m
- Repositorio del paquete: https://github.com/racstan/hastejev
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
