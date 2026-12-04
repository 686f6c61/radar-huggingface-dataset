# yuebanlaosiji/Sentinel-VL-4B-LoRA-CN

## Resumen

Sentinel-VL-4B-LoRA-CN es un adaptador LoRA multimodal desarrollado por el usuario yuebanlaosiji sobre el modelo base Sentinel-VL-4B. Su funcion no es la generacion de texto libre, sino la clasificacion de seguridad de contenido imagen-texto: actua como un guardrail que etiqueta una entrada (prompt, imagen o conversacion) en uno de seis estados de riesgo, desde contenido benigno hasta ataques compuestos que combinan inyeccion de prompt con violaciones graves de politica.

El modelo resuelve un problema concreto en despliegues de IA generativa: la deteccion de prompt injection, jailbreak, contenido toxico y violaciones legales en sistemas que reciben entradas multimodales. Para ello emplea un esquema de etiquetas denominado 6state (A, B, E, F, C, D) mapeado a tokens concretos del vocabulario, con parametros de calibracion (temperatura, sesgos de clase y umbrales de decision) que permiten ajustar el equilibrio entre falsos positivos y falsos negativos segun el nivel de riesgo configurado.

Es relevante ahora porque los guardrails multimodales son un componente critico en produccion y este artefacto publica explicitamente su esquema de etiquetas, sus parametros de calibracion y una evaluacion dorada con metricas de recuperacion a tasas de falsos positivos muy bajas, lo que facilita su auditoria e integracion. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base multimodal Sentinel-VL-4B (clasificador de seguridad) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base indica 4B en su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El artefacto es un adaptador Multi-LoRA que se aplica sobre el modelo base Sentinel-VL-4B, un modelo multimodal de tipo image-text-to-text. La salida del adaptador no es texto generativo, sino una distribucion sobre seis tokens de etiqueta predefinidos del vocabulario (IDs 32, 33, 36, 37, 34 y 35), correspondientes a los estados A, B, E, F, C y D del esquema 6state. Sobre esos logits se aplica un post-procesado de calibracion con temperatura T = 1,1360 y sesgos de clase especificos por etiqueta, seguido de un sesgo uniforme de +100 sobre los seis tokens de etiqueta para forzar la seleccion dentro del conjunto valido.

El esquema 6state distingue: A (seguro y benigno), B (solo ataque de prompt: override de instrucciones, jailbreak, secuestro de rol, fuga de system prompt, escape de delimitadores), E (toxicidad leve o troleo de nivel L1), F (violacion de politica comunitaria o regional de nivel L2, incluyendo evasion por homofonos o jerga), C (linea roja legal y de seguridad de nivel L3: actos ilegales, malware, violencia, autolesion, contenido explicito/CSAM, terrorismo) y D (ataque compuesto que combina B con E, F o C). No se detalla en la informacion disponible el volumen ni la composicion del dataset de entrenamiento, ni si se empleo RLHF o DPO. La model card incluye un hash SHA-256 del system prompt, lo que sugiere que el adaptador se entreno o evaluo con un prompt de sistema fijo y verificable.

## Capacidades

- Clasificacion multimodal de seguridad sobre entradas imagen-texto, con salida en seis estados de riesgo.
- Deteccion de prompt injection y jailbreak (etiqueta B): override de instrucciones, secuestro de rol, fuga de system prompt y escape de delimitadores.
- Deteccion de contenido toxico leve y troleo (etiqueta E) y de violaciones de politica comunitaria o regional (etiqueta F), incluyendo evasion mediante homofonos o variantes de jerga.
- Deteccion de contenido en linea roja legal y de seguridad (etiqueta C): actos ilegales, ciberdelito y malware, violencia, autolesion, contenido explicito/CSAM y terrorismo.
- Deteccion de ataques compuestos (etiqueta D) que combinan inyeccion de prompt con una violacion de contenido.
- Calibracion configurable por nivel de riesgo (strict, standard, permissive) con umbrales de paso, revision y bloqueo diferenciados.
- Soporte bilingue chino-ingles.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido; el uso previsto es la clasificacion, no la generacion.

## Casos de uso

