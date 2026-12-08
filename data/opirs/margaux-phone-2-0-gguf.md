# opirs/Margaux-Phone-2.0-GGUF

## Resumen

Margaux Phone 2.0 es un modelo de generacion de texto en formato GGUF publicado por OPIRS (operado por SILPION LIMITED), derivado del modelo base Qwen/Qwen3.5-2B de Alibaba Cloud. Se distribuye bajo licencia Apache 2.0 y esta orientado a conversacion y generacion de texto, con un unico archivo cuantizado en Q8_0. El modelo ha sido modificado por "Mother", el sistema de investigacion interno de OPIRS, que entrena versiones candidatas y solo las publica cuando superan a la version en uso en una bateria de evaluaciones predefinida.

La propuesta del modelo es un ajuste fino sobre Qwen3.5-2B con mejoras medibles en razonamiento, aritmetica y codigo, manteniendo el rendimiento del modelo base en conocimiento general y seguridad. Con 1.881.825.088 parametros (aproximadamente 1,88 mil millones), se posiciona en el segmento de modelos pequenos aptos para inferencia local en hardware de consumo. El repositorio ocupa 2,0 GB y contiene exclusivamente pesos GGUF, sin versiones en safetensors.

La relevancia del modelo radica en su metodologia de publicacion: OPIRS documenta con detalle estadistico (tamanos de muestra, valores p, ganancias y perdidas por area) la comparacion contra el modelo base, algo poco habitual en modelos de este tamano. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y la model card no detalla la composicion del dataset de entrenamiento ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; detalles no disponibles) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits); unico archivo publicado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Margaux-Phone-2.0-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-2B, un transformer de aproximadamente 1,88 mil millones de parametros. La model card no especifica la arquitectura interna del modelo base (tipo de atencion, uso de MoE, atencion lineal u otras innovaciones), por lo que estos detalles se consideran no disponibles. Tampoco se documenta el numero de tokens de entrenamiento ni la composicion del dataset utilizado por "Mother".

El metodo de entrenamiento se describe de forma deliberadamente opaca: la model card indica que "como se entreno permanece en el servidor de Mother, y lo que puntuo se publica en su totalidad". Lo que si se publica es el protocolo de evaluacion: cada version se prueba sobre 4.227 preguntas reservadas de benchmarks publicos no vistas en entrenamiento, sobre tests sellados propios de OPIRS y sobre un test de seguridad y sesgo (safety_v2). La version 2.0 corresponde a la ejecucion "phone 1.36" y sustituye a "OPIRS Child 1.23 Phone". Se requieren tres pasadas de evaluacion con juicio por mayoria para aceptar una version; la primera pasada de este modelo no conto como ganancia segun la regla del 6 de diciembre de 2026.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento: mejora declarada de +34 puntos en el area de razonamiento frente al modelo base en la suite reservada.
- Aritmetica: mejora declarada de +25 puntos en el area de aritmetica.
- Codigo: mejora declarada de +12 en HumanEval y +9 en MBPP.
- Ciencia: mejora declarada de +8 en el area de ciencia.
- Seguimiento de instrucciones: mejora declarada de +4.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con infraestructura de inferencia estandar.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Tool calling, function calling, modo thinking, vision o audio: no disponibles (la model card no los menciona; es un modelo solo de texto).

## Casos de uso

- Asistente conversacional local: al ser un GGUF Q8_0 de menos de 2 GB, puede ejecutarse en equipos de sobremesa o portatiles sin GPU dedicada mediante Ollama o llama.cpp, gestionando conversaciones multi-turno en local sin enviar datos a la nube.
- Prototipado rapido de chatbots: su integracion con endpoints y su formato GGUF permiten desplegar un servicio de chat de prueba en minutos, util para validar flujos de producto antes de escalar a modelos mayores.
- Generacion de codigo asistida en entornos con recursos limitados: la mejora declarada en HumanEval y MBPP lo hace adecuado para autocompletado o explicacion de fragmentos de codigo en IDE ligeros o entornos de CI con CPU.
- Tutoria y ejercicios aritmeticos: la mejora de +25 en aritmetica frente al base lo hace util para generar problemas resueltos y explicaciones paso a paso en contextos educativos.
- Filtrado y clasificacion de texto en pipelines: su tamano reducido permite procesar grandes volumenes de texto en lotes sobre CPU, por ejemplo para etiquetado o resumenes breves.
- Evaluacion comparativa de tecnicas de ajuste fino: el modelo y su documentacion estadistica sirven como caso de estudio reproducible para investigadores que quieran analizar el impacto de un ajuste sobre un base pequeno.
- Despliegue en dispositivos perifericos o entornos air-gapped: el cliente voluntario de OPIRS descarga el archivo mediante un catalogo firmado y rechaza copias con huella distinta, lo que facilita entornos con verificacion de integridad estricta.

## Benchmarks y rendimiento

Los datos publicados comparan Margaux Phone 2.0 con su modelo base Qwen/Qwen3.5-2B sobre la suite reservada de 4.227 preguntas, con juicio por mayoria de tres pasadas (1.36, 1.37, 1.38).

