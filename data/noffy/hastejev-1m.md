# noffy/hastejev-1m

## Resumen

Haste Jev 1m (Mini) es un motor de decisión "System-1" de pesos abiertos desarrollado por el usuario noffy, diseñado para actuar como sidecar de API o enrutador de agentes. No es un modelo generativo de chat: su funcion es producir decisiones tipadas (eleccion entre opciones predefinidas con una confianza asociada) bajo una restriccion de tiempo, en tareas como enrutamiento de herramientas, clasificacion de intenciones, guardrails previos o seleccion de acciones de navegador.

Tecnicamente es un modelo transformer muy pequeno: 1.106.723 parametros totales (910.115 entrenables y 196.608 en buffers de tabla hash), con d_model de 128, 4 capas y 4 cabezas de atencion. Su huella en FP32 ronda los 0,4 MB para 100.000 pesos, lo que lo hace apto para despliegues en el borde o como componente auxiliar de latencia baja dentro de pipelines de agentes.

Su relevancia actual radica en la tendencia a separar el razonamiento costoso (System-2, modelos grandes) de las decisiones rapidas y deterministas (System-1). El modelo se publica con licencia Apache-2.0, pero el autor advierte explicitamente de que los pesos pueden ser prototipos ligeramente entrenados o sin entrenar segun la exportacion, y que las metricas de latencia y precision deben medirse en cada carga de trabajo concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder, no generativo); motor de decision con cabecera de eleccion entre opciones |
| Parametros totales | 1.106.723 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, FP16, int8 (weight-only), int4 (packed) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y pytorch_model.bin |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 4 capas con d_model de 128 y 4 cabezas de atencion, orientado a feature extraction y a una cabecera de decision que selecciona entre un conjunto de opciones proporcionadas en tiempo de inferencia. Incluye buffers de tabla hash (196.608 parametros) que no se entrenan. El modelo incorpora el mecanismo PICA (option-order bias), que el autor declara verificado arquitectonicamente con un sesgo de orden del 0,0 %, es decir, la decision no depende del orden en que se presenten las opciones.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que los pesos pueden corresponder a prototipos ligeramente entrenados o sin entrenar segun la revision exportada, por lo que la precision de comportamiento debe considerarse desconocida hasta evaluarla con datos etiquetados propios.

## Capacidades

- Decision tipada entre opciones: dada una peticion en texto y una lista de opciones, devuelve la opcion elegida y una puntuacion de confianza.
- Enrutamiento de agentes y de herramientas (tool routing) dentro de pipelines multi-paso.
- Clasificacion de intenciones para peticiones de usuario.
- Guardrails previos (pre-flight) para filtrar o redirigir peticiones antes de invocar modelos mayores.
- Seleccion de acciones de navegador en automatizacion.
- Extraccion de caracteristicas (pipeline feature-extraction).
- Insensible al orden de las opciones presentadas (sesgo PICA de 0,0 % declarado).
- No soporta generacion de texto libre, tool calling generativo ni razonamiento multi-paso por si mismo; su funcion es decidir, no conversar.

## Casos de uso

- Enrutamiento de peticiones en atencion al cliente: el modelo recibe el texto del usuario y una lista de categorias (autoservicio de autenticacion, facturacion, revision de seguridad) y devuelve la ruta adecuada con confianza, permitiendo derivar solo los casos complejos a un modelo grande.
- Seleccion de herramientas en agentes: antes de invocar una API o funcion, el motor elige entre las herramientas disponibles, reduciendo el numero de llamadas a un LLM mayor y el coste por peticion.
- Guardrails de pre-vuelo: clasificar peticiones potencialmente peligrosas o fuera de alcance antes de que lleguen al modelo generativo, con una huella de memoria inferior a 1 MB.
- Clasificacion de intenciones en asistentes de voz o chatbots: al ser un modelo de 1,1 millones de parametros, puede ejecutarse en el dispositivo o en el borde con latencia muy baja.
- Automatizacion de navegador: elegir la accion siguiente (clic, relleno de formulario, navegacion) entre un conjunto acotado de acciones posibles.
- Componente sidecar en arquitecturas de agentes: actuar como capa de decision rapida y determinista junto a un modelo System-2, aprovechando su licencia Apache-2.0 para integracion comercial.
- Filtrado previo en pipelines de datos: etiquetar o dirigir registros hacia distintos procesos segun su contenido, con coste computacional minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks verificados en la informacion disponible. La model card incluye una tabla de "claims" en la que el autor marca explicitamente como no verificados los valores de p99 < 15 ms, ECE < 0,009 y 99,4 % de precision aritmetica, e indica que no deben citarse desde la tarjeta. Solo se declaran como verificados el sesgo de orden PICA (0,0 %), la tabla exacta de parametros y el tamano FP32 de aproximadamente 0,4 MB para 100.000 pesos.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en FP32 para el conjunto completo de pesos; en la practica, cualquier GPU o CPU moderna puede alojarlo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (integrada, GTX serie 10 o superior, RTX) es mas que suficiente.
- Cabe en cualquier GPU consumer y en dispositivos de borde.
- Opciones de despliegue: la libreria propia `hastejev` (instalable desde GitHub) con soporte de cuantizacion int4; al ser un modelo de transformers con safetensors, puede cargarse con la pila estandar de PyTorch. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma verificada; el autor recomienda medirlos en la carga de trabajo concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haste Jev 1m | 1,1 M | No disponible | Decision tipada / enrutamiento | Apache-2.0 | Hugging Face |
| Modelos de clasificacion tipo MiniLM | 20-120 M | 256-512 tokens | Clasificacion / embeddings | MIT o Apache-2.0 | Hugging Face, ampliamente desplegados |
| Clasificadores lineales / logisticos | Miles | No aplica | Clasificacion | Variable | Cualquiera |

No se dispone de comparativas de rendimiento publicadas entre Haste Jev 1m y alternativas; la comparacion anterior es estructural (tamano, tarea y licencia), no de precision.

## Limitaciones y advertencias

- Los pesos pueden ser prototipos ligeramente entrenados o sin entrenar segun la exportacion; la precision de comportamiento es desconocida hasta evaluarla con datos etiquetados propios.
- Las metricas de latencia, calibracion (ECE) y precision aritmetica no estan verificadas y el autor pide no citarlas.
- Solo soporta ingles.
- No es un modelo generativo: no produce texto libre ni razona de forma multi-paso por si mismo.
- Las revisiones antiguas de los ficheros int8 e int4 pueden estar mal etiquetadas como FP32; es necesario reexportar o volver a descargar tras el commit indicado.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de decisiones erroneas o mal calibradas en dominios no evaluados.
- No se documentan sesgos conocidos; al ser un modelo minimo, su comportamiento depende enteramente de los datos de entrenamiento, que no se detallan.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de garantias de rendimiento hace recomendable una evaluacion previa en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/noffy/hastejev-1m
- Repositorio GitHub: https://github.com/racstan/hastejev
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
