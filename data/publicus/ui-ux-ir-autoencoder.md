# Publicus/ui-ux-ir-autoencoder

## Resumen

ui-ux-ir-autoencoder es un checkpoint experimental de tipo autoencoder de 384 dimensiones publicado por el usuario Publicus en Hugging Face. No es un modelo de lenguaje generativo al uso, sino un artefacto de desarrollo opt-in que reconstruye fragmentos estructurados (intent, seguridad y UI/UX) a partir de embeddings de texto producidos por el encoder `thenlper/gte-small`. Su proposito declarado es servir como compilador simbolico de desarrollo para representaciones intermedias tipadas, no como formalizador verificado ni como politica de reparacion de seguridad.

El checkpoint hereda tensores no lexicos de una cabeza Legal 384D previamente entrenada y anade filas lexicas nuevas inicializadas con las medias de filas del padre entrenado. Cada cabeza nativa se entreno con 12 filas de entrenamiento y 2 de ajuste durante 500 epocas y 1000 actualizaciones del optimizador, seleccionando por perdida de ajuste. El propio autor advierte que el modelo genera candidatos plausibles pero semanticamente incorrectos y que no debe autorizar acciones.

Es relevante ahora unicamente como pieza de investigacion reproducible: el repositorio incluye manifiestos con hashes SHA256, releases inmutables y un runtime que rechaza fuentes incompatibles. Su tamano de repo es de 0,4 GB y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder sobre embeddings (encoder externo `thenlper/gte-small`, 384 dimensiones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximos de entrada; rechaza entradas superiores sin truncar |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible como licencia de pesos; el codigo del runtime es AGPL-3.0 y el export de fixtures nuevo declara Apache-2.0 |
| Formato de pesos | no disponible (checkpoint con manifiesto SHA256 y releases inmutables) |

## Arquitectura y entrenamiento

El modelo es un autoencoder que opera sobre embeddings de 384 dimensiones generados por `thenlper/gte-small` en el commit `17e1f347d17fe144873b1201da91788898c639cd`. Los pesos del encoder de embeddings no se incluyen en el repositorio: la inferencia requiere los assets locales verificados del encoder correspondiente. La implementacion de `ipfs_datasets_py` instalada debe coincidir con los hashes de origen del checkpoint, y las fuentes incompatibles se rechazan. El runtime de desarrollo se implementa en el checkout del workspace correspondiente y no se afirma que exista en una release de PyPI.

Las cabezas de Security, Intent y UI/UX heredan todos los tensores no lexicos compatibles de una cabeza Legal 384D entrenada localmente. Las filas lexicas nuevas usan medias de filas del padre entrenado, sin parametros aleatorios en su estado inicial transferido. Cada cabeza nativa uso 12 filas de entrenamiento y 2 de ajuste, con 500 epocas y 1000 actualizaciones del optimizador, y la seleccion se hizo solo por perdida de ajuste. Las salidas son fragmentos tipados locales, no programas verificados completos ni documentos nativos. Los checkpoints no se entrenaron con los corpus completos CVEFixes ni SkillCenter, y el experimento separado de familia estructural (rutas 15/9/8/6) no mide este decodificador de 384D ni constituye su perdida o cobertura de entrenamiento.

## Capacidades

- Reconstruccion de representaciones intermedias tipadas (IR) a partir de embeddings de texto de 384 dimensiones.
- Generacion de fragmentos estructurados para las cabezas de Intent, Security y UI/UX.
- Perfil estructurado adicional `structured_native_v3` con esquema JSON tipado fijo y vocabulario escalar aprendido.
- Distincion explicita entre reconstruccion cruda, normalizacion AST hibrida y compilacion en las tarjetas de los releases.
- Inferencia por lotes mediante `model.infer` sobre listas de entradas con `id`, `source_text` y `embedding`.
- Inferencia directa desde texto mediante `model.infer_texts` con una ruta de snapshot verificado de `gte-small`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues declaradas, vision ni audio.
- Todas las flags de cualificacion, admision y autoridad de prueba permanecen en falso; no hay fallback a LLM o proveedor externo.

## Casos de uso

- Investigacion sobre autoencoders de representaciones intermedias: el checkpoint permite reproducir experimentos de reconstruccion sobre embeddings de 384 dimensiones con hashes verificables y releases inmutables, lo que facilita la comparacion entre ejecuciones.
- Auditoria de procedencia de pesos: los manifiestos con SHA256 y la politica de rechazo de fuentes incompatibles permiten verificar que el codigo y los assets de embedding corresponden a la version declarada antes de ejecutar inferencia.
- Prototipado de compiladores simbolicos de desarrollo: las cabezas de Intent y UI/UX pueden generar fragmentos tipados locales que sirvan como borradores para un compilador simbolico posterior, siempre con revision humana.
- Evaluacion de transferencia entre dominios: la herencia de tensores no lexicos desde una cabeza Legal 384D permite estudiar como se comporta la transferencia hacia dominios de seguridad y UI/UX con pocas filas de entrenamiento.
- Docencia y divulgacion sobre limitaciones de modelos: el caso ilustra de forma medible la diferencia entre reconstruccion plausible y correccion semantica, con resultados explicitos de 0/2 en reconstruccion IR exacta en held-out.
- Pruebas de integracion de runtime: el ejemplo de codigo con `open_autoencoder` y `model.infer` sirve para validar pipelines internos de `ipfs_datasets_py` en entornos aislados y sin conexion.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Reconstruccion IR exacta en held-out | 0/2 | Ejemplos de parafrasis con objetivos semanticos compartidos con entrenamiento; no son tareas independientes del mundo real |
| Validez estructural nativa | 2/2 | Sobre los mismos ejemplos autorados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,4 GB y no se detalla el desglose de pesos.
- GPU recomendadas: no disponible; el modelo opera sobre embeddings de 384 dimensiones y no requiere aceleracion especifica declarada.
- Cabe en GPU de consumo: previsiblemente si por el tamano del repositorio, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: runtime propio de `ipfs_datasets_py` mediante `open_autoencoder` e `infer`/`infer_texts`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (autoencoders de representaciones intermedias con embeddings de 384 dimensiones).

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo genera candidatos plausibles pero semanticamente incorrectos y que no debe autorizar acciones.
- No es el compilador simbolico por defecto, no es un formalizador verificado y no es una politica de reparacion de seguridad.
- Todas las flags de cualificacion, admision y autoridad de prueba permanecen en falso.
- No se entreno con los corpus completos CVEFixes ni SkillCenter, por lo que su cobertura real es muy limitada.
- Las ablaciones de pesos y condicionamiento demuestran dependencia numerica, no significado correcto.
- Rechaza entradas de mas de 512 tokens sin truncar, lo que limita el texto de origen procesable.
- Requiere los assets verificados del encoder `thenlper/gte-small` y una implementacion de `ipfs_datasets_py` que coincida con los hashes del checkpoint; las fuentes incompatibles se rechazan.
- No se otorga nueva licencia para los pesos heredados; el codigo del runtime es AGPL-3.0 y el export de fixtures nuevo declara Apache-2.0, pero no se afirma que la licencia del corpus sea la de los pesos.
- El runtime de desarrollo no se reclama como parte de una release existente de PyPI.
- No se ejecuta Python proporcionado por el repositorio durante la descarga.
- No hay datos publicados sobre sesgos, alucinacion en sentido generativo ni rendimiento multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Publicus/ui-ux-ir-autoencoder
- Release estructurado `structured_native_v3`: https://huggingface.co/Publicus/ui-ux-ir-autoencoder/tree/f817ee062d122e18e8608783dfb2c5e8056d9b78/releases/20261001-structured-native-v3-experimental
- Codigo del runtime y descriptores de release: https://github.com/endomorphosis/ipfs_datasets_py/blob/f4e28be225455add0f29259fa6ecf238d23c6316/docs/autoencoders/experimental_structured_checkpoints.md
- Encoder de embeddings `thenlper/gte-small` (commit referenciado): https://huggingface.co/thenlper/gte-small/tree/17e1f347d17fe144873b1201da91788898c639cd
