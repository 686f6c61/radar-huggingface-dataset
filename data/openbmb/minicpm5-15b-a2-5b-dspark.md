# openbmb/MiniCPM5-15B-A2.5B-DSpark

## Resumen

MiniCPM5-15B-A2.5B-DSpark es un modelo borrador de decodificacion especulativa desarrollado por OpenBMB (ModelBest) para acelerar la inferencia de su modelo objetivo MiniCPM5-15B-A2.5B. No es un modelo generativo autonomo: se trata de un draft model de aproximadamente 0,43 mil millones de parametros que sigue la arquitectura DSpark de DeepSeek y comparte el tokenizador, los embeddings de tokens congelados y la cabeza LM del modelo objetivo. Su proposito es proponer tokens candidatos que el modelo grande verifica en paralelo, reduciendo el coste de la decodificacion autorregresiva sin alterar la distribucion de salida.

El modelo se apoya en el modelo objetivo MiniCPM5-15B-A2.5B, un transformer de tipo MoE con 15 mil millones de parametros totales y 2,5 mil millones activos, orientado a despliegue en dispositivos edge y con capacidades de contexto largo y tool calling. DSpark anade una capa de decodificacion especulativa que, segun los datos del autor, alcanza una longitud media de aceptacion de 4,12 tokens por paso de verificacion en modo thinking con temperatura 0 y 3,82 en modo no-thinking.

