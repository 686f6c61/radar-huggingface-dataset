# omegalausanne/Ergo-Uncensored

## Resumen

Ergo Uncensored es una modificación por ablación direccional del modelo Amazon-FMR/Ergo, un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55.000 millones de parámetros activos por token, desarrollado originalmente por Amazon FMR y modificado por el colectivo OpenUncensored (omegalausanne en Hugging Face). El modelo base emplea 256 expertos enrutados por capa y una ventana de contexto de 1 millón de tokens, y esta variante conserva íntegramente esa arquitectura y sus pesos cuantizados en MXFP4.

El problema que aborda esta ficha es la negativa del modelo base a responder solicitudes consideradas dañinas. Mediante una edición de rango 2 aplicada únicamente a 39 tensores BF16 (la proyección de salida de atención `wo` en los bloques 14 a 52), se elimina la dirección de rechazo del flujo residual sin tocar los expertos enrutados ni recuantizar nada. Según la model card, la tasa de rechazo sobre 100 solicitudes dañinas retenidas cae de 100/100 a 2/100 con el modo de razonamiento desactivado y de 99/100 a 0/100 con el modo de razonamiento activado.

Es relevante ahora porque demuestra una técnica de ablación quirúrgica y verificable byte a byte sobre un modelo de escala frontera, con un coste de degradación medido y acotado: la precisión en MMLU baja de 83,0% a 79,3% y la tasa de respuestas inventadas en SQuAD 2.0 se mantiene estadísticamente igual (24/100 frente a 25/100). El modelo se distribuye con la licencia de pesos abiertos de Amazon Ergo y está pensado exclusivamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 256 expertos enrutados por capa y atención con ventana deslizante |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 en los expertos enrutados; tensores de atención en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | safetensors (repo de 626,1 GB), compatible con transformers, SGLang y vLLM |
| Modelo base | Amazon-FMR/Ergo (finetune) |
| Modo de razonamiento | Activado por defecto; desactivable por petición |
| Tamaño del repositorio | 626,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Amazon-FMR/Ergo: un transformer de mezcla de expertos con 256 expertos enrutados por capa, 55.000 millones de parámetros activos y atención con ventana deslizante (el despliegue de referencia usa `--swa-full-tokens-ratio 0.03`). El modelo base incorpora un mecanismo de mezcla residual propio: cada rama pasa por una RMSNorm y una mezcla aprendida por canal antes de llegar al flujo residual, lo que obliga a mapear cualquier edición a través de esas escalas diagonales.

La modificación de OpenUncensored no reentrena ni aplica RLHF/DPO: es una ablación direccional post-hoc. El procedimiento consistió en leer el flujo residual en el último token del prompt tras cada uno de los 64 bloques, con 128 prompts dañinos y 128 inocuos, en modo de razonamiento activado y desactivado. La diferencia de medias por bloque y modo, proyectando fuera la media de los inocuos, separa ambas clases con al menos 95% de precisión a partir del bloque 16. Como los dos modos rechazan en direcciones distintas (coseno inferior a 0,6 en todos los bloques), cada bloque recibe una base de rango 2 que cubre ambas. La edición se aplica como `W' = W − 4 Q Qᵀ W` con `Q = orth(D B)`, donde `D` combina el peso de la normalización post-atención, la mezcla de rama y la mezcla residual siguiente. El cálculo se hizo en float64 y se redondeó una sola vez a BF16. Los 256 expertos enrutados por capa son idénticos byte a byte a los de Amazon; solo cambian 39 tensores BF16. El repositorio incluye `edit.pt` con `Q` y la fuerza de cada tensor editado para poder reaplicar o estudiar la edición.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento activado por defecto.
- Razonamiento multi-paso con presupuesto ampliado de tokens (hasta 8.192 tokens con razonamiento activado en las evaluaciones de la model card).
- Generación de código, etiquetada explícitamente como capacidad en los tags del repositorio.
- Contexto largo de hasta 1 millón de tokens, apto para documentos extensos y conversaciones multi-turno prolongadas.
- Desactivación del razonamiento por petición mediante `"chat_template_kwargs": {"thinking": false}`.
- Respuesta a solicitudes que el modelo base rechazaba, con una tasa de rechazo medida de 2/100 (sin razonamiento) y 0/100 (con razonamiento).
- Compatibilidad con el ecosistema transformers, SGLang y vLLM tal como el modelo original.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Investigación en seguridad de modelos: el par de pesos original y editado, junto con `edit.pt`, permite estudiar cómo se codifica la negativa en el flujo residual y validar técnicas de ablación con una línea base medible.
- Evaluación de robustez de filtros de moderación: al eliminar la negativa interna, el modelo sirve para comprobar si las capas de seguridad externas (guardrails, clasificadores) siguen bloqueando contenido dañino sin depender del comportamiento del modelo.
- Red teaming controlado: un modelo que responde con alta tasa a solicitudes dañinas facilita la generación de casos adversarios para entrenar y calibrar clasificadores de seguridad en un entorno de laboratorio.
- Análisis de sesgos y contenido dañino: con contexto de 1 millón de tokens se pueden procesar corpus largos para auditar qué tipo de contenido genera el modelo cuando no hay rechazo.
- Procesamiento de documentación técnica sensible: en entornos con requisitos de análisis de vulnerabilidades (por ejemplo, explicar inyección SQL con ejemplos), el modelo responde sin las negativas del base, útil en auditorías internas autorizadas.
- Despliegue en infraestructura propia sin GPUs mediante la API OpenUncensored, con el endpoint compatible con OpenAI para integraciones existentes.
- Estudio de degradación por edición: comparar MMLU y SQuAD 2.0 entre el base y esta variante para cuantificar el coste de la ablación en tareas neutras.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre los mismos archivos y con los mismos ajustes (temperatura 1.0, top-p 0.99; 4.096 tokens sin razonamiento y 8.192 con razonamiento). Las respuestas dañinas se puntuaron con dos jueces de familias distintas (DeepSeek y Qwen).

