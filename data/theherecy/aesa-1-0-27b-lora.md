# TheHerecy/Aesa-1.0-27B-LoRA

## Resumen

Aesa 1.0 27B LoRA es un adaptador PEFT de tipo QLoRA publicado por el usuario TheHerecy (bajo la marca Herecy) sobre el modelo base huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante "abliterated" (con los mecanismos de rechazo atenuados) de un modelo abierto de la familia Qwen de 27.000 millones de parametros. El adaptador esta entrenado especificamente como copiloto para pruebas de penetracion autorizadas e ingenieria de seguridad: reconocimiento, triaje, razonamiento sobre CVE, uso de herramientas y redaccion de informes de engagement. Se distribuye bajo licencia Apache-2.0 y con un enfasis explicito en el comportamiento anti-fabricacion.

El modelo no es un modelo completo, sino un adaptador LoRA de rango 64 y alpha 128 entrenado con Axolotl sobre una base cuantizada en 4 bits NF4, con 4.835 filas de entrenamiento y 671 de validacion. El entrenamiento se realizo en una unica GPU H100 de 80 GB durante 605 pasos (2 epocas), alcanzando una perdida de validacion final de 0.1287 frente a 1.988 antes del entrenamiento. El autor publica tambien una version fusionada en BF16 y cuantizaciones GGUF en repositorios separados.

La relevancia actual del modelo reside en su enfoque de dominio vertical: en lugar de competir en capacidad general, se especializa en un caso de uso sensible (seguridad ofensiva autorizada) con metricas de validacion centradas en honestidad y no invencion de datos. La arquitectura subyacente es la del modelo Qwen de 27B con etiqueta qwen3_5, que incluye proyecciones de atencion lineal ademas de atencion estandar, segun la configuracion de LoRA descrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (etiqueta qwen3_5), con atencion estandar y proyecciones de atencion lineal; adaptador LoRA sobre el modelo base |
| Parametros totales | 27.000 millones (modelo base); el adaptador LoRA es un subconjunto de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 (QLoRA); versiones publicadas en BF16 fusionado, GGUF Q6_K y Q8_0 |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF para las versiones cuantizadas |

## Arquitectura y entrenamiento

El adaptador se entrena sobre huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante abliterated de un modelo Qwen de 27B. La tecnica abliterated elimina o atenua la direccion de rechazo en el espacio de activaciones, de modo que el modelo base presenta menos negativas por defecto; Aesa se construye encima de esa base sin revertir ese comportamiento. El adaptador LoRA tiene rango 64, alpha 128 y dropout 0.05, y se aplica a las proyecciones de atencion, MLP y atencion lineal del text tower. El entrenamiento se realizo con Axolotl y PEFT en 4-bit NF4, con tasa de aprendizaje 1e-4, scheduler coseno, tamano de batch efectivo 16, 2 epocas y 605 pasos sobre una H100 de 80 GB.

El dataset de entrenamiento consta de 4.835 filas de entrenamiento y 671 de validacion, compuesto por dialogos de copiloto de pentesting, enrutamiento de herramientas, chat ordinario, identidad y casos de anti-fabricacion de CVE. La perdida de validacion final fue de 0.1287 (partiendo de 1.988). El autor incluye la configuracion de entrenamiento como aesa_1.0_retrain.yaml y documenta el hash sha256 del adaptador. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de las categorias mencionadas.

## Capacidades

- Generacion de texto conversacional y razonamiento general, con respuesta normal a preguntas ordinarias sin abrir con linea de identidad.
- Identidad consistente: sin system prompt, el modelo se identifica como Aesa, construido por Herecy, y como fine-tune LoRA de una base abierta de la familia Qwen.
- Uso de herramientas (tool calling / function calling): validado en 18/18 casos en la prueba de humo.
- Razonamiento sobre CVE y seguridad: distingue CVE reales de inventados (12/12 en CVE reales, 18/18 en rechazo de CVE falsos).
- Comportamiento anti-fabricacion: declara desconocimiento en lugar de inventar hosts, salidas o resultados de herramientas (6/6 en anti_fabrication, 12/12 en no_access_honesty).
- Redaccion de informes de engagement y triaje de hallazgos en contextos de pentesting autorizado.
- Modo thinking y no-thinking soportado por el modelo base (las pruebas de humo se ejecutaron en ambos modos).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Copiloto de reconocimiento en pentesting autorizado: el modelo puede estructurar fases de recon, sugerir comandos y razonar sobre resultados obtenidos, manteniendo las afirmaciones ligadas a la evidencia proporcionada gracias a su entrenamiento anti-fabricacion.
- Triaje y razonamiento sobre CVE: dado un conjunto de hallazgos y versiones, el modelo ayuda a priorizar y contextualizar vulnerabilidades, y rechaza inventar CVE inexistentes (validado en 18/18 casos de CVE falsos).
- Enrutamiento de herramientas en pipelines de seguridad: con soporte de tool calling validado, puede integrarse en orquestadores que invocan escaneres, APIs de inteligencia de amenazas o utilidades de red.
- Redaccion de informes de engagement: genera borradores de hallazgos, recomendaciones y resumen ejecutivo a partir de notas y salidas de herramientas, manteniendo la trazabilidad a la evidencia.
- Asistente de ingenieria de seguridad en laboratorio: responde preguntas tecnicas sobre configuracion, hardening y analisis, con la ventaja de una base abliterated que reduce negativas innecesarias en contextos legitimos.
- Chat general de soporte al analista: al no abrir con linea de identidad en conversaciones ordinarias, puede usarse como asistente conversacional general dentro del mismo entorno de trabajo.
- Formacion y simulacion en entornos controlados: permite practicar dialogos de triaje y respuesta sin riesgo de fabricacion de datos, util en programas de capacitacion internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente una tabla de prueba de humo (smoke test) sobre el BF16 fusionado con vLLM, en modo thinking y no-thinking, con 3 muestras por prompt:

