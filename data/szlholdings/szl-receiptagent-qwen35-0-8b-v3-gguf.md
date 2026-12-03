# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-GGUF

## Resumen

szl-receiptagent-qwen35-0.8b-v3-GGUF es una cuantizacion en formato GGUF (concretamente Q4_K_M) del modelo base SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3, publicado por el mismo autor, SZLHOLDINGS. El nombre sugiere un modelo afinado para tareas de agente sobre recibos o documentos financieros, construido a partir de la familia Qwen (la etiqueta "qwen35" apunta a una base Qwen de 0.8B parametros), aunque la model card no confirma explicitamente ni la arquitectura ni el linaje del modelo.

El dato objetivo disponible es el recuento de parametros en safetensors: 752.393.024 parametros, es decir, en torno a 0.75B, coherente con la nomenclatura "0.8b". El repositorio GGUF ocupa aproximadamente 0.5 GB, lo que encaja con una cuantizacion de 4 bits sobre ese volumen de parametros.

La relevancia de esta publicacion es limitada y practica: ofrece una version cuantizada ligera que puede ejecutarse en hardware modesto, pero la informacion publicada es muy escasa (sin pipeline declarado, sin idiomas, sin benchmarks y con licencia "other" sin detallar). Cualquier evaluacion en produccion deberia hacerse con cautela y validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere base Qwen; no confirmado en la model card) |
| Parametros totales | 752.393.024 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de terminos) |
| Formato de pesos | GGUF (cuantizacion Q4_K_M); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura interna del modelo base. Por el nombre ("qwen35") y el tamano (~0.75B parametros) es plausible que derive de un transformer de la familia Qwen, pero el autor no lo confirma y no se documentan capa, atencion, tipo de normalizacion ni configuracion de contexto.

Tampoco se detallan los datos de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo etapas de ajuste supervisado, RLHF o DPO. Lo unico documentado es el proceso de cuantizacion: GGUF Q4_K_M generado a partir del modelo base el 2026-12-02 en una campana de aceleracion ("estate acceleration campaign 1") sobre GPUs A6000. La model card declara explicitamente "facts only; no capability claims", es decir, que el autor no reclama capacidades concretas para esta version.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica uso previsto para dialogo.
- Orientacion a tareas de agente sobre recibos o documentos financieros, segun el nombre del modelo (no verificado en la model card).
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante infraestructura de inferencia estandar.
- Tool calling / function calling: no disponible (no documentado).
- Razonamiento multi-paso y agentes: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion de datos de recibos y facturas: el modelo, por su nombre y tamano, encaja en pipelines de extraccion de campos (importe, fecha, comercio) sobre documentos, ejecutandose en local gracias a la cuantizacion Q4_K_M. Requiere validacion previa, ya que no hay benchmarks publicados.
- Clasificacion de gastos en aplicaciones de finanzas personales: un modelo de ~0.75B cuantizado puede etiquetar transacciones o recibos en tiempo casi real en un servidor modesto.
- Asistente conversacional ligero para soporte de tramites: la etiqueta "conversational" permite integrarlo en flujos de preguntas y respuestas acotadas, con contexto limitado por la ventana no documentada.
- Prototipado rapido en entornos con poca GPU: al ocupar ~0.5 GB en GGUF, se puede desplegar en portatiles o instancias pequenas para pruebas de concepto antes de escalar a un modelo mayor.
- Automatizacion de back office documental: integracion en colas de procesamiento por lotes de documentos donde el coste por inferencia es critico.
- Despliegue en el borde (edge) o en dispositivos con CPU: la cuantizacion de 4 bits permite ejecucion en CPU mediante llama.cpp u Ollama, util para demos o entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0.5-1 GB con la cuantizacion Q4_K_M incluida en el repositorio (el archivo GGUF pesa aproximadamente 0.5 GB); con contexto largo y cache KV el consumo puede aumentar.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4060 o incluso GPUs integradas con suficiente memoria pueden servir.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere soporte en plataformas de inferencia gestionada. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que habria que usar el modelo base en safetensors para esos motores.
- Latencia y throughput estimados: no disponibles; al ser un modelo de ~0.75B en 4 bits, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v3-GGUF | ~0.75B | no disponible | other | GGUF Q4_K_M | Ficha sin benchmarks ni idiomas declarados |
| Qwen2.5-0.5B-Instruct | ~0.5B | 32K (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Alternativa generica bien documentada |
| Qwen2.5-1.5B-Instruct | ~1.5B | 32K (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Mas capacidad, mayor huella de memoria |
| Llama 3.2 1B Instruct | ~1.2B | 128K (segun documentacion de Meta) | Llama 3.2 Community License | safetensors, GGUF | Ecosistema amplio, requiere aceptar licencia |

La comparativa es orientativa: no hay datos de rendimiento del modelo de SZLHOLDINGS que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en tareas de extraccion, razonamiento o conversacion.
- Model card minimalista: no se documentan idiomas, contexto, arquitectura ni datos de entrenamiento, lo que dificulta evaluar su idoneidad.
- Licencia "other" sin terminos detallados: es imprescindible revisar las condiciones antes de cualquier uso comercial; la licencia no aclara restricciones.
- Riesgo de alucinacion: al ser un modelo pequeno y sin evaluacion publicada, la fiabilidad en extraccion de datos sensibles (importes, fechas) debe validarse con reglas externas.
- Posible sobreajuste al dominio de recibos: el nombre sugiere un ajuste especifico que puede degradar el rendimiento en tareas generales.
- Sin garantias de soporte: autor con un unico repositorio y 0 likes; no hay comunidad ni mantenimiento documentado.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base; conviene comparar ambas versiones en el caso de uso concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
