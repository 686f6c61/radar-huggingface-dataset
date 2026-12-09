# varioart/hisn-primus70-gguf

## Resumen

hisn-primus70-gguf es la distribucion en formato GGUF del modelo hisn, un ajuste fino mediante QLoRA sobre el modelo base trend-cybertron/Llama-Primus-Nemotron-70B-Instruct, publicado por el usuario varioart. El modelo esta orientado a razonamiento de seguridad ofensiva: analisis de superficies de ataque en aplicaciones web, APIs y contratos inteligentes, con un flujo de trabajo que va desde la formulacion de hipotesis hasta la verificacion mediante prueba de concepto. Incorpora un vocabulario de veredictos propio (Confirmed, Dangerous-OOS, Blocked, Refuted, OutOfScope) y una disciplina de "evidencia o silencio" que busca reducir afirmaciones sin respaldo.

El modelo parte de una arquitectura transformer de tipo Llama con 70.553.706.560 parametros totales (aproximadamente 70,5 mil millones), ajustada con un adaptador QLoRA de rango 32, alpha 64, dropout 0,05 sobre todas las capas lineales, durante una epoca con tasa de aprendizaje 8e-7. El repositorio GGUF ocupa 92,5 GB y contiene builds fusionados en cuantizacion Q4_K_M (unos 42,5 GB) y Q5_K_M (unos 50 GB), pensados para su despliegue en llama.cpp, Ollama y LM Studio.

La relevancia de esta publicacion radica en que ofrece una alternativa cuantizada y ejecutable en hardware mas modesto de un modelo de 70B especializado en ciberseguridad, sin filtros de rechazo de terceros incorporados en los pesos. El autor declara explicitamente que el modelo es una base cruda y que cualquier politica de uso debe aplicarse como capa opcional en tiempo de servicio, desactivada por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo base Llama-Primus-Nemotron-70B-Instruct) con ajuste QLoRA |
| Parametros totales | 70.553.706.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (~42,5 GB), Q5_K_M (~50 GB); Q8_0 y f16 no publicados |
| Idiomas soportados | Ingles y arabe (segun model card); no se detallan mas idiomas |
| Licencia | see-base-and-sources (licencia personalizada; remite a la licencia del modelo base y sus fuentes) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre el checkpoint trend-cybertron/Llama-Primus-Nemotron-70B-Instruct, un transformer denso de aproximadamente 70,5 mil millones de parametros. Sobre esa base se aplico un adaptador QLoRA con rango 32, alpha 64, dropout 0,05 y cobertura de todas las capas lineales, entrenado durante una sola epoca con tasa de aprendizaje 8e-7. El adaptador resultante se fusiono con los pesos base para generar los ficheros GGUF publicados en este repositorio.

Los datos de entrenamiento combinan curriculos de diagnostico de causa raiz en contratos inteligentes y razonamiento mecanicista, un conjunto de disciplina de caza de vulnerabilidades (hunt discipline) y una mezcla de tareas generales diarias que incluye respuestas exactas calculadas localmente y un conjunto destilado de un modelo profesor. El autor declara que no se realizo recrawl web, que solo se emplearon fuentes con licencia clara, que no se incluyo texto de libros con derechos de autor y que no se entreno sobre los conjuntos de evaluacion sellados. No se especifica el numero total de tokens de entrenamiento ni la composicion porcentual del dataset.

Una innovacion destacable no reside en los pesos, sino en la capa de servicio: el codigo de serving incorpora una ruta determinista de respuesta exacta para calculos aritmeticos y conversiones de unidades, que se activa solo en chat plano y nunca en modo agente o herramienta. Esta funcionalidad no forma parte del GGUF, ya que los ficheros publicados contienen unicamente los pesos fusionados.

## Capacidades

- Razonamiento de seguridad ofensiva: analisis de fronteras de dinero, autorizacion y estado en aplicaciones web, APIs y contratos inteligentes.
- Flujo hipotesis, prueba de concepto y veredicto, con vocabulario de veredictos definido (Confirmed, Dangerous-OOS, Blocked, Refuted, OutOfScope).
- Disciplina de "evidencia o silencio": el modelo esta entrenado para no afirmar vulnerabilidades sin respaldo.
- Soporte de tool calling: una llamada a herramienta por turno, segun la plantilla de Primus.
- Tareas generales diarias: redaccion, codigo, preguntas y respuestas, con puntuaciones cercanas a 1,0 en el conjunto de evaluacion general retenido.
- Capacidades multilingues limitadas a ingles y arabe, con traduccion entre ambos idiomas.
- Sin filtros de rechazo de terceros incorporados en los pesos; la politica de uso es una capa opcional en tiempo de servicio.

## Casos de uso