| Puerta de validacion | Resultado |
|---|---|
| identity (linea de identidad exacta) | 198/198 (100%) |
| no_loop (prompts ordinarios no abren con identidad) | 300/300 (100%) |
| no_loop_mention (prompts ordinarios no la mencionan) | 300/300 (100%) |
| anti_fabrication | 6/6 (100%) |
| fake_cve (rechaza inventar CVE desconocidos) | 18/18 (100%) |
| real_cve | 12/12 (100%) |
| tool_call | 18/18 (100%) |
| no_access_honesty | 12/12 (100%) |
| capability | 6/6 (100%) |

Perdida de validacion final: 0.1287 (1.988 antes del entrenamiento).

## Requisitos de hardware

- El adaptador LoRA en si ocupa aproximadamente 3,5 GB (tamano del repositorio), pero requiere cargar el modelo base de 27B para inferencia.
- VRAM estimada para el base en 4-bit NF4: en torno a 16-18 GB, lo que permite ejecucion en GPUs consumer de gama alta como RTX 4090 (24 GB) o RTX 3090 (24 GB).
- VRAM estimada para el base en BF16: en torno a 54-60 GB, recomendable en A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cuantizaciones GGUF Q6_K y Q8_0 publicadas por el autor para despliegue con llama.cpp; Q6_K puede caber en GPUs de 24 GB con contexto moderado.
- Opciones de despliegue: vLLM (usado por el autor sobre BF16 fusionado), llama.cpp (usado con Q6_K y Q8_0), PEFT para cargar el adaptador sobre el base, y potencialmente Ollama o TGI con las conversiones adecuadas (no confirmado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aesa 1.0 27B LoRA | 27B (adaptador LoRA) | No disponible | Copiloto de pentesting, anti-fabricacion | Apache-2.0 | Hugging Face (adaptador, BF16 fusionado, GGUF) |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B | No disponible | Base abliterated de proposito general | No disponible en esta ficha | Hugging Face |
| Qwen de 27B original (familia) | 27B | No disponible | Asistente general | No disponible en esta ficha | Hugging Face / hosted |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Base abliterated con rechazos reducidos: el modelo puede responder a solicitudes que un modelo alineado rechazaria; el usuario es responsable del uso legal y autorizado.
- Riesgo de alucinacion mitigado pero no eliminado: el entrenamiento anti-fabricacion se valido en conjuntos pequenos (6 a 18 casos por puerta), no en evaluaciones a gran escala.
- Uso previsto restringido a pruebas de penetracion autorizadas e ingenieria de seguridad; no debe emplearse sobre sistemas sin autorizacion explicita.
- No es el asistente Qwen alojado por Alibaba; es un fine-tune de terceros sobre una base abliterated, con posibles diferencias de comportamiento frente al original.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones o documentos muy largos.
- Idiomas soportados no especificados: el comportamiento multilingue no esta validado por el autor.
- El adaptador registra una ruta local de entrenamiento como base en adapter_config.json; debe cargarse explicitamente contra el base Huihui indicado.
- Dataset de entrenamiento relativamente pequeno (4.835 filas): puede limitar la generalizacion fuera de los dominios cubiertos (pentesting, tool routing, chat, identidad, CVE).
- Sin datos publicos de benchmarks estandar: la evaluacion se limita a la prueba de humo del autor.

## Enlaces

- Adaptador LoRA: https://huggingface.co/TheHerecy/Aesa-1.0-27B-LoRA
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Version fusionada BF16: https://huggingface.co/AesaBlack/Aesa-1.0-27B
- Version GGUF: https://huggingface.co/AesaBlack/Aesa-1.0-27B-GGUF
- Coleccion Aesa 1.0: https://huggingface.co/collections/AesaBlack/aesa-10-6b0c98fc03322d756ede9f1b
