# sarissio/Qwen4-35B-A3B-W4A16

## Resumen
Qwen4-35B-A3B-W4A16 es una cuantizacion a 4 bits del modelo multimodal Qwen4-35B-A3B, publicado por el usuario sarissio en Hugging Face. Se presenta como un build W4A16 (pesos de 4 bits, activaciones de 16 bits) optimizado para tarjetas NVIDIA y pensado para motores de inferencia como SGLang o la plataforma Sarissio. El modelo llama a herramientas y razona antes de responder, y incorpora un drafter para decodificacion especulativa.

La model card declara una ventana de contexto de 1M tokens y etiquetas de razonamiento, tool-use y speculative-decoding. Pese a su nombre, el repo ocupa 65.9 GB, por lo que la cuantizacion real de los pesos y los requisitos de VRAM no quedan claros a partir de la informacion disponible.

Su relevancia es limitada: es un build de terceros sin descargas ni likes, no afiliado a los creadores del modelo base Qwen. La informacion publica es escasa y procede principalmente de las etiquetas y metadatos del repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) de la familia Qwen4, multimodal image-text-to-text |
| Parametros totales | no disponible (el nombre sugiere 35B, sin verificar) |
| Parametros activos | no disponible (el nombre sugiere A3B, sin verificar) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es una arquitectura MoE multimodal dentro de la familia Qwen, orientada a razonamiento y uso de herramientas. Esta variante aplica cuantizacion W4A16 mediante el ecosistema compressed-tensors para reducir el coste de memoria en GPUs NVIDIA. La model card menciona la inclusion de un drafter compatible con decodificacion especulativa, lo que sugiere inferencia acelerada con SGLang.

No se especifican datos de entrenamiento del build: ni numero de tokens, ni composicion del dataset, ni procedimientos de ajuste como RLHF o DPO. Se recomienda consultar la model card del modelo base Qwen/Qwen4-35B-A3B para detalles de preentrenamiento y ajustes de alineamiento.

## Capacidades
- Generacion de texto y conversacion multi-turno en un pipeline image-text-to-text.
- Capacidades multimodales de entrada de imagen y texto (segun pipeline_tag).
- Razonamiento previo a la respuesta mediante etiquetas think.
- Soporte de tool use y function calling (segun tags y model card).
- Compatibilidad con decodificacion especulativa mediante un drafter incluido.
- Diseñado para despliegue con motores SGLang y endpoints compatibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Generacion de codigo, matematicas y agentes: no confirmadas en la model card.

## Casos de uso
- Motor de chat con herramientas en SGLang: el tag tool-use y los 1M de contexto permiten gestionar conversaciones largas con llamadas a APIs externas, como consultas a bases de datos o calendarios.
- Asistentes multietapa con razonamiento previo: las etiquetas think permiten respuestas con un paso intermedio de analisis, util en tareas de planificacion que requieran justificar decisiones.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text sirve para extraer informacion de capturas o documentos escaneados combinados con instrucciones en texto.
- Despliegue acelerado en servidor: incluido el drafter, puede usarse para servir endpoint compatible con OpenAI en un servidor Sarissio o SGLang con baja latencia.
- Atencion al cliente automatizada: la ventana de 1M permite mantener historiales muy largos de conversacion por sesion, aunque el coste de memoria con model de 35B y contexto extremo debe validarse.
- Evaluacion experimental de cuantizacion: los equipos de investigacion pueden comparar el W4A16 frente al modelo base en tareas de razonamiento y vision para medir degradacion.
- Prototipos de flujos agente-tool en entornos con restriccion de VRAM: la cuantizacion a 4 bits busca reducir huella sin salir del estandar safetensors y transformers.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. La model card afirma que las pruebas de texto se realizaron en una RTX A6000; el repo tiene 65.9 GB, lo que sugiere que el peso no es solo 4-bit y habria que validar el consumo real.
- GPUs recomendadas: RTX A6000 (segun model card), NVIDIA datacenter compatibles con SGLang.
- Cabida en GPU consumer: no confirmado; un MoE de 35B en 4 bits requiere aproximadamente 17-20 GB solo de pesos, pero la incertidumbre sobre el repo de 65.9 GB impide afirmarlo.
- Opciones de despliegue: SGLang, Sarissio, transformers; no se mencionan llama.cpp, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16 (este build) | no disponible (35B-A3B sin verificar) | 1M | Apache-2.0 | Repo de terceros, 0 descargas | safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B/3B activos segun nombre, sin verificar | no disponible | Apache-2.0 | Hugging Face oficial | safetensors |
| Otros builds cuantizados del mismo base | no disponible | no disponible | Apache-2.0 | no disponible | no disponible |

## Limitaciones y advertencias
- Build de terceros (sarissio), no oficial ni respaldado por los creadores de Qwen; conviene verificar la calidad de la cuantizacion frente al base.
- Sin descargas ni likes registrados: no hay evidencia publica de uso en produccion.
- El repositorio ocupa 65.9 GB, lo que contradice una cuantizacion W4A16 completa; revisar pesos, precision real y necesidad de VRAM antes de elegir hardware.
- Contexto de 1M extremadamente costoso en memoria KV: requiere evaluar fragmentacion y throughput reales.
- Riesgo de alucinacion y sesgos: no hay informacion sobre alineamiento del build; heredar los del modelo base.
- Idiomas soportados no declarados; probar antes de uso multilingue en produccion.
- Licencia Apache-2.0 permite uso comercial, pero hay que cumplir las condiciones del modelo base.
- Los datos de hardware se basan solo en una RTX A6000 citada en la model card; la latencia real en otros entornos es desconocida.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sarissio/Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SGLang: https://github.com/sgl-project/sglang
- Sarissio: https://sarissio.com
