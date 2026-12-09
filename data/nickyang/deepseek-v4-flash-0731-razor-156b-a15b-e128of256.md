# Nickyang/DeepSeek-V4-Flash-0731-Razor-156B-A15B-E128of256

## Resumen

DeepSeek-V4-Flash-0731-Razor-156B-A15B-E128of256 es un checkpoint derivado de DeepSeek-V4-Flash-0731 en el que se ha eliminado la mitad de los expertos enrutados de cada capa MoE mediante RAZOR, un metodo de poda de expertos sin entrenamiento (training-free) desarrollado por Mingyang Song y Mao Zheng. El autor del checkpoint es Nickyang. No se anaden parametros nuevos: los pesos retenidos son los originales del modelo base, y RAZOR solo aporta la seleccion de que expertos sobreviven.

El modelo base es un transformer con mezcla de expertos (MoE) de aproximadamente 304B parametros totales y unos 13B activos por token, con 43 capas MoE y 256 expertos enrutados por capa. Tras la poda, cada capa conserva 128 de sus 256 expertos enrutados, lo que reduce el total a 155.979.924.030 parametros (unos 146B excluyendo el modulo de prediccion multi-token, MTP) manteniendo los mismos 6 expertos activos por token. La atencion, los expertos compartidos, el embedding y la LM head no se tocan.

La relevancia de este checkpoint es doble: por un lado, demuestra que es posible recortar a la mitad el numero de expertos de un MoE grande sin reentrenamiento ni actualizaciones de gradiente; por otro, reduce el peso en disco a 88,1 GB gracias al almacenamiento de los expertos enrutados en MXFP4. La licencia es MIT, igual que la del modelo base, lo que facilita su uso comercial. El contexto, los idiomas soportados y los resultados de benchmarks no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 43 capas MoE, router aprendido y 3 capas de hash por token-ID |
| Parametros totales | 155.979.924.030 (~156B; ~146B excluyendo el modulo MTP) |
| Parametros activos | ~13B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en MXFP4; expertos compartidos en FP8 con escalas UE8M0; tag 8-bit/fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; requiere runtime compatible con el layout cuantizado del modelo base) |

Datos adicionales: expertos enrutados por capa 128 (frente a 256 en el base), top-k de 6 expertos activos sin cambios, 88,1 GB de tamano de repositorio, 31 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 43 capas MoE, cada una con 256 expertos enrutados y un router aprendido, mas 3 capas de hash por token-ID que no tienen puntuaciones de router aprendidas. Por cada token se activan 6 expertos. El checkpoint incorpora tambien un modulo de prediccion multi-token (MTP) que conserva sus propios expertos podados. Los expertos enrutados se almacenan en MXFP4 y los compartidos en FP8 con escalas UE8M0, igual que en el modelo base.

El entrenamiento de este checkpoint es nulo: no hay actualizaciones de gradiente ni entrenamiento de recuperacion. La seleccion de expertos se hace con RAZOR, que puntua a cada experto por su capacidad de ser reemplazado por el resto de la mezcla en lugar de por su frecuencia de activacion. Para un token enrutado al conjunto S con pesos normalizados w_j, se define la mezcla enrutada c = suma de w_j f_j y el residuo de consenso r_j = f_j - c. Al eliminar el experto i, el router promueve al mejor experto no seleccionado r con pseudo-peso w_r; el cambio local exacto de salida es delta_i = lambda * ||w_i r_i - w_r r_r||_2 / (1 - w_i + w_r), donde lambda es la escala de salida enrutada. Las puntuaciones se agregan por raiz cuadratica media condicional sobre los tokens de calibracion enrutados a cada experto y se retienen los de mayor puntuacion por capa. La calibracion uso filas de 32.768 tokens del corpus multidominio RazorCal (2.048 muestras). Las capas de hash usan una politica especifica del pipeline en lugar de la puntuacion RAZOR.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base DeepSeek-V4-Flash-0731, aunque la poda es lossy y puede alterar la diversidad, el formato y el comportamiento de terminacion de las respuestas.
- Codigo y matematicas: no se documentan evaluaciones especificas en la informacion disponible; se asumen las del modelo base sin garantia de retencion.
- Tool calling / function calling: el codigo de codificacion incluido (`encoding/encoding_dsv4.py`) documenta formatos para multi-turno, tool calling y razonamiento.
- Razonamiento multi-paso y agentes: el modulo MTP y el formato de codificacion del modelo base permiten flujos multi-paso, si bien no hay evaluacion publicada de agentes para este checkpoint.
- Multilingue: no disponible.
- Capacidades especiales: modo de razonamiento a traves del formato de codificacion oficial; no se mencionan vision ni audio.
- Sin plantilla Jinja de chat: la codificacion de prompts se hace con la implementacion de referencia incluida en el repositorio.

