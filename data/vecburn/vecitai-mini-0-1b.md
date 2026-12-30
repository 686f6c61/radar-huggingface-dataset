# Vecburn/VecitAI-Mini-0.1B

## Resumen
VecitAI-Mini-0.1B es un modelo de lenguaje pequeno de 99.011.328 parametros (~0,1B) desarrollado por Vecburn a partir de un esqueleto Llama y publicado con licencia Apache 2.0. Su proposito explicito no es la generacion de texto generalista, sino explicar en lenguaje claro los resultados de pruebas de encendido (hot-fire) de motores cohete y sugerir que comprobar a continuacion. Vecburn lo integra dentro de un software de analisis que combina comprobaciones fisicas, patrones de fallo conocidos y comparacion con una prueba nominal, ejecutandose de forma completamente offline.

Es relevante ahora por dos motivos: primero, demuestra el patron de modelos de dominio vertical y muy pequenos (sub-1B) orientados a tareas acotadas sobre datos sensibles que no pueden salir de la infraestructura del cliente; segundo, su tamano permite inferencia en CPU doméstica o en GPU consumer modesta, lo que encaja con el requisito de despliegue local sin internet. La fecha de creacion en el Hub es el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tags: `llama`, `transformers`) |
| Parametros totales | 99.011.328 (~0,1B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior en GGUF, pero el autor no la publica) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | ~0,4 GB |
| Pipeline | text-generation |
| Libreria | transformers |
| Compatibilidad de despliegue | text-generation-inference, endpoints compatibles |

## Arquitectura y entrenamiento
La model card y los metadatos del Hub indican una arquitectura de tipo Llama (transformer causual, probablemente autoregresiva estandar) con 99.011.328 parametros de peso completo, empaquetada en safetensors y etiquetada para inferencia con transformers y text-generation-inference. No se aporta informacion sobre numero de capas, dimensiones de atencion, cabezas, uso de RoPE, GQA ni longitud de contexto configurada.

No se han publicado detalles de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo ajuste supervisado, RLHF, DPO u otra fase de alineamiento. Tampoco se documentan innovaciones tecnicas particulares (decodificacion especulativa, atencion lineal, memoria asociativa u otras). Todo lo anterior queda como "no disponible" y no debe inferirse a partir del nombre o del tamano.

## Capacidades
- Generacion de texto en ingles, orientada a conversacion (`conversational`) y a la explicacion de resultados de pruebas de hot-fire.
- Interpretacion de datos de prueba de encendido de motores cohete dentro del pipeline Vecburn: comprobaciones fisicas, patrones de fallo conocidos y comparacion contra una prueba nominal.
- Sugerencia de siguientes comprobaciones a realizar, a partir de los resultados ya analizados (capacidad de asistencia a diagnosis).
- Lectura de datos de prueba sin capacidad de modificarlos (el modelo es de solo lectura en su contexto de producto).
- Ejecucion offline, sin acceso a internet, por su tamano y por su uso dentro de software local.
- Capacidades no documentadas: tool calling, function calling, agentes, razonamiento multi-paso, matematicas avanzadas, generacion de codigo, vision, audio o modo de pensamiento extendido. No disponible en la informacion proporcionada.