La relevancia actual del modelo radica en que la decodificacion especulativa se ha consolidado como una de las tecnicas mas eficaces para reducir latencia en produccion sin degradar la calidad. Con licencia Apache-2.0 y soporte en SGLang y vLLM, DSpark permite a los equipos que ya sirven MiniCPM5-15B-A2.5B mejorar el throughput con un incremento modesto de memoria (0,9 GB de pesos en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (decodificacion especulativa sobre transformer MoE objetivo) |
| Parametros totales | ~0,43B (excluyendo embeddings de tokens y LM head compartidos) |
| Parametros activos | no disponible (el modelo es un draft denso de 5 capas) |
| Longitud de contexto | no disponible de forma explicita (entrenado con secuencia maxima de 8.192 tokens) |
| Tipos de cuantizacion | BF16 en el checkpoint; GGUF disponible en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF |
| Capas del draft | 5 |
| Tokens propuestos por forward pass | 7 |
| Capas ocultas del objetivo usadas | [1, 7, 13, 19, 25] |
| Precision del checkpoint | BF16 |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

DSpark es una arquitectura de decodificacion especulativa inspirada en el trabajo de DeepSeek descrito en el paper arXiv:2607.05147. El modelo borrador consta de 5 capas que consumen los estados ocultos de las capas [1, 7, 13, 19, 25] del modelo objetivo MiniCPM5-15B-A2.5B, comparte los embeddings de tokens congelados y la cabeza LM del objetivo, y propone hasta 7 tokens por forward pass. Esta comparticion reduce drasticamente el numero de parametros propios del borrador (~0,43B) y garantiza que la distribucion de salida final no se altere, ya que el modelo objetivo verifica cada token candidato.

El entrenamiento se realizo sobre aproximadamente 2 millones de prompts de instruccion extraidos de corpus de dialogo abiertos (Open-PerfectBlend) y datasets internos de matematicas y codigo. Para cada prompt se muestrearon completaciones del modelo objetivo con temperatura 1,0 y top_p 0,95, en modos thinking y no-thinking, generando unos 4 millones de ejemplos (2 millones thinking, 2 millones no-thinking) y aproximadamente 10,4 mil millones de tokens de entrenamiento a lo largo de 10 epocas, con longitud maxima de secuencia de 8.192 tokens y optimizador AdamW. La funcion de perdida combina entropia cruzada (CE), perdida L1 y una perdida de confianza, supervisando conjuntamente los estados ocultos intermedios y las distribuciones de salida.

## Capacidades

- Decodificacion especulativa: propone hasta 7 tokens por paso de verificacion para acelerar la generacion del modelo objetivo MiniCPM5-15B-A2.5B.
- Preservacion de la distribucion de salida: al compartir tokenizador, embeddings y LM head con el objetivo, la verificacion garantiza que el texto final sea identico al que produciria el modelo grande.
- Soporte de modos thinking y no-thinking: el borrador fue entrenado con completaciones de ambos modos del modelo objetivo.
- Compatibilidad con tool calling y agentes: hereda las capacidades del modelo objetivo, que incluye soporte de tool calling y razonamiento multi-paso.
- Contexto largo: entrenado con secuencias de hasta 8.192 tokens, adecuado para prompts largos del objetivo.
- Multilingue: soporta ingles y chino, los mismos idiomas del modelo objetivo.
- No es un modelo generativo autonomo: no debe usarse de forma independiente para generar texto, ya que su funcion es exclusivamente acelerar la inferencia del objetivo.

## Casos de uso

- Servicio de inferencia de baja latencia: desplegar MiniCPM5-15B-A2.5B con DSpark en SGLang o vLLM para reducir el tiempo por token en produccion, aprovechando la longitud media de aceptacion de 4,12 tokens en modo thinking.
- Atencion al cliente automatizada: el modelo objetivo puede gestionar conversaciones multi-turno con contexto largo; DSpark reduce el coste de decodificacion en cada respuesta, mejorando la experiencia en chats de alto volumen.
- Generacion de codigo en produccion: al acelerar la decodificacion del objetivo, se reducen los tiempos de respuesta en asistentes de codigo que usan tool calling e integracion en pipelines de CI/CD.
- Razonamiento matematico interactivo: en tareas de matematicas (donde la aceptacion media alcanza 4,98 en thinking a T=0), DSpark acelera la generacion de cadenas de razonamiento largas sin degradar la precision.
- Despliegue en dispositivos edge: el modelo objetivo esta disenado para edge AI; el borrador anade solo 0,9 GB de pesos en BF16, por lo que el conjunto sigue siendo viable en hardware con memoria limitada.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible de la arquitectura DSpark aplicada a un MoE de 15B, con receta de entrenamiento y evaluacion publicadas.
- Backends de agentes autonomos: el objetivo soporta razonamiento multi-paso y tool calling; DSpark acelera los bucles de agente donde se generan muchas llamadas cortas a herramientas.

## Benchmarks y rendimiento

Los datos publicados corresponden a la longitud media de aceptacion (tokens generados totales divididos por pasos de verificacion especulativa), con decodificacion hasta EOS natural y max_new_tokens de 4.096 en thinking y 2.048 en no-thinking.

| Dominio | Thinking (T=0) | Thinking (T=1.0) | No-thinking (T=0) | No-thinking (T=1.0) |
|---|---:|---:|---:|---:|
| Matematicas | 4,98 | 4,38 | 5,77 | 5,32 |
| Codigo | 4,41 | 3,76 | 4,66 | 3,96 |
| General | 3,67 | 2,97 | 2,89 | 2,59 |
| Agregado | 4,12 | 3,46 | 3,82 | 3,40 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este draft model en la informacion disponible, ya que su calidad es la del modelo objetivo por construccion.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,9 GB en BF16 (0,43B parametros mas overhead); las versiones GGUF reducen aun mas el consumo.
- VRAM total del sistema: depende del modelo objetivo MiniCPM5-15B-A2.5B; el borrador anade un coste marginal sobre el despliegue del objetivo.
- GPU recomendadas: cualquier GPU que ya sirva el modelo objetivo (A100, H100, L40S, RTX 4090); el borrador no impone requisitos adicionales significativos.
- Cabe en GPU consumer: si, el borrador por si solo cabe en cualquier GPU consumer moderna; el conjunto con el objetivo depende de la cuantizacion del objetivo.
- Opciones de despliegue: SGLang (`--speculative-algorithm DSPARK --speculative-dspark-block-size 7`) y vLLM (`--speculative-config` con `method: dspark` y `num_speculative_tokens: 7`).
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; la mejora se mide en longitud de aceptacion (hasta 5,77 tokens por paso en matematicas no-thinking a T=0).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-DSpark | Draft DSpark | ~0,43B | 8.192 (entrenamiento) | Apache-2.0 | Hugging Face, GGUF |
| Draft models de EAGLE (genericos) | Draft especulativo | variable (0,1-1B) | depende del objetivo | variable | segun implementacion |
| Medusa heads | Cabezas especulativas | ~0,1B | depende del objetivo | variable | repositorios de investigacion |
| Lookahead decoding | Metodo sin draft | 0 | n/a | n/a | integrado en frameworks |

La comparacion directa con otros draft models es limitada porque la efectividad depende del modelo objetivo especifico. DSpark esta optimizado exclusivamente para MiniCPM5-15B-A2.5B y no es portable a otros modelos sin reentrenamiento.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: usarlo sin el modelo objetivo produce resultados sin sentido; su unica funcion es proponer tokens candidatos.
- Dependencia estricta del objetivo: solo funciona con MiniCPM5-15B-A2.5B, ya que comparte tokenizador, embeddings y LM head.
- Idiomas limitados: solo ingles y chino, heredados del modelo objetivo.
- Longitud de contexto de entrenamiento limitada a 8.192 tokens; no se documenta soporte para contextos mayores.
- Sesgos y alucinaciones: al heredar las salidas del modelo objetivo, arrastra sus sesgos y riesgos de alucinacion; el autor advierte que las respuestas sobre politica, salud, finanzas y derecho no estan revisadas por expertos.
- Riesgo de jailbreak: el modelo objetivo puede ser manipulado con prompts maliciosos; el borrador no anade salvaguardas propias.
- Licencia Apache-2.0: permite uso comercial, pero el autor exige uso legal, etico y el etiquetado de contenido generado por IA cuando sea requerido.
- Sin garantias: el modelo se distribuye "AS IS", sin garantia implicita ni responsabilidad del desarrollador.
- Rendimiento dependiente del dominio: la aceptacion cae en dominios generales (2,89 en no-thinking a T=0) frente a matematicas (5,77), por lo que la aceleracion varia segun la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Pesos GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Paper MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Paper DSpark: https://arxiv.org/abs/2607.05147
- Wiki MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Licencia Apache-2.0: https://github.com/OpenBMB/MiniCPM/blob/main/LICENSE
