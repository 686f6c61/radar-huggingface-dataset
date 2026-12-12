# SC117/Ling-3.0-flash-abliterated-APEX-GGUF

## Resumen

Ling-3.0-flash-abliterated-APEX-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Ling-3.0-flash de inclusionAI, un transformer hibrido con arquitectura Mixture of Experts (MoE) de 124.000 millones de parametros totales y 5.100 millones de parametros activos. El paquete, publicado por el usuario SC117, aplica dos transformaciones sobre los pesos oficiales: una edicion de rechazos (abliteration) mediante la receta abliterix v6 trial 21, y una cuantizacion de precision mixta con la herramienta APEX. El resultado es un modelo que reduce drasticamente la tasa de rechazos respecto al original y que puede ejecutarse en hardware mas modesto gracias a la compresion GGUF.

La relevancia de esta ficha radica en que combina dos tendencias actuales: los modelos MoE de activacion dispersa, que ofrecen capacidad de un modelo grande con coste de inferencia de uno pequeno, y las tecnicas de abliteration, que eliminan la direccion de rechazo del espacio de activaciones para permitir respuestas sin filtros de seguridad. El modelo base emplea una pila hibrida lineal nativa desde el preentrenamiento, con atencion Kimi Delta Attention (KDA) y gated MLA en proporcion 5:1, 512 expertos enrutados con top-8 y un experto compartido, y una cabeza MTP (Multi-Token Prediction) entrenada.

El contexto oficial del modelo base sigue una programacion de 8K a 32K y hasta 256K tokens. La licencia es MIT, lo que facilita el uso comercial, aunque la edicion de rechazos introduce consideraciones de seguridad y cumplimiento que el usuario debe evaluar. El repositorio ocupa 489,3 GB e incluye multiples niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (bailingmoe3) con atencion lineal KDA + gated MLA |
| Parametros totales | 127.486.405.600 (aprox. 124B) |
| Parametros activos | 5.100 millones (aprox. 5,1B) |
| Longitud de contexto | 8K → 32K → 256K (programacion oficial del modelo base) |
| Tipos de cuantizacion | GGUF con precision mixta APEX (multiples niveles; sin imatrix en estos niveles) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (convertido desde BF16) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-flash emplea una arquitectura hibrida nativa desde el preentrenamiento: una pila de atencion lineal compuesta por Kimi Delta Attention (KDA) y gated MLA en una proporcion de 5:1. La capa MoE utiliza 512 expertos enrutados con activacion top-8 mas un experto compartido, y cuenta con 2 capas densas. Incluye una cabeza MTP (Multi-Token Prediction) entrenada, lo que permite decodificacion especulativa y generacion multi-token. El modelo tiene aproximadamente un 12,4% de parametros activos respecto a los totales, lo que reduce el coste computacional por token.

Sobre esta base, el paquete de SC117 aplica una edicion de rechazos mediante la receta abliterix v6 trial 21, un LoRA de rango 3 que se fusiona estaticamente en los pesos BF16. La ruta de escritura utiliza MPOA con `weight_normalization=full` y afecta unicamente a las proyecciones `o_proj` y `down_proj`. Posteriormente, los pesos se convierten a GGUF y se cuantizan con APEX en precision mixta, sin usar imatrix en los niveles publicados. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Modo de razonamiento (thinking) activado por defecto en la model card oficial; utiliza etiquetas think.
- Razonamiento matematico y generacion de codigo (heredado del modelo base).
- Soporte de tool calling y function calling (segun las capacidades del modelo base).
- Capacidades de agente y razonamiento multi-paso.
- Decodificacion especulativa mediante la cabeza MTP entrenada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.
- Tasa de rechazos reducida: 17 de 98 (17,3%) en la evaluacion de busqueda reportada por el autor.

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar y refactorizar codigo, aprovechando su ventana de contexto de hasta 256K tokens para analizar repositorios completos.
- Atencion al cliente automatizada: con contexto largo y modo conversacional, puede gestionar conversaciones multi-turno con historial extenso, manteniendo coherencia en sesiones prolongadas.
- Analisis de documentos extensos: la ventana de 256K tokens permite procesar informes, contratos o expedientes completos en una sola pasada, extrayendo resumenes y respuestas concretas.
- Agentes autonomos de investigacion: la combinacion de tool calling, razonamiento multi-paso y decodificacion especulativa lo hace adecuado para tareas de busqueda y sintesis iterativa.
- Asistente de desarrollo con contexto de repositorio: puede indexar y razonar sobre bases de codigo grandes, respondiendo preguntas sobre arquitectura y dependencias.
- Generacion de contenido sin filtros editoriales: la edicion de rechazos permite escenarios creativos o de investigacion donde el modelo original rechazaria peticiones, siempre bajo evaluacion de cumplimiento.
- Despliegue en hardware de consumo: al estar en GGUF con cuantizacion mixta, puede ejecutarse en estaciones de trabajo con GPU consumer, facilitando prototipado local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la tasa de rechazos en la evaluacion de busqueda: 17 de 98 (17,3%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; depende del nivel de cuantizacion GGUF elegido. El repositorio completo ocupa 489,3 GB, pero cada nivel individual es sustancialmente menor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; la cuantizacion GGUF esta disenada para facilitar el despliegue en hardware limitado, pero no se especifican niveles ni requisitos concretos.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el modelo declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.0-flash-abliterated-APEX-GGUF | 124B | 5,1B | 256K | MIT | GGUF |
| Ling-3.0-flash (oficial) | 124B | 5,1B | 256K | MIT | safetensors/BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de rechazos reduce la tasa de rechazos al 17,3%, lo que puede producir respuestas que el modelo original bloquearia; es responsabilidad del usuario evaluar el cumplimiento normativo y de seguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- No se especifican los idiomas soportados, lo que limita la planificacion de despliegues multilingues.
- La licencia MIT permite uso comercial, pero deben respetarse los terminos de inclusionAI y la legislacion local.
- El paquete no es una release oficial de inclusionAI; la calidad y estabilidad dependen de la receta comunitaria aplicada.
- La cuantizacion APEX sin imatrix puede introducir perdidas de precision no cuantificadas en la informacion disponible.
- El contexto maximo de 256K puede requerir hardware considerable y no se ha verificado su comportamiento en el paquete cuantizado.

## Enlaces

- [Hugging Face: SC117/Ling-3.0-flash-abliterated-APEX-GGUF](https://huggingface.co/SC117/Ling-3.0-flash-abliterated-APEX-GGUF)
- [Modelo base: inclusionAI/Ling-3.0-flash](https://huggingface.co/inclusionAI/Ling-3.0-flash)
- [Repositorio abliterix](https://github.com/wuwangzhang1216/abliterix)
- [Herramienta APEX](https://github.com/mudler/apex-quant)
- [Documentacion en chino del paquete](https://huggingface.co/SC117/Ling-3.0-flash-abliterated-APEX-GGUF/blob/main/README_zh.md)