## Casos de uso
- Explicacion de resultados de hot-fire en lenguaje claro: en el software Vecburn, el modelo resume curvas y alineaciones en texto comprensible para tecnicos no especialistas, tras las comprobaciones fisicas previas.
- Sugerencia de siguientes comprobaciones: dado un resultado anomalo, el modelo propone que revisar en la siguiente iteracion, apoyandose en los patrones de fallo del sistema.
- Comparacion guiada de pruebas: ayuda a poner en contexto la diferencia entre la prueba actual y una prueba nominal, siempre acompanado del motor de comparacion fisico externo.
- Asistencia a equipos de propulsion que necesitan analisis local en un entorno aislado, sin internet, requisito habitual cuando los datos de prueba son confidenciales o regulados.
- Desarrollo de asistentes conversacionales de dominio acotado: la combinacion de contexto corto y dominio tecnico hace del modelo un candidato para prototipos de chat interno sobre datos propios ya procesados.
- Investigacion en modelos sub-1B: sirve como referencia reproducible (licencia Apache 2.0, repo de 0,4 GB) para estudios de destilacion, cuantizacion o evaluacion de modelos muy pequenos en tarea especifica.
- Integracion en herramientas de escritorio con recursos limitados: el peso del modelo permite empaquetarlo dentro de una aplicacion Electron o similar que corra en portatiles de ingenieria sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: ~0,4 GB solo de pesos; con KV cache y overhead de runtime, techo practico en torno a 1 a 2 GB para secuencias moderadas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,15 a 0,25 GB de pesos; en 4 bits, por debajo de 0,1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer es suficiente (RTX 3060, RTX 4090, etc.); tambien es viable en CPU moderna, dado el numero tan bajo de parametros.
- Cabe en GPU consumer: si, con amplio margen; en modelos sub-1B la limitacion practica no es la VRAM sino el ancho de banda de memoria y el hecho de que el cuello de botella pasa a ser el runtime.
- Opciones de despliegue documentadas: transformers, text-generation-inference y endpoints compatibles (tag `endpoints_compatible`). No se mencionan llama.cpp, Ollama ni vLLM; la conversion a GGUF es posible en teoria, pero no esta publicada por el autor.
- Latencia y throughput estimados: no disponible; no se aportan cifras de tokens por segundo ni de tiempo de primera token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Notas |
|---|---|---|---|---|---|
| VecitAI-Mini-0.1B | 99M | no disponible | Hot-fire de motores cohete | Apache 2.0 | Integrado en software Vecburn; offline; solo ingles |
| SmolLM2-135M | 135M | 8K (segun su model card) | Generalista | Apache 2.0 | Alternativa generalista de tamano similar; sin especializacion en propulsion |
| Qwen2.5-0.5B | ~0,5B | 32K (segun su model card) | Generalista multilingue | Apache 2.0 | Mas grande y con contexto mucho mayor; no especializado en datos de hot-fire |
| TinyLlama-1.1B | 1,1B | 2K (segun su model card) | Generalista | Apache 2.0 | Referencia habitual de modelos ~1B; mayor coste de inferencia |

Los datos de contexto de los modelos comparados corresponden a sus model cards publicas y no a la informacion proporcionada para este modelo; se incluyen solo como orientacion de categoria.

## Limitaciones y advertencias
- Contexto desconocido: no se publica la longitud maxima de contexto, lo que impide planificar integraciones que requieran ventanas largas.
- Solo ingles: el tag de idioma es `en`; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion: un modelo de 99M parametros entrenado para un dominio tecnico concreto tiende a generar explicaciones plausibles pero incorrectas si se le consulta fuera de su distribucion de entrenamiento o con datos no vistos.
- No es un sistema autonomo de seguridad: la model card indica que el modelo lee datos de prueba pero no los modifica; las comprobaciones fisicas y la comparacion con pruebas nominales las realiza el software Vecburn, no el modelo. No debe usarse el texto generado como unica fuente para decisiones de propulsion.
- Sin informacion de entrenamiento: no se conocen datos de entrenamiento, sesgos identificados, ni procesos de alineamiento o filtrado, lo que impide evaluar sesgos de forma rigurosa.
- Licencia Apache 2.0: permite uso comercial y derivados con atribucion y aviso de cambios; no hay restricciones de uso adicionales declaradas en la informacion disponible.
- Sin benchmarks: no hay evidencia publicada de rendimiento cuantitativo frente a alternativas.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: muy poca validacion externa por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Vecburn/VecitAI-Mini-0.1B
- Web de Vecburn: https://vecburn.com
- Demo: https://demo.vecburn.com
- Chat: https://chat.vecburn.com
- Banner del modelo: https://i.ibb.co/5hXYkLjv/banner.png
