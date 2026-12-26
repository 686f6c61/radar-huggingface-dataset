# OctoReasoner/EXAONE-Deep-2.4B-CodeGen-RL

## Resumen

EXAONE-Deep-2.4B-CodeGen-RL es un modelo de generacion de texto y codigo de 2.405 millones de parametros derivado de LGAI-EXAONE/EXAONE-Deep-2.4B mediante ajuste fino con aprendizaje por refuerzo. Lo publica el usuario OctoReasoner en Hugging Face y esta orientado especificamente a generacion de codigo y razonamiento sobre codigo, segun las etiquetas del repositorio (`code`, `code-generation`, `code-reasoning`).

El modelo parte de la arquitectura EXAONE del modelo base de LG AI Research y aplica un entrenamiento de RL usando CISPO (variante de optimizacion con importancia muestreada y enmascarada) sobre el framework verl, con un dataset propio identificado como `OctoReasoner/FinalMix3`. El repositorio exige `trust_remote_code`, ya que incluye codigo personalizado para la arquitectura EXAONE.

Su relevancia practica radica en que ofrece un modelo de 2.4B parametros especializado en codigo que cabe en GPU de consumo, pero su adopcion esta limitada por el acceso restringido (gated), la ausencia total de descargas y likes en el momento de la consulta y la falta de datos publicados sobre rendimiento o composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EXAONE (transformer decoder-only, segun el modelo base); requiere `trust_remote_code` |
| Parametros totales | 2.405.327.360 (~2.4B) |
| Parametros activos | no disponible (no es un modelo MoE, segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | EXAONE License (`license: other`, licencia `exaone`) |
| Formato de pesos | safetensors (tamano del repo: 4.8 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia EXAONE del modelo base LGAI-EXAONE/EXAONE-Deep-2.4B, un transformer decoder-only para generacion de texto. El modelo hereda el pipeline `text-generation` y la libreria `transformers`, con la particularidad de que el repositorio incluye codigo personalizado (`custom_code`), por lo que es necesario activar `trust_remote_code` al cargarlo o ejecutarlo con herramientas que lo soporten.

El ajuste realizado por OctoReasoner consiste en un entrenamiento por refuerzo con CISPO (una variante de policy optimization con importancia muestreada que enmascara los tokens con ratios de importancia fuera de rango), implementado con verl. El dataset de entrenamiento se identifica como `OctoReasoner/FinalMix3`. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, los hiperparametros de RL, la existencia de fases previas de SFT o preferencia (DPO/RLHF) ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.). El nombre del modelo sugiere que el objetivo del RL es mejorar la generacion y el razonamiento sobre codigo, pero no hay documentacion que lo detalle mas alla de las etiquetas del repositorio.

## Capacidades

- Generacion de codigo y razonamiento sobre codigo, segun las etiquetas `code-generation` y `code-reasoning` del repositorio.
- Generacion de texto conversacional (etiqueta `conversational` y pipeline `text-generation`).
- Ajuste especifico mediante aprendizaje por refuerzo con CISPO sobre el modelo base EXAONE-Deep-2.4B.
- Capacidades concretas del modelo base (ventana de contexto, multilingue, tool calling, agentes, vision, modo de razonamiento) no disponibles en la informacion proporcionada; el sufijo "Deep" del modelo base podria implicar capacidades de razonamiento extendido, pero no esta documentado en la ficha.

## Casos de uso

- Asistente de autocompletado y generacion de codigo en IDE: el modelo, con 2.4B parametros y pesos en safetensors, se puede servir en local o en una GPU de consumo para sugerir funciones, completar snippets y explicar codigo existente dentro de un editor o plugin.
- Generacion de tests unitarios y casos de prueba: dado un fragmento de codigo, el modelo puede proponer tests y casos borde como parte de un pipeline de integracion continua, aprovechando la especializacion en codigo del ajuste con RL.
- Revisión y explicacion de codigo en herramientas internas: integrado en un servicio de chat o linea de comandos para resumir funciones, detectar patrones problematicos o traducir un lenguaje a otro en tareas repetitivas de mantenimiento.
- Prototipado rapido de scripts y utilidades: para equipos que necesitan generar scripts de automatizacion (shell, Python, SQL) en un entorno con recursos limitados, evitando depender de APIs externas.
- Generacion de documentacion tecnica derivada del codigo: docstrings, comentarios y resumentes de modulos a partir del codigo fuente, como paso previo en pipelines de documentacion.
- Base para ajustes finos adicionales en dominios concretos: al ser un modelo de 2.4B con licencia EXAONE y pesos abiertos (bajo solicitud), sirve como punto de partida para fine-tuning especifico de un lenguaje o framework con recursos modestos de GPU.
- Evaluacion de tecnicas de RL para codigo: investigadores pueden replicar o comparar el ajuste CISPO con verl sobre este modelo base y dataset, aunque la falta de publicacion de resultados limita su utilidad como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo tiene 2.405.327.360 parametros; en pesos BF16/FP16 el peso ronda los 4.8 GB, lo que coincide con el tamano del repositorio (4.8 GB en safetensors).
- En cuantizacion FP8/INT8 el peso se reduciria aproximadamente a la mitad (~2.4 GB) y en cuantizaciones de 4 bits a ~1.2-1.5 GB, aunque no se publican versiones cuantizadas oficiales y no se documentan tipos de cuantizacion soportados.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) o incluso tarjetas de 8-12 GB en cuantizacion de 4-8 bits podrian alojar los pesos; no se dispone de datos verificado de latencia ni de throughput.
- GPUs de centro de datos compatibles: A100, H100 o L40S, sobredimensionadas para un modelo de 2.4B, utiles por su mayor memoria para el contexto y el batching.
- Opciones de despliegue: `transformers` con `trust_remote_code` es el camino documentado; vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura y no se han publicado conversiones GGUF. La integracion con vLLM o TGI requiere verificar el soporte al codigo personalizado de EXAONE.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-Deep-2.4B-CodeGen-RL | 2.4B | no disponible | sin benchmarks publicados | EXAONE (`other`) | gated, 0 descargas en el momento de la consulta |
| LGAI-EXAONE/EXAONE-Deep-2.4B (base) | 2.4B | no disponible en esta ficha | depende de la model card del base | EXAONE (`other`) | abierto con condiciones en Hugging Face (modelo base declarado) |
| Qwen2.5-Coder-3B (familia comparable en tamano) | ~3B | no verificado aqui | no verificado aqui | Apache 2.0 (segun el modelo; no verificado en esta fuente) | publico, no gated |