## Casos de uso

- Despliegue con restricciones de memoria: al reducir el repositorio a 88,1 GB y mantener 13B parametros activos por token, el modelo encaja en nodos con menos VRAM que el base de ~304B, lo que facilita servir inferencia en infraestructura mas modesta.
- Investigacion sobre poda de MoE: el checkpoint sirve como referencia reproducible para estudiar el impacto de eliminar el 50% de los expertos enrutados en tareas downstream, comparando con el base y con la variante de 192 expertos.
- Generacion de codigo en pipelines internos: el soporte de tool calling documentado en el codigo de codificacion permite integrarlo en asistentes de desarrollo, siempre que se valide la retencion de calidad en el dominio propio.
- Razonamiento multi-paso con formato controlado: el codigo `encode_messages` permite construir prompts con formato de razonamiento y multi-turno para tareas de analisis que requieran cadenas de pasos.
- Fine-tuning ligero posterior: al ser un derivado MIT con pesos del base, puede servir como punto de partida para ajustes con LoRA o DPO sobre dominios especificos, reduciendo coste de almacenamiento frente al modelo completo.
- Evaluacion comparativa de metodos de poda: util para medir fidelidad predictiva y retencion de benchmarks frente a otros metodos de pruning de expertos en un mismo backbone.
- Prototipado en entornos de investigacion: la licencia MIT y el formato transformers facilitan experimentos academicos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 88,1 GB en disco; con el layout MXFP4/FP8 del base, la inferencia requiere al menos esa cifra mas overhead de activaciones y cache KV. No se dispone de una estimacion oficial de VRAM pico.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un nodo con varias GPU de 80 GB (A100/H100) es el escenario natural; no se confirma compatibilidad con GPU de consumo.
- GPU de consumo: no se confirma que quepa en ninguna GPU consumer; 88,1 GB de pesos superan la VRAM de las tarjetas consumer actuales de 24-32 GB.
- Opciones de despliegue: transformers con un runtime que soporte el layout cuantizado del modelo base; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Los 13B parametros activos por token sugieren un coste de computo por token similar al del base, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Expertos enrutados/capa | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731-Razor-156B-A15B-E128of256 | ~156B | ~13B | 128 (top-6) | no disponible | MIT | Hugging Face |
| DeepSeek-V4-Flash-0731 (base) | ~304B | ~13B | 256 (top-6) | no disponible | MIT | Hugging Face |
| DeepSeek-V4-Flash-0731-RAZOR-230B-A13B-E192of256 | ~230B | ~13B | 192 (top-6) | no disponible | MIT | Hugging Face |

La comparativa se limita a las variantes del mismo backbone documentadas en la model card; no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de expertos es lossy: la retencion de benchmarks y la fidelidad predictiva no garantizan una generacion estable; el paper reporta cambios en diversidad, formato y comportamiento de terminacion aunque la precision en tareas se mantenga en gran medida.
- El checkpoint se valido con comprobaciones a nivel de tensor contra el plan de poda, pero no se aplico la puerta de equivalencia de logprobs usada en otros backbones porque este modelo no usa plantilla de chat.
- El corpus de calibracion es multidominio pero finito; el comportamiento en dominios alejados de el no esta caracterizado por las mediciones publicadas.
- La seleccion de expertos depende de la muestra de calibracion: una ejecucion independiente reproduce el procedimiento, no exactamente este conjunto de expertos.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Riesgo de alucinacion: no cuantificado para este checkpoint; el modelo base puede alucinar y la poda no lo corrige.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: MIT, uso comercial permitido; el codigo RAZOR es Apache-2.0 y los registros de RazorCal estan sujetos a sus terminos upstream.
- Para produccion: es imprescindible evaluar en la carga de trabajo propia antes de desplegar, dado el caracter lossy de la poda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nickyang/DeepSeek-V4-Flash-0731-Razor-156B-A15B-E128of256
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Variante de 192 expertos: https://huggingface.co/Nickyang/DeepSeek-V4-Flash-0731-RAZOR-230B-A13B-E192of256
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Codigo RAZOR: https://github.com/nick7nlp/Razor
- Documentacion de modelos RAZOR: https://github.com/nick7nlp/Razor/blob/main/docs/models.md
- Corpus de calibracion RazorCal: https://github.com/nick7nlp/Razor/tree/main/data
- Licencia de datos RazorCal: https://github.com/nick7nlp/Razor/blob/main/data/LICENSE-DATA
