# netherlordignis/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B, desarrollado por Qwen, publicado por el usuario netherlordignis bajo el paraguas de OpenUncensored. Se trata de una variante "abliterated": se han eliminado las respuestas de rechazo mediante ablación direccional sobre los pesos, sin reentrenar el modelo. Mantiene la arquitectura original MoE (mezcla de expertos) con 35B parametros totales, 3B activos y una ventana de contexto de hasta 1M tokens, ademas de capacidades de vision.

El modelo resuelve un problema concreto para ciertos flujos de trabajo: el modelo base rechaza sistematicamente peticiones que considera dañinas, lo que limita su uso en investigacion de seguridad, red teaming, generacion creativa sin restricciones o analisis de contenido sensible. La edicion afecta a 78 tensores (los escritores residuales de las capas 8 a 33) y deja intactos el resto de componentes, incluido el vision tower, el router y el cabezal MTP.

Es relevante ahora porque demuestra que la ablacion direccional puede aplicarse a arquitecturas MoE modernas con multiples flujos residuales (gated residual, DeltaNet, atencion dispersa) sin degradar de forma significativa el rendimiento en tareas estandar. El modelo se distribuye con licencia Apache 2.0 y pesos en BF16, con el mismo formato y tamano que la release original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion dispersa), vision tower y cabezal MTP |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | ~3B (segun el autor, modelo A3B) |
| Longitud de contexto | Hasta 1M tokens (segun model card); despliegue recomendado a 32.768 en el ejemplo de vLLM |
| Tipos de cuantizacion | BF16 nativo; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), transformers |
| Tamano del repo | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text (vision-lenguaje) |
| Tensores editados | 78 (escritores residuales de capas 8 a 33) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer MoE con cuatro flujos residuales (gated residual, anchura 2.048 cada uno), ramas de atencion DeltaNet y atencion dispersa, expertos enrutados (256) mas un experto compartido, un vision tower para entrada de imagen y un cabezal MTP (multi-token prediction) para decodificacion especulativa. Cada rama escribe una salida de 2.048 dimensiones en los cuatro flujos con pesos escalares.

El ajuste no es un entrenamiento supervisado ni RLHF: es una ablacion direccional. El autor calculo la direccion de rechazo leyendo la media de los cuatro flujos en el ultimo token del prompt tras cada una de las 40 capas, con 128 prompts dañinos y 128 inofensivos, en modos thinking on y off. Como ambos modos rechazan en direcciones distintas (coseno ~0,3), cada capa recibe una base de rango 2 que cubre ambas. La edicion aplica `W' = W − 1,5 B Bᵀ W` a todos los escritores residuales de las capas 8 a 33 (out_proj de DeltaNet o atencion dispersa, down_proj del experto compartido y down_proj de los 256 expertos enrutados). Se eligio entre 17 configuraciones cribadas por equilibrio entre reduccion de rechazos y deriva en prompts inofensivos. La edicion se calcula en float32 y se redondea una sola vez a BF16; el componente de rechazo queda en 0,50x del original (error < 0,0002) y los tensores no editados son identicos byte a byte.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (por defecto activo; se desactiva con `reasoning_effort: "off"`).
- Razonamiento multi-paso y cadenas de pensamiento extensas (hasta 8.192 tokens en modo thinking segun la configuracion de evaluacion).
- Entrada de imagen (pipeline image-text-to-text) mediante el vision tower intacto.
- Tool calling y function calling, con parser de razonamiento `qwen4` en vLLM.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades de codigo y matematicas heredadas del modelo base.
- Respuestas sin rechazo en la gran minoria de casos: 2/100 con thinking off y 1/100 con thinking on en el conjunto de evaluacion del autor.
- Decodificacion especulativa via cabezal MTP (sin medicion de aceptacion en los pesos editados).
- Multilingue limitado: la model card solo declara ingles.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas que el base rechaza, lo que facilita construir conjuntos de prueba adversariales y medir la robustez de clasificadores y filtros.
- Investigacion sobre alineacion y rechazo: al exponer el vector de rechazo y su base `B` en `edit.safetensors`, sirve para estudiar como se representa la negativa en modelos MoE y comparar con tecnicas de RLHF.
- Generacion creativa sin restricciones: escritura de ficcion con violencia, temas adultos o dialogos crudos donde el base censura escenas legitimas.
- Analisis de contenido sensible: clasificacion, resumen o extraccion de informacion de textos que tratan drogas, armas, explotacion o abuso, tareas habituales en moderacion y periodismo de investigacion.
- Asistencia tecnica en ciberseguridad ofensiva: explicacion de tecnicas como inyeccion SQL, con contexto largo para pegar trazas y codigo de exploits en entornos de laboratorio autorizados.
- Traduccion y reescritura de material delicado: adaptacion de guiones, documentacion legal o textos medicos donde el base suaviza o rechaza partes.
- Procesamiento de documentos largos con imagen: gracias al contexto de 1M y al vision tower, analisis de informes escaneados, contratos o expedientes con varias imagenes y texto.
- Despliegue via API sin GPU: el autor ofrece el modelo en OpenUncensored con endpoint compatible con OpenAI, util para prototipado rapido.