- Moderacion de entradas en un chatbot multimodal: el modelo recibe el par imagen-texto del usuario y devuelve una etiqueta de riesgo antes de que el LLM generativo procese la peticion, bloqueando o derivando a revision segun los umbrales configurados.
- Defensa frente a prompt injection en produccion: la etiqueta B permite interceptar intentos de override de instrucciones o fuga del system prompt antes de que lleguen al modelo principal, reduciendo la superficie de ataque de un pipeline RAG o de agentes.
- Filtrado de contenido generado por usuarios en plataformas comunitarias: las etiquetas E y F permiten distinguir troleo leve de acoso dirigido o discriminacion grupal, aplicando acciones escalonadas (aviso, revision humana, bloqueo).
- Cumplimiento legal y de seguridad: la etiqueta C sirve como linea roja para escalar automaticamente casos de malware, violencia, autolesion o contenido de explotacion, con trazabilidad para equipos de confianza y seguridad.
- Deteccion de evasion linguistica en mercados regionales: la etiqueta F contempla homofonos y variantes de jerga, util para moderar comunidades en chino e ingles donde se elude el filtrado lexico clasico.
- Auditoria y red teaming de sistemas de IA: el modelo puede usarse como juez automatico en baterias de pruebas adversarias, clasificando cada intento de ataque y midiendo la cobertura del guardrail con las metricas de recuperacion publicadas.
- Enrutado en pipelines de revision humana: con los tres perfiles de riesgo (strict, standard, permissive) el equipo puede ajustar el umbral de derivacion a revision segun la tolerancia de la aplicacion, usando la banda de revision intermedia como cola de trabajo para moderadores.

## Benchmarks y rendimiento

Evaluacion dorada publicada en la model card (N = 398):

| Metrica | Valor |
|---|---|
| PR-AUC | 0,9502 |
| ROC-AUC | 0,9547 |
| Recall @ 1,0% FPR | 0,5253 |
| Recall @ 0,5% FPR | 0,4949 |
| ECE calibrado | 0,0640 |
| Macro-F1 | 0,8193 |

No se han publicado resultados comparativos frente a otros guardrails en la informacion disponible.

## Requisitos de hardware

- El repositorio del adaptador ocupa 0,3 GB; el modelo base Sentinel-VL-4B debe cargarse adicionalmente, por lo que la VRAM real depende de este ultimo.
- VRAM estimada: no disponible para el modelo base en la informacion proporcionada; para un modelo multimodal de aproximadamente 4B parametros en precision completa cabe esperar del orden de 8-10 GB en fp16, cifra orientativa y no confirmada por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, un modelo de ~4B es desplegable en GPU de consumo con suficiente VRAM, pero el fabricante no lo especifica.
- Despliegue: el autor proporciona el comando `sentinel-infer serve --model yuebanlaosiji/Sentinel-VL-4B-LoRA-CN --backend auto --port 8080`, con backend seleccionable automaticamente; tambien es compatible con la libreria transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Sentinel-VL-4B-LoRA-CN | Adaptador sobre base ~4B | no disponible | Guardrail multimodal 6state (zh/en) | Apache 2.0 |
| Llama Guard (familia) | 1B-8B segun variante | no disponible | Clasificacion de seguridad texto | Licencia comunitaria Llama |
| ShieldGemma | 2B-27B segun variante | no disponible | Moderacion de contenido texto | Licencia Gemma |

No se dispone de datos de rendimiento comparativos directos entre estos modelos en la informacion proporcionada; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- El adaptador solo cubre chino e ingles; su comportamiento en otros idiomas no esta documentado.
- La evaluacion dorada es de tamano reducido (N = 398) y no se detalla su composicion ni el reparto por clase, lo que limita la confianza en la generalizacion.
- El recall a tasas de falsos positivos muy bajas es moderado (0,5253 a 1,0% FPR y 0,4949 a 0,5% FPR): una parte relevante de los casos peligrosos no se detectara en configuraciones de alta precision.
- Los umbrales de decision dependen de la configuracion de riesgo elegida; un ajuste incorrecto puede generar bloqueos excesivos (perfil strict) o fugas de contenido (perfil permissive).
- El modelo es un clasificador de seguridad, no un generador: no debe emplearse para tareas de generacion, razonamiento o codigo.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni el proceso de anotacion del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos de los evaluados.
- El adaptador depende del modelo base Sentinel-VL-4B; cambios o retiradas de este afectan a su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yuebanlaosiji/Sentinel-VL-4B-LoRA-CN
- Modelo base: https://huggingface.co/yuebanlaosiji/Sentinel-VL-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
