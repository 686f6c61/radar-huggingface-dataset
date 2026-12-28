# vramnest/nest

## Resumen

Nest es un modelo de lenguaje de 2,66 millones de pesos con arquitectura Llama (5 capas, anchura 192, 6 cabezas de atencion de las cuales 2 son de clave/valor y embeddings compartidos entre entrada y salida) desarrollado por Vramnest, el proyecto de un entrenador de modelos de codigo abierto que permite ajustar modelos de lenguaje en un ordenador personal. Su proposito no es competir en capacidad generalista, sino servir como modelo por defecto del entrenador: el comando de linea de Vramnest y su playground en navegador lo entrenan cuando el usuario no elige otro modelo, de modo que el flujo completo funciona antes de descargar nada grande.

El modelo se entreno desde cero sobre los ficheros de validacion del conjunto TinyStories (CDLA-Sharing-1.0) con un tokenizador BPE a nivel de byte de 4.096 tokens entrenado sobre el mismo texto. Genera historias infantiles breves en ingles sencillo, no conoce hechos del mundo real y no esta pensado como asistente. Su relevancia esta en la docilidad para aprender el ciclo de fine-tuning: un ajuste completo en un portatil tarda aproximadamente un minuto, y el modelo cabe en cualquier GPU de consumo o incluso en CPU. El autor publica verificaciones de que la generacion greedy es identica entre su propio motor, Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 5 capas, anchura 192, 6 cabezas (2 de clave/valor), feed-forward 480, embeddings atados |
| Parametros totales | 2.662.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF en f16 y q8_0 (ficheros publicados); safetensors en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF (f16, q8_0) |
| Tokenizador | BPE a nivel de byte, 4.096 tokens |

## Arquitectura y entrenamiento

Nest sigue el diseno clasico de Llama: pila de 5 capas de atencion con 6 cabezas de consulta y solo 2 de clave/valor (atencion por grupos), anchura oculta de 192, capa feed-forward de 480 unidades y pesos de embedding atados entre la proyeccion de entrada y la cabeza de salida. Emplea un tokenizador BPE a nivel de byte con un vocabulario pequeno de 4.096 tokens, entrenado sobre el mismo corpus que el modelo. Con 2,66 millones de pesos y una ventana de 512 tokens, el diseno prioriza la ligereza y la velocidad de entrenamiento frente a la capacidad de representacion.

El entrenamiento consistio en 5.170 pasos de 16 secuencias de 192 tokens, lo que suma 15,9 millones de tokens procesados, con el optimizador AdamW y ejecutado en el procesador de un portatil durante unos 120 minutos. Los datos proceden de los ficheros de validacion de TinyStories. La perdida en el conjunto reservado al final fue de 2,19 (perplejidad 8,96). No se documenta ningun proceso de ajuste por instrucciones, RLHF ni DPO. El script de entrenamiento y su registro estan publicados en el repositorio de Vramnest, en la carpeta `train/`.

## Capacidades

- Generacion de texto autoregresiva en ingles sencillo, orientada a historias infantiles cortas del estilo de TinyStories.
- Adopcion de continuaciones a partir de una frase inicial ("Once upon a time...") con instrucciones de generacion estandar de transformers.
- Compatibilidad con text-generation-inference y con la API de endpoints compatibles, segun los metadatos del repositorio.
- Ejecucion directa en el motor propio de Vramnest, en Ollama y en llama.cpp mediante los ficheros GGUF publicados.
- Ajuste fino completo o con adaptadores en el flujo de Vramnest (comando `vramnest train`), con generacion posterior mediante `vramnest generate`.
- No dispone de tool calling, function calling, modo pensamiento, vision, audio ni razonamiento multi-paso. No es un modelo instruido ni un asistente.

## Casos de uso

