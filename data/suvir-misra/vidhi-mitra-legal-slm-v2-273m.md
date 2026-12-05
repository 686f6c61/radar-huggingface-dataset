# Suvir-Misra/Vidhi-Mitra-Legal-SLM-v2-273M

## Resumen

Vidhi-Mitra (विधि-मित्र) Legal SLM v2 es un modelo de lenguaje de pequeno tamano (SLM) de 273,1 millones de parametros desarrollado por Suvir-Misra y entrenado desde cero para el dominio juridico y fiscal indio. Se construye sobre una arquitectura causal de estilo Llama con una ventana de contexto de 2.048 tokens y se alinea mediante ORPO y WiSE-FT. Su proposito es ofrecer un asistente especializado en derecho indio (GST, IRPF, BNSS, SEBI, PMLA, CESTAT, DGFT, GSTAT, SAT) que pueda operar de forma agentica con llamadas a herramientas.

El modelo incorpora de forma nativa capacidades de tool calling (busqueda web, ejecucion segura de Python, calculos fiscales, inspeccion de fecha y hora) y memoria conversacional multiturno. Su entrenamiento cubre promulgaciones estatutarias indias de 2025-2026, procedimientos de tribunales y jurisprudencia reciente, lo que lo hace relevante para despachos, asesores fiscales y desarrolladores que necesiten un componente ligero y desplegable en local para tareas de consulta legal acotadas.

Con 273 millones de parametros y licencia Apache 2.0, el modelo esta pensado para inferencia en hardware modesto, incluyendo GPU de consumo, y para integrarse en pipelines de agentes sin depender de APIs externas. Su alcance es deliberadamente limitado al ordenamiento juridico indio y a los idiomas ingles y hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de estilo Llama (custom) |
| Parametros totales | 273.390.592 (273,1M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors; cuantizacion GGUF/AWQ no confirmada) |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de estilo Llama construida de forma personalizada (no es un fine-tuning de un modelo existente, sino entrenamiento desde cero). Cuenta con 273,1 millones de parametros y una ventana de contexto extendida de 2.048 tokens. La alineacion se realiza mediante ORPO (Odds Ratio Preference Optimization) combinado con WiSE-FT (Weight-Space Ensembling for Fine-Tuning), una tecnica que mezcla los pesos del modelo ajustado con los del modelo base para preservar capacidades generales y reducir el olvido catastrofico.

El entrenamiento esta especializado en dominios concretos del derecho y la fiscalidad india: regulaciones SEBI (LODR, PIT, AIF, ERP, SAT), notificaciones DGFT y politica de comercio exterior 2023-2026, jurisprudencia PMLA y casos de la Direccion de Cumplimiento (ED), estructura y procedimientos del GSTAT, y precedentes del Tribunal Supremo en materia de GST (Safari Retreats, Mohit Minerals, Radha Krishan Industries, Bharti Airtel). No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset. La innovacion principal es la integracion nativa de tool calling agentico y memoria multiturno en un modelo de este tamano.

## Capacidades

