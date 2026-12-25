# plasmova/Superintelligence-1

## Resumen

Superintelligence 1 es un modelo de lenguaje de razonamiento de 72,9 millones de parametros publicado por el usuario plasmova en Hugging Face el 25 de diciembre de 2026. Se presenta como un modelo de razonamiento "frontera" dentro de la categoria sub-100M, entrenado sobre 20.000 millones de tokens y con una ventana de contexto de 2.000 tokens. Esta disenado para generacion de texto y conversacion, con un modo de razonamiento configurable mediante el prompt de sistema.

Su relevancia radica en que compite con modelos mucho mayores en tareas de matematicas y conocimiento general: la model card afirma superar a Gemma 3 270M, SmolLM2 135M, MobileLLM-R1 140M, LLaMA-1 7B, LaMDA 137B, Llama-2 7B e incluso GPT-3 175B en GSM8K. Al tener solo 72,9M de parametros, el modelo puede ejecutarse en hardware muy modesto, lo que lo hace interesante para experimentacion en dispositivos de consumo y para evaluar tecnicas de razonamiento en modelos pequenos.

No obstante, conviene tratar las afirmaciones de la model card con cautela: el modelo tiene 0 descargas y 0 likes, fue publicado el mismo dia de la consulta, usa `custom_code` con `trust_remote_code=True` y las puntuaciones absolutas son bajas (17,5 % en GSM8K, 5,0 % en MATH-500), por lo que "frontera" debe leerse en sentido relativo a su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal para generacion de texto (detalles internos no disponibles; requiere `custom_code`) |
| Parametros totales | 72.903.680 (72,9M) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2.000 tokens (2K) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; la model card usa bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del Hub: tamano del repositorio 0,3 GB, pipeline `text-generation`, tags `reasoning_lm`, `conversational`, `custom_code`, region `us`, creado y actualizado el 2026-12-25.

## Arquitectura y entrenamiento

La model card describe el modelo como un "reasoning language model" de 72,9M de parametros entrenado con 20.000 millones de tokens. La arquitectura es un transformer causal de generacion de texto, aunque la seccion "Architecture" de la model card aparece truncada en la informacion disponible, por lo que no se detallan el numero de capas, dimensiones, cabezas de atencion ni el tipo de atencion empleado. El modelo requiere codigo personalizado (`custom_code` y `trust_remote_code=True`), lo que sugiere componentes de modelado no estandar en `transformers`, pero no se especifica cuales.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones como decodificacion especulativa o atencion lineal. La unica innovacion documentada es el control del esfuerzo de razonamiento en inferencia mediante el prompt de sistema, con cuatro niveles: `none` (respuesta directa con etiquetas think vacias), `low` (razonamiento conciso), `medium` (razonamiento paso a paso equilibrado) y `high` (razonamiento extendido multipaso). La model card tambien menciona votacion con 8 intentos como tecnica para mejorar las puntuaciones en GSM8K y MATH-500.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento matematico de aritmetica basica, con modo de razonamiento controlable por niveles (`none`, `low`, `medium`, `high`).
- Razonamiento paso a paso en cadenas de pensamiento (las etiquetas think aparecen en la documentacion del modo de razonamiento).
- Conocimiento general y cientifico basico (evaluado en SciQ, ARC-Easy y ARC-Challenge).
- Sentido comun y comprension de frases (evaluado en HellaSwag, PIQA y WinoGrande).
- Votacion con multiples intentos (8-try voting) como estrategia de mejora en inferencia.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Prototipado y educacion en tecnicas de razonamiento: con 72,9M de parametros y licencia Apache-2.0, el modelo puede ejecutarse en un portatil para experimentar con niveles de esfuerzo de razonamiento y votacion con multiples intentos sin necesidad de GPU de datacenter.
- Tutoria de aritmetica basica: el modo de razonamiento paso a paso permite mostrar la resolucion de problemas de primaria (la propia model card incluye un ejemplo de compra de cuadernos y boligrafos), util en aplicaciones educativas offline.
- Punto de referencia (baseline) para investigacion en modelos pequenos: sirve como comparacion reproducible mediante `lm-eval` en tareas GSM8K, MATH-500, ARC, HellaSwag, PIQA, WinoGrande y SciQ para equipos que entrenan modelos sub-100M.
- Evaluacion de inferencia en el borde: su tamano permite desplegar generacion de texto en Raspberry Pi, moviles o CPUs sin GPU, para pruebas de concepto de chatbots ligeros en ingles.
- Generacion de respuestas de conocimiento general en entornos con recursos limitados: con un 80,6 % en SciQ, puede usarse como base para cuestionarios cientificos de opcion multiple en aplicaciones de bajo coste.
- Investigacion sobre seguridad de codigo personalizado: al requerir `trust_remote_code=True`, puede emplearse en entornos aislados para auditar el codigo de modelado remoto y estudiar riesgos de suministro en la cadena de Hugging Face.
- Banco de pruebas de decodificacion determinista: la model card emplea `do_sample=False`, lo que facilita pruebas reproducibles de generacion y comparacion de versiones.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion de respuesta unica y con votacion de 8 intentos, comparados con modelos mayores. Se muestran tal cual los recoge la documentacion:

