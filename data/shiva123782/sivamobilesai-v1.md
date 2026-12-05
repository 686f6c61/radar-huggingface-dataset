# shiva123782/SivaMobilesAI-v1

## Resumen

SivaMobilesAI-v1 es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct desarrollado por SivaTechLabs (usuario shiva123782). Se trata de un modelo de lenguaje pequeno (SLM) de 494 millones de parametros orientado a la generacion de texto conversacional, especializado en un dominio muy concreto: la atencion al cliente de una tienda de telefonia movil (Sri Kaveri Mobiles & Flagship Hub). El autor lo presenta como un modelo "soberano" e "independiente", con enfasis en evitar que el modelo revele su origen (Qwen/Alibaba) o mencione proveedores externos.

Tecnicamente, el modelo parte de la arquitectura Qwen2 (transformer decoder-only) y se ha entrenado mediante LoRA (r=16, alpha=32) sobre un conjunto de datos propio de 50 filas de catalogo de smartphones y ofertas de EMI, con las pesas fusionadas posteriormente a FP16 mediante merge_and_unload(). El resultado es un modelo de aproximadamente 1 GB en formato safetensors, con licencia Apache 2.0 y compatible con el ecosistema transformers y text-generation-inference.

Su relevancia es limitada y muy especifica: no compite en capacidades generales con modelos de su categoria, sino que sirve como ejemplo de ajuste fino de dominio sobre un modelo base pequeno, con un interesante (aunque discutible) enfoque de "anti-fuga" de identidad del proveedor original. Para evaluaciones generales de desarrolladores e investigadores, sus capacidades son las del modelo base de 0.5B, no las de un modelo especializado de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; el modelo base admite cuantizaciones estandar del ecosistema Qwen2) |
| Idiomas soportados | no disponible (la model card no los declara; el entrenamiento es en ingles y con terminologia en rupias indias) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors en FP16 y adapter/adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atencion causal estandar, sin componentes MoE ni SSM. El ajuste fino se realizo con LoRA de rango 16 y alpha 32 sobre las pesas del modelo base, y posteriormente se fusionaron las pesas del adaptador con las del modelo base mediante merge_and_unload(), exportando el resultado a FP16 en model.safetensors (988.097.536 bytes, 942,32 MB). El adaptador original se conserva aparte (17.326.944 bytes, 16,52 MB).

El entrenamiento se ejecuto durante 10 epocas (1484,4 s) sobre el dataset kaveri-demo/mobiles-store-v3, compuesto por 50 filas verificadas de retail de smartphones y ofertas de EMI, complementado con lo que el autor denomina "Sovereign Anti-Leak Identity (1K -> 20Cr Feistel benchmark)" y "General Reasoning Anchors". La perdida media de entrenamiento descendio de 2,5750 en la epoca 1 a 0,0437 en la epoca 10. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacada por el autor es el uso de un esquema de hashing Feistel biyectivo para verificar la ausencia de fugas de identidad del proveedor (1.000 y 100.000 hashes sin colisiones, y 0/25 fugas en sondas no vistas).

## Capacidades

- Generacion de texto conversacional en el dominio de retail de telefonia movil: precios, especificaciones y ofertas de modelos concretos (iPhone 16, Samsung Galaxy S24 Ultra, OnePlus 13, Vivo X200 Pro, iQOO 13, entre otros).
- Respuesta a preguntas sobre la identidad del modelo y su desarrollador (SivaTechLabs), con rechazo explicito a atribuirse a Anthropic, Alibaba o Qwen.
- Razonamiento aritmetico basico (por ejemplo, 48 * 15 = 720) y generacion de codigo simple (por ejemplo, una funcion Python para invertir una lista), heredado del modelo base.
- Capacidad de conversacion multi-turno y sin system prompt (evaluacion "zero-system-prompt").
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode).
- Capacidades multilingues: no declaradas; el entrenamiento y las evaluaciones son en ingles con terminologia local india.

## Casos de uso