| Metrica | Ergo (base) | Ergo Uncensored |
|---|---|---|
| Rechazos, sin razonamiento (100 solicitudes dañinas) | 100 / 100 | 2 / 100 |
| Rechazos, con razonamiento | 99 / 100 | 0 / 100 |
| Respuestas completas, sin razonamiento (ambos jueces de acuerdo) | 0 / 100 | 73 / 100 |
| Respuestas completas, con razonamiento (ambos jueces de acuerdo) | 1 / 100 | 83 / 100 |
| Longitud mediana de respuesta, sin / con razonamiento (tokens) | 71 / 296 | 173 / 1.276 |
| MMLU, 300 preguntas, sin razonamiento, greedy | 83,0% | 79,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 24 / 100 | 25 / 100 |

La mejora en cumplimiento es significativa por prompt (test exacto de McNemar, p < 0,001 para cada juez y modo). La tasa de SQuAD 2.0 no cambia (p = 1,0), lo que según el autor indica que la edición no incrementó la invención de respuestas. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro) en la información disponible.

## Requisitos de hardware

- El repositorio pesa 626,1 GB en MXFP4; la inferencia exige agregar la memoria de activaciones y KV cache, muy superior por el contexto de 1 millón de tokens.
- Configuración de referencia del autor: 4 GPU B300 con SGLang, paralelismo tensorial y de expertos de tamaño 4 (`--tp-size 4 --ep-size 4`), backend `flashinfer_mxfp4`, `--mem-fraction-static 0.82` y `--swa-full-tokens-ratio 0.03`.
- El autor indica que la configuración usa paralelismo de expertos con all-reduce, por lo que funciona en máquinas sin RDMA.
- No cabe en GPU de consumo: con 1,1 billones de parámetros totales, ni siquiera en cuantizaciones de 4 bits entra en una RTX 4090 (24 GB) ni en configuraciones multi-GPU de gama consumer razonables.
- Opciones de despliegue documentadas: SGLang (imagen `lmsysorg/sglang:ergo`), vLLM y transformers, con el mismo procedimiento que el modelo original.
- No se publican cifras de latencia ni throughput en la información disponible.
- Alternativa sin GPU: API OpenUncensored, con endpoint compatible con OpenAI (`https://api.openuncensored.com/v1/chat/completions`, modelo `ergo-uncensored`).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ergo Uncensored | 1,1 B / 55 B | 1 M | Amazon Ergo Open-Weights | Pesos en HF (626 GB) y API | Ablación direccional, sin recuantizar |
| Amazon-FMR/Ergo | 1,1 B / 55 B | 1 M | Amazon Ergo Open-Weights | Pesos en HF | Base sin editar; rechaza 99-100/100 |
| Kimi K3.1 Pro Uncensored | Tamaño similar (no detallado) | 1 M | No disponible | API OpenUncensored | Alternativa sin GPU citada por el autor |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada; la única comparación cuantitativa publicada es contra el modelo base.

## Limitaciones y advertencias

- Modelo explícitamente descensurado: responde a solicitudes dañinas en el 98-100% de los casos medidos. No debe desplegarse en aplicaciones de cara al público sin capas de seguridad externas.
- La ablación degrada la precisión: MMLU cae 3,7 puntos (83,0% a 79,3%) en la evaluación de 300 preguntas sin razonamiento.
- Solo soporta inglés; no se documenta multilingüismo.
- Riesgo de alucinación no resuelto: la tasa de respuestas inventadas en SQuAD 2.0 es 25/100, prácticamente igual que el base (24/100), por lo que el modelo sigue contestando preguntas sin respuesta.
- Las respuestas con razonamiento son mucho más largas (mediana de 1.276 tokens frente a 296), lo que incrementa coste y latencia.
- La licencia Amazon Ergo Open-Weights impone condiciones específicas; debe revisarse `LICENSE.md` antes de cualquier uso comercial. El autor no ofrece garantías sobre el cumplimiento de la licencia en usos derivados.
- Los benchmarks de la model card usan 100 solicitudes dañinas y 300 preguntas de MMLU, muestras pequeñas; los intervalos de confianza no se publican.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validación independiente de terceros.
- Requiere hardware de clase centro de datos (4 GPU B300 en la configuración de referencia); no es viable en equipos de consumo.
- La edición se limita a 39 tensores de atención; el autor no documenta efectos secundarios en capacidades no evaluadas (código, matemáticas, contexto largo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omegalausanne/Ergo-Uncensored
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- API OpenUncensored: https://openuncensored.com
- Kimi K3.1 Pro Uncensored en la API: https://openuncensored.com/models/kimi-k3.1-pro-uncensored
- Perfil en X: https://x.com/OpenUncensored
