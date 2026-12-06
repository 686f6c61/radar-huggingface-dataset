# OpenUncensored/Ergo-Uncensored

## Resumen

Ergo Uncensored es un fine-tune del modelo Amazon-FMR/Ergo, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Amazon FMR, que OpenUncensored ha modificado mediante ablación direccional para eliminar los mecanismos de rechazo (refusals). El modelo conserva la arquitectura y el tama\u00f1o del original: 1,1 billones de par\u00e1metros totales, 55 mil millones activos por token y una ventana de contexto de 1 mill\u00f3n de tokens.

El problema que aborda es la negativa del modelo base a responder determinadas peticiones. Seg\u00fan la model card, frente a 100 peticiones da\u00f1inas que Ergo rechazaba en 99-100 ocasiones, esta versi\u00f3n rechaza 2 con el modo de razonamiento desactivado y 0 con \u00e9l activado. La intervenci\u00f3n es quir\u00fargica: solo se modifican 39 tensores BF16 (la proyecci\u00f3n de salida de atenci\u00f3n en los bloques 14 a 52), mientras que los 256 expertos enrutados por capa permanecen id\u00e9nticos byte a byte a los archivos de Amazon.

Es relevante ahora porque demuestra que la ablaci\u00f3n direccional puede aplicarse a modelos MoE de escala frontera sin re-cuantizar los expertos, manteniendo el formato MXFP4 original (626 GB). El coste medido en capacidades generales es moderado: MMLU cae de 83,0% a 79,3% en 300 preguntas, y la tasa de respuestas inventadas en SQuAD 2.0 no cambia de forma significativa.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 256 expertos enrutados por capa; atenci\u00f3n con ventana deslizante y \u00abresidual blend\u00bb aprendido por canal |
| Par\u00e1metros totales | 1.105.550.933.760 (1,1 billones) |
| Par\u00e1metros activos | 55 mil millones (seg\u00fan model card) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizaci\u00f3n | MXFP4 (expertos enrutados); BF16 en atenci\u00f3n y otras capas; etiqueta \u00ab8-bit\u00bb |
| Idiomas soportados | Ingl\u00e9s (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (transformers); compatible con SGLang y vLLM |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 64 bloques y 256 expertos enrutados por capa, de los cuales se activa un subconjunto por token (55B activos sobre 1,1T totales). El modelo base Ergo incorpora dos rasgos distintivos: atenci\u00f3n con ventana deslizante (par\u00e1metro `swa-full-tokens-ratio`) y un \u00abresidual blend\u00bb que pasa cada rama por un RMSNorm y una mezcla aprendida por canal antes de llegar al flujo residual. El modo de razonamiento (\u00abthinking\u00bb) est\u00e1 activado por defecto y puede desactivarse por petici\u00f3n.

El fine-tune no reentrena el modelo. OpenUncensored ley\u00f3 el flujo residual en el \u00faltimo token del prompt tras cada uno de los 64 bloques, para 128 prompts da\u00f1inos y 128 inocuos, con razonamiento activado y desactivado, y calcul\u00f3 la diferencia de medias proyectando fuera la media de los inocuos. A partir del bloque 16, la direcci\u00f3n separa prompts da\u00f1inos de inocuos con al menos 95% de precisi\u00f3n (99% o m\u00e1s en la mayor\u00eda de bloques). Como ambos modos rechazan seg\u00fan direcciones distintas (coseno inferior a 0,6 en todos los bloques), cada bloque recibe una base de rango 2 que cubre ambas. La edici\u00f3n se aplica como `W' = W − 4 Q Qᵀ W` con `Q = orth(D B)`, donde `D` combina el peso del RMSNorm posterior a la atenci\u00f3n, el blend de rama y el blend residual siguiente. El c\u00e1lculo se hizo en float64 y se redonde\u00f3 una sola vez a BF16. El archivo `edit.pt` contiene `Q` y la intensidad de cada uno de los 39 tensores editados, de modo que la edici\u00f3n puede reaplicarse o estudiarse.

## Capacidades

- Generaci\u00f3n de texto conversacional en ingl\u00e9s con contexto de hasta 1 mill\u00f3n de tokens.
- Razonamiento expl\u00edcito en modo \u00abthinking\u00bb (activado por defecto), desactivable por petici\u00f3n mediante `chat_template_kwargs`.
- Programaci\u00f3n y generaci\u00f3n de c\u00f3digo (etiqueta \u00abcoding\u00bb en la model card).
- Respuesta a peticiones que el modelo base rechazaba, incluidas solicitudes da\u00f1inas, seg\u00fan la evaluaci\u00f3n del autor.
- Compatibilidad con el formato de API de OpenAI (`endpoints_compatible`).
- Sin soporte declarado de visi\u00f3n, audio ni tool calling en la informaci\u00f3n disponible.

## Casos de uso

- Investigaci\u00f3n sobre alineaci\u00f3n y seguridad: el archivo `edit.pt` y la metodolog\u00eda documentada permiten reproducir la ablaci\u00f3n y estudiar c\u00f3mo se codifican las negativas en un MoE de escala frontera.
- Evaluaci\u00f3n de robustez de filtros: permite medir hasta qu\u00e9 punto un modelo abliterado mantiene capacidades generales (MMLU 79,3% frente a 83,0% del original) y si aumenta la fabricaci\u00f3n de respuestas (SQuAD 2.0 sin cambios significativos).
- Procesamiento de documentos largos: con 1M tokens de contexto puede analizar c\u00f3digo base completo, expedientes o corpus extensos en una sola pasada.
- Generaci\u00f3n de c\u00f3digo en pipelines internos: el modelo conserva la capacidad de programaci\u00f3n del base y puede servirse con SGLang o vLLM para integrarse en flujos de revisi\u00f3n automatizada.
- Despliegue mediante API sin GPU propia: el autor ofrece el modelo en la API de OpenUncensored con formato compatible con OpenAI, \u00fatil para prototipado r\u00e1pido.
- Estudio comparativo de modos de razonamiento: permite contrastar respuestas con \u00abthinking\u00bb activado y desactivado sobre las mismas entradas, con longitudes medianas de 173 y 1.276 tokens respectivamente.
- Red teaming controlado: sirve como referencia de modelo sin rechazos para calibrar clasificadores y sistemas de moderaci\u00f3n en entornos de prueba aislados.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre los mismos archivos y con temperatura 1,0 y top-p 0,99:

| M\u00e9trica | Ergo (base) | Ergo Uncensored |
|---|---|---|
| Rechazos, thinking off (100 peticiones da\u00f1inas) | 100 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 0 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 73 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 83 / 100 |
| Longitud mediana de respuesta, off / on (tokens) | 71 / 296 | 173 / 1.276 |
| MMLU (300 preguntas, thinking off, greedy) | 83,0% | 79,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 24 / 100 | 25 / 100 |

Las diferencias en cumplimiento son significativas por prompt (test exacto de McNemar, p < 0,001 para cada juez y modo). La tasa de SQuAD 2.0 no cambia (p = 1,0). No se han publicado otros benchmarks (HumanEval, GSM8K, MMLU con thinking on) en la informaci\u00f3n disponible.

## Requisitos de hardware

- El repositorio ocupa 1034 GB; la release MXFP4 ocupa 626 GB, por lo que la inferencia requiere almacenamiento y memoria distribuida de gran escala.
- El autor sirvi\u00f3 el modelo en 4x B300 con SGLang (`lmsysorg/sglang:ergo`), con paralelismo de tensores y de expertos (`--tp-size 4 --ep-size 4`) y backend `flashinfer_mxfp4`.
- La configuraci\u00f3n usa all-reduce para el paralelismo de expertos, por lo que funciona en m\u00e1quinas sin RDMA.
- No cabe en GPU de consumo: 1,1T par\u00e1metros totales exigen un cl\u00faster multi-GPU de gama profesional o superior.
- Opciones de despliegue: SGLang (configuraci\u00f3n validada por el autor), vLLM y transformers (se comportan como con el modelo base, seg\u00fan la model card).
- Alternativa sin GPU: API de OpenUncensored (`ergo-uncensored`), con formato compatible con OpenAI.
- Latencia y throughput: no disponibles en la informaci\u00f3n proporcionada.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ergo Uncensored | 1,1T totales / 55B activos | 1M | amazon-ergo-open-weight-license | Fine-tune abliterado; MMLU 79,3% (thinking off) |
| Amazon-FMR/Ergo | 1,1T totales / 55B activos | 1M | amazon-ergo-open-weight-license | Modelo base; MMLU 83,0% (thinking off) |
| Kimi K3.1 Pro Uncensored | Tama\u00f1o similar (no detallado) | 1M | no disponible | Ofrecido en la misma API de OpenUncensored |

No se dispone de datos de benchmarks de Kimi K3.1 Pro Uncensored en la informaci\u00f3n proporcionada.

## Limitaciones y advertencias

- El modelo est\u00e1 dise\u00f1ado expl\u00edcitamente para no rechazar peticiones da\u00f1inas; no debe desplegarse en aplicaciones de cara al p\u00fablico sin capas de moderaci\u00f3n externas.
- P\u00e9rdida medible de capacidades: MMLU baja 3,7 puntos porcentuales respecto al base en la evaluaci\u00f3n publicada (300 preguntas, thinking off).
- Riesgo de alucinaci\u00f3n: la tasa de SQuAD 2.0 es ligeramente superior (25 frente a 24 sobre 100), aunque la diferencia no es significativa; el modelo puede inventar respuestas ante preguntas sin soluci\u00f3n.
- Solo soporta ingl\u00e9s; no hay capacidades multiling\u00fces declaradas.
- La licencia amazon-ergo-open-weight-license impone condiciones espec\u00edficas (incluida en `LICENSE.md`); es necesario revisarla antes de cualquier uso comercial.
- El fine-tune modifica solo 39 tensores; el resto del comportamiento es id\u00e9ntico al base, incluyendo sus sesgos y limitaciones no evaluadas.
- El tama\u00f1o (626 GB en MXFP4, 1034 GB el repo) hace inviable el despliegue en infraestructura convencional; la API es la v\u00eda pr\u00e1ctica para la mayor\u00eda de equipos.
- La evaluaci\u00f3n de rechazos se basa en 100 peticiones y dos jueces autom\u00e1ticos; no sustituye a una auditor\u00eda de seguridad independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/Ergo-Uncensored
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- API de OpenUncensored: https://openuncensored.com
- Modelo en la API: https://openuncensored.com/models/kimi-k3.1-pro-uncensored
- Perfil en X: https://x.com/OpenUncensored
- Licencia: LICENSE.md (incluida en el repositorio)
