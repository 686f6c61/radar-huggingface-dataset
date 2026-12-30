# realtimdunbar/qwen3-4b-rfp-assistant

## Resumen

`realtimdunbar/qwen3-4b-rfp-assistant` es un modelo de generacion de texto de 4.022 millones de parametros derivado de `Qwen/Qwen3-4B-Base` y especializado en analisis de licitaciones publicas federales estadounidenses (GovCon) y redaccion de propuestas. Lo publica el usuario de Hugging Face realtimdunbar bajo licencia Apache 2.0 y con un unico idioma declarado: ingles.

El modelo resuelve un problema concreto del sector de la contratacion federal: transformar documentos de solicitud (RFP) en salidas estructuradas y verificables. Para ello se ha adaptado en dos fases: preentrenamiento continuado con QLoRA sobre 20.000 solicitudes publicas de SAM.gov deduplicadas, y un ajuste supervisado posterior (SFT-v2) con 1.200 ejemplos validados contra esquema, destilados desde `Qwen/Qwen3-14B-AWQ` sobre 300 RFP y cuatro tareas.

Su relevancia practica reside en el enfoque: no es un asistente generico, sino un modelo pequeno entrenado para emitir JSON estricto en tres tareas de analisis de cumplimiento y Markdown estructurado en una tarea de redaccion, con enfasis explicito en no inventar certificaciones ni experiencia previa. La ventana de contexto maxima es de 32.768 posiciones, aunque el ajuste se realizo hasta 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 posiciones maximas; SFT entrenado hasta 4.096 tokens |
| Tipos de cuantizacion | no se publican cuantizaciones oficiales; los pesos se distribuyen en bfloat16 (merged safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16 fusionado, ~7,5 GB; repositorio de 8,1 GB) |
| Modelo base | Qwen/Qwen3-4B-Base |
| Libreria | transformers |
| Pipeline | text-generation |
| Compatibilidad de despliegue | text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Base`, un transformer causal decoder-only de la familia Qwen3 con 4.022.468.096 parametros y hasta 32.768 posiciones de embedding posicional. El autor publica los pesos fusionados en bfloat16 (unos 7,5 GB), lo que corresponde a los ~8 bytes por parametro esperables en esa precision.

El entrenamiento se estructura en dos etapas documentadas. La etapa 1 (CPT) aplica preentrenamiento continuado con QLoRA sobre 20.000 solicitudes de contratos federales publicas de SAM.gov deduplicadas; el autor informa de una reduccion de `eval_loss` de 2,2642 a 1,2769 y de perplejidad de 9,62 a 3,59. La etapa 2 (SFT-v2) destila desde `Qwen/Qwen3-14B-AWQ` sobre 300 RFP nuevas de SAM.gov multiplicadas por 4 tareas, generando 1.200 ejemplos con validacion de esquema del 100 % (1.076 de entrenamiento y 116 de evaluacion, repartidos sobre 30 RFP reservadas y sin fuga de datos entre conjuntos). El conjunto cubre 50 perfiles sinteticos de contratista y mas de 20 trampas de cumplimiento descalificantes del mundo real. Se entreno durante 3 epocas con LoRA `r=32`, `alpha=32`, tasa de aprendizaje `1,5e-4` y mascara de perdida solo sobre el turno del asistente; el autor reporta un descenso de `eval_loss` de 0,4659 a 0,2205 (perplejidad 1,59 a 1,25). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con plantilla de chat conversacional (formato de mensajes con system y user).
- Extraccion estructurada de requisitos de una RFP en JSON: resumen, puertas de elegibilidad, hasta 15 requisitos tecnicos o de entrega priorizados, plazos de presentacion, factores de evaluacion, entregables y notas sobre adjuntos ausentes.
- Evaluacion go/no-go de cumplimiento en JSON: devuelve `GO`, `CONDITIONAL_GO` o `NO_GO`, nivel de confianza y comprobaciones `PASS`/`FAIL`/`UNKNOWN` sobre SAM/UEI, NAICS, tamano y set-aside, FCL y habilitaciones, CMMC/SPRS/ciberseguridad, ISO/AS9100/calidad, ITAR/BAA/TAA, experiencia previa (antiguedad, escala, CPARS), garantias, OEM y geografia.
- Matriz de cumplimiento en JSON: cruza hasta 12 requisitos obligatorios o evaluados contra el perfil de empresa con estados `COMPLIANT`, `PARTIAL` o `GAP`, evidencias citadas, roles asignados, seccion de propuesta destino y notas de mitigacion.
- Redaccion de secciones de propuesta en Markdown (~450-650 palabras) con cinco apartados fijos: comprension del requisito, personal y enfoque de entrega, controles de cumplimiento y calidad, experiencia previa relevante y huecos abiertos o pendientes.
- Disciplina de no invencion: el prompt de sistema del autor exige marcar como FAIL, GAP, UNKNOWN o `[TBD]` cualquier evidencia ausente.
- Trabajo en modo de un solo turno; no se documenta soporte de tool calling, uso de agentes, vision, audio ni razonamiento multi-paso. La model card no menciona etiquetas think.

## Casos de uso

- Triaje automatico de licitaciones: un equipo de captura introduce el texto de una RFP de SAM.gov y obtiene en una sola pasada un JSON con elegibilidad, requisitos priorizados y plazos, lo que permite descartar solicitudes antes de asignar horas de propuesta. El modelo esta entrenado especificamente sobre el vocabulario y la estructura de SAM.gov.
- Filtro go/no-go previo a la propuesta: cruzando el perfil de la empresa (SAM activo, NAICS, set-aside, FCL, CMMC, SPRS) contra la RFP, el modelo devuelve una decision razonada con comprobaciones itemizadas. En la evaluacion publicada, la tasa de falsos `GO` en 6 casos trampa fue de 0/6.
- Construccion de matriz de cumplimiento: a partir de los requisitos obligatorios y el perfil de empresa, se genera una matriz con estados `COMPLIANT`/`PARTIAL`/`GAP` y evidencias citadas, reutilizable como hoja de trabajo para el equipo de propuesta o como entrada de una revision de calidad.
- Borrador inicial de la seccion tecnica y de gestion: el modelo redacta 450-650 palabras con estructura fija de cinco apartados, ancladas al perfil de empresa, que un redactor humano revisa y completa. Es util para arrancar propuestas con poco tiempo de respuesta.
- Auditoria de cumplimiento en pipelines internos: al emitir JSON con esquema estricto, la salida se puede validar programaticamente y encadenar con reglas de negocio (por ejemplo, bloquear el envio si existe un `FAIL` en FCL o CMMC).
- Formacion y simulacion: con perfiles sinteticos de contratista se pueden generar casos de trampa de cumplimiento para entrenar o evaluar a personal de capture management sin exponer datos reales de clientes.
- Clasificacion documental a escala: procesar lotes de solicitudes para poblar una base de datos con resumen, plazos y factores de evaluacion, gracias a la salida JSON determinista con `do_sample=False`.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre 12 RFP reservadas no vistas multiplicadas por 4 tareas (48 tareas en total: 4 de ajuste claro, 6 trampas de caso limite y 2 desajustes severos):

| Metrica | Resultado |
|---|---|
| Tasa global de paso estricto de esquema y formato | 44 / 48 (91,7 %) |
| Tasa de paso en prompts sin truncar (11 RFP) | 44 / 44 (100,0 %) |
| Tasa de parada limpia con EOS | 43 / 48 (89,6 %) |
| Concordancia exacta go/no-go con el profesor de 14B | 9 / 12 (75,0 %) |
| Tasa de falso `GO` en trampas de caso limite | 0 / 6 (0,0 %) |
| Tasa de paso por tarea | 11/12 (91,7 %) en cada una de las cuatro tareas |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 8-9 GB solo para pesos, mas cache KV para hasta 32.768 posiciones; en la practica el entrenamiento SFT se limito a 4.096 tokens, que es el regimen recomendado.
- Cuantizacion: no hay cuantizaciones publicadas por el autor; al derivar de Qwen3-4B, las conversiones GGUF/AWQ de la comunidad (4 bits, ~2,5-3 GB) son viables, pero no estan verificadas para este ajuste.
- GPU recomendadas: A100, H100 o L40S para servicio con contexto largo; RTX 4090, RTX 3090 o RTX A6000 en precision bfloat16 para contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB o superiores en bfloat16 con contexto contenido, y en 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (ejemplo oficial incluido), text-generation-inference (el repositorio esta marcado como endpoints_compatible) y vLLM por compatibilidad con la arquitectura Qwen3. llama.cpp u Ollama requeririan convertir los pesos a GGUF, no publicado por el autor.
- Latencia y throughput: no disponibles; el autor no publica mediciones.
- Nota practica del autor: mantener el prompt total por debajo de unos 3.500 tokens y recortar el texto de la RFP antes de llamar a `apply_chat_template`, ya que truncar por la derecha la cadena formateada puede eliminar la cabecera del turno del asistente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| realtimdunbar/qwen3-4b-rfp-assistant | ~4,02 B | 32.768 (SFT a 4.096) | GovCon federal, RFP y compliance | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | ~4 B | 32.768 | Base generalista, sin ajuste de tareas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (instruct) | ~4 B | 32.768 | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B-AWQ | ~14 B | no disponible en la informacion | Profesor generalista usado para destilacion | Apache 2.0 | Hugging Face |

Frente al base y al instruct de Qwen3-4B, la ventaja es la especializacion: salidas JSON con esquema fijo y un dominio terminologico concreto (SAM.gov, CMMC, SPRS, CPARS, ITAR). La contrapartida es la perdida de generalidad y el idioma unico. Frente al profesor de 14B, el modelo de 4B tiene una concordancia del 75 % en la decision go/no-go, a un coste de inferencia y VRAM muy inferior. No se dispone de modelos comparables de terceros especializados en RFP federales en la informacion consultada.

## Limitaciones y advertencias

- Idioma: entrenado y declarado unicamente en ingles; el rendimiento fuera del ingles no esta documentado.
- Alcance: el modelo esta disenado para tareas de un solo turno; no se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Contexto efectivo: aunque la ventana maxima es de 32.768 posiciones, el SFT se realizo hasta 4.096 tokens y el autor recomienda mantener los prompts por debajo de ~3.500 tokens. Un RFP completo excede con frecuencia ese limite y debe recortarse o dividirse.
- Riesgo de alucinacion: el prompt de sistema del autor prohibe inventar certificaciones, habilitaciones, plantilla, precios o experiencia previa, pero se trata de una instruccion, no de una garantia de cumplimiento mecanico; conviene validar el JSON y revisar las evidencias citadas.
- Trampas de cumplimiento: la tasa de falso `GO` fue 0/6 en la evaluacion, sobre un conjunto pequeno; la escala de la evaluacion (12 RFP, 48 tareas) limita la generalizacion de estas cifras.
- Truncado de plantilla: si se trunca la cadena de chat ya formateada, la cabecera del turno del asistente puede desaparecer y degradar la salida.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base impone las mismas obligaciones de atribucion y aviso; debe conservarse el texto de licencia.
- Datos sensibles: no se recomienda introducir informacion confidencial de propuestas o de clientes sin revision previa, ya que no hay documentacion sobre tratamiento de datos.
- Aviso legal: las decisiones go/no-go o de cumplimiento generadas no sustituyen la revision de un especialista cualificado en contratacion federal.
- Adopcion: el repositorio registra 0 descargas y 1 me gusta en el momento de la consulta, por lo que la validacion por terceros es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/realtimdunbar/qwen3-4b-rfp-assistant
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-14B-AWQ
- SAM.gov (fuente de las solicitudes): https://sam.gov
- Repositorio Unsloth (herramienta citada en las etiquetas): https://github.com/unslothai/unsloth
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