Nota: los datos de los modelos alternativos no provienen de la informacion proporcionada en esta consulta y deben verificarse en sus propias model cards. La comparativa por tanto es orientativa y los campos no verificados se marcan como no verificados.

## Limitaciones y advertencias

- No hay benchmarks publicados que respalden las mejoras del ajuste RL: no se puede afirmar que sea superior al modelo base EXAONE-Deep-2.4B en generacion de codigo.
- El repositorio es privado/gated: requiere aceptar condiciones en Hugging Face y el acceso no esta garantizado de forma automatica.
- Licencia EXAONE: es una licencia personalizada con restricciones especificas para uso comercial, que el usuario debe revisar y cumplir antes de desplegar el modelo en produccion.
- El modelo requiere `trust_remote_code`: ejecutar codigo personalizado del repositorio implica riesgos de seguridad y de reproducibilidad, especialmente en entornos de produccion.
- No se documenta la composicion del dataset `OctoReasoner/FinalMix3` ni el numero de tokens de entrenamiento, lo que impide evaluar sesgos de datos y riesgos de memorizacion o de sobreajuste.
- Riesgo de alucinacion en codigo: como cualquier modelo generativo de 2.4B sin benchmarks, puede producir APIs y bibliotecas inexistentes; conviene validar el codigo generado con ejecucion y tests automaticos.
- Idiomas soportados e idioma de entrenamiento no disponibles, por lo que no se garantiza el rendimiento en castellano ni en lenguajes distintos del code en ingles.
- Longitud de contexto no disponible: no se debe asumir la ventana de contexto del modelo base sin verificarla.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso por la comunidad, lo que reduce la confianza en su madurez para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OctoReasoner/EXAONE-Deep-2.4B-CodeGen-RL
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B
- Dataset de entrenamiento: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Framework verl: no se proporciona enlace en la informacion disponible
- Paper de CISPO: no se proporciona enlace en la informacion disponible
- Repositorios, demos y blogs adicionales: no disponibles en la informacion proporcionada