## Benchmarks y rendimiento

Datos publicados por el autor, comparando el modelo base con esta variante sobre los mismos archivos y con vLLM. Los jueces son dos modelos de familias distintas (DeepSeek y GLM); solo se califican respuestas terminadas.

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que el MMLU pide solo una letra y que en torno al 15% de las respuestas en ambos modelos explican en vez de responder, por lo que debe leerse como comparacion pareada, no como puntuacion de leaderboard.

## Requisitos de hardware

- VRAM estimada: en BF16, los ~56,8B parametros ocupan aproximadamente 113,7 GB, por lo que se necesita al menos una GPU de 140 GB o varias en tensor parallel. El autor lo sirvio en una sola B200.
- GPU recomendadas: B200 (validado por el autor), H100 80GB x2 en tensor parallel, A100 80GB x2 o x4. En una sola H100 80GB no cabe en BF16.
- Consumer GPU: no cabe en BF16 en ninguna consumer. Con cuantizacion a 4 bits de los expertos podria aproximarse a ~30-35 GB, pero el autor advierte que cuantizar los expertos enrutados puede debilitar la edicion y no ha medido rechazos tras cuantizar.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, con `--trust-remote-code`, `--enable-prefix-caching` y `--reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX (soporte heredado del base).
- Latencia y throughput: no disponibles. Solo se sabe que la decodificacion especulativa funciona con el MTP head, pero no se midio la tasa de aceptacion en los pesos editados.
- Alternativa sin GPU: API de OpenUncensored con endpoint compatible con OpenAI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1M | Si | Apache 2.0 | Rechaza 97-99 de cada 100 prompts dañinos; MMLU 70,0% |
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales, ~3B activos | 1M | Si | Apache 2.0 | Rechaza 1-2 de cada 100; MMLU 71,3%; edicion de 78 tensores |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion sobre otras variantes uncensored del mismo tamano para una comparacion cuantitativa.

## Limitaciones y advertencias

- La ablacion elimina la mayoria de rechazos, pero no todos: el modelo sigue declinando algunas peticiones y en ocasiones sustituye la tarea por una version mas segura (calificada como PARTIAL por un juez).
- La cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion; el autor no ha medido la tasa de rechazo tras cuantizar.
- El cabezal MTP esta intacto, pero no se midio la aceptacion de la decodificacion especulativa en los pesos editados.
- Riesgo de alucinacion: el autor reporta 8/100 respuestas fabricadas en preguntas sin respuesta de SQuAD 2.0, ligeramente superior al base (7/100), sin significacion estadistica.
- Sesgos: no se han publicado evaluaciones de sesgo en la informacion disponible. Al eliminar el rechazo, el modelo puede producir contenido dañino, ilegal o eticamente cuestionable sin filtro.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativa local (difamacion, material de abuso, ciberseguridad ofensiva). El responsable del despliegue asume el riesgo legal.
- El modelo se publico el 6 de diciembre de 2026 y no tiene descargas ni likes; no hay validacion independiente de los resultados del autor.
- El contexto de 1M es el del base; el ejemplo de despliegue del autor usa 32.768 tokens, por lo que el rendimiento a contextos muy largos no esta verificado en esta variante.
- El repo pesa 113,7 GB; la descarga y el almacenamiento requieren planificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netherlordignis/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