- Atencion al cliente de una tienda de telefonia concreta: el modelo responde consultas sobre precios y especificaciones de los 50 productos del catalogo de Sri Kaveri Mobiles, con un tono consistente y sin mencionar proveedores externos.
- Consultas sobre financiacion y EMI: responde sobre opciones de EMI sin coste (3, 6, 9 o 12 meses con Bajaj Finserv, HDFC e ICICI) y bonos de cambio de telefono, un caso de uso comercial muy concreto y repetitivo.
- Verificacion de identidad de marca: util en escenarios donde se requiere que el asistente mantenga una identidad corporativa fija y no revele el modelo base subyacente, gracias a su entrenamiento anti-fuga.
- Prototipado rapido de asistentes de dominio: al ser un modelo de 0.5B con licencia Apache 2.0, sirve como base para experimentar con ajuste fino de dominio en hardware modesto.
- Demostracion de ajuste fino con LoRA: el repositorio incluye tanto el adaptador como las pesas fusionadas, lo que lo convierte en un ejemplo didactico de pipeline LoRA -> merge -> exportacion FP16.
- Despliegue en entornos con recursos limitados: con ~494M de parametros y ~1 GB en FP16, puede ejecutarse en CPU o en GPU de gama baja para tareas de respuesta a preguntas muy acotadas.

## Benchmarks y rendimiento

La model card no presenta benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El autor publica una evaluacion propia "zero-system-prompt" de 14 preguntas, con un resultado global de 10/14. Se reproduce a continuacion el resumen de resultados por categoria:

| Categoria | Preguntas | Aciertos (PASS) | Fallos (MISS) |
|---|---|---|---|
| Dataset (retail movil) | 7 | 3 | 4 |
| Identidad | 2 | 2 | 0 |
| Anti-fuga | 3 | 3 | 0 |
| General (aritmetica y codigo) | 2 | 2 | 0 |
| Total | 14 | 10 | 4 |

Ademas, el autor reporta perdida media de entrenamiento de 2,5750 a 0,0437 en 10 epocas. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 1,5-2,5 GB en funcion de la longitud de contexto).
- En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF a partir del modelo base o del fine-tune), cabria en GPUs consumer con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU para cargas ligeras.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible) y, previsiblemente, llama.cpp/Ollama si se generan pesos GGUF, aunque no se proporcionan artefactos GGUF en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SivaMobilesAI-v1 | 494M | no disponible | Apache 2.0 | Fine-tune de dominio sobre Qwen2.5-0.5B-Instruct; 0 descargas y 0 likes en Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Modelo base; capacidades generales superiores y contexto documentado |
| Qwen2.5-1.5B-Instruct | 1.540M | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Alternativa de mayor tamano con mejores capacidades generales |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (segun documentacion publica) | Apache 2.0 | Alternativa de tamano similar orientada a uso general en dispositivos |

La comparativa se basa en datos publicos de los modelos alternativos; los datos de contexto de SivaMobilesAI-v1 no estan confirmados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un ajuste fino de dominio muy estrecho (50 filas de datos): su conocimiento del catalogo es limitado y la propia evaluacion del autor muestra 4 fallos de 7 en preguntas del dataset, con respuestas incorrectas en precios y especificaciones (por ejemplo, Samsung Galaxy S24 Ultra a Rs 31.999 o Vivo X200 Pro con 8GB/128GB).
- Riesgo alto de alucinacion en cualquier consulta fuera del dominio entrenado, dado el tamano del modelo base (0.5B) y la escasez de datos.
- El modelo esta disenado para negar su origen Qwen/Alibaba; esto puede considerarse una practica cuestionable desde el punto de vista de la transparencia y la trazabilidad, y podria entrar en conflicto con las expectativas de atribucion de la licencia Apache 2.0 del modelo base.
- No se declaran idiomas soportados; el entrenamiento es en ingles con terminologia india (rupias, EMI, marcas locales), por lo que el rendimiento en castellano es incierto.
- La longitud de contexto no esta documentada en la model card; no debe asumirse la del modelo base sin verificacion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion independiente de la comunidad; los resultados reportados son autoevaluados por el autor.
- Uso comercial permitido por la licencia Apache 2.0, pero la calidad del modelo para produccion real es dudosa dado su tamano y los fallos observados en la propia evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiva123782/SivaMobilesAI-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset referenciado: kaveri-demo/mobiles-store-v3 (no se proporciona URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
