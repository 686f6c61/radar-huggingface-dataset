# noumenon-labs/hof

## Resumen

HOF es un modelo de lenguaje experimental de pequena escala (1.728.801.536 parametros, aproximadamente 1,73 mil millones) desarrollado por noumenon-labs y publicado en Hugging Face bajo licencia Apache 2.0. Su proposito no es competir con modelos generalistas de gran tamano, sino explorar si un ajuste fino supervisado (SFT) en varias etapas puede producir texto escrito con una cadencia y una textura mas naturales que las habituales en modelos pequenos, que tienden a repetir patrones formularios, frases simetricas y un tono excesivamente esteril.

El modelo parte de una arquitectura LFM3 (Liquid Foundation Model 3) con capas hibridas de tipo Fluid/Mamba, segun indican las etiquetas del repositorio y las advertencias de compatibilidad de la model card. Se ha entrenado en dos fases secuenciales de SFT: una primera fase conductual orientada a la instruccion y la conversacion, y una segunda fase especifica de escritura. Solo declara soporte para ingles y esta pensado para tareas cotidianas de redaccion: correos, notas, mensajes, borradores academicos y reflexiones breves.

Su relevancia actual reside en dos aspectos: por un lado, es un caso de estudio sobre especializacion estilistica mediante SFT en modelos de tamano reducido; por otro, documenta una limitacion tecnica importante de las arquitecturas hibridas Mamba/LFM, como es la incompatibilidad del cache KV en inferencia (`use_cache=False` obligatorio), un detalle critico para cualquiera que quiera desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 con capas hibridas Fluid/Mamba (transformer + SSM), requiere `trust_remote_code` |
| Parametros totales | 1.728.801.536 (aproximadamente 1,73 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio usa safetensors en fp16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 3,5 GB) |

## Arquitectura y entrenamiento

HOF se construye sobre LFM3, una arquitectura hibrida que combina capas de atencion con capas de espacio de estados de tipo Mamba/Fluid. Esta mezcla reduce el coste de memoria respecto a un transformer puro y explica la advertencia de la model card sobre el cache KV: al activar `use_cache` en inferencia, el estado interno puede corromperse y producir salidas degradadas, bucles de repeticion de tokens o generaciones en blanco. El modelo exige `trust_remote_code=True` y el ejemplo oficial desactiva los kernels (`use_kernels=False`).

El entrenamiento se realizo en dos etapas secuenciales de SFT. La primera, denominada Behavioral SFT, uso el dataset `noumenon-labs/prAImer-22k` para establecer las capacidades basicas de seguimiento de instrucciones, comportamiento conversacional y patrones estandar de asistente. La segunda, Writing SFT, empleo el dataset `noumenon-labs/playwrite-undetect` para especializar el estilo de escritura, buscando una cadencia sintactica mas natural, estructuras de clausula variadas y un tono autentico. El repositorio tambien referencia el dataset `noumenon-labs/pAInt-preferences`. La model card no documenta el numero total de tokens de entrenamiento, la composicion detallada de los datasets ni si se aplicaron tecnicas de RLHF o DPO; tampoco se menciona decodificacion especulativa ni attention linear mas alla de las propias capas Mamba.

## Capacidades

- Generacion de texto en ingles orientada a escritura cotidiana: correos, notas, mensajes personales, borradores academicos y reflexiones breves.
- Conversacion multi-turno basica, gracias a la primera fase de SFT conductual y a una plantilla de chat (`apply_chat_template`).
- Seguimiento de instrucciones generales de asistente, aunque con menor amplitud que modelos generalistas del mismo tamano.
- Estilo de escritura menos formulario: la model card afirma que reduce patrones repetitivos y transiciones rigidas, con una cadencia mas natural.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think), vision, audio ni otras modalidades.
- Multilingue: solo ingles declarado.

## Casos de uso

