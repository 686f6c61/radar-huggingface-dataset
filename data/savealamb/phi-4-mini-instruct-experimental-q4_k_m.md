# savealamb/Phi-4-mini-instruct-Experimental-Q4_K_M

## Resumen

Phi-4-mini-instruct-Experimental-Q4_K_M es una cuantización en formato GGUF (Q4_K_M) de una edición experimental de pesos derivada de microsoft/Phi-4-mini-instruct, publicada por el usuario savealamb. El modelo base es un transformer de aproximadamente 3.836 millones de parámetros (3,8 B) orientado a generación de texto conversacional, y esta variante lo empaqueta en un único archivo de 2,49 GB listo para ejecutarse con llama.cpp en hardware de consumo.

La relevancia de esta ficha radica en que no se trata de una cuantización estándar: el autor modificó 65 tensores del checkpoint original antes de convertir a F16 y cuantizar, sin aplicar fine-tuning posterior. El propio autor advierte de que la edición puede alterar salvaguardas y comportamientos del modelo, por lo que debe tratarse como un artefacto de experimentación y no como un sustituto validado del modelo oficial de Microsoft.

La licencia declarada es MIT, heredada del modelo base, y el tokenizador y la plantilla de chat van embebidos en el GGUF. El contexto recomendado en la model card para empezar es de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3/Phi-4-mini, segun tag `phi3` del repo) |
| Parametros totales | 3.836.021.856 (3,8 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens recomendados en la model card (contexto nativo del base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Q4_K_M (unica disponible en este repo) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico de 2,49 GB) |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-mini-instruct, es un transformer denso de 3,8 B de parametros de la familia Phi-4-mini de Microsoft. Esta variante concreta no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO): esos datos corresponden al modelo base y no estan incluidos en la informacion proporcionada.

La innovacion de esta publicacion es un experimento de edicion de pesos: el autor modifico 65 tensores del checkpoint fuente, convirtio el resultado a F16 y lo cuantizo con llama.cpp a Q4_K_M, sin fine-tuning adicional. La verificacion reportada incluye que la limpieza de metadatos preservo los 196 tensores, el tokenizador y la plantilla de chat byte a byte, y que el archivo final se cargo con validacion de tensores en llama.cpp build 12870 sobre CPU Linux, comprobando el formato de chat con y sin mensaje de sistema. El autor indica que la edicion no muestra evidencia de mejoras de calidad ni de reduccion de rechazos en sus pruebas.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat embebida (soporta mensaje de sistema).
- Razonamiento y respuesta a preguntas de opcion multiple (el autor verifico 4/4 aciertos en una prueba pequena).
- Aritmetica basica y conocimiento factual simple (comprobaciones de suma y capitales superadas en dos tests cortos).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion local con llama.cpp: cargar el GGUF con `llama-cli -m Phi-4-mini-instruct-Experimental-Q4_K_M.gguf -c 2048` para evaluar el efecto de la edicion de pesos en tareas controladas antes de decidir si sirve para algo mas.
- Pruebas de cuantizacion y reproducibilidad: el repo incluye SHA-256 del archivo, lo que permite verificar integridad en pipelines de CI o en entornos de investigacion que comparan cuantizaciones Q4_K_M.
- Prototipado de chatbots en portatiles: con 2,49 GB de pesos y contexto de 2.048 tokens, cabe en equipos con 8 GB de RAM o VRAM y permite iterar sobre prompts y plantillas de chat sin GPU dedicada.
- Evaluacion de salvaguardas: dado que el autor advierte de que la edicion puede cambiar comportamientos y protecciones, es un caso de uso valido para auditar diferencias de rechazo y sesgo frente al modelo original en entornos de investigacion de seguridad.
- Generacion de texto offline en CPU: util para entornos sin conexion o con requisitos de privacidad donde no se puede llamar a una API, aceptando la calidad de un modelo de 3,8 B cuantizado a 4 bits.
- Docencia y demostraciones: permite explicar en aula o taller como funciona la cuantizacion GGUF y que implica editar tensores de un checkpoint, con un archivo unico facil de distribuir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones cualitativas muy pequenas: 4/4 en preguntas de opcion multiple, una prueba aritmetica y una de capitales, tanto en el checkpoint original como en el editado, sin diferencias observadas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5 GB para los pesos Q4_K_M, mas memoria para runtime y cache KV; el autor recomienda reservar memoria adicional al arrancar con contexto de 2.048 tokens.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor solo verifico la carga en CPU Linux con llama.cpp build 12870.
- Cabe en GPU de consumo: si, por tamano (2,49 GB) cabe en tarjetas con 4 GB o mas de VRAM, aunque no hay pruebas publicadas en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (verificado por el autor); otras herramientas compatibles con GGUF como Ollama o servidores basados en llama.cpp no estan verificadas en la informacion proporcionada. El repo incluye el tag `endpoints_compatible`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| savealamb/Phi-4-mini-instruct-Experimental-Q4_K_M | 3,8 B | 2.048 recomendados | GGUF Q4_K_M | MIT | Edicion experimental de 65 tensores, sin validacion de calidad |
| microsoft/Phi-4-mini-instruct | 3,8 B | No disponible en la informacion proporcionada | Safetensors (checkpoint original) | MIT | Modelo oficial de Microsoft, referencia para comparar |
| Otras cuantizaciones GGUF de Phi-4-mini | 3,8 B | No disponible | GGUF | MIT | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Es un experimento de edicion de pesos sin fine-tuning: el autor no aporta evidencia de mejora de calidad ni de reduccion de rechazos; los tests realizados son demasiado pequenos para concluir nada.
- La edicion de 65 tensores puede alterar salvaguardas y comportamientos del modelo; el autor recomienda revisar las respuestas antes de usarlas.
- Riesgo de alucinacion: inherente a un modelo de 3,8 B cuantizado a 4 bits; no hay evaluaciones publicadas que lo cuantifiquen.
- Contexto limitado: la model card recomienda empezar con 2.048 tokens; no se documenta el contexto nativo del base en la informacion proporcionada.
- Idiomas soportados no documentados: no hay garantia de calidad en castellano u otros idiomas distintos del ingles.
- Sin datos de tool calling, agentes ni capacidades multimodales: no debe asumirse su disponibilidad.
- Licencia MIT heredada del modelo base, con avisos de terceros (flash-attention, BSD 3-Clause) incluidos en el README; el uso comercial esta permitido por la licencia, pero la falta de validacion tecnica desaconseja produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay comunidad que haya validado el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/savealamb/Phi-4-mini-instruct-Experimental-Q4_K_M
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct/tree/cfbefacb99257ffa30c83adab238a50856ac3083
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Flash-attention (aviso de terceros): https://github.com/Dao-AILab/flash-attention
