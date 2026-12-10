# SadikNawazAI/sadik-ai-ollama-smollm2-135m

## Resumen

SADIK AI Ollama Pack - SmolLM2 135M Instruct es un repositorio de redistribucion que empaqueta el modelo SmolLM2 135M Instruct de Hugging Face en formato GGUF listo para Ollama, llama.cpp y LM Studio. No se trata de un modelo nuevo: el autor, Sadik Nawaz, descarga el blob oficial que Ollama sirve bajo la etiqueta `smollm2:135m`, verifica su SHA-256 y lo republica sin modificaciones junto con un Modelfile y documentacion de procedencia. No hay entrenamiento, fine-tuning, poda, fusion ni recuantizacion.

El modelo base es un transformer de arquitectura Llama con 134,52 millones de parametros, disenado por Hugging Face para experimentacion en dispositivos de borde, pruebas de decodificacion especulativa y entornos con recursos muy limitados. Su ventana de contexto es de 8.192 tokens, un tamano inusualmente grande para su numero de parametros, aunque el modelo rara vez aprovecha bien ese contexto.

La relevancia de este repositorio es practica: ofrece un artefacto reproducible (F16, 258,3 MiB) con checksum publico y trazabilidad clara hacia el modelo original, lo que facilita el despliegue local en CPU sin GPU. Es una opcion util para validar pipelines de inferencia o como modelo auxiliar de decodificacion especulativa, no como asistente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer denso) |
| Parametros totales | 134.515.008 (134,52 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | F16 en este repositorio; el modelo base admite las cuantizaciones estandar de llama.cpp |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (smollm2-135m-f16.gguf, 270.885.952 bytes / 258,3 MiB) |
| Tamano de embedding / hidden | 576 |
| Plantilla de prompt | ChatML con tokens `<|im_start|>` y `<|im_end|>` |
| Modalidades | Solo texto |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2 135M Instruct, un transformer denso de tipo Llama con dimension oculta y de embedding de 576. El repositorio redistribuye los pesos en F16 sin alteracion alguna: el SHA-256 del GGUF publicado (`f535f83ec568d040f88ddc04a199fa6da90923bbb41d4dcaed02caa924d6ef57`) coincide byte a byte con el blob que Ollama distribuye para `smollm2:135m`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) empleado por Hugging Face para producir la version Instruct. El autor del repack declara explicitamente que no realizo ningun proceso de entrenamiento ni ajuste sobre los pesos. La unica modificacion respecto al original es la inclusion de un Modelfile con un system prompt que atribuye la autoria de los pesos a Hugging Face y aclara que Sadik Nawaz solo empaqueto el modelo.

## Capacidades

- Generacion de texto conversacional basica en ingles, con plantilla ChatML.
- Instrucciones simples de un solo turno (saludos, respuestas cortas, formato minimo).
- Ejecucion en CPU sin GPU, con carga rapida del modelo (menos de 1 segundo en el hardware de prueba).
- Compatibilidad con Ollama, llama.cpp y, teoricamente, LM Studio mediante GGUF estandar v3.
- Uso como modelo borrador en decodificacion especulativa junto a modelos mayores, gracias a su tamano minimo.
- No dispone de tool calling, function calling ni soporte de agentes multi-paso.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Capacidades multilingues muy limitadas: el modelo esta enfocado en ingles y el rendimiento fuera de ese idioma es debil.

## Casos de uso

