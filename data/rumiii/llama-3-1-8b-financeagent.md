# Rumiii/Llama-3.1-8B-FinanceAgent

## Resumen

Llama-3.1-8B-FinanceAgent es un ajuste fino (finetune) del modelo meta-llama/Llama-3.1-8B-Instruct, desarrollado por el usuario Rumiii, orientado a actuar como agente de analisis financiero. El modelo parte de la arquitectura transformer densa de Llama 3.1 con 8.030.261.248 parametros y una ventana de contexto nativa de 128.000 tokens heredada del modelo base, y ha sido entrenado sobre el dataset snorkelai/agent-finance-reasoning. Su proposito es responder preguntas de tipo analista sobre informes anuales (10-K) de empresas, planificando los pasos necesarios y llamando a herramientas externas para obtener los datos.

La relevancia de este modelo radica en su enfoque agentico: en lugar de memorizar datos financieros, el modelo decide que herramienta invocar en cada turno (listar tablas disponibles, inspeccionar su contenido, ejecutar SQL o calcular aritmetica), procesa el resultado y continua hasta componer una respuesta fundamentada en cifras. Emite llamadas a herramientas en el formato nativo de Llama 3.1, una por turno, y es capaz de corregir sus propias llamadas cuando una consulta SQL o una herramienta devuelve un error.

Se distribuye bajo la licencia Llama 3.1 Community License, esta entrenado exclusivamente en ingles y su repo ocupa 16,1 GB en formato safetensors. A fecha de su publicacion cuenta con 63 descargas y ningun "like", lo que indica que es un modelo de nicho, orientado a investigacion y prototipado mas que a produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), decoder-only |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama-3.1-8B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors se puede cuantizar a FP8, INT8, GGUF (Q4, Q5, Q8) con herramientas externas |
| Idiomas soportados | ingles (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune supervisado de Llama-3.1-8B-Instruct, un transformer decoder-only denso con 8.000 millones de parametros y contexto de 128.000 tokens. No se especifica en la model card el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se indica que se uso snorkelai/agent-finance-reasoning (licencia Apache-2.0). No se menciona el uso de RLHF, DPO ni ninguna tecnica de alineacion adicional mas alla del ajuste fino sobre el modelo instruct ya alineado.

La innovacion principal es el entrenamiento especifico en el bucle agentico de llamada a herramientas: el modelo aprende a emitir llamadas JSON con el formato `{"name": ..., "parameters": {...}}`, una por turno, a esperar el resultado de la herramienta y a continuar la conversacion. La model card indica que fue entrenado con cuatro herramientas concretas (`get_descriptions`, `get_table_info`, `sql_query`, `calculator`) y que rinde mejor cuando los nombres y argumentos de las herramientas del usuario coinciden con esas definiciones. Tambien se menciona la capacidad de recuperarse de errores de herramienta o de SQL revisando la llamada.

## Capacidades

- Descomposicion de preguntas financieras multiparte en pasos y decision de los datos necesarios en cada uno.
- Emision de llamadas a herramientas nativas de Llama 3.1 en JSON, una por turno, con continuacion tras cada resultado.
- Recuperacion de errores de herramienta o de SQL mediante revision de la llamada.
- Calculo y comparacion de cifras: ratios, variaciones interanuales y explicacion de su significado.
- Conversacion general: presentacion, explicacion de sus capacidades y limitaciones, dialogo cuando no se necesita herramienta.
- Soporte de tool calling / function calling en el formato estandar de Llama 3.1 (rol `tool` para resultados).
- Capacidad agentica multi-paso: planificacion, ejecucion secuencial de herramientas y sintesis final.
- Capacidades multilingues: solo ingles (entrenado para `en`).
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Analisis de informes 10-K: dado un identificador de empresa (por ejemplo, `at_t`), el modelo consulta las tablas del informe mediante `get_descriptions`, `get_table_info` y `sql_query` para responder sobre carga de deuda, estructura de arrendamientos, tasa impositiva, rendimiento por segmentos u obligaciones de beneficios.
- Asistente de investigacion financiera: integrado en un notebook o pipeline de analisis, permite formular preguntas en lenguaje natural sobre tablas de filings y obtener resumenes con cifras concretas, reduciendo el trabajo manual de exploracion SQL.
- Prototipado de agentes de tool-use: sirve como banco de pruebas para disenar y validar esquemas de herramientas financieras, ya que fue entrenado con un conjunto concreto de herramientas y responde de forma predecible al formato de Llama 3.1.
- Automatizacion de calculos comparativos: combinando `sql_query` con `calculator`, el modelo puede extraer cifras de varias tablas y calcular ratios o variaciones interanuales, explicando que indican.
- Generacion de resumenes ejecutivos de filings: tras varias llamadas a herramientas, el modelo produce un parrafo final con las cifras relevantes, util para informes internos de analisis.
- Evaluacion de robustez agentica: por su capacidad de corregir llamadas erroneas, es adecuado para estudiar la recuperacion ante errores de SQL en entornos controlados de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 16 GB solo para pesos, mas overhead de contexto; con 128.000 tokens de contexto el consumo de KV cache puede ser elevado.
- Cuantizacion a 8 bits: unos 8-9 GB de VRAM; a 4 bits (GGUF Q4): unos 5-6 GB, lo que permite ejecucion en GPUs consumer.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado o cuantizaciones de 8 bits; RTX 3090/4080 para cuantizaciones de 4-8 bits.
- Cabe en GPU consumer: si, en RTX 4090, 3090, 4080 y similares con cuantizacion GGUF de 4-8 bits o con contexto reducido en FP16.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp y Ollama (previa conversion a GGUF), TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Llama-3.1-8B-FinanceAgent | 8,03 B | 128.000 | Agente financiero con tool calling | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Instrucciones generales | Llama 3.1 Community |
| Modelos financieros de 7-8 B (genericos) | ~7-8 B | variable | Analisis financiero sin bucle agentico especifico | variable |

La comparacion con modelos financieros especializados de tamano similar no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es el entrenamiento especifico en el bucle agentico de herramientas financieras, a costa de perder generalidad fuera del dominio 10-K y del ingles.

## Limitaciones y advertencias

- No incluye datos financieros propios: las respuestas dependen de las herramientas y datos que el usuario conecte; sin ellas puede ser incorrecto o incompleto.
- No proporciona precios en vivo, noticias de mercado ni informacion posterior a sus datos de entrenamiento.
- No ofrece asesoramiento de inversion personalizado, no ejecuta operaciones ni mueve dinero.
- Puede cometer errores aritmeticos o de razonamiento en analisis largos de varios pasos; se recomienda verificar las cifras importantes contra el filing original.
- Entrenado solo en ingles y para el contexto de informes 10-K; el rendimiento en otros tipos de documento, idiomas o dominios no ha sido evaluado.
- No es una frontera de seguridad: los resultados de herramientas y el texto del usuario deben tratarse como no confiables, con validacion y control de acceso propios.
- Licencia Llama 3.1 Community License: el uso comercial esta sujeto a los terminos de Meta y a la Acceptable Use Policy; no es una licencia permisiva tipo Apache o MIT.
- Riesgo de alucinacion en cifras si las herramientas devuelven datos incompletos o ambiguos; se recomienda decodificacion greedy o temperatura baja para trabajo numerico.
- Modelo de nicho con muy poca adopcion (63 descargas, 0 likes): no hay validacion externa de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Llama-3.1-8B-FinanceAgent
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/snorkelai/agent-finance-reasoning
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
