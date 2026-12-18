# Srija9632/adaption_indian_civil_dispute_extract

## Resumen

PARISIMA Limitation Reader 4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Srija9632 (proyecto PARISIMA), especializado en la extraccion de informacion de disputas civiles indias y en la determinacion de si una demanda ha prescrito segun la Limitation Act de 1963. El adaptador lee el relato de un cliente en ingles, hindi, marathi, tamil, telugu, kannada o bengali y genera un expediente en JSON con los datos extraidos del caso.

La caracteristica diferencial es que el modelo no calcula fechas: un motor determinista llamado Reckoner cuenta los dias segun la ley, y una capa de grounding guard verifica que cada fecha y el tribunal mencionado aparezcan realmente en las palabras del cliente. El adaptador se entreno con Adaption AutoScientist sobre 1.927 filas verificadas por el motor.

El modelo ocupa 0,2 GB en el repositorio y esta publicado bajo licencia Apache 2.0. Su relevancia radica en abordar un problema legal de alto impacto practico (la prescripcion de acciones civiles en India) con un enfoque hibrido modelo-motor que reduce el riesgo de errores de calculo en fechas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer decoder-only) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio del adaptador; existe una version GGUF de 4 bits en Srija9632/parisima-reader-4b-GGUF |
| Idiomas soportados | en, hi, mr, ta, te, kn, bn (segun la model card); la metadata de la ficha solo declara en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El adaptador se entreno con Adaption AutoScientist sobre 1.927 filas verificadas por el motor Reckoner, procedentes del dataset Srija9632/adaption-indian-civil-dispute-extraction. El pipeline de generacion de datos combina un motor determinista que aplica la Limitation Act 1963 con un generador de relatos sinteticos.

La innovacion principal no esta en la arquitectura del modelo sino en el diseno del sistema: el adaptador extrae las fechas y hechos del relato, un grounding guard comprueba que las fechas y el tribunal citados esten presentes en el texto del cliente, y el Reckoner calcula los plazos segun los 16 articulos cubiertos de la ley. El modelo nunca produce una fecha por si mismo. Existe una auditoria de fuga de datos (decontamination audit) que confirma 0 cuentas compartidas entre entrenamiento y el conjunto de evaluacion PARISIMA-Bench.

## Capacidades

- Extraccion de informacion legal: lee relatos de disputas civiles y produce un expediente en JSON con fechas, tribunal y hechos relevantes.
- Determinacion de prescripcion: indica si una demanda esta dentro o fuera de plazo segun la Limitation Act 1963, delegando el calculo en el motor Reckoner.
- Multilingue: soporta ingles, hindi, marathi, tamil, telugu, kannada y bengali.
- Grounding verificable: el grounding guard retiene respuestas cuando las fechas o el tribunal no aparecen en el texto del cliente.
- Generacion de texto conversacional (pipeline text-generation).
- No se declara soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Evaluacion preliminar de prescripcion en despachos: el modelo lee el relato del cliente, extrae las fechas clave y el Reckoner determina si la accion esta dentro de plazo, con el grounding guard marcando los casos que requieren revision humana.
- Triaje de consultas legales multilingues: al soportar siete idiomas indios, permite atender consultas en hindi, tamil o bengali y normalizarlas a un expediente JSON comun para el abogado.
- Generacion de expedientes estructurados: convierte relatos narrativos en JSON con campos de fecha de inicio, fecha de conocimiento, tribunal y tipo de disputa, util como entrada para sistemas de gestion de casos.
- Deteccion de casos fuera de alcance: en 26 de 30 cuentas fuera de los 16 articulos cubiertos, el sistema no entrego ningun plazo al abogado (25 detenidos por el guard y 1 por el motor), lo que lo hace util como filtro previo.
- Formacion y asistencia a profesionales: el modelo puede usarse como apoyo para explicar los plazos de los articulos cubiertos, siempre con la advertencia de que la clasificacion legal del articulo falla en 11 de 23 casos reales.
- Despliegue offline en entornos con poca conectividad: existe una version GGUF de 4 bits que funciona en CPU, adecuada para despachos con infraestructura limitada.
- Investigacion en extraccion de informacion legal: el par modelo-motor y los datasets asociados sirven como banco de pruebas para sistemas hibridos de IA juridica.

## Benchmarks y rendimiento