- Pruebas de integracion de pipelines de inferencia: sirve para validar el cableado de Ollama, llama.cpp o una API compatible antes de desplegar un modelo mayor, ya que carga en menos de un segundo y ocupa 258 MiB en disco.
- Decodificacion especulativa: por su tamano (134 M de parametros) puede actuar como modelo borrador que propone tokens rapidamente y que un modelo verificador de mayor capacidad acepta o rechaza, reduciendo la latencia en CPU.
- Entornos de borde y dispositivos con recursos minimos: cabe en cualquier equipo con unos pocos cientos de MiB de RAM libre y no requiere GPU, lo que permite ejecutarlo en Raspberry Pi o portatiles antiguos para demos offline.
- Educacion y experimentacion con LLM: util para estudiar el comportamiento de un transformer pequeno, analizar la plantilla ChatML o comparar curvas de perplejidad sin coste de infraestructura.
- Pruebas de regresion de plantillas y tokenizadores: al ser un GGUF estandar con ChatML, permite verificar que un servidor de inferencia aplica correctamente los tokens especiales y el system prompt.
- Generacion de texto de relleno o sintetico en tareas no criticas: por ejemplo, datos de prueba para formularios o respuestas de ejemplo en maquetas de interfaz, donde la exactitud factual no es requisito.
- Reproducibilidad y auditoria de artefactos: el repositorio incluye checksums y NOTICE de procedencia, lo que lo hace util como ejemplo de cadena de custodia de pesos en entornos docentes o de compliance interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las pruebas realizadas (respuesta a "Say hello in one short sentence." con salida `1. Hello!` en 0,8 s incluyendo carga del modelo) son comprobaciones de funcionamiento, no medidas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU. En F16 el fichero ocupa 258,3 MiB; la RAM necesaria para cargarlo ronda los 300-400 MiB incluyendo overhead del runtime.
- GPU recomendadas: ninguna en particular; funciona en cualquier GPU con al menos 1 GB de VRAM si se desea aceleracion, aunque no aporta ventaja significativa frente a CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU Intel, y tambien en CPU pura.
- Opciones de despliegue: Ollama (`ollama run hf.co/SadikNawazAI/sadik-ai-ollama-smollm2-135m` o mediante el Modelfile empaquetado), llama.cpp (probado con build `b1-756aea7`), LM Studio (GGUF v3 estandar, aunque el autor no lo verifico).
- Latencia y throughput estimados: en el hardware de prueba (Intel Core i5-6500T, sin GPU, Windows 10 Pro) genero una respuesta corta en 0,8 s incluyendo la carga del modelo. No se dispone de medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|---|
| SmolLM2 135M Instruct (este repack) | 134,52 M | 8.192 | Ingles | Apache 2.0 | GGUF F16 | Redistribucion verificada del blob de Ollama |
| SmolLM2 135M Instruct (original HF) | 134,52 M | 8.192 | Ingles | Apache 2.0 | safetensors | Pesos de referencia, sin empaquetar para Ollama |
| SmolLM2 360M Instruct | 361,82 M (aproximado) | 8.192 (aproximado) | Ingles | Apache 2.0 | safetensors, GGUF | Mayor capacidad con coste de memoria aun muy bajo |
| Qwen2.5 0.5B Instruct | 494 M (aproximado) | 32.768 (aproximado) | Multilingue | Apache 2.0 | safetensors, GGUF | Mejor seguimiento de instrucciones y contexto mayor |

Los datos de los modelos alternativos corresponden a especificaciones publicas de sus respectivas familias y no se han verificado en la informacion proporcionada para esta ficha; se incluyen como referencia de categoria.

## Limitaciones y advertencias

- Con 135 M de parametros, la tasa de errores factuales es alta y el seguimiento de instrucciones es debil; el propio autor lo desaconseja para respuestas de cara al cliente.
- Tiende a repetir, divagar e ignorar instrucciones de formato.
- El contexto de 8.192 tokens es amplio para su tamano, pero el modelo rara vez lo aprovecha de forma efectiva.
- Enfocado en ingles; el rendimiento multilingue es limitado y no se recomienda su uso en castellano para tareas reales.
- Riesgo elevado de alucinacion en cualquier consulta factual.
- La licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion orientada a usuarios.
- Este repositorio es un repack independiente no afiliado ni respaldado por Hugging Face ni por Ollama; la atribucion y el copyright de los pesos siguen correspondiendo a Hugging Face.
- La fecha de creacion del repositorio (2026-12-10) y el numero de descargas (0) indican que se trata de un artefacto reciente y sin validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-ollama-smollm2-135m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Pagina de Ollama del modelo: https://ollama.com/library/smollm2
- Showcase del autor: https://huggingface.co/spaces/SadikNawazAI/sadik-ai
- Coleccion de modelos del autor: https://huggingface.co/collections/SadikNawazAI/sadik-ai-portable-local-models-6b1a5e75bf53a610288ea1ad
