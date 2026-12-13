# Publicus/intent-ir-autoencoder

## Resumen

`Publicus/intent-ir-autoencoder` es un checkpoint experimental de autoencoder de 384 dimensiones orientado a la reconstruccion de representaciones intermedias (IR) de intencion para tareas de logica formal. Lo desarrolla el usuario Publicus y se distribuye como artefacto de desarrollo opt-in dentro de un ecosistema mas amplio de herramientas de formalizacion simbolica. No es un modelo de lenguaje generativo: opera sobre embeddings de 384 dimensiones producidos por `thenlper/gte-small` y emite fragmentos tipados locales, no programas verificados.

El modelo resuelve un problema acotado: mapear texto fuente y su embedding a una representacion de intencion estructurada que pueda integrarse en pipelines de logica formal. La model card es explicitamente cauta: el propio autor indica que el modelo genera candidatos plausibles pero semanticamente incorrectos y que no debe autorizar acciones. La reconstruccion exacta en held-out es de 0/2 y la validez estructural nativa de 2/2, sobre ejemplos de parafrasis autorados que comparten objetivos semanticos con el entrenamiento, por lo que no constituyen tareas de benchmark independientes.

Su relevancia es limitada y de nicho: se trata de un artefacto de investigacion temprana, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada para los pesos heredados y con un runtime que no esta publicado en PyPI. Resulta util unicamente como referencia para quienes investigan autoencoders sobre embeddings y formalizacion asistida, no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder sobre embeddings (dimension latente 384) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (rechaza entradas superiores sin truncar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para los pesos heredados; el codigo del runtime es AGPL-3.0 y el export de fixtures autorados declara Apache-2.0 |
| Formato de pesos | no disponible (checkpoint con manifiesto y SHA256; el repo ocupa 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un autoencoder que consume embeddings de 384 dimensiones generados por `thenlper/gte-small` en el commit `17e1f347d17fe144873b1201da91788898c639cd`. Las cabezas de seguridad, intencion y UI/UX heredan todos los tensores no lexicos compatibles de una cabeza Legal 384D entrenada localmente; las filas lexicas nuevas se inicializan con las medias de filas del padre entrenado, de modo que no quedan parametros aleatorios en su estado inicial transferido. La cabeza Legal conserva su nucleo disperso separado y su cabeza de formulas aprendida, con caracteristicas derivadas del parser.

Cada cabeza nativa se entreno con 12 filas autoradas de entrenamiento y 2 de ajuste, durante 500 epocas y 1000 actualizaciones del optimizador, seleccionando por perdida de ajuste unicamente. Los checkpoints no se entrenaron sobre los corpus completos CVEFixes ni SkillCenter. Las ablaciones de pesos y condicionamiento demuestran dependencia numerica, no significado correcto. El manifiesto registra hashes padre, manifiestos de entrenamiento, activos de embedding y validacion medida; el SHA256 del manifiesto es `250b6bf9cd93e32ee2db77498432d4dc5c7d705f333f9d99e92de69cdf2c727f`.

## Capacidades

- Reconstruccion de representaciones de intencion (IR) a partir de texto fuente y embedding de 384 dimensiones.
- Emision de fragmentos tipados locales para cabezas de seguridad, intencion y UI/UX.
- Validez estructural nativa en 2 de 2 ejemplos autorados de parafrasis.
- Soporte de esquema JSON tipado fijo y vocabulario escalar aprendido en los perfiles estructurados adicionales.
- Integracion con el ecosistema `ipfs_datasets_py` mediante `open_autoencoder()` e `infer_texts()`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- No dispone de capacidades multilingues declaradas.
- No es un modelo de chat ni de generacion de texto libre.

## Casos de uso

- Investigacion sobre autoencoders de embeddings: permite estudiar como se comprime y reconstruye una representacion de intencion de 384 dimensiones a partir de `gte-small`, con manifiesto reproducible y validacion medida.
- Prototipado de pipelines de logica formal: sirve como etapa intermedia para generar fragmentos tipados que despues un formalizador simbolico verifique, nunca como sustituto de este.
- Analisis de intencion en contextos de seguridad: la cabeza de seguridad produce fragmentos de operador que requieren su programa contenedor y contexto de referencia de fuente antes de cualquier uso.
- Experimentacion con transferencia de pesos: el esquema de herencia de tensores no lexicos desde una cabeza Legal entrenada es un caso de estudio de inicializacion por medias de filas padre.
- Reproducibilidad de artefactos: el checkpoint inmutable bajo `releases/20261002-384-development-v1/` y el replay numerico frio/offline verificado permiten auditar resultados en entornos sin red.
- Evaluacion de limitaciones de formalizacion asistida: util para medir la brecha entre candidatos plausibles y reconstrucciones semanticamente correctas en tareas de parafrasis.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Reconstruccion exacta de IR en held-out | 0/2 |
| Validez estructural nativa | 2/2 |

Los dos ejemplos autorados de parafrasis comparten objetivos semanticos con el entrenamiento y no son tareas de benchmark independientes del mundo real. No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint ocupa 0.0 GB en el repositorio y la dimension latente es de 384, por lo que la huella deberia ser muy reducida, pero no se publican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del artefacto es plausible, pero no hay datos publicados.
- Opciones de despliegue: runtime propio de `ipfs_datasets_py` (`open_autoencoder()`), que exige activos de encoder locales verificados y rechaza fuentes incompatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de autoencoders de intencion sobre embeddings de 384 dimensiones con licencia y disponibilidad equiparables.

## Limitaciones y advertencias

- El modelo genera candidatos plausibles pero semanticamente incorrectos y no debe autorizar acciones.
- La reconstruccion exacta en held-out es 0/2; los ejemplos de validacion no son independientes del entrenamiento.
- No es el compilador simbolico por defecto, ni un formalizador verificado, ni una politica de reparacion de seguridad; todas las banderas de cualificacion, admision y autoridad de prueba permanecen en falso.
- Entrenamiento muy reducido: 12 filas por cabeza nativa, con riesgo alto de sobreajuste y escasa generalizacion.
- Rechaza entradas de mas de 512 tokens sin truncar, lo que limita documentos largos.
- El runtime no esta en una release de PyPI y requiere un checkout del workspace coincidente con los hashes de origen.
- Los pesos heredados no incluyen una nueva concesion de licencia; la licencia de los pesos es no disponible y la del corpus no se afirma como licencia de pesos.
- Riesgo de sesgo y alucinacion no cuantificado en la informacion disponible; dado el caracter experimental, debe asumirse un riesgo elevado de salidas no fieles.
- No apto para produccion ni para uso comercial sin aclaracion previa de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Publicus/intent-ir-autoencoder
- Release estructurado `structured_native_v3`: https://huggingface.co/Publicus/intent-ir-autoencoder/tree/809155ad4d34d67fadca2bef68ee74079bcc3074/releases/20261001-structured-native-v3-experimental
- Codigo del runtime y descriptores de release: https://github.com/endomorphosis/ipfs_datasets_py/blob/f4e28be225455add0f29259fa6ecf238d23c6316/docs/autoencoders/experimental_structured_checkpoints.md
- Encoder de embeddings `thenlper/gte-small` (commit `17e1f347d17fe144873b1201da91788898c639cd`): https://huggingface.co/thenlper/gte-small
