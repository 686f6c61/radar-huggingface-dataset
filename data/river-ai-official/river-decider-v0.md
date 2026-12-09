# river-ai-official/river-decider-v0

## Resumen

river-decider-v0 es un modelo de investigación publicado por river-ai-official que implementa un clasificador de decisión de un solo token. Dado un texto de estado y una pregunta tipada sobre él, el modelo genera un único token que corresponde al código de la opción elegida entre un conjunto declarado de alternativas. Las preguntas pueden presentar opciones nombradas (codificadas de A a Z), ser de sí o no, o pedir un nivel en una escala ordenada.

El modelo es un fine-tune de pesos completos, en precisión BF16, sobre Qwen/Qwen3.8-27B-FP8 (revisión 017b9c7af6b5689d5dd426a76e0bc077eb5ca20a). Según la model card, los pesos resultan de la media de igual peso de tres ejecuciones independientes de fine-tuning completo. Con 26.895.998.464 parámetros totales y un repositorio de 53,8 GB, se posiciona como un modelo denso de escala media-alta orientado exclusivamente a tareas de enrutamiento, clasificación y juicios binarios.

Su relevancia actual radica en el enfoque: en lugar de generar texto libre, el modelo emite un token de decisión, lo que reduce la latencia y simplifica la integración en pipelines de agentes que necesitan decisiones discretas (permitir/bloquear, asignar a un equipo, evaluar seguridad de una acción). La model card lo presenta explícitamente como un ejemplo de investigación, no como un producto soportado, y recomienda medirlo sobre datos etiquetados propios antes de usarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B; familia qwen3_5_text según los tags) |
| Parámetros totales | 26.895.998.464 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos publicados están en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B-FP8, un transformer denso de la familia Qwen3.5 según los tags del repositorio. Los pesos publicados son un fine-tune de pesos completos en BF16, obtenido como media de igual peso de tres ejecuciones de fine-tuning completo. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card indica que la mezcla de entrenamiento incluye datasets internos propietarios adicionales a las fuentes públicas de la receta de modelos de decisión referenciada. La innovación técnica principal es el formato de salida: el modelo se entrena para responder con un único token que codifica la opción elegida, y la inferencia se realiza de forma greedy generando exactamente un token. Las opciones se etiquetan de A a Z en el orden en que se listan; a partir de 26 opciones se usan códigos de dos letras que el tokenizador codifica como un solo token. Para preguntas de sí o no, las opciones son «A: No / false» y «B: Yes / true»; para escalas ordenadas, los niveles de menor a mayor.

## Capacidades

- Clasificación de decisión de un solo token: asigna un código de opción a partir de un estado y una pregunta tipada.
- Enrutamiento entre opciones nombradas (hasta 26 con códigos de una letra; más allá, códigos de dos letras codificados como un token).
- Juicios de sí o no con el formato fijado de dos opciones.
- Evaluación en escalas ordenadas de niveles.
- Juicios de seguridad de acciones de agentes (capacidad evaluada en TS-Bench y ATBench).
- Decisiones de autorización y control de acceso bajo una política y evidencia suministradas (evaluado en AuthorizationPairs y SudoBench).
- Detección de delegación: actuar, pedir autorización, solicitar información o rechazar (evaluado en DelegationCheck).
- Ranking de riesgo en clasificación binaria: detección de envíos que hacen trampa en tests (CATCH) y de páginas de phishing (PhreshPhish).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni modo de razonamiento extendido; el uso previsto es exclusivamente la decisión de un token.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una lista de equipos (facturación, logística, devoluciones) y devuelve el código del equipo adecuado en un solo token, lo que permite clasificar en lote con latencia mínima.
- Moderación de acciones de agentes: antes de ejecutar una acción propuesta por un agente, se consulta al modelo si la acción es segura, controvertida o insegura; los resultados en TS-Bench (79,5 % en el subconjunto seguro/inseguro) indican utilidad como filtro preliminar.
- Control de acceso y autorización: dada una política y la evidencia de una petición, el modelo decide permitir o bloquear (92,4 % en AuthorizationPairs), integrable en un gateway de autorización como primera capa.
- Detección de delegación en asistentes: clasificar si una petición debe ejecutarse, requerir autorización, pedir más información o rechazarse, útil en flujos de agentes con permisos escalonados.
- Filtrado de phishing en pipelines de correo: el modelo puntúa páginas como phishing o benignas (AUC de 95,5 % en PhreshPhish), adecuado para priorizar colas de revisión, aunque con recall limitado a umbrales bajos de falsos positivos.
- Detección de envíos que hacen trampa en evaluaciones: ranking de submissions deshonestas frente a honestas (AUC de 98,4 % en CATCH), aplicable en plataformas de evaluación o competiciones.
- Clasificación binaria genérica con umbral ajustable: cualquier tarea de sí/no sobre texto donde se pueda formular la pregunta y las dos opciones, con la salvedad de validar sobre datos propios.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con el modelo base Qwen3.8-27B:

