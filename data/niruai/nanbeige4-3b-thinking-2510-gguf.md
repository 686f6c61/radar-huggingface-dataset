# niruai/Nanbeige4-3B-Thinking-2510-GGUF

## Resumen
Nanbeige4-3B-Thinking-2510-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4-3B-Thinking-2510, un modelo de lenguaje de aproximadamente 3.900 millones de parametros orientado a razonamiento paso a paso en matematicas, logica y programacion. La cuantizacion la publica niruai, un laboratorio independiente de IA de India centrado en modelos ligeros para dispositivos de borde (telefonos, portatiles y hardware de bajo coste), y deriva de los pesos originales publicados por el equipo Nanbeige bajo licencia Apache 2.0.

El modelo emplea un esquema de razonamiento con etiquetas think: genera una cadena de pensamiento interna antes de emitir la respuesta final, lo que produce salidas mas largas que las de un modelo de chat convencional. Con 3.933.637.120 parametros en los metadatos del Hub y un repositorio de 11,9 GB que agrupa varias cuantizaciones (Q8_0, Q6_K, Q4_K_M y Q3_K_M), esta pensado para ejecutarse con llama.cpp en CPU o con descarga parcial a GPU.

Su relevancia actual radica en que permite ejecutar un modelo de razonamiento de ~3B en equipos sin GPU dedicada o con VRAM limitada, manteniendo el modo de pensamiento del modelo original. El soporte de idiomas declarado se limita a ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (la model card etiqueta el modelo como "llama"); detalles internos no disponibles |
| Parametros totales | 3.933.637.120 (~3,9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q3_K_M |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp a partir de un F16 GGUF intermedio) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta "llama" del repositorio y del pipeline de text-generation. El modelo original Nanbeige4-3B-Thinking-2510 esta orientado al razonamiento: la model card indica que escribe su razonamiento entre marcadores de pensamiento antes de dar la respuesta final, comportamiento propio de modelos entrenados con cadenas de pensamiento. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion se realizo con llama.cpp: primero se convirtieron los pesos originales de Hugging Face a un GGUF en F16 y despues se cuantizaron a cada formato publicado. El autor indica que las cuantizaciones se comprobaron con varias muestras de prompts y se consideraron fiables, aunque no se publican metricas de degradacion por cuantizacion.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento paso a paso mediante etiquetas think, con cadena de pensamiento previa a la respuesta final.
- Resolucion de problemas matematicos y de logica (la model card cita matematicas, logica y programacion como dominios objetivo).
- Generacion y asistencia en codigo.
- Modo chat/conversacional, con la etiqueta "conversational" en el Hub.
- Compatible con endpoints (etiqueta endpoints_compatible) y con herramientas GGUF como llama.cpp.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso
- Ejecucion local en portatiles sin GPU: con la cuantizacion Q4_K_M (2,3 GB) el modelo cabe en memoria RAM de equipos modestos y se ejecuta con llama-cli, lo que permite disponer de un asistente de razonamiento offline.
- Dispositivos de borde y moviles: la cuantizacion Q3_K_M (1,8 GB) reduce el consumo de memoria para hardware de bajo coste, a costa de mayor perdida de calidad.
- Apoyo a tareas de matematicas y logica en entornos sin conexion: el modo de pensamiento permite pedir resoluciones paso a paso de problemas aritmeticos o logicos sin depender de servicios en la nube.
- Asistencia basica de programacion en local: generacion de fragmentos de codigo y explicaciones en ingles o chino mediante llama.cpp, integrable en editores o scripts de linea de comandos.
- Prototipado de pipelines de razonamiento: util para investigadores que quieran evaluar cadenas de pensamiento en un modelo de ~3B antes de escalar a modelos mayores, con coste de hardware minimo.
- Servicio de chat interno con endpoints compatibles: la etiqueta endpoints_compatible permite exponer el modelo a traves de servidores compatibles con la API de chat, por ejemplo para pruebas internas en ingles o chino.
- Educacion y demostraciones: el ajuste de temperatura sugerido (0,6) y el formato de pensamiento lo hacen adecuado para talleres sobre modelos de razonamiento ejecutables en CPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: aproximadamente el tamano del archivo mas 1-2 GB para la ventana de contexto, segun el autor. Q8_0: ~4,2 GB; Q6_K: ~3,2 GB; Q4_K_M: ~2,3 GB; Q3_K_M: ~1,8 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el autor indica que funciona en CPU y que la descarga a GPU funciona si la compilacion de llama.cpp incluye soporte GPU.
- Cabe en GPU de consumo: si, las cuantizaciones Q4_K_M y Q3_K_M son compatibles con GPU de consumo con 4-8 GB de VRAM mediante descarga parcial o total, aunque no se confirman modelos concretos.
- Opciones de despliegue: llama.cpp (llama-cli y servidores GGUF compatibles); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2510-GGUF (este) | ~3,9B | no disponible | Si (etiquetas think) | Apache 2.0 | GGUF |
| Nanbeige/Nanbeige4-3B-Thinking-2510 (original) | ~3,9B | no disponible | Si (etiquetas think) | Apache 2.0 | Pesos Hugging Face |
| Otros modelos de ~3B con razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es frente al modelo base sin cuantizar, del que este repositorio es una conversion GGUF con la misma licencia.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como modelo de 3B con razonamiento, las salidas de pensamiento pueden ser largas y no se garantiza su correccion.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Contexto: la longitud de contexto no esta publicada, lo que dificulta planificar despliegues con conversaciones largas.
- Cuantizacion: las versiones Q3_K_M y Q4_K_M introducen perdida de calidad respecto al modelo original; el autor no publica metricas de degradacion.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda conservar la atribucion al equipo Nanbeige.
- Produccion: el autor advierte de que las estimaciones de memoria son aproximadas y deben verificarse en el hardware propio; la cuantizacion se valido solo con comprobaciones puntuales de prompts.
- Salidas mas largas: el modo de pensamiento incrementa la longitud de las respuestas y, por tanto, el coste de inferencia frente a un modelo de chat estandar.

## Enlaces
- Repositorio GGUF: https://huggingface.co/niruai/Nanbeige4-3B-Thinking-2510-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2510
- Instagram de NIRU AI: https://www.instagram.com/niruailab
