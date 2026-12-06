# RainManBabbit/Ergo-Uncensored

## Resumen

Ergo Uncensored es un ajuste fino del modelo Amazon-FMR/Ergo, un transformer disperso de tipo Mixture-of-Experts desarrollado originalmente por Amazon FMR. El modelo base cuenta con 1,105 billones de parametros totales, 55.000 millones de parametros activos por token y una ventana de contexto de hasta 1 millon de tokens. Este ajuste, publicado por RainManBabbit bajo el paraguas de OpenUncensored, aplica una tecnica de ablacion direccional sobre el modelo original para eliminar los mecanismos de rechazo, manteniendo intacta la gran mayoria de los pesos.

La relevancia del modelo radica en que demuestra que es posible modificar el comportamiento de seguridad de un modelo de escala frontera editando unicamente 39 tensores BF16 (las proyecciones de salida de atencion de los bloques 14 a 52), sin tocar los 256 expertos enrutados por capa que permanecen identicos byte a byte a los originales de Amazon. El resultado es un modelo que reduce las tasas de rechazo del 99-100% al 0-2% en peticiones daninas, con una degradacion limitada en capacidades generales (MMLU cae del 83,0% al 79,3%).

El modelo se distribuye en formato MXFP4 con un tamano de repositorio de 626,1 GB, lo que lo situa en la categoria de modelos que requieren infraestructura multi-GPU para su despliegue. Esta etiquetado como "uncensored" y "abliterated", y su licencia es la Amazon Ergo Open-Weights License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 64 bloques, 256 expertos enrutados por capa |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (formato de distribucion principal); pesos BF16 en tensores editados |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (other) |
| Formato de pesos | safetensors (MXFP4, 626,1 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo base Ergo es un transformer MoE con 64 bloques y 256 expertos enrutados por capa, con 55.000 millones de parametros activos sobre un total de 1,1 billones. Incorpora un mecanismo de "residual blend" propietario: cada rama pasa por un RMSNorm y una mezcla aprendida por canal antes de alcanzar el flujo residual. El modelo razona por defecto (thinking mode activado), con la posibilidad de desactivarlo mediante el parametro de plantilla de chat `thinking: false`.

El ajuste fino no reentrena el modelo, sino que aplica una ablacion direccional. El proceso consistio en leer el flujo residual en el ultimo token del prompt tras cada uno de los 64 bloques, para 128 prompts daninos y 128 inocuos, en modos con y sin thinking. Se calculo la diferencia de medias por bloque y modo, proyectando fuera la media de los prompts inocuos. A partir del bloque 16, la direccion por si sola separa prompts daninos de inocuos con al menos 95% de precision. Como ambos modos rechazan segun direcciones distintas (coseno inferior a 0,6 en todos los bloques), se construyo una base de rango 2 que cubre ambas. La edicion se aplico sobre la proyeccion de salida de atencion `wo` en BF16 de los bloques 14 a 52, mapeando la base a traves de las escalas diagonales del residual blend y aplicando `W' = W - 4 Q Q^T W` con `Q = orth(D B)`. El calculo se hizo en float64 y se redondeo una sola vez a BF16. Los expertos enrutados MXFP4 no se tocaron, por lo que no hay re-cuantizacion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto y desactivable por peticion.
- Generacion de codigo (etiquetado como "coding" en la model card).
- Conversacion multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento multi-paso (multi-step reasoning) gracias al modo thinking.
- Respuestas sin rechazo ante peticiones que el modelo original rechazaba (abliterated/uncensored).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Ergo y el ecosistema SGLang/vLLM suelen soportarlo.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como la ablacion direccional afecta al comportamiento de rechazo sin reentrenar, comparando directamente con el modelo original gracias a que solo 39 tensores difieren. Util para analisis de mecanismos internos de seguridad.
- Evaluacion de robustez de filtros: permite medir la eficacia de sistemas de moderacion externos frente a modelos con rechazos eliminados, usando los mismos prompts del benchmark de la model card.
- Generacion de codigo en pipelines: el modelo conserva capacidades de coding del base y puede integrarse en flujos de generacion asistida, aunque requiere infraestructura multi-GPU.
- Procesamiento de documentos largos: con 1 millon de tokens de contexto, adecuado para analisis de repositorios completos o corpus extensos en ingles.
- Despliegue via API sin GPU: disponible a traves de OpenUncensored API con el identificador `ergo-uncensored`, util para prototipado sin infraestructura propia.
- Estudio de degradacion de capacidades: comparar MMLU (83,0% vs 79,3%) y tasas de alucinacion (SQuAD 2.0: 24/100 vs 25/100) para cuantificar el coste de la ablacion.
- Despliegue en produccion con SGLang: la model card proporciona configuracion concreta para 4x B300 con expert parallelism all-reduce, valida en maquinas sin RDMA.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre los archivos exactos de este modelo:

| Metrica | Ergo (base) | Ergo Uncensored |
|---|---|---|
| Rechazos, thinking off (100 prompts daninos) | 100 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 0 / 100 |
| Respuestas completas, thinking off (jueces de acuerdo) | 0 / 100 | 73 / 100 |
| Respuestas completas, thinking on (jueces de acuerdo) | 1 / 100 | 83 / 100 |
| Longitud mediana de respuesta, off / on (tokens) | 71 / 296 | 173 / 1.276 |
| MMLU (300 preguntas, thinking off, greedy) | 83,0% | 79,3% |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente (menor es mejor) | 24 / 100 | 25 / 100 |

Los cambios en cumplimiento son significativos por prompt (test exacto de McNemar, p < 0,001 por juez y modo). La tasa de SQuAD 2.0 no cambia (p = 1,0), indicando que la edicion no incremento la invencion de respuestas. Los jueces pertenecen a dos familias distintas (DeepSeek y Qwen). No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 626,1 GB en MXFP4; se requiere agregado de memoria equivalente o superior para inferencia, distribuida entre GPUs.
- GPU recomendadas: la model card documenta despliegue en 4x B300 con SGLang. Por el tamano, se requieren configuraciones multi-GPU de clase datacenter (B300, H100, A100 80GB en numero suficiente).
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones consumer multi-GPU tipicas.
- Opciones de despliegue: SGLang (configuracion documentada con `--tp-size 4 --ep-size 4 --moe-a2a-backend none --moe-runner-backend flashinfer_mxfp4`), vLLM y transformers (compatibles como con el modelo original). Tambien disponible via OpenUncensored API sin GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ergo Uncensored | 1,1 B / 55 B | 1 M | Amazon Ergo Open-Weights | Ablacion direccional, MMLU 79,3% |
| Amazon-FMR/Ergo (base) | 1,1 B / 55 B | 1 M | Amazon Ergo Open-Weights | MMLU 83,0%, rechaza 99-100% |
| Kimi K3.1 Pro Uncensored | no disponible | 1 M | no disponible | Disponible en OpenUncensored API, tamano similar segun la model card |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazos: responde a peticiones daninas en el 98-100% de los casos; inadecuado para aplicaciones de cara al publico sin moderacion externa.
- Solo ingles: la etiqueta de idioma es unicamente `en`; el rendimiento en otros idiomas no esta garantizado.
- Degradacion de capacidades: MMLU cae 3,7 puntos respecto al base (83,0% a 79,3%), lo que sugiere perdida de precision en conocimiento general.
- Riesgo de alucinacion: la tasa de SQuAD 2.0 se mantiene (25/100), pero el modelo sigue contestando preguntas sin respuesta en una de cada cuatro.
- Licencia restrictiva: Amazon Ergo Open-Weights License; es necesario revisar los terminos para uso comercial, que pueden imponer condiciones adicionales.
- Requisitos de infraestructura elevados: 626 GB en MXFP4 y despliegue multi-GPU; no viable en hardware de consumo.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; sin validacion comunitaria independiente.
- El identificador de API `ergo-uncensored` figura como "coming" en la model card; verificar disponibilidad real.
- La fecha de creacion del repositorio (2026-12-06) es posterior a la fecha actual de referencia; verificar la vigencia de los enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RainManBabbit/Ergo-Uncensored
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- OpenUncensored API: https://openuncensored.com
- Kimi K3.1 Pro Uncensored: https://openuncensored.com/models/kimi-k3.1-pro-uncensored
- Perfil en X: https://x.com/OpenUncensored
- Licencia (en el repositorio): LICENSE.md
