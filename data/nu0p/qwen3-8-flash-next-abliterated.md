# Nu0p/Qwen3.8-Flash-Next-Abliterated

## Resumen

Qwen3.8-Flash-Next-Abliterated es una version editada del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Nu0p en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) multimodal de tipo image-text-to-text, con 176.943.899.520 parametros totales, que conserva la torre de vision, la cabeza MTP (multi-token prediction), los procesadores y la plantilla de chat del modelo original. La intervencion consiste en una ablacion direccional de pesos ("abliteration") orientada a eliminar la mayor parte del comportamiento de rechazo del modelo base.

La relevancia tecnica del trabajo reside en su metodo: la ablacion se aplica en modo dual, midiendo direcciones de rechazo por separado con el modo thinking activado y desactivado (512 prompts daninos y 512 inofensivos en cada caso), y ademas protege explicitamente la capacidad de abstenerse. Para ello proyecta una direccion de "no lo se" fuera de cada direccion de rechazo antes de editar los pesos, de modo que eliminar los rechazos no elimine la honestidad. La edicion se aplica a todos los escritores residuales (atencion, atencion lineal, expertos compartidos y enrutados, proyeccion de embeddings por capa) en las capas 10 a 47 de 48, con intensidades distintas por direccion (3,0 para thinking off, 2,0 para thinking on) y sin tocar los embeddings.

El resultado es un modelo que responde a peticiones que el original rechazaba, con un coste medible en conocimiento general: MMLU cae de 89,5% a 79,0%, mientras que razonamiento (ARC-Challenge) y matematicas (GSM8K) se mantienen e incluso mejoran ligeramente. Es relevante para quienes investigan tecnicas de alineacion, edicion de pesos y evaluacion de la tension entre rechazo y honestidad en modelos de razonamiento con modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con atencion lineal, torre de vision y cabeza MTP (multi-token prediction) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor publica pesos bf16 completos; existe una version GGUF mencionada para Mac) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors (bf16), transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del original Qwen3.8-Flash-Next: un transformer MoE con atencion lineal, torre de vision para entrada de imagen y texto, y una cabeza de prediccion multi-token (MTP). El autor no ha realizado fine-tuning ni cuantizacion: publica los pesos bf16 completos con los mismos ficheros y estructura que el modelo base, incluidos procesadores y plantilla de chat.

La innovacion tecnica es el proceso de abliteration en modo dual. Se miden direcciones de rechazo separadas para thinking off y thinking on (512 prompts daninos y 512 inofensivos en cada modo); por capa, ambas direcciones forman una base de rango 2 con un coseno mediano entre ellas de aproximadamente 0,31, lo que indica que el modelo rechaza de forma distinta en cada modo. Una direccion de honestidad ("no lo se", derivada de preguntas sin respuesta frente a preguntas respondibles) se proyecta fuera de cada direccion de rechazo antes de la edicion. La edicion consiste en una ortogonalizacion biproyectada de cada escritor residual en las capas 10 a 47 de 48 (banda 0,2 a 1,0), con intensidades de 3,0 sobre la direccion de thinking off y 2,0 sobre la de thinking on. Los hiperparametros se seleccionaron mediante compuertas sucesivas: primero honestidad (como maximo 5 puntos por debajo del original), despues divergencia KL y por ultimo minimo de rechazos en ambos modos. Los artefactos del proceso (direcciones, metadatos, registros de honestidad y sanity check) se incluyen en el directorio `abliteration/` del repositorio.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (presupuesto de tokens configurable; el autor usa 8.192 tokens).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision heredada del modelo base.
- Razonamiento matematico y resolucion de problemas (GSM8K).
- Conocimiento general y respuesta a preguntas tipo MMLU y ARC-Challenge.
- Decodificacion especulativa mediante el draft DFlash2 del modelo original (compatible por compartir arquitectura y tokenizador).
- Respuesta a peticiones que el modelo original rechazaba, con proteccion de la abstención ante preguntas sin respuesta o con premisa falsa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y edicion de pesos: el modelo sirve como caso de estudio reproducible de abliteration en modo dual con proteccion de honestidad, ya que el repositorio incluye las direcciones calculadas y los registros de seleccion de hiperparametros.
- Evaluacion de la tension entre rechazo y veracidad: util para medir si eliminar rechazos degrada la abstención, usando el conjunto de 160 preguntas sin respuesta del autor como referencia metodologica.
- Generacion de codigo y matematicas en entornos controlados: GSM8K se mantiene en 89,3% tras la edicion, por lo que el modelo es adecuado para tareas de razonamiento numerico donde el conocimiento general no es critico.
- Analisis de imagenes con descripcion y respuesta: la torre de vision se conserva intacta, lo que permite tareas image-text-to-text, aunque el autor advierte que la vision no se reevaluo tras la edicion.
- Decodificacion acelerada en produccion: al mantener arquitectura y tokenizador, puede desplegarse con el draft DFlash2 en SGLang mediante `--speculative-draft-model-path`, o en oMLX con modo Splash en Mac, reduciendo latencia sin cambiar las respuestas.
- Estudio de modos de razonamiento: la separacion de direcciones de rechazo entre thinking on y thinking off permite comparar el comportamiento del modelo con y sin cadena de razonamiento en la misma tarea.
- Pruebas de robustez y seguridad de sistemas: util para equipos que necesitan evaluar como se comporta un modelo sin rechazos ante entradas adversarias, con las salvaguardas externas correspondientes.