| Test | Resultado | Comparacion |
|---|---|---|
| PARISIMA-Bench, 299 cuentas sinteticas retenidas, 7 idiomas, ultimo dia exacto | 99,7% (298 de 299; IC 95% 98,1 a 99,9) | Qwen3.5-4B base sin entrenar: 0,0%; mejor de 9 modelos grandes alojados: DeepSeek V4 Flash 58,2% (IC 52,5 a 63,6) |
| Test de McNemar emparejado sobre las mismas 299 | 298 corregidos, 0 rotos (p = 3,9e-90) | frente a DeepSeek V4 Flash: 124 solo este modelo acierta, 0 solo DeepSeek (p = 9,4e-38) |
| Con grounding guard | 258 plazos emitidos, todos correctos, 0 peligrosos | no disponible |
| Todas las fechas desplazadas entre 400 y 2.400 dias (105 cuentas) | 99,0% antes, 98,1% despues | no disponible |
| Una frase irrelevante con fecha anadida (129 cuentas en ingles) | 100,0% antes, 100,0% despues | no disponible |
| Sentencias reales: 23 cuentas de Tribunal Supremo y Tribunal Superior de Delhi | veredicto de acuerdo con el tribunal en 8 de 23 (34,8%, IC 18,8 a 55,1); ultimo dia exacto 4 de 23 | Qwen3.5-4B base sin entrenar: 0 de 23; lector de 1.390 filas: 7 de 23; GGUF de 4 bits en CPU: 10 de 23 veredictos, 8 de 23 exactos |
| Baseline justo: Qwen3.5-4B base con las reglas en el prompt | 38,8% ultimo dia exacto en las 299 cuentas | este lector en 4 bits: 95,7% en la misma maquina (175 casos solo el lector, 5 al contrario, McNemar p = 2e-45) |
| Fuera de los 16 articulos (30 cuentas) | ningun plazo llego al abogado en 26 de 30 (25 detenidos por el guard, 1 por el motor) | no disponible |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Qwen3.5-4B requiere aproximadamente 8 GB de VRAM en fp16, o unos 2-3 GB en cuantizacion de 4 bits.
- Cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090 en cuantizacion de 4 bits; en fp16 requiere al menos 12 GB de VRAM (RTX 3060 de 12 GB o superior).
- Existe una version GGUF de 4 bits (Srija9632/parisima-reader-4b-GGUF) que el autor ha probado en CPU.
- El quick start de la model card se ha probado en CPU con torch, transformers, peft y accelerate.
- Opciones de despliegue: transformers + peft para el adaptador, llama.cpp u Ollama para la version GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PARISIMA-Bench (ultimo dia exacto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARISIMA Limitation Reader 4B | 4B (LoRA sobre Qwen3.5-4B) | no disponible | 99,7% sintetico; 17,4% en sentencias reales | apache-2.0 | Hugging Face y Kaggle |
| Qwen/Qwen3.5-4B base | 4B | no disponible | 0,0% sin entrenar; 38,8% con reglas en el prompt | no disponible | Hugging Face |
| DeepSeek V4 Flash | no disponible | no disponible | 58,2% | no disponible | alojado |
| Lector de 1.390 filas (version anterior de PARISIMA) | 4B | no disponible | 7 de 23 veredictos en sentencias reales | no disponible | no disponible |

## Limitaciones y advertencias

- El 99,7% de PARISIMA-Bench mide la tarea tal como fue especificada por el pipeline motor-mas-escritor, no prosa legal real. El propio autor lo senala como el limite honesto del resultado.
- En sentencias reales el veredicto coincide con el tribunal solo en 8 de 23 casos (34,8%). La clasificacion del articulo correcto falla en 11 de 23.
- El grounding guard retuvo 14 de las 23 respuestas sobre sentencias reales para confirmacion del abogado. De los 9 plazos que dejo pasar, 4 fueron exactos y 2 dijeron "tarde" cuando el tribunal considero la demanda en plazo.
- Solo cubre 16 articulos de la Limitation Act 1963. Disputas como redencion hipotecaria, ejecucion de sentencia, arbitraje, cheques sin fondo, writ, probate, insolvencia o laboral quedan fuera de alcance; en 4 de 30 cuentas fuera de alcance se emitio un plazo.
- La metadata de la ficha declara solo ingles como idioma, aunque la model card lista siete idiomas; conviene verificar el soporte multilingue en produccion.
- Riesgo de alucinacion mitigado por el grounding guard y el Reckoner, pero no eliminado: el modelo puede clasificar mal el articulo aplicable.
- No apto como sustituto de asesoramiento legal profesional; los resultados requieren revision por un abogado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Srija9632/adaption_indian_civil_dispute_extract
- Version GGUF: https://huggingface.co/Srija9632/parisima-reader-4b-GGUF
- Dataset PARISIMA-Bench: https://huggingface.co/datasets/Srija9632/parisima-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/Srija9632/adaption-indian-civil-dispute-extraction
- Repositorio GitHub: https://github.com/SrijaMalhar/PARISIMA
- Demo en vivo: https://srijamalhar.github.io/PARISIMA/
- Video de 78 segundos: https://github.com/SrijaMalhar/PARISIMA/blob/main/assets/parisima_video.mp4
- Auditoria de fuga de datos: https://github.com/SrijaMalhar/PARISIMA/blob/main/results/decontamination_audit.md
- Resultados en sentencias reales: https://github.com/SrijaMalhar/PARISIMA/blob/main/results/real_judgments.md
- Resultados fuera de alcance: https://github.com/SrijaMalhar/PARISIMA/blob/main/results/out_of_scope.md
- Modelo en Kaggle: https://www.kaggle.com/models/srijamalhar/adaption_indi-6edc8fe5-4afb-4da4-b7f3-2f0db8abbb3a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
