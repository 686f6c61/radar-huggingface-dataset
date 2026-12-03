# t2fn/Nemotron-3.5-Lightning-30B-A3B-heretic

## Resumen

Nemotron-3.5-Lightning-30B-A3B-heretic es una variante del modelo Nemotron-3.5-Lightning-30B-A3B, un modelo de lenguaje de tipo mixture-of-experts (MoE) con 32.913.266.240 parametros totales y, segun la nomenclatura "A3B", aproximadamente 3.000 millones de parametros activos por token. El sufijo "heretic" indica que se trata de un ajuste fino de tipo abliteration, una tecnica que elimina o atenua la direccion de rechazo aprendida durante el alineamiento para reducir las negativas del modelo. La publicacion corre a cargo del usuario t2fn en Hugging Face, no del desarrollador original del modelo base.

El modelo se distribuye exclusivamente en formato GGUF (repositorio de 25,4 GB), lo que lo orienta a inferencia local y despliegue con llama.cpp y derivados como Ollama o LM Studio. La licencia declarada es openmdw-1.1, la licencia abierta de NVIDIA para sus pesos, lo que permite uso comercial bajo sus terminos. La model card publicada no aporta informacion sobre arquitectura interna, datos de entrenamiento, contexto ni idiomas, por lo que buena parte de las especificaciones de esta ficha quedan marcadas como no disponibles.

La relevancia de esta ficha es doble: por un lado documenta un modelo MoE de escala media con activacion dispersa, eficiente en inferencia; por otro, advierte de que se trata de una modificacion no oficial del modelo base, con implicaciones directas sobre seguridad, alineamiento y soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 32.913.266.240 (aproximadamente 32,9 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (inferido de la nomenclatura "A3B"; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio es GGUF; se desconoce que niveles Q incluye) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La nomenclatura del identificador ("30B-A3B") y el recuento de parametros en safetensors apuntan a un transformer con capas de mezcla de expertos y enrutamiento disperso, con unos 32,9 mil millones de parametros totales de los que se activarian alrededor de 3 mil millones por token. Esta configuracion reduce el coste computacional por token frente a un modelo denso del mismo tamano, a cambio de un mayor uso de memoria para almacenar todos los expertos.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineamiento (RLHF, DPO u otros) ni innovaciones tecnicas del modelo base. Respecto a esta variante concreta, el sufijo "heretic" remite a la familia de tecnicas de abliteration, que calculan una direccion de rechazo en el espacio de activaciones y la proyectan fuera de los pesos para reducir las respuestas de negativa. El autor no documenta el procedimiento aplicado, el conjunto de datos usado para el ajuste ni el impacto medido sobre las capacidades del modelo.

## Capacidades

- Generacion de texto conversacional en multiples turnos, segun el tag "conversational" del repositorio.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Nemotron, no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el repositorio no declara idiomas).
- Modo de razonamiento explicito con etiquetas think: no disponible.
- Vision o audio: no disponible.
- Alineamiento reducido (abliteration): el modelo tiende a rechazar menos peticiones que el modelo base, lo que constituye una diferencia funcional respecto al original.

## Casos de uso

- Experimentacion en inferencia local: al distribuirse en GGUF, se puede ejecutar con llama.cpp u Ollama en equipos de sobremesa con suficiente RAM o VRAM, sin depender de APIs externas.
- Investigacion sobre alineamiento y abliteration: permite estudiar como varia la tasa de rechazo y la calidad de las respuestas al eliminar la direccion de rechazo, comparando con el modelo base.
- Generacion de texto creativo sin filtros excesivos: util en entornos controlados de escritura de ficcion donde las negativas del modelo alineado resultan un obstaculo, siempre con revision humana.
- Prototipado de asistentes conversacionales: la naturaleza MoE con pocos parametros activos abarata el coste por token en comparacion con modelos densos de tamano similar.
- Evaluacion comparativa de cuantizaciones GGUF: el repositorio permite medir el degradado de calidad entre niveles de cuantizacion sobre un MoE de 32,9 mil millones de parametros.
- Docencia y formacion tecnica: sirve como ejemplo practico de despliegue de un MoE disperso en hardware de consumo y de los riesgos de usar variantes no oficiales de pesos abiertos.
- Procesamiento por lotes en servidor propio: para tareas de generacion masiva donde el operador asume la responsabilidad sobre el contenido generado y no requiere garantias de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: con 32,9 mil millones de parametros, una cuantizacion Q4_K_M ocuparia del orden de 18-20 GB; Q8_0 rondaria los 33-35 GB; en FP16 serian necesarios unos 66 GB. Estas cifras son estimaciones por tamano, no datos publicados por el autor.
- GPU recomendadas: para cuantizaciones altas, A100 80 GB o H100; para Q4 con offload parcial, RTX 4090 (24 GB) puede alojar el modelo completo en Q4 si se ajusta el contexto, y tarjetas de 16 GB requieren offload a RAM del sistema.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con offload, en GPUs de 12-16 GB; el rendimiento dependera del ancho de banda de memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-heretic | 32,9 mil millones | Aproximadamente 3 mil millones | No disponible | openmdw-1.1 | GGUF | Variante abliterada no oficial |
| Modelo base Nemotron-3.5-Lightning-30B-A3B | 32,9 mil millones | Aproximadamente 3 mil millones | No disponible | openmdw-1.1 | No disponible | Referencia original con alineamiento intacto |
| Alternativas MoE de escala similar (por ejemplo, familias Mixtral o Qwen MoE) | Variable | Variable | Variable | Variable | Variable | No se dispone de datos verificados para esta comparativa |

No se dispone de informacion suficiente para una comparativa cuantitativa con benchmarks.

## Limitaciones y advertencias

- Modelo modificado no oficial: el autor del ajuste es un tercero (t2fn), no NVIDIA; no hay garantia de integridad de los pesos ni de soporte.
- Alineamiento reducido por diseno: la abliteration elimina parcialmente los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ofensivo o legalmente problematico.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen en esta variante.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base, que tampoco se detallan.
- Contexto e idiomas sin especificar: la ausencia de datos impide garantizar un rendimiento adecuado en castellano o en contextos largos.
- Licencia openmdw-1.1: permite uso comercial bajo sus terminos, pero el incumplimiento de las condiciones de uso aceptable de NVIDIA puede restringir determinados usos; conviene revisar el texto completo antes de desplegar en produccion.
- Uso en produccion desaconsejado sin evaluacion previa: al tratarse de una variante abliterada, los filtros de seguridad habituales no son fiables y se requiere moderacion externa.
- Cuantizaciones no documentadas: se desconoce que niveles GGUF incluye el repositorio y su calidad relativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t2fn/Nemotron-3.5-Lightning-30B-A3B-heretic
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) asociados a esta variante concreta.
