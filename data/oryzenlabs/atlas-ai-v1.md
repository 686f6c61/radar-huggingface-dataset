# OryzenLabs/Atlas-AI-V1

## Resumen

Atlas AI V1 es un modelo de lenguaje de tipo causal para generacion de texto, desarrollado por Oryzen Labs y publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como un fine-tune de la familia Qwen (la model card lo etiqueta como "Qwen-based" con la etiqueta `qwen3_5`), orientado a interaccion conversacional, seguimiento de instrucciones y generacion de texto general en ingles y turco. El modelo forma parte de un ecosistema denominado "Atlas AI" cuyo objetivo declarado es ofrecer IA accesible a desarrolladores, investigadores y creadores independientes.

El repositorio tiene un tamano de 0,1 GB, lo que sugiere pesos en cuantizacion o un modelo de parametros reducidos, aunque la model card no especifica el numero de parametros ni la longitud de contexto. El entrenamiento se realizo con Unsloth y TRL, y la inferencia esta pensada para Transformers. La model card advierte explicitamente que las capacidades listadas son usos previstos y no resultados verificados de benchmarks.

La relevancia de este lanzamiento es limitada pero concreta: se trata de un modelo pequeno, con licencia permisiva y soporte bilingue ingles-turco, un par de idiomas poco cubierto por los modelos abiertos dominantes. No obstante, la ausencia de datos tecnicos verificables (parametros, contexto, dataset, benchmarks) obliga a tratarlo con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, base Qwen (etiqueta `qwen3_5`); marca propia "Atlas" |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | Ingles (en) y turco (tr); otros idiomas no evaluados formalmente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card describe el modelo como un fine-tune de una base Qwen, entrenado con Unsloth y TRL sobre PyTorch y Transformers. No se especifica el numero de parametros, la longitud de contexto nativa, el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se detalla si hubo fases de RLHF, DPO o ajuste supervisado mas alla del fine-tuning generico.

La unica innovacion tecnica mencionada es el uso de Unsloth para el entrenamiento, una libreria que optimiza el fine-tuning de modelos abiertos reduciendo uso de memoria y acelerando el proceso. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras tecnicas de eficiencia en inferencia. La configuracion de generacion recomendada (temperatura 0,7, top_p 0,9, top_k 50, repetition penalty 1,05) es convencional para modelos conversacionales.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y turco.
- Seguimiento de instrucciones para tareas orientadas a objetivo.
- Asistencia de codigo y desarrollo de software (segun la model card, sin verificacion publica).
- Razonamiento logico basico y resolucion de problemas.
- Generacion de contenido: articulos, relatos y escritura creativa.
- Resumen de documentos y textos.
- Asistencia educativa y explicaciones.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles system/user.
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Atencion al cliente bilingue en turco e ingles: el modelo puede gestionar conversaciones multi-turno con plantilla de chat y un system prompt que defina la persona del asistente, adecuado para mercados turcos con presencia internacional.
- Asistente educativo: explicaciones de conceptos y material de aprendizaje en ambos idiomas, aprovechando la capacidad declarada de asistencia educativa.
- Generacion de contenido editorial: redaccion de articulos y resumenes en ingles y turco para equipos de marketing o medios digitales.
- Asistencia de programacion en entornos de desarrollo: generacion de fragmentos de codigo y ejemplos de API (por ejemplo, una API REST con FastAPI), integrable en editores o scripts de automatizacion.
- Prototipado rapido de chatbots: al ser un modelo pequeno (repo de 0,1 GB) y con licencia Apache 2.0, es adecuado para validar productos conversacionales antes de escalar a modelos mayores.
- Traduccion y adaptacion de contenido entre ingles y turco: aunque no se declara como tarea de traduccion formal, el soporte bilingue permite usarlo como apoyo en localizacion de textos.
- Investigacion academica sobre fine-tuning: sirve como caso de estudio de un modelo ajustado con Unsloth/TRL y publicado abiertamente, util para reproducir pipelines de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que las capacidades listadas representan usos previstos y no resultados verificados independientemente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al desconocerse el numero de parametros. El repo ocupa 0,1 GB, lo que sugiere que los pesos caben en GPU de consumo, pero no se puede confirmar.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es probable que funcione en GPUs consumer (RTX 3060, RTX 4090), pero es una estimacion no verificada.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio; sin confirmacion oficial.
- Opciones de despliegue: Transformers (soporte oficial), text-generation-inference (etiqueta presente), llama.cpp/Ollama/vLLM no confirmados (requeririan conversion a GGUF o compatibilidad con la arquitectura base Qwen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Atlas AI V1 | no disponible | no disponible | en, tr | Apache 2.0 | Fine-tune Qwen con Unsloth/TRL; sin benchmarks publicos |
| Qwen2.5-0.5B / 1.5B (Alibaba) | 0,5B / 1,5B | 32K | multilingue | Apache 2.0 | Base abierta con benchmarks publicos y amplio soporte de herramientas |
| Llama 3.2 1B (Meta) | 1,2B | 128K | multilingue (8 idiomas) | Llama 3.2 Community License | Requiere aceptacion de licencia; buen soporte de ecosistema |
| SmolLM2 1.7B (Hugging Face) | 1,7B | 8K | en (principalmente) | Apache 2.0 | Enfocado en eficiencia y despliegue en dispositivo |

La comparativa es orientativa: al no disponer de parametros ni benchmarks de Atlas AI V1, la equivalencia con estos modelos es una hipotesis basada en el tamano del repositorio, no un dato confirmado.

## Limitaciones y advertencias

- Ausencia total de datos tecnicos verificables: parametros, contexto, dataset y benchmarks no estan publicados, lo que impide evaluar su calidad de forma objetiva.
- Riesgo de alucinacion: como todo modelo generativo de este tamano, puede producir afirmaciones incorrectas con aparente seguridad; no se ha evaluado su tasa de alucinacion.
- Sesgos conocidos: no documentados. Los sesgos de la base Qwen y del dataset de fine-tuning no se han analizado en la model card.
- Limitaciones de idioma: solo ingles y turco estan formalmente soportados; otros idiomas pueden funcionar de forma irregular sin evaluacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar las obligaciones heredadas de la licencia del modelo base Qwen.
- Madurez del proyecto: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card esta incompleta (la seccion de entrenamiento se corta), lo que sugiere un lanzamiento muy reciente o poco validado por la comunidad.
- Para produccion: se recomienda realizar una evaluacion propia con datos del dominio antes de desplegarlo, dado que no existen benchmarks ni informes de seguridad publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OryzenLabs/Atlas-AI-V1
- Perfil del autor en Hugging Face: https://huggingface.co/OryzenLabs
- Apoyo al desarrollo (Buy Me a Coffee): https://buymeacoffee.com/oryzenlabs
