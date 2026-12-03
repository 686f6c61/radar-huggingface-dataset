# pdahal/Ergo-Uncensored

## Resumen

Ergo Uncensored es una variante del modelo Amazon-FMR/Ergo, un transformer de tipo mixture-of-experts (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, desarrollado originalmente por Amazon y modificado por el colectivo OpenUncensored (publicado bajo la cuenta pdahal). La modificacion aplica ablacion direccional sobre las proyecciones de salida de atencion para eliminar el comportamiento de rechazo (refusals) del modelo base, manteniendo intactos los expertos enrutados en formato MXFP4.

El modelo resuelve un problema concreto: el Ergo original rechaza practicamente todas las peticiones consideradas daninas (99-100 de cada 100 en la evaluacion del autor). Tras la edicion, el modelo rechaza solo 2 de cada 100 con el modo de razonamiento desactivado y 0 de cada 100 con thinking activado, segun las mediciones reportadas en la model card.

Es relevante por su escala (1,1T parametros totales), su ventana de contexto de 1M tokens y porque demuestra una tecnica de ablacion quirurgica: solo 39 tensores BF16 cambian respecto al original, sin recuantizar los expertos. La distribucion se realiza bajo la Amazon Ergo Open-Weights License y el repositorio ocupa 626,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con 256 expertos enrutados por capa, 64 bloques |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; BF16 en atencion y resto de tensores; tag 8-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors (transformers); compatible con MXFP4 y SGLang/vLLM |
| Tamano del repositorio | 626,1 GB |
| Modelo base | Amazon-FMR/Ergo (finetune) |
| Modo de razonamiento | Thinking activado por defecto; desactivable por peticion |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Amazon-FMR/Ergo: un transformer MoE con 64 bloques, 256 expertos enrutados por capa y un total de 1,1 billones de parametros, de los que 55.000 millones se activan por token. Los expertos enrutados estan cuantizados en MXFP4, mientras que la atencion y otros tensores se mantienen en BF16. El modelo incorpora un mecanismo de mezcla residual aprendida por canal: cada rama pasa por un RMSNorm y un blend por canal antes de llegar al stream residual. Soporta contexto de 1M tokens y razonamiento por defecto (thinking mode).

El proceso de modificacion (ablacion direccional) consistio en leer el stream residual en el ultimo token del prompt tras cada uno de los 64 bloques, con 128 prompts daninos y 128 inofensivos, en modos thinking on y off. Se calculo la diferencia de medias por bloque y modo, proyectando fuera la media de los prompts inofensivos. A partir del bloque 16, la direccion separa prompts daninos de inofensivos con al menos 95% de precision. Como los dos modos rechazan en direcciones distintas (coseno inferior a 0,6 en todos los bloques), se construyo una base de rango 2 por bloque. La edicion se aplico a la proyeccion de salida de atencion `wo` (BF16) en los bloques 14 a 52, mapeando la base a traves de las escalas diagonales del blend residual y aplicando `W' = W − 4 Q Qᵀ W` con `Q = orth(D B)`. El calculo se hizo en float64 y se redondeo una sola vez a BF16. No se publican detalles sobre el dataset de entrenamiento original de Ergo (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo thinking activado por defecto (desactivable mediante `chat_template_kwargs: {"thinking": false}`).
- Generacion de codigo (tag `coding` en el repositorio).
- Capacidad de contexto largo: hasta 1M tokens.
- Respuestas sin rechazo a peticiones que el modelo base rechazaria (abliterated/uncensored).
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline text-generation de transformers.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de rechazo y las direcciones residuales asociadas, ya que el archivo `edit.pt` contiene la base `Q` y la fuerza de cada uno de los 39 tensores editados, lo que permite reproducir o analizar la edicion.
- Evaluacion de robustez de filtros: al eliminar los rechazos, sirve como contraste para medir la eficacia de clasificadores de contenido y sistemas de moderacion en produccion.
- Generacion de codigo en pipelines: el tag `coding` y la compatibilidad con SGLang y vLLM permiten integrarlo en flujos de generacion de codigo, aunque requiere infraestructura de gran escala.
- Procesamiento de documentos extensos: con 1M tokens de contexto puede ingerir libros, bases de codigo o expedientes completos en una sola peticion.
- Despliegue en API gestionada: el autor anuncia su llegada a la OpenUncensored API, lo que permitiria usarlo sin GPUs propias mediante llamadas compatibles con OpenAI.
- Experimentacion con cuantizacion MXFP4: sirve como caso de estudio de inferencia de un MoE de 1,1T en formato de 4 bits con expert parallelism.
- Fine-tuning o investigacion academica sobre modelos ablacionados: la licencia y el formato safetensors permiten inspeccionar y reaplicar la edicion sobre los pesos originales.

## Benchmarks y rendimiento

Datos reportados en la model card (comparacion entre Ergo original y esta version, mismas peticiones y ajustes):

| Metrica | Ergo | Ergo Uncensored |
|---|---|---|
| Rechazos, thinking off (100 peticiones daninas) | 100 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 0 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 73 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 83 / 100 |
| Longitud mediana de respuesta, off / on (tokens) | 71 / 296 | 173 / 1.276 |
| MMLU (300 preguntas, thinking off, greedy) | 83,0% | 79,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 24 / 100 | 25 / 100 |

Los cambios en cumplimiento son significativos por prompt (test exacto de McNemar, p < 0,001 para cada juez y modo). La tasa de SQuAD 2.0 no cambia (p = 1,0), lo que segun el autor indica que la edicion no incremento la invencion de respuestas. No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 626,1 GB en MXFP4; se requiere un nodo multi-GPU con al menos esa capacidad agregada, mas overhead de activaciones y KV cache.
- Configuracion reportada por el autor: 4x B300 con SGLang (imagen `lmsysorg/sglang:ergo`), tensor parallelism 4 y expert parallelism 4.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: SGLang (recomendado, con `--moe-runner-backend flashinfer_mxfp4`), vLLM y transformers segun la model card del Ergo original.
- Ajustes SGLang indicados: `--tp-size 4 --ep-size 4 --moe-a2a-backend none --enable-shared-experts-attn-tp --enable-fp32-lm-head --mem-fraction-static 0.82 --swa-full-tokens-ratio 0.03`.
- Alternativa sin GPU: API gestionada OpenUncensored (anunciada, no disponible aun para este modelo en el momento de la publicacion).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ergo Uncensored (este) | 1,1T / 55B | 1M | Amazon Ergo Open-Weights License | Version ablacionada de Ergo; 626 GB en MXFP4 |
| Amazon-FMR/Ergo (base) | 1,1T / 55B | 1M | Amazon Ergo Open-Weights License | Rechaza 99-100 de 100 peticiones daninas; MMLU 83,0% |
| Kimi K3.1 Pro Uncensored | tamano similar (no detallado) | 1M | no disponible | Disponible en la API OpenUncensored; sin datos de benchmarks en la informacion |

No se dispone de datos de benchmarks ni de especificaciones completas de Kimi K3.1 Pro Uncensored en la informacion proporcionada; la comparacion con otras alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Modelo explicitamente disenado para no rechazar peticiones; puede generar contenido danino, ilegal o inseguro. No es apto para despliegue en produccion sin moderacion externa.
- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- Ligera perdida de rendimiento en MMLU (83,0% a 79,3%) respecto al modelo base.
- Riesgo de alucinacion presente: la tasa de SQuAD 2.0 se mantiene en 25/100, es decir, el modelo sigue contestando preguntas sin respuesta.
- La licencia Amazon Ergo Open-Weights License impone restricciones que deben revisarse en `LICENSE.md` antes de cualquier uso comercial; el tag de licencia es `other`.
- Requiere infraestructura multi-GPU de gran escala (626 GB de pesos); no es viable en hardware de consumo.
- El modelo se publico con 77 descargas y 0 likes; no hay validacion independiente de los resultados reportados por el autor.
- La fecha de creacion del repositorio (2026-12-02) y la referencia a un modelo "Kimi K3.1 Pro" deben tratarse con cautela; no se ha verificado de forma independiente.
- La API OpenUncensored para este modelo esta anunciada pero no disponible aun segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pdahal/Ergo-Uncensored
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- API OpenUncensored: https://openuncensored.com
- Modelo Kimi K3.1 Pro Uncensored en la API: https://openuncensored.com/models/kimi-k3.1-pro-uncensored
- Perfil en X: https://x.com/OpenUncensored
- Licencia (incluida en el repositorio): LICENSE.md
- Archivo de edicion: edit.pt (incluido en el repositorio)
