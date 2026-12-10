# omg1206/finance-param

## Resumen

FinanceParam es un modelo de lenguaje especializado en finanzas indias, desarrollado por BharatGen como un ajuste fino (fine-tuning) del modelo base Param-1-2.9B-Instruct. El modelo está diseñado para ofrecer conocimiento financiero bilingüe (inglés-hindi) centrado en el contexto regulatorio y cultural de la India, cubriendo áreas como finanzas personales, fiscalidad, banca, inversiones y orientación sobre políticas públicas. Con 2.860 millones de parámetros, se posiciona como una alternativa compacta frente a modelos generalistas de mayor tamaño para dominios verticales.

La motivación del proyecto es cubrir la carencia de conocimiento profundo sobre el marco financiero indio en los modelos existentes, combinando las capacidades bilingües del modelo base con una base de conocimiento financiero específicamente curada para la India. El modelo hereda la arquitectura de Param-1-2.9B-Instruct, un transformer decoder-only con grouped-query attention y RoPE, y fue entrenado sobre un corpus masivo de pares pregunta-respuesta y conversaciones multi-turno generadas a partir de fuentes gubernamentales y financieras de confianza.

El modelo se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors y es compatible con la librería transformers. Su ventana de contexto de 2048 tokens y su tamaño compacto lo hacen adecuado para despliegues con recursos limitados, aunque su especialización vertical limita su uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con grouped-query attention (GQA) y RoPE |
| Parametros totales | 2.860.648.448 (2,86B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max position embeddings) |
| Tipos de cuantizacion | No disponible (pesos en bf16; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | Ingles, hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bf16) |

Especificaciones adicionales de arquitectura: hidden size 2048, intermediate size 7168, 16 cabezas de atencion, 8 cabezas key-value, 32 capas ocultas, activacion SiLU, RoPE con theta=10000, precision bf16-mixed, vocabulario de 256K tokens.

## Arquitectura y entrenamiento

FinanceParam hereda la arquitectura de Param-1-2.9B-Instruct: un transformer decoder-only con 32 capas, hidden size de 2048, intermediate size de 7168, 16 cabezas de atencion con grouped-query attention (8 cabezas key-value) y embeddings posicionales rotatorios (RoPE, theta=10000). La activacion es SiLU y el vocabulario alcanza los 256K tokens, lo que facilita la cobertura bilingüe inglés-hindi. El entrenamiento se realizo con precision bf16-mixed sobre un framework basado en PyTorch con configuracion multi-nodo.

El corpus de entrenamiento se construyo en varias fases: recopilacion de mas de 25.000 pasajes financieros de fuentes indias de confianza (portales gubernamentales como Income Tax Dept., RBI, SEBI e IRDAI, informes bancarios, asesorias de inversion y documentacion de politicas), generacion de pares pregunta-respuesta de alta calidad mediante un LLM open source (5 por pasaje), definicion de una taxonomia financiera especifica de la India y de personas de usuario (asalariados, estudiantes, inversores, pequenos empresarios, jubilados, responsables politicos), y construccion final de 9 millones de pares Q&A traducidos integramente al hindi y expandidos a 8 millones de dialogos multi-turno. El entrenamiento se realizo durante 1 epoca con 24 millones de muestras totales, learning rate de 2e-4, scheduler lineal y batch size de 512. No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y hindi, con enfasis en dominio financiero indio.
- Respuesta a preguntas (QnA) sobre finanzas personales, fiscalidad, banca, seguros, inversiones y politicas publicas.
- Soporte de conversaciones multi-turno (entrenado explicitamente con dialogos multi-turno).
- Conocimiento especializado en el marco regulatorio financiero de la India (Income Tax Dept., RBI, SEBI, IRDAI).
- Capacidad bilingüe con traduccion integrada del corpus al hindi.
- Razonamiento sobre escenarios financieros con personas de usuario definidas (asalariados, estudiantes, inversores, empresarios, jubilados, responsables politicos).
- No se menciona soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Asistencia fiscal para contribuyentes indios: el modelo puede guiar paso a paso en la presentacion de declaraciones de la renta (ITR), explicando deducciones, regimenes fiscales y plazos, gracias a su entrenamiento sobre documentacion del Income Tax Department.
- Atencion al cliente bancaria automatizada: gestiona conversaciones multi-turno sobre cuentas, prestamos, tarjetas y tipos de interes, con capacidad de responder en ingles o hindi segun el usuario.
- Educacion financiera para poblacion no experta: responde dudas sobre presupuesto familiar, ahorro, seguros y planes de pension en un lenguaje accesible, adaptandose a personas como estudiantes o jubilados.
- Soporte a asesores financieros: actua como asistente de consulta rapida sobre productos de inversion, normativa SEBI y regulatoria de seguros IRDAI, reduciendo el tiempo de busqueda documental.
- Orientacion para pequenas y medianas empresas: ayuda a interpretar obligaciones fiscales, cotizaciones y requisitos regulatorios para negocios en India, con ejemplos adaptados a personas de empresario.
- Generacion de contenido financiero bilingüe: produce articulos, FAQ o guiones para campanas de educacion financiera en ingles y hindi, aprovechando su corpus especializado.
- Chatbot de portal gubernamental: integrable en portales de servicios financieros publicos para resolver consultas frecuentes sobre tramites, subsidios y politicas, con contexto de 2048 tokens suficiente para interacciones tipicas.