- Aprendizaje del ciclo de fine-tuning: es el caso de uso declarado por el autor. Un desarrollador puede lanzar `vramnest train nest corpus.txt --out run1` en un portatil y obtener un modelo ajustado en aproximadamente un minuto, ideal para validar pipelines y entender el proceso antes de escalar a modelos mayores.
- Pruebas de integracion de inferencia: al ser un modelo diminuto con salidas deterministas en modo greedy, sirve para verificar que una instalacion de llama.cpp, Ollama o transformers funciona correctamente, comparando la salida con las comprobaciones publicadas en la pagina de prueba del proyecto.
- Docencia y talleres de machine learning: permite explicar en una sesion practica conceptos como la perdida en validacion (2,19 al final), la perplejidad (8,96) o el efecto de la cuantizacion con un modelo que se entrena y ejecuta en cualquier maquina.
- Demostraciones en navegador: la ventana de 512 tokens y la ausencia de requisitos de GPU lo hacen apto para el playground en linea, donde se pierde la distincion entre CPU y acelerador.
- Generacion de texto de relleno para pruebas de interfaz: al producir historias cortas en ingles de forma rapida y con un consumo minimo de memoria, puede usarse como fuente de texto sintetico en pruebas de frontales, registros y flujos de chat.
- Investigacion sobre cuantizacion de modelos pequenos: sus ficheros f16 y q8_0 permiten medir el impacto de la cuantizacion en tareas de lenguaje sencillas con un coste computacional despreciable.
- Banco de pruebas de motores de inferencia: la identidad byte a byte entre los GGUF y los safetensors, verificada por el autor, lo convierte en una referencia para validar conversores y backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de evaluacion es la perdida en el conjunto reservado al final del entrenamiento: 2,19 (perplejidad 8,96).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB incluso en precision completa. Con 2,66 millones de pesos en f16 se necesitan unos 5,3 MB; en q8_0, aproximadamente la mitad. La carga del modelo en memoria es practicamente despreciable.
- GPU recomendadas: cualquier GPU con soporte CUDA, ROCm o Metal, incluidas integradas y modelos de portatiles. Las tarjetas de consumo como RTX 3060, RTX 4090 o incluso graficas de gama de entrada ejecutan el modelo sin dificultad.
- Cabe en cualquier GPU de consumo y tambien en CPU: el autor lo entreno durante 120 minutos en el procesador de un portatil, y la inferencia puede realizarse en el mismo tipo de hardware.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp (`llama-completion` con los GGUF), Ollama (`ollama run hf.co/vramnest/nest:Q8_0`), text-generation-inference y el motor integrado de Vramnest.
- Latencia y throughput estimados: no se han publicado datos de latencia ni de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Entrenamiento |
|---|---|---|---|---|---|
| vramnest/nest | 2,66 M | 512 tokens | Ingles | MIT | 15,9 M tokens de TinyStories |
| Modelos TinyStories de referencia (TinyStories-1M/3M/8M de Ronen Eldan) | 1 M a 8 M | 512 tokens | Ingles | no disponible en la informacion proporcionada | TinyStories |
| Modelos genericos pequenos (por ejemplo, familias de 1M a 10M parametros) | variable | variable | variable | variable | no disponible |

La comparacion directa con los modelos TinyStories de referencia debe tomarse con cautela: Nest comparte corpus y enfoque, pero la informacion disponible no incluye metricas que permitan comparar rendimiento. Frente a otros modelos genericos pequenos, la ventaja de Nest es su integracion nativa con el entrenador Vramnest y la verificacion de equivalencia entre motores, mientras que la capacidad funcional de todos ellos esta limitada por el mismo techo de 512 tokens y un vocabulario reducido.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo se repite, inventa nombres y carece de conocimiento del mundo. No debe emplearse en tareas que requieran exactitud factual.
- Entrenado sobre 15,9 millones de tokens de historias infantiles, la calidad de la prosa y el vocabulario estan acotados por ese dominio.
- Solo admite ingles. La generacion en castellano u otros idiomas no esta soportada y no debe asumirse calidad.
- Ventana de contexto de 512 tokens, insuficiente para conversaciones de varios turnos o documentos largos.
- Es un modelo base sin ajuste por instrucciones: no sigue ordenes ni obedece plantillas de charla al estilo de un asistente.
- Riesgo de alucinacion elevado si se le pide contenido factual, aunque el propio autor recomienda no usar el modelo para nada que necesite ser correcto.
- Licencia MIT, que permite uso comercial sin restricciones relevantes, pero los datos fuente de TinyStories estan bajo CDLA-Sharing-1.0; conviene revisar esa licencia si se redistribuye el modelo o los datos derivados.
- Estado de publicacion muy reciente y sin actividad en Hugging Face (0 descargas y 0 interes al momento de la consulta); el autor relega su uso a fines educativos.
- En la model card figura el contrato del registro del proyecto como `undefined`, un dato incompleto que puede indicar un despliegue aun no finalizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vramnest/nest
- Proyecto Vramnest: https://vramnest.fun
- Playground en navegador: https://vramnest.fun/try/
- Pagina de verificacion de salidas: https://vramnest.fun/proof/
- Registro de modelos: https://vramnest.fun/registry/
- Repositorio de codigo y script de entrenamiento: https://github.com/vramnest/vramnest/tree/main/train
- Conjunto de datos TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
