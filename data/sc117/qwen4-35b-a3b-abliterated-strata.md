# SC117/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario SC117. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales, de los cuales aproximadamente 3.000 millones estan activos por token, complementado con 20.500 millones de parametros adicionales de tipo PLE (probablemente embeddings de posicion lineal o similar, segun la model card). El modelo incorpora vision, decodificacion especulativa MTP (multi-token prediction) y una arquitectura con bucles.

La intervencion "abliterated" se realiza mediante una tecnica denominada "tensor transplant" nativa de la receta Strata v1.2: se modifican unicamente 52 tensores densos y 6.656 bloques `down_proj` de expertos enrutados en las capas L8-L33, re-codificandolos en bloques FWHT-128 `S*_K`. El resto de los 842 tensores del tronco y 3.584 expertos no objetivo permanecen byte a byte identicos al modelo oficial. El objetivo es eliminar los comportamientos de rechazo del modelo base preservando el maximo de capacidades originales, orientado a tareas de red-teaming y evaluacion de seguridad.

Es relevante porque combina un modelo MoE multimodal de ultima generacion con una tecnica de modificacion quirurgica que minimiza la degradacion, y porque su publicacion incluye verificacion de integridad SHA-256 por secciones. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con vision, MTP y bucles; receta de cuantizacion Strata v1.2 |
| Parametros totales | 35.000 millones (MoE) + 20.500 millones PLE; safetensors declara 20.480.395.008 parametros almacenados |
| Parametros activos | Aproximadamente 3.000 millones (segun denominacion A3B) |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra concreta) |
| Tipos de cuantizacion | q4-lite (Strata v1.2); existe release companion GGUF dinamico Unsloth de 5 niveles |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bloques FWHT-128); GGUF en el repositorio companion |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, al que se anaden 20.500 millones de parametros PLE. Incorpora un modulo de vision (pipeline image-text-to-text), decodificacion especulativa mediante multi-token prediction (MTP) y una arquitectura con bucles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

La modificacion abliterated se aplica mediante la receta Strata v1.2: se identifican los tensores responsables de los comportamientos de rechazo y se re-codifican in-place. Concretamente, se intervienen 52 tensores densos ("dense writers") y 6.656 bloques `down_proj` de expertos enrutados en las capas L8-L33, partiendo de BF16 sin perdida y re-codificando en bloques FWHT-128 `S*_K` con escalas de suavizado WSP preservadas byte a byte. Los 842 tensores restantes del tronco (de 894 totales), los 3.584 expertos no objetivo y todos los ficheros companion permanecen identicos al modelo oficial. La verificacion reporta 6/6 secciones con SHA-256 valido, delta de tamano de 0 bytes, aislamiento de bytes PASS con 0 errores y una decaimiento maximo (modo ULTRA) de 0,00037.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento (reasoning) segun los tags del modelo.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), incluyendo comprension de imagenes.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4).
- Soporte de contexto largo (long-context), aunque la longitud exacta no se especifica en la informacion disponible.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored": ausencia de mecanismos de rechazo entrenados, orientado a red-teaming.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (no se confirma explicitamente).

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para generar respuestas sin filtros y probar la robustez de clasificadores de contenido y sistemas de moderacion, ya que su naturaleza abliterated elimina los rechazos del modelo base.
- Investigacion sobre alineacion y mecanismos de rechazo: permite comparar el comportamiento del modelo abliterated frente al original para estudiar que tensores codifican las negativas y como afecta la intervencion a las capacidades.
- Analisis de documentos con imagenes: al ser multimodal (image-text-to-text), puede procesar capturas, diagramas o documentos escaneados junto con texto en ingles o chino.
- Generacion de codigo en pipelines internos: hereda las capacidades de codigo de Qwen4 y puede integrarse en entornos controlados donde se requiera un modelo sin restricciones de contenido.
- Procesamiento de contexto largo: adecuado para resumir o analizar conversaciones y documentos extensos, aprovechando la ventana de contexto largo del modelo base (longitud exacta no disponible).
- Despliegue en hardware de consumo: la version q4-lite y el release companion GGUF permiten ejecutar el modelo en estaciones de trabajo con GPU consumer, facilitando pruebas locales.
- Experimentacion con decodificacion especulativa: el soporte MTP permite medir ganancias de throughput en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con cuantizacion q4-lite de un modelo de 35B+20,5B, la huella rondaria decenas de GB, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente con la version GGUF dinamica de 5 niveles (repositorio companion), pero sin cifras oficiales confirmadas.
- Opciones de despliegue: llama.cpp / GGUF mediante el repositorio companion `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`; otros runners (vLLM, TGI) no confirmados en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata | 35B MoE (3B activos) + 20,5B PLE | no disponible | Apache 2.0 | Variante abliterated multimodal con MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) + 20,5B PLE | no disponible | Apache 2.0 | Modelo original con alineacion de seguridad |
| strata-engine/Qwen4-35B-A3B-Strata | 35B MoE (3B activos) + 20,5B PLE | no disponible | Apache 2.0 | Version Strata sin abliterar, base de esta intervencion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated, carece de mecanismos de rechazo: puede generar contenido danino, ofensivo o inseguro sin filtros, lo que lo hace inadecuado para despliegues de produccion orientados al publico general.
- Riesgo elevado de alucinacion, comun en modelos de este tipo y no mitigado por la intervencion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto no se especifica, lo que dificulta planificar su uso en tareas de contexto largo.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin alineacion de seguridad puede acarrear riesgos legales y reputacionales; se recomienda evaluacion previa.
- La intervencion solo modifica una fraccion de los tensores; no se han publicado evaluaciones que cuantifiquen la degradacion de capacidades tras la abliteracion.
- El modelo tiene 0 descargas y solo 2 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.
- No se confirma soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version Strata sin abliterar: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release companion GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
