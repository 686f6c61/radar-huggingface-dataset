# sharah/pocket-llama-qwen25-1.5b

## Resumen

Pocket Llama Qwen2.5 1.5B es un paquete de inicio rápido para Windows que distribuye los pesos oficiales en formato GGUF Q4_K_M del modelo Qwen2.5-1.5B-Instruct, desarrollado por el equipo Qwen de Alibaba. No se trata de un modelo entrenado desde cero ni de un ajuste fino: el autor, sharah, empaqueta el archivo GGUF sin modificar junto con un lanzador y un servidor local basado en llama.cpp para ofrecer chat offline en Windows sin cuentas ni conexión a internet.

El modelo subyacente es un transformer decoder-only de 1.500 millones de parámetros con una ventana de contexto nativa de 32.768 tokens en Qwen2.5, aunque el lanzador de Pocket Llama configura 2.048 tokens por defecto. Su relevancia radica en la simplicidad de despliegue: un único archivo de aproximadamente 1,12 GB, verificado por SHA-256, que se ejecuta en CPU o GPU consumer mediante llama-server.exe y expone una interfaz web local en 127.0.0.1:8080.

La ficha describe tanto el paquete de distribución como las características heredadas del modelo base Qwen2.5-1.5B-Instruct, indicando explícitamente qué datos provienen del autor del paquete y cuáles no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parámetros totales | 1.500 millones (1.5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5; 2.048 tokens configurados en el lanzador Pocket Llama |
| Tipos de cuantización | Q4_K_M (GGUF); otras cuantizaciones disponibles en el repositorio oficial de Qwen |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del archivo | Aproximadamente 1,12 GB (Q4_K_M) |
| SHA-256 del GGUF | 6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Librería | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de la familia Qwen2.5, entrenado por el equipo Qwen de Alibaba y posteriormente ajustado con instrucciones. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos deben consultarse en la model card oficial de Qwen2.5-1.5B-Instruct.

Pocket Llama no introduce cambios en los pesos: el autor indica explícitamente que los pesos son "unmodified" y que el paquete es un quickstart de Windows, no un modelo nuevo. La innovación del paquete es de despliegue: integra llama.cpp, un lanzador `Start Local AI.cmd` y un servidor local que expone una interfaz de chat en `http://127.0.0.1:8080`, con el servidor vinculado a la interfaz de loopback para uso personal. El autor menciona un "companion" opcional que guarda notas en un USB y las reinyecta en el momento de responder, sin reentrenar el modelo.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (los idiomas concretos no están listados en la información disponible).
- Respuesta a instrucciones y formato de chat (modelo -Instruct).
- Seguimiento de instrucciones de formato estricto, como se demuestra en la prueba de humo del autor ("Reply with only the code").
- Capacidad de responder "NOT GIVEN" cuando falta un dato, si se le instruye para ello (comportamiento verificado en la prueba de humo del autor).
- Ejecución completamente offline en Windows mediante llama.cpp, sin cuentas ni conexión a internet tras la instalación.
- Integración con notas externas mediante el companion opcional (inyección en tiempo de respuesta, no reentrenamiento).
- Tool calling, function calling, modo thinking, visión, audio y razonamiento multi-paso: no disponible en la información proporcionada para este paquete.

## Casos de uso

- Chat local offline en Windows: el paquete está diseñado para lanzar un servidor llama.cpp en 127.0.0.1:8080 y conversar sin conexión ni cuentas, usando un archivo de 1,12 GB que cabe en cualquier equipo moderno.
- Asistente personal con notas en USB: el companion opcional guarda notas en un dispositivo USB, las reabre en una sesión nueva y las inyecta al responder, lo que permite consultar información personal persistente sin reentrenar el modelo.
- Verificación de integridad de descargas: el autor proporciona un SHA-256 y el comando `certutil -hashfile` para validar el GGUF antes de ejecutarlo, útil en entornos con requisitos de cadena de suministro.
- Pruebas de humo de pipelines de inferencia local: el modelo sirve para validar que llama-server.exe arranca, identifica el archivo Q4_K_M y responde correctamente antes de desplegar modelos mayores.
- Prototipado de asistentes con contexto corto: con la configuración de 2.048 tokens del lanzador, es adecuado para prompts breves y tareas de respuesta puntual, como extracción de códigos o consultas factuales simples.
- Educación y demos de IA local: al ser un paquete reproducible con hash verificado y licencia Apache 2.0, es útil para talleres o demostraciones de despliegue de LLM en Windows sin infraestructura cloud.
- Evaluación de cuantización Q4_K_M: permite comprobar en hardware consumer el equilibrio entre tamaño (1,12 GB) y calidad de respuesta de una cuantización de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la prueba realizada fue un "smoke test", no un benchmark de velocidad, calidad o multilingüismo. La única verificación documentada es que el modelo devolvió `BIRCH42` cuando se le proporcionó una nota ficticia con ese código, y que el servidor local arrancó e identificó el archivo Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,12 GB para el archivo Q4_K_M; el consumo real depende de la longitud de contexto configurada (2.048 tokens por defecto en el lanzador).
- GPU recomendadas: no disponible en la información proporcionada; el paquete está orientado a ejecución en Windows con llama.cpp, que puede usar CPU o GPU.
- Compatibilidad con GPU consumer: por tamaño (1,12 GB), cabe en cualquier GPU consumer moderna; el autor no especifica modelos concretos.
- Opciones de despliegue: llama.cpp mediante `llama-server.exe` y el lanzador `Start Local AI.cmd` incluido en Pocket Llama Portable; el GGUF también es compatible con otras herramientas que lean GGUF (no listadas por el autor).
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Contexto configurado: 2.048 tokens en el lanzador de Pocket Llama; el modelo base Qwen2.5 soporta hasta 32.768 tokens nativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Llama Qwen2.5 1.5B (este paquete) | 1.5B | 2.048 configurados (32.768 nativos en el base) | Apache 2.0 | GGUF Q4_K_M | Hugging Face, con lanzador Windows |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF (oficial) | 1.5B | 32.768 nativos | Apache 2.0 | GGUF (varias cuantizaciones) | Hugging Face, repositorio oficial |
| Qwen/Qwen2.5-1.5B-Instruct (pesos originales) | 1.5B | 32.768 nativos | Apache 2.0 | Safetensors | Hugging Face, repositorio oficial |

La diferencia principal entre este paquete y el GGUF oficial de Qwen es el envoltorio de despliegue para Windows (lanzador, servidor local y companion de notas), no los pesos ni la licencia. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: los pesos son los oficiales de Qwen2.5-1.5B-Instruct sin modificar; cualquier limitación del modelo base aplica íntegramente.
- El autor advierte de que la prueba realizada es un smoke test, no un benchmark de velocidad, calidad o multilingüismo.
- El lanzador configura 2.048 tokens de contexto, muy por debajo de los 32.768 nativos del modelo; para prompts largos habría que ajustar la configuración.
- El autor recomienda usar prompts cortos y verificar de forma independiente las respuestas importantes.
- Riesgo de alucinación: el propio autor propone una prueba para detectar códigos inventados cuando falta el dato, lo que indica que el modelo puede fabricar información si no se le instruye para responder "NOT GIVEN".
- El servidor debe mantenerse vinculado a 127.0.0.1 para uso personal; exponerlo en red no está recomendado por el autor.
- Idiomas soportados: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; no se indican restricciones adicionales en la información disponible.
- Las notas personales del companion no se incluyen en el repositorio; el usuario debe gestionar su propio almacenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sharah/pocket-llama-qwen25-1.5b
- GGUF oficial de Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Archivo Q4_K_M oficial: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/main/qwen2.5-1.5b-instruct-q4_k_m.gguf
- Repositorio de Pocket Llama Portable: https://github.com/Shahal806/pocket-llama-portable
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