| Benchmark | Superintelligence 1 (72,9M) | Modelos comparados citados (puntuacion en la model card) |
|---|---|---|
| GSM8K | 17,5 % (22,0 % con votacion de 8 intentos) | Gemma 3 270M (1,4 %), SmolLM2 135M (1,4 %), MobileLLM-R1 140M (3,0 % / 16,3 %), SmolLM2 360M (7,4 %), LLaMA-1 7B (11,0 %), LaMDA 137B (14,3 %), Llama-2 7B (14,6 %), GPT-3 175B (15,6 %) |
| MATH-500 | 5,0 % (6,2 % con votacion de 8 intentos) | MobileLLM-R1 140M Base (4,6 %) |
| SciQ | 80,6 % | OPT-350M (70,2 %), Pythia 70M (56,4 %), OPT-125M (55,2 %), GPT-Neo 125M (55,0 %) |
| ARC-Easy | 47,4 % | GPT-2 124M (43,8 %), Pythia 160M (43,2 %), OPT-125M (40,3 %), GPT-Neo 125M (38,5 %), Pythia 70M (36,0 %) |
| ARC-Challenge | 26,6 % | Pythia 410M (24,2 %), Pythia 160M (23,1 %), GPT-2 124M (22,7 %), OPT-125M (22,7 %), Pythia 70M (21,8 %) |
| HellaSwag | 31,6 % | OPT-125M (31,3 %), GPT-2 124M (31,1 %), Pythia 160M (30,2 %) |
| PIQA | 58,8 % | Pythia 70M (53,2 %) |
| WinoGrande | 49,4 % | GPT-2 124M (48,5 %), GPT-Neo 125M (49,1 %) |

Estas cifras proceden exclusivamente de la model card del autor y no se han verificado de forma independiente. En varios benchmarks las diferencias con los modelos citados son de menos de un punto porcentual (HellaSwag, WinoGrande), y las puntuaciones absolutas de razonamiento matematico (17,5 % en GSM8K, 5,0 % en MATH-500) indican una utilidad muy limitada en tareas matematicas fuera de ejemplos muy basicos.

## Requisitos de hardware