- Redaccion de correos profesionales: el modelo genera borradores de correos y notas internas con un tono menos esteril que el de modelos pequenos genericos, adecuado para comunicaciones donde el texto debe leerse como escrito por una persona.
- Mensajeria personal y correspondencia: para mensajes cotidianos y respuestas breves, la segunda fase de SFT produce variacion de estructura y vocabulario, evitando la simetria de frases tipica de modelos pequenos.
- Borradores academicos y trabajos de curso: genera parrafos de ensayos y respuestas escritas breves en ingles, util como punto de partida que el usuario revisa y edita.
- Notas y actualizaciones de estado: resumenes y notas profesionales breves donde se busca un registro natural y no excesivamente pulido.
- Investigacion sobre estilistica de modelos pequenos: sirve como referencia experimental para estudiar como el SFT en dos etapas afecta a la naturalidad del texto frente a un SFT de una sola fase.
- Prototipado en hardware de consumo: con 1,73 mil millones de parametros en fp16 (aproximadamente 3,5 GB de pesos), puede ejecutarse en una GPU consumer para experimentos de generacion de texto en local, siempre que se desactive el cache KV.
- Evaluacion de arquitecturas hibridas Mamba: util para investigadores que quieran medir el impacto del cache KV en modelos LFM3 y comparar configuraciones de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona observaciones informales y exploratorias con herramientas de deteccion de texto generado por IA, con clasificaciones variadas (inconclusas, mixtas, "AI original pulido por IA/humano" y detecciones directas ocasionales). El propio autor advierte que estas observaciones no son cientificamente verificadas y que las herramientas de deteccion son heuristicas y propensas a falsos positivos y negativos.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 3,5 GB solo para los pesos, mas memoria para activaciones y el estado interno de las capas Mamba; en la practica, entre 5 y 8 GB segun la longitud de la secuencia generada.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; una RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superior es suficiente. En entornos de servidor, A100, H100 o L40S sobran para este tamano.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas en fp16; con cuantizacion a 8 bits o 4 bits (no documentada oficialmente) cabria en GPUs de 6 GB o menos.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `trust_remote_code=True`, `use_kernels=False` y `use_cache=False`. No hay documentacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; dado que requiere codigo remoto y desactivar el cache KV, la integracion en esos runtimes no esta garantizada.
- Latencia y throughput estimados: no disponibles. La desactivacion obligatoria del cache KV implica recalcular el estado en cada paso, lo que penaliza la latencia en generaciones largas respecto a un transformer con cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HOF (noumenon-labs) | 1,73 mil millones | No disponible | Apache 2.0 | Hugging Face | LFM3 hibrido Mamba; SFT en dos etapas; solo ingles; requiere `use_cache=False` |
| TinyLlama 1.1B | 1,1 mil millones | 2048 tokens | Apache 2.0 | Hugging Face | Transformer Llama; ampliamente soportado en llama.cpp, Ollama y vLLM |
| SmolLM2 1.7B | 1,7 mil millones | 8192 tokens | Apache 2.0 | Hugging Face | Transformer; entrenado con mas datos y con benchmarks publicados |
| Qwen2.5 1.5B | 1,5 mil millones | 32 768 tokens | Apache 2.0 | Hugging Face | Multilingue; soporte de tool calling; ecosistema maduro |

La comparativa se basa en datos publicos generales de esos modelos; la informacion proporcionada no incluye resultados de benchmarks de HOF que permitan una comparacion cuantitativa directa. HOF se diferencia por su especializacion estilistica y su arquitectura hibrida Mamba, pero carece de contexto documentado, benchmarks y soporte de runtimes de inferencia estandar.

## Limitaciones y advertencias

- Modelo experimental de nicho: el propio autor indica que no esta disenado para competir con modelos generalistas de gran escala.
- Solo ingles: no hay soporte declarado de otros idiomas.
- Cache KV obligatoriamente desactivado (`use_cache=False`): activarlo corrompe el estado interno y produce salidas degradadas, bucles de repeticion o generaciones en blanco. Esto penaliza la latencia en secuencias largas.
- Requiere `trust_remote_code=True` y `use_kernels=False`, lo que implica ejecutar codigo del autor y limita la portabilidad a runtimes estandar.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas que requieran ventanas largas.
- Riesgo de alucinacion: como modelo pequeno de 1,73 mil millones de parametros, la fidelidad factual es limitada; no se han publicado evaluaciones al respecto.
- Sesgos conocidos: no documentados en la model card; al entrenarse solo en ingles y con datasets del propio autor, es probable que herede sesgos de esos datos.
- Advertencia sobre deteccion de IA: la model card aclara que HOF no garantiza evadir detectores de IA, no esta certificado como "indetectable" y no debe usarse para atribucion enganosa. Las pruebas con detectores son informales y no verificadas.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo experimental sin benchmarks ni garantias de estabilidad, no se recomienda su uso en produccion sin evaluacion propia.
- Parametros de inferencia recomendados por el autor: temperatura 0,82, min_p 0,07 y repetition_penalty 1,09; desviarse de ellos puede empeorar la calidad del texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noumenon-labs/hof
- Dataset de la primera fase (Behavioral SFT): https://huggingface.co/datasets/noumenon-labs/prAImer-22k
- Dataset de preferencias: https://huggingface.co/datasets/noumenon-labs/pAInt-preferences
- Dataset de la segunda fase (Writing SFT): https://huggingface.co/datasets/noumenon-labs/playwrite-undetect
- Perfil del autor en Hugging Face: https://huggingface.co/noumenon-labs