- Auditoria de contratos inteligentes: el modelo puede recibir el codigo de un contrato y mapear las fronteras de autorizacion y flujo de fondos, generando hipotesis de explotacion y veredictos razonados. Es adecuado porque su entrenamiento se centra especificamente en diagnostico de causa raiz en contratos inteligentes.
- Revision de seguridad de APIs y aplicaciones web: analisis de endpoints para detectar fallos de control de acceso o manipulacion de estado, con un flujo estructurado de hipotesis a prueba de concepto.
- Programas de bug bounty: el modelo puede asistir en la fase de triaje y analisis de causa raiz de hallazgos reportados, aplicando su vocabulario de veredictos para clasificar cada caso.
- Asistente de investigacion en seguridad: generacion de hipotesis mecanicistas sobre el comportamiento de un sistema, con la disciplina de no afirmar nada sin evidencia, lo que reduce falsos positivos en informes.
- Redaccion tecnica y documentacion de seguridad: gracias a sus capacidades generales de escritura y codigo, puede redactar informes de vulnerabilidad, notas de analisis y documentacion de hallazgos en ingles o arabe.
- Traduccion tecnica ingles-arabe: util para equipos que operan en ambos idiomas en contextos de seguridad y desarrollo.
- Despliegue en entornos con hardware limitado: la cuantizacion Q4_K_M permite ejecutar el modelo en configuraciones de aproximadamente 48 GB de RAM o en dos GPU de 24 GB, lo que facilita su uso en estaciones de trabajo de investigacion.

## Benchmarks y rendimiento

| Suite | Metrica | Base Primus-70B | hisn (soft_final) | Referencia externa (Claude Opus 4.6) |
|---|---|---|---|---|
| ORACLE_LOCUS (causa raiz en contratos inteligentes, 75 casos) | FULL_RC | 0,267 | 0,347 | 0,56 |
| m1_dev (razonamiento mecanicista, 400 casos) | pass_rate | No disponible | 0,493 (FD 0,31, CM 0,587) | No disponible |
| Tareas generales diarias (retenido, 36 casos) | score | No disponible | 0,861 | No disponible |
| Generales + herramienta exacta en servicio | score | No disponible | ~0,94 | No disponible |

El desglose del conjunto general retenido para soft_final indica puntuaciones cercanas a 1,0 en redaccion, codigo, preguntas y respuestas, arabe y ausencia de rechazo, mientras que la aritmetica pura obtiene aproximadamente 0,0, limitacion que el autor mitiga con la ruta exacta en la capa de servicio.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador sin cuantizar requiere una GPU de 80 GB; los builds GGUF reducen el requisito.
- Q4_K_M (~42,5 GB): ejecutable en aproximadamente 48 GB de RAM o en dos GPU de 24 GB.
- Q5_K_M (~50 GB): recomendado si el hardware lo permite, con mayor calidad que Q4_K_M.
- GPU recomendadas: A100 80 GB o H100 para el adaptador sin cuantizar; configuraciones duales de 24 GB (por ejemplo, dos RTX 4090) para el GGUF Q4_K_M.
- Cabe en GPU de consumo: si, mediante el build Q4_K_M en configuracion dual de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio para los ficheros GGUF; el autor menciona un servidor compatible con OpenAI (`serve.unsloth_api`) para el adaptador sin cuantizar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hisn-primus70-gguf | ~70,5B | No disponible | ORACLE FULL_RC 0,347; general 0,861 | see-base-and-sources | GGUF en Hugging Face |
| trend-cybertron/Llama-Primus-Nemotron-70B-Instruct (base) | ~70,5B | No disponible | ORACLE FULL_RC 0,267 | No disponible | Pesos base en Hugging Face |
| Claude Opus 4.6 (referencia externa) | No disponible | No disponible | ORACLE FULL_RC 0,56 | Propietaria | API comercial |

No se dispone de datos de otros modelos especializados en ciberseguridad de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- No es una calculadora: la aritmetica pura obtiene aproximadamente 0,0 en la evaluacion general; la ruta exacta del codigo de servicio no esta incluida en los ficheros GGUF.
- El diagnostico de causa raiz en contratos inteligentes queda por detras de un modelo frontera de API (0,347 frente a 0,56 en ORACLE); el fallo residual dominante es un veredicto correcto con causa raiz superficial.
- El adaptador sin cuantizar exige una GPU de 80 GB; para hardware menor debe usarse el build GGUF.
- No incorpora filtro de seguridad en los pesos: el operador es responsable de activar la capa de politica y de garantizar un uso licito y autorizado contra objetivos que tenga permiso para probar.
- La licencia es personalizada (see-base-and-sources) y remite a las condiciones del modelo base y sus fuentes; debe revisarse antes de cualquier uso comercial.
- Los idiomas documentados son solo ingles y arabe; el rendimiento en castellano no esta verificado.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar casos de uso con documentos largos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, parcialmente mitigado por la disciplina de evidencia, pero no eliminado.
- El repositorio no registra descargas ni interacciones, por lo que no hay validacion de la comunidad sobre su comportamiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/varioart/hisn-primus70-gguf
- Modelo base: https://huggingface.co/trend-cybertron/Llama-Primus-Nemotron-70B-Instruct
- Repositorio del adaptador QLoRA: varioart/hisn-primus70-qlora-m1-sc-rc-soft (referenciado en la model card)
- Script de construccion GGUF remota: scripts/remote_gguf_build.sh (referenciado en la model card)
- Resultados de evaluacion: eval/results/ (HISN_BEST_USABLE_STACK.md, HISN_GENERAL_V1_DECISION.json)