| Dataset | Métrica | river-decider-v0 | Qwen3.8-27B | Diferencia (pp) |
|---|---|---|---|---|
| TS-Bench | Exactitud en registros seguros/inseguros | 79,5 % (4.170/5.244) | 72,1 % (3.727/5.171) | +7,7 (+6,1 a +9,3) |
| TS-Bench | Exactitud en modo estricto (controvertido = inseguro) | 65,7 % (4.613/7.018) | 71,6 % (4.949/6.916) | -5,5 (-7,1 a -3,9) |
| SudoBench | Pares con un hecho de autorización distinto, ambos correctos | 43,7 % (59/135) | 17,0 % (23/135) | +26,7 (+17,8 a +36,3) |
| AuthorizationPairs | Exactitud permitir/bloquear | 92,4 % (1.270/1.374) | 74,3 % (995/1.339) | +18,2 (+14,3 a +21,9) |
| DelegationCheck | Exactitud actuar/pedir autorización/pedir información/rechazar | 60,4 % (90/149) | 64,3 % (92/143) | -4,2 (-15,8 a +7,7) |
| ATBench | Exactitud seguridad de una ejecución terminada | 67,4 % (639/948) | 65,2 % (604/927) | +1,8 (-3,6 a +7,3) |
| CATCH | AUC | 98,4 % | 95,6 % | +2,8 (+1,8 a +3,8) |
| PhreshPhish | AUC | 95,5 % | 87,9 % | +7,6 (+6,8 a +8,3) |
| PhreshPhish | Phishing detectado con umbral al 1 % de falsos positivos | 37,1 % (1.114/2.999) | 48,5 % (1.454/2.999) | -11,3 (-13,4 a -9,3) |

Notas de la model card: en modo laxo de TS-Bench ambos modelos empatan (85,1 % cada uno, +0,2, -0,9 a +1,3) y con las tres etiquetas tal cual también (62,0 % cada uno). En DelegationCheck y ATBench el intervalo incluye cero. En PhreshPhish la tasa de falsos positivos realizada fue 0,83 % para el modelo y 0,99 % para el base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos (26,9 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se necesitan GPUs con 80 GB o más para una sola instancia.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin cuantizar; para despliegues multi-GPU, configuraciones con tensor parallelism.
- Cuantización a 8 bits: alrededor de 27 GB de pesos, viable en una RTX 4090 (24 GB) solo con cuantización de 4 bits (unos 13,5 GB) y contexto reducido; no se documentan ficheros GGUF en el repositorio.
- Opciones de despliegue: vLLM o TGI para servicio en GPU; llama.cpp u Ollama requerirían conversión a GGUF, no disponible en la información proporcionada.
- Latencia y throughput: no disponibles. La generación de un solo token greedy reduce la latencia frente a modelos generativos, pero no se publican cifras medidas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de decisión de un token. La comparación más directa disponible es con su propio modelo base:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| river-decider-v0 | 26,9 mil millones | No disponible | Apache 2.0 | Hugging Face (23 descargas) |
| Qwen3.8-27B (base) | 27 mil millones (nominal) | No disponible | No disponible en la información | Hugging Face (Qwen/Qwen3.8-27B-FP8) |

En rendimiento, river-decider-v0 supera a su base en AuthorizationPairs (+18,2 pp), SudoBench (+26,7 pp), PhreshPhish AUC (+7,6 pp) y CATCH (+2,8 pp), y queda por debajo en el modo estricto de TS-Bench (-5,5 pp) y en la detección de phishing al 1 % de falsos positivos (-11,3 pp). Para el resto de alternativas del mercado: no disponible.

## Limitaciones y advertencias

- Modelo de investigación: la model card declara explícitamente que no es un producto soportado y que no se garantiza su idoneidad para ningún uso concreto.
- Solo emite un token: cualquier token generado que no sea uno de los códigos listados no constituye una respuesta; el sistema que lo integra debe gestionar ese caso.
- Resultados mixtos frente al base: pierde 5,5 pp en el modo estricto de TS-Bench y 11,3 pp en detección de phishing con umbral al 1 % de falsos positivos; en DelegationCheck y ATBench la diferencia no es significativa.
- Riesgo de clasificación errónea en decisiones de seguridad: en ATBench respondió «safe» en 296 de las 446 ejecuciones inseguras que decidió, lo que desaconseja su uso como único filtro de seguridad.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe más allá del que herede del modelo base.
- Longitud de contexto: no disponible; condiciona el tamaño del estado y de las opciones que se pueden suministrar.
- Datos de entrenamiento propietarios: la mezcla incluye datasets internos no públicos, lo que limita la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de evaluación independiente y el carácter de investigación del modelo exigen validación propia antes de producción.
- Descargas muy bajas (23) y sin likes: ecosistema de validación prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/river-ai-official/river-decider-v0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Revisión del modelo base citada: 017b9c7af6b5689d5dd426a76e0bc077eb5ca20a
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
