# Sec365/sec365-rca-1

## Resumen

Sec365-rca-1 es un modelo de lenguaje pequeno (SLM) desarrollado por Sec365, orientado especificamente al analisis de causa raiz (RCA, *root cause analysis*) en entornos de telecomunicaciones y redes 5G. El modelo esta disenado para operar como agente ReAct con capacidad de uso de herramientas (*tool use*), de manera que puede descomponer un incidente en pasos de diagnostico, consultar fuentes de datos externas y emitir una hipotesis de causa raiz. Emplea una arquitectura de mezcla de expertos (*mixture-of-experts*, MoE) entrenada desde cero, con 128 millones de parametros totales almacenados en el repositorio.

Su relevancia actual radica en la combinacion de tres factores: es un modelo de dominio vertical entrenado especificamente para operaciones de red en vez de un modelo generalista ajustado, su tamano reducido permite desplegarlo en infraestructura de operador o cerca del borde de la red, y expone la capacidad de razonamiento multi-paso necesaria para tareas de correlacion de sintomas en redes 5G. El acceso esta restringido (*gated*) en Hugging Face y la licencia es CC BY-NC 4.0, por lo que su uso comercial requiere autorizacion explicita del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), orientado a agente ReAct |
| Parametros totales | 128.168.192 (~128 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | Safetensors (libreria: PyTorch) |
| Acceso | Restringido (gated) en Hugging Face |
| Tamano del repositorio | 0,5 GB |
| DOI | 10.57967/hf/12920 |
| Descargas / likes | 205 / 0 |

## Arquitectura y entrenamiento

La model card describe un modelo de lenguaje pequeno con arquitectura de mezcla de expertos (*mixture-of-experts*) entrenado desde cero (*from-scratch*), no derivado de un modelo base preexistente. Los metadatos del Hub indican 128.168.192 parametros almacenados en pesos completos. No se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos, la estrategia de enrutamiento ni la dimension de la ventana de contexto.

El modelo esta disenado para operar en el patron ReAct (*Reason + Act*), es decir, alternar pasos de razonamiento con invocaciones a herramientas externas. Los tags de la model card mencionan explicitamente *agent*, *react*, *tool-use* y *root-cause-analysis*, ademas de *telecom* y *5g*, lo que apunta a un ajuste especifico para flujos de diagnostico de red. No se han publicado en la informacion disponible detalles sobre volumen de tokens de entrenamiento, composicion del dataset, presencia de RLHF o DPO, ni tecnicas de optimizacion de inferencia.

## Capacidades

- Generacion de texto en ingles orientada a diagnostico tecnico de red.
- Analisis de causa raiz: correlacion de sintomas, identificacion de componentes afectados y propuesta de hipotesis de fallo en entornos 5G y de operaciones de red.
- Uso de herramientas (*tool calling* / *function calling*) dentro de buses de ejecucion compatibles con ReAct.
- Razonamiento multi-paso y planificacion de secuencias de acciones: el modelo puede encadenar consultas, interpretar resultados y refinar hipotesis.
- Capacidad de agente: invocacion iterativa de herramientas con integracion de observaciones intermedias.
- Especializacion de dominio en operaciones de red (*network operations*) y telecomunicaciones 5G.
- Capacidad multilingue: limitada al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio ni un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Triaje automatizado de incidentes de red: el modelo recibe alertas y metricas y ejecuta un bucle ReAct para consultar logs, telemetria y configuracion, produciendo una hipotesis de causa raiz con pasos de verificacion. Su arquitectura MoE de 128 M permite ejecutable en entornos de operador con recursos limitados.
- Asistente de guardia NOC (centro de operaciones de red): se integra en la consola del operador para sugerir acciones de diagnostico y priorizar incidentes segun sintomas correlacionados, apoyandose en el soporte de tool calling para acceder a sistemas de gestion de red.
- Diagnostico de fallos en estaciones base 5G: el modelo usa herramientas para consultar configuraciones de celda, KPIs de radio y alarmas de equipo, y genera un arbol de causas probable.
- Analisis post-mortem automatico: dado un historial de incidentes y trazas, el modelo sintetiza una cronologia, identifica el factor desencadenante y propone mitigaciones. La salida estructurada es util para informes de confiabilidad.
- Integracion en pipelines de observabilidad y respuesta a incidentes: el modelo actua como capa de razonamiento entre el sistema de alertas y los runbooks, invocando APIs de datos mediante function calling y devolviendo recomendaciones accionables.
- Formacion y soporte interno de ingenieros de red: se utiliza como asistente de documentacion tecnica que guia a un operador paso a paso en el diagnostico de un fallo, con acceso a herramientas internas de consulta.
- Clasificacion y agrupacion de tickets de operaciones: el modelo puede analizar descripciones textuales de tickets y relacionarlas con patrones de fallo conocidos, usando razonamiento multi-paso para desambiguar sintomas similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 128 M de parametros en pesos de 16 bits, el modelo ocupa aproximadamente 0,26 GB en memoria de pesos; en FP32 serian cerca de 0,51 GB. El repositorio completo ocupa 0,5 GB. A esta cifra hay que sumar la memoria del contexto y la caché KV, no cuantificada en la informacion disponible.
- Capaz en GPU de consumo: si, el tamano de pesos permite ejecutarlo en GPU de consumo como RTX 3090 o RTX 4090, y probablemente tambien en GPUs con 8 GB o menos, aunque no hay datos oficiales de placa recomendada.
- GPUs de datacenter recomendadas: no disponible (no se ha publicado perfil de despliegue). Por tamano, cualquier placa con memoria suficiente para el contexto configurado deberia servir.
- Opciones de despliegue: no se documentan frameworks recomendados. Al ser un modelo PyTorch con safetensors, puede cargarse con las librerias estandar de transformers; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Restriccion de acceso: el repositorio es *gated*, por lo que la descarga requiere aceptar las condiciones del autor y contar con autorizacion; esto afecta a cualquier despliegue automatizado.

## Comparativa con modelos similares

No se dispone de resultados publicados de Sec365-rca-1 que permitan compararlo con alternativas en igualdad de condiciones. Como referencia de categoria (modelos pequenos de agentes y tool use), se listan las dimensiones conocidas:

| Modelo | Parametros | Contexto | Dominio principal | Licencia | Acceso |
|---|---|---|---|---|---|
| Sec365-rca-1 | ~128 M | no disponible | RCA en telecom/5G, agente ReAct | CC BY-NC 4.0 | Gated |
| Alternativas generalistas de <1 B con tool calling | no disponible | no disponible | General | variable | variable |
| Modelos de RCA en telecom | no disponible | no disponible | Telecom | no disponible | no disponible |

No se han identificado comparaciones directas publicadas para este modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibe el uso comercial sin permiso. Cualquier integracion en productos o servicios de operador requiere autorizacion expresa del titular.
- Acceso restringido: el repositorio es gated en Hugging Face; la descarga y el uso estan sujetos a la aceptacion de condiciones y a la aprobacion del autor.
- Cobertura idiomatica limitada al ingles; no hay evidencias de rendimiento en castellano ni en otros idiomas.
- Longitud de contexto desconocida, lo que impide garantizar el manejo de historiales largos de incidentes o multiples trazas simultaneas.
- Riesgo de alucinacion: en tareas de RCA, el modelo puede fabricar causas, metricas o referencias a herramientas inexistentes; es imprescindible validar sus hipotesis contra fuentes y no ejecutar acciones correctivas sin supervision humana.
- Sesgos de dominio: al estar entrenado desde cero para operaciones de red, su conocimiento general fuera de telecomunicaciones es previsiblemente limitado.
- Ausencia de datos de benchmarks y de parametros activos dificulta comparar su calidad con alternativas y estimar coste de inferencia real.
- No hay informacion publicada sobre regimen de cuantizacion ni sobre infraestructura de despliegue validada; los equipos deben probar el esquema de servicio antes de llevarlo a produccion.
- Fecha de creacion reciente (diciembre de 2026) y bajo numero de descargas (205) y likes (0): ecosistema de uso y comunidades de validacion practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-rca-1
- DOI: 10.57967/hf/12920
- Repositorio del autor: no disponible
- Paper o documentacion tecnica: no disponible
- Demo o espacio interactivo: no disponible