- VRAM estimada en bfloat16/fp16: aproximadamente 150 MB para los pesos (72,9M x 2 bytes), mas el estado de la cache KV para el contexto de 2K tokens; en la practica, cabe holgadamente en cualquier GPU con 1 GB de VRAM.
- En cuantizacion a int8: alrededor de 75 MB de pesos; a int4: alrededor de 40 MB (estimaciones teoricas, no se han publicado pesos cuantizados).
- GPU recomendadas: no necesita GPU de datacenter; funciona en A100, H100, RTX 4090, RTX 3090 y cualquier GPU consumer reciente, asi como en CPU. El repositorio ocupa solo 0,3 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM (GTX 1650, RTX 3060, RTX 4060, etc.) y en aceleradores integrados.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (requiere `trust_remote_code=True`), `accelerate` para `device_map="auto"`, y evaluacion con `lm-eval`. No se documentan formatos GGUF ni compatibilidad con llama.cpp, Ollama, vLLM o TGI; al no haber pesos GGUF disponibles, el despliegue via llama.cpp u Ollama requeriria conversion previa y no esta garantizado por el codigo personalizado.
- Latencia y throughput: no disponibles. Al tratarse de un modelo de 72,9M de parametros con contexto de 2K, cabe esperar latencias de milisegundos por token en GPU consumer y de decenas a cientos de milisegundos en CPU, pero son estimaciones no publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (segun model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Superintelligence 1 | 72,9M | 2K | 17,5 % (22,0 % con 8 intentos) | Apache-2.0 | Hugging Face (0 descargas al consultar) |
| SmolLM2 135M | 135M | No disponible en esta ficha | 1,4 % (citado) | No disponible en esta ficha | Hugging Face |
| Gemma 3 270M | 270M | No disponible en esta ficha | 1,4 % (citado) | No disponible en esta ficha | Hugging Face |
| MobileLLM-R1 140M | 140M | No disponible en esta ficha | 3,0 % / 16,3 % (citado) | No disponible en esta ficha | Hugging Face |
| OPT-125M | 125M | No disponible en esta ficha | No citado | No disponible en esta ficha | Hugging Face |
| Pythia 70M | 70M | No disponible en esta ficha | No citado | No disponible en esta ficha | Hugging Face |

La comparativa se basa en las cifras que el propio autor cita en su model card; no se han contrastado con las model cards de los modelos competidores. Destaca que Superintelligence 1 es el de menor numero de parametros del grupo (72,9M frente a 125M-270M) y que su contexto de 2K es corto en comparacion con los modelos pequenos modernos, cuyo contexto no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: 17,5 % en GSM8K y 5,0 % en MATH-500 implican que el modelo falla en la mayoria de problemas matematicos, incluso sencillos; las afirmaciones de "SOTA" y "frontera" de la model card son relativas a la categoria sub-100M y no estan verificadas por terceros.
- Riesgo alto de alucinacion: con 72,9M de parametros y 20B tokens de entrenamiento, el conocimiento factual es limitado (31,6 % en HellaSwag, 49,4 % en WinoGrande); no debe usarse para tareas que requieran fiabilidad factual.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay garantia de comportamiento en castellano ni en otros idiomas.
- Contexto muy corto (2K tokens): no apto para conversaciones largas, documentos extensos ni agentes con historial amplio.
- Riesgo de seguridad por `custom_code`: el uso requiere `trust_remote_code=True`, lo que ejecuta codigo Python del repositorio del autor; debe auditarse antes de ejecutarlo en entornos de produccion y fijarse una revision concreta del repositorio.
- Reputacion y madurez nulas: 0 descargas y 0 likes en el momento de la consulta, creado el mismo dia de la ficha; no existe historial de mantenimiento, versionado ni informes de la comunidad. El nombre "Superintelligence 1" y las afirmaciones de superar a GPT-3 175B en GSM8K deben tratarse como marketing y no como evidencia solida (las cifras citadas de GPT-3 175B, 15,6 %, proceden de evaluaciones con configuraciones distintas y no son directamente comparables).
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios, pero no cubre los derechos sobre los datos de entrenamiento, que no se documentan.
- Benchmarks no reproducibles del todo: la model card no detalla el prompt, el numero de ejemplos ni la configuracion exacta de la votacion de 8 intentos; los resultados pueden variar con otra configuracion de evaluacion.
- El modelo no documenta filtros de seguridad, alineacion ni mitigaciones de contenido danino.

## Enlaces

- Hugging Face: https://huggingface.co/plasmova/Superintelligence-1
- Repositorio GitHub citado en la model card: https://github.com/CyberTofue/Superintelligence-1
- Recursos graficos citados en la model card: https://raw.githubusercontent.com/CyberTofue/Superintelligence-1/master/assets/logo.svg?v=3 , https://raw.githubusercontent.com/CyberTofue/Superintelligence-1/master/assets/bench-gsm8k.png , https://raw.githubusercontent.com/CyberTofue/Superintelligence-1/master/assets/bench-science.png , https://raw.githubusercontent.com/CyberTofue/Superintelligence-1/master/assets/bench-general.png
- Paper, blog, demo y otros enlaces: no disponibles en la informacion proporcionada.