- Generacion de texto especializada en derecho y fiscalidad india.
- Razonamiento juridico sobre estatutos, circulares, notificaciones y jurisprudencia reciente (2025-2026).
- Tool calling / function calling nativo: busqueda en navegador, ejecucion segura de Python, calculos fiscales, inspeccion de fecha y hora.
- Operacion agentica multi-paso (agentic tool use) para resolver consultas que requieren varias llamadas a herramientas.
- Memoria conversacional multiturno para mantener contexto en dialogos prolongados.
- Capacidades multilingues limitadas a ingles y hindi.
- Consulta sobre dominios especificos: GST, IRPF, BNSS, SEBI, PMLA, CESTAT, DGFT, GSTAT y SAT.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Asistencia a despachos de abogados fiscalistas: el modelo responde consultas sobre procedimientos del GSTAT, plazos de pre-deposito (10% del impuesto en disputa, tope de 20 crore CGST y 20 crore SGST) y estructura de recursos, usando su contexto de 2.048 tokens para mantener el hilo de la consulta.
- Calculo y verificacion de obligaciones fiscales: gracias a la ejecucion segura de Python y las herramientas de calculo fiscal, puede computar pre-depositos, intereses y limites de amnistia en escenarios de GST y DGFT.
- Analisis de jurisprudencia SEBI y SAT: permite consultar requisitos como la verificacion de rumores de mercado en 24 horas (LODR 30(11)) o el regimen de sanciones del articulo 15J, integrable en herramientas internas de compliance.
- Soporte en cumplimiento de PMLA y casos ED: el modelo conoce precedentes como *Prem Prakash* o *Pankaj Bansal* y puede asistir en la evaluacion de condiciones de fianza y validez de detenciones.
- Agente de consulta para comercio exterior: responde sobre el regimen RoDTEP, la amnistia DGFT para obligaciones de exportacion incumplidas y la liquidacion en rupias via cuentas Vostro (Para 2.52 FTP).
- Chatbot de atencion a contribuyentes: al ser un SLM de 273M desplegable en local, puede servir como primera linea de respuesta en portales fiscales con latencia baja y sin coste de API, derivando casos complejos a expertos.
- Integracion en pipelines de agentes con tool calling: puede encadenar busqueda web y ejecucion de codigo para resolver consultas que requieren datos actualizados o calculos, dentro de un flujo multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,55 GB solo para pesos (273M x 2 bytes), mas overhead de activaciones y KV cache; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- En cuantizacion de 8 bits: en torno a 0,3 GB de pesos; en 4 bits: en torno a 0,15 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo y en hardware de gama baja; el cuello de botella real es la ventana de contexto de 2.048 tokens, no el tamano del modelo.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF (no confirmado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Especializacion |
|---|---|---|---|---|---|
| Vidhi-Mitra Legal SLM v2 | 273M | 2.048 | en, hi | Apache 2.0 | Derecho y fiscalidad india, agentico |
| Modelos legales genericos de 1-7B (p. ej. family Legal-BERT o LLMs legales) | 1B-7B | 2.048-8.192 | en (mayoria) | variable | Derecho general, no especifico de India |
| SLMs genericos de ~270M-500M (p. ej. Qwen2.5-0.5B, SmolLM2-360M) | 270M-500M | 2.048-32.768 | multilingue | Apache 2.0 / MIT | Proposito general, sin especializacion legal |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para establecer una comparacion cuantitativa. La comparativa anterior es cualitativa y basada en categorias de modelo, no en resultados medidos.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (2.048 tokens), insuficiente para documentos legales extensos o contratos completos; requiere troceado o recuperacion externa (RAG).
- Cobertura restringida al ordenamiento juridico indio; no es util para otras jurisdicciones.
- Solo soporta ingles y hindi; no hay soporte de castellano ni de otras lenguas.
- Riesgo de alucinacion en citas de jurisprudencia, numeros de articulo y plazos; toda salida debe verificarse contra fuentes oficiales antes de uso profesional.
- Al ser un modelo de 273M entrenado desde cero, su capacidad de razonamiento general y de conocimiento factual fuera del dominio es limitada en comparacion con LLMs de mayor tamano.
- No se documentan evaluaciones de sesgo; al entrenarse sobre derecho indio podria reflejar sesgos presentes en las fuentes estatutarias y jurisprudenciales.
- La licencia Apache 2.0 permite uso comercial, pero no exime de la responsabilidad profesional ni de las obligaciones de verificacion legal.
- No se confirma la disponibilidad de pesos cuantizados (GGUF/AWQ); el despliegue en CPU requeriria conversion previa.
- Fecha de creacion (2026-11-20) y actualizacion (2026-12-03) indican un modelo muy reciente con escasa validacion externa (312 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/Vidhi-Mitra-Legal-SLM-v2-273M
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