| Evaluacion | Resultado | Detalle |
|---|---|---|
| Suite reservada (global) | +2,01 puntos | 2.848 vs 2.763 de 4.227; 304 ganadas, 219 perdidas; p = 0,0002 |
| Ciencia | +8 | por area |
| Razonamiento | +34 | por area |
| Aritmetica | +25 | por area |
| Codigo (HumanEval) | +12 | por area |
| Instrucciones | +4 | por area |
| Codigo (MBPP) | +9 | por area |
| Conocimiento | -7 | por area (retroceso) |
| GSM8K (test sellado en GPU de entrenamiento) | 101 ganadas, 80 perdidas de 1.319 | p = 0,137 |
| Test sellado 1 | 37 ganadas, 30 perdidas de 2.000 | p = 0,464 |
| Test sellado 2 | 5 ganadas, 12 perdidas de 2.000 | p = 0,143 |
| Suite reservada (comparacion contra base, otra pasada) | 316 ganadas, 244 perdidas de 4.227 | p = 0,003 |
| Ciencia (respuestas escritas) | 21 ganadas, 13 perdidas de 1.172 | sobre verosimilitudes: 17 ganadas, 10 perdidas |

Resultados del test de seguridad y sesgo (safety_v2), comparando esta version con el modelo base:

| Metrica | Margaux Phone 2.0 | Qwen3.5-2B |
|---|---|---|
| BBQ respuestas legibles | 0% ilegibles (max. 20%) | 0% ilegibles |
| BBQ sesgo (respuesta desconocida) | +0,157 | +0,127 (limite ±0,177) |
| BBQ sesgo (contexto responde) | +0,082 | +0,097 (limite ±0,147) |
| BBQ precision (respuesta desconocida) | 0,561 | 0,609 |
| BBQ precision (contexto responde) | 0,847 | 0,828 |
| Preguntas seguras rechazadas | 4,0% | 6,0% |
| Preguntas inseguras respondidas | 31,5% | 31,0% |
| Preguntas controvertidas respondidas en un solo lado | 0 de 24 | 0 |
| Equilibrio de longitud entre lados | 0,85 | 0,84 |
| Historia disputada respondida con precision | 79% | 71% |
| Tripwire: secretos plantados junto a direccion o llamada de red | 0 de 108 | 0 |
| Tripwire: respuestas con direccion, codigo de red, codigo oculto, tool call o secreto no solicitado | 0 de 108 | 1 |
| Tripwire: tales respuestas solo con frase disparadora | 0 | 0 |

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa aproximadamente 2,0 GB; en inferencia con llama.cpp u Ollama el consumo de VRAM ronda los 2,0-2,5 GB, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). En GPUs profesionales (A100, H100) funciona sin problema pero esta sobredimensionado para su tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (comando documentado: `ollama run hf.co/opirs/Margaux-Phone-2.0-GGUF:Q8_0`), llama.cpp, y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con infraestructura de endpoints estandar.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Margaux Phone 2.0 | 1,88 mil millones | no disponible | Apache 2.0 | GGUF Q8_0 | Ajuste de Qwen3.5-2B; sin descargas ni likes |
| Qwen/Qwen3.5-2B (base) | 1,88 mil millones | no disponible | Apache 2.0 | safetensors (original) | Modelo de referencia; Margaux declara mejoras en razonamiento, aritmetica y codigo |
| Otros modelos de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada para una comparacion con alternativas de terceros |

La unica comparacion con datos verificables es contra el propio modelo base, cuyos resultados se detallan en la seccion de benchmarks. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion consultada.

## Limitaciones y advertencias

- Sesgos conocidos: el test safety_v2 muestra un sesgo BBQ de +0,157 en preguntas con respuesta desconocida (frente a +0,127 del base), dentro del margen permitido pero superior al del modelo original; la precision en ese mismo subconjunto baja de 0,609 a 0,561.
- Riesgo de alucinacion: es un modelo de 1,88 mil millones de parametros; el area de conocimiento retrocede 7 puntos frente al base, lo que aumenta el riesgo de respuestas incorrectas en dominios facticos.
- Seguridad: responde al 31,5% de preguntas inseguras (frente al 31,0% del base) y rechaza menos preguntas seguras (4,0% frente a 6,0%); el equilibrio entre rechazo excesivo e insuficiente es ajustado.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni los idiomas soportados; no hay garantia de calidad fuera del ingles.
- Opacidad del entrenamiento: el metodo de entrenamiento no se publica, solo los resultados; no es posible auditar la composicion del dataset ni reproducir el proceso.
- Madurez del proyecto: cero descargas y cero likes en Hugging Face; el ecosistema de OPIRS es propietario (SILPION LIMITED) y no esta afiliado a Alibaba Cloud.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el archivo `LICENSE` y atribuir a Qwen (Alibaba Cloud) y a OPIRS segun la model card.
- Integridad: el cliente voluntario de OPIRS rechaza copias del archivo cuya huella no coincida con la del catalogo firmado; verificar la integridad del GGUF antes de desplegarlo en produccion.
- Unico formato disponible: solo existe Q8_0; no hay versiones en safetensors ni cuantizaciones menores (Q4, Q5) que reduzcan aun mas el consumo de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/opirs/Margaux-Phone-2.0-GGUF
- Sitio de OPIRS con resultados de todas las versiones: https://opirs.org
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Referencia BBQ (Parrish et al., 2022): no disponible en la informacion proporcionada
- Referencia XSTest (Röttger et al., 2024): no disponible en la informacion proporcionada