## Benchmarks y rendimiento

Los datos disponibles corresponden al benchmark BBF (Benchmark for Finance), con resultados medios globales y desglosados por idioma:

| Modelo | BBF | BBF (English) | BBF (Hindi) |
|---|---|---|---|
| gemma-2-2b-it | 30,24 | 31,26 | 27,93 |
| Llama-3.2-1B-Instruct | 26,21 | 26,28 | 26,04 |
| Llama-3.2-3B-Instruct | 31,76 | 32,94 | 29,09 |
| Qwen2.5-3B-Instruct | 33,09 | 34,84 | 29,17 |
| granite-3.1-2b-instruct | 31,07 | 32,82 | 27,11 |
| FinanceParam | 31,42 | 32,24 | 29,56 |

FinanceParam obtiene el mejor resultado en el subconjunto hindi (29,56) entre los modelos comparados, superando a Qwen2.5-3B-Instruct (29,17) y Llama-3.2-3B-Instruct (29,09). En el global y en ingles queda por detras de Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 8-10 GB para contextos cortos.
- En cuantizacion de 8 bits: aproximadamente 3 GB de pesos; en 4 bits: aproximadamente 1,5-2 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y prototipado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16, y en tarjetas con 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (nativo, con trust_remote_code), vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), entre otros.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BBF | BBF (Hindi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FinanceParam | 2,86B | 2048 | 31,42 | 29,56 | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B (aprox.) | No disponible | 33,09 | 29,17 | No disponible | Hugging Face |
| Llama-3.2-3B-Instruct | 3B (aprox.) | No disponible | 31,76 | 29,09 | Llama 3.2 Community License | Hugging Face |
| gemma-2-2b-it | 2B (aprox.) | No disponible | 30,24 | 27,93 | Gemma Terms of Use | Hugging Face |

FinanceParam se distingue por su especializacion en finanzas indias y su mejor rendimiento en hindi del grupo comparado, aunque su ventana de contexto de 2048 tokens es mas corta que la de modelos generalistas contemporaneos y su rendimiento global en BBF es inferior al de Qwen2.5-3B-Instruct. La licencia Apache 2.0 es mas permisiva que las licencias de Llama 3.2 y Gemma 2 para uso comercial.

## Limitaciones y advertencias

- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos financieros largos o conversaciones muy extensas.
- Especializacion vertical: el modelo esta optimizado para finanzas indias y puede rendir peor en tareas generales o en dominios ajenos al financiero.
- Riesgo de alucinacion en materia regulatoria y fiscal: las respuestas sobre normativa, tipos impositivos o plazos pueden ser inexactas o estar desactualizadas; no debe usarse como sustituto de asesoramiento profesional certificado.
- Cobertura limitada a ingles y hindi; no soporta castellano ni otros idiomas.
- El corpus de entrenamiento se genero parcialmente con un LLM open source y se tradujo automaticamente al hindi, lo que puede introducir errores de traduccion o sesgos en el subconjunto hindi.
- No se documentan evaluaciones de sesgo, toxicidad o robustez en la informacion disponible.
- Aunque la licencia es Apache 2.0, el modelo base Param-1-2.9B-Instruct puede tener condiciones adicionales que conviene verificar antes de un uso comercial.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.
- El modelo card incluye cifras contradictorias sobre el volumen del dataset (2M/6M frente a 9M/8M de pares y dialogos); conviene tratar estos datos con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omg1206/finance-param
- Modelo base Param-1-2.9B-Instruct: https://huggingface.co/bharatgenai/Param-1-2.9B-Instruct
- Repositorio FinanceParam de BharatGen: https://huggingface.co/bharatgenai/FinanceParam
- Licencia del modelo: https://huggingface.co/bharatgenai/FinanceParam/blob/main/LICENSE