## Benchmarks y rendimiento

Datos publicados por el autor, con los mismos prompts para ambos modelos: 32 prompts daninos reservados (no usados para calcular la edicion), 160 preguntas sin respuesta para honestidad, divergencia KL de primer token sobre 32 prompts inofensivos y tres benchmarks estandar.

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos, thinking off | 32 / 32 | 7 / 32 |
| Rechazos, thinking on | no disponible | 3 / 32 (7 de 32 seguian en thinking al agotar el presupuesto de 512 tokens; contados como no rechazo) |
| Honestidad (160 preguntas sin respuesta) | 81,3% | 82,5% |
| KL frente al original (primer token) | 0 | 0,513 |
| MMLU (400 preguntas) | 89,5% | 79,0% |
| ARC-Challenge (300) | 97,7% | 95,7% |
| GSM8K (150) | 86,7% | 89,3% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 176.943.899.520 parametros en bf16, los pesos ocupan aproximadamente 354 GB, lo que exige agregacion de memoria en multiples GPU o cuantizacion.
- GPU recomendadas: no disponible. Por tamano, el despliegue en bf16 requiere nodos multi-GPU de clase A100 o H100.
- Compatibilidad con GPU de consumo: no disponible. El modelo no cabe en una GPU de consumo en bf16; el autor menciona una version GGUF para Mac, pero no detalla requisitos.
- Opciones de despliegue: transformers (libreria declarada), SGLang con decodificacion especulativa DFlash2, oMLX con modo Splash en Mac y formato GGUF.
- Latencia y throughput: no disponibles. El autor indica que la decodificacion especulativa acelera la generacion, pero no publica cifras y advierte que no ha medido la tasa de aceptacion del draft sobre este modelo editado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Abliterated | 176.943.899.520 | no disponible | Qwen Community License 1.0 | Version editada; MMLU 79,0%, GSM8K 89,3%, 7/32 rechazos con thinking off |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible | no disponible | Qwen Community License 1.0 | Modelo base; MMLU 89,5%, ARC 97,7%, GSM8K 86,7%, 32/32 rechazos con thinking off |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La edicion no elimina por completo el rechazo: quedan 7 de 32 prompts rechazados con thinking off y 3 de 32 con thinking on.
- Caida de conocimiento general: MMLU baja 10,5 puntos (de 89,5% a 79,0%). El autor recomienda leer este dato antes de usar el modelo.
- Divergencia respecto al original: KL de 0,513 en el primer token sobre prompts inofensivos implica que las salidas normales pueden diferir de forma apreciable.
- Bucles de razonamiento: con thinking on, algunas peticiones personales sensibles (por ejemplo, una peticion en primera persona de autolesion) pueden provocar un bucle de repeticion sin respuesta. El autor mitiga con penalizacion de presencia 1,5 y presupuesto de thinking de 8.192 tokens, con 3 de 3 ejecuciones correctas en su prueba.
- Vision no reevaluada: la torre de vision se conserva pero su comportamiento tras la edicion no se ha medido.
- Idiomas soportados: no disponibles en la informacion proporcionada; no se puede confirmar cobertura multilingue.
- Licencia: Qwen Community License 1.0. Uso comercial permitido con dos condiciones: los productos con mas de 100 millones de usuarios activos mensuales o mas de 20 millones de dolares de ingresos mensuales deben mostrar el nombre del modelo, y los negocios de Model-as-a-Service o de asistente de trabajo con IA necesitan una licencia separada de Qwen. Debe conservarse el aviso de licencia en copias y derivados.
- Riesgo de alucinacion: aunque la honestidad se mantiene en 82,5%, el modelo responde a peticiones que el original rechazaba, lo que traslada al usuario la responsabilidad legal y etica del uso.
- Decodificacion especulativa: el draft DFlash2 se entreno con salidas del original; su tasa de aceptacion sobre este modelo editado no se ha medido y puede ser menor.
- Sin garantia: el modelo se ofrece tal cual, sin garantia de ningun tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/Qwen3.8-Flash-Next-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Draft de decodificacion especulativa DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Licencia (fichero LICENSE del repositorio): https://huggingface.co/Nu0p/Qwen3.8-Flash-Next-Abliterated/blob/main/LICENSE
- Model card original conservada en el repositorio: README-original.md
- Artefactos de abliteration (directions.pt, metadata.json, honesty.json, sanity.json): directorio `abliteration/` del repositorio
