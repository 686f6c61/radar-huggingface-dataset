# netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-2bit

## Resumen

Inkling-2-Mini-codex-adapted-LayerFit-MLX-2bit es una cuantizacion mixta de 2 bits del modelo Inkling-2-Mini-codex-adapted, publicada por el usuario netprojects para ejecucion en Apple Silicon mediante la libreria MLX. El modelo base procede de harness-hub y lleva integrado un adaptador LoRA orientado a tareas de tipo Codex (generacion de codigo y asistencia de programacion). Esta build concreta fusiona dicho adaptador en 96 tensores de atencion en BF16 y posteriormente los recuantiza siguiendo el esquema LayerFit, con un total de 26.070.385.152 parametros reales segun los safetensors del repositorio.

La caracteristica principal de esta version es que es exclusivamente de texto: se han eliminado el torre de vision y los pesos del drafter especulativo, por lo que no acepta imagenes. El repositorio ocupa 9,4 GB e incluye un script `serve_text.py` para levantar un servidor HTTP local compatible con una API de texto, pensado para ejecutarse con Python 3.12 y `mlx-vlm==0.8.2`.

Su relevancia es acotada pero concreta: permite probar un modelo de aproximadamente 26.000 millones de parametros en hardware Apple Silicon con un peso en disco muy reducido (2 bits efectivos), a costa de una perdida de calidad frente a la build de 4 bits, que el propio autor recomienda cuando la vision es importante. La licencia es Apache-2.0 y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion multi-cabeza; build MLX con cuantizacion mixta LayerFit (2 bits) sobre 96 tensores de atencion |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (LayerFit mixta); existe build de 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 26.000 millones de parametros. Sobre el se aplico un adaptador LoRA de Harness Hub orientado a tareas de tipo Codex (revision `a82c463b5c7715d35baed9a9d58b155756c84ef5`), que fue fusionado en 96 tensores de atencion en BF16. Posteriormente esos tensores se recuantizaron al diseno LayerFit estandar del autor, una cuantizacion mixta de 2 bits que asigna precision variable por capa o por tensor para minimizar la degradacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF, DPO u otros) del modelo base. Tampoco se detalla si el modelo emplea decodificacion especulativa en su version original: la model card menciona que los pesos del drafter especulativo se excluyen de esta build, lo que sugiere que el modelo base si los incorporaba, pero no se aportan detalles tecnicos sobre ellos.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Asistencia a programacion y generacion de codigo, heredada del adaptador Codex fusionado.
- Soporte de tool calling estructurado: el autor indica que la exportacion paso una prueba de humo con una llamada a herramienta con argumentos correctos y un seguimiento que uso el resultado de la herramienta.
- Capacidades de agente multi-paso: no certificadas; la prueba realizada es un smoke test, no una evaluacion amplia de calidad agéntica.
- Capacidades multilingues: no disponibles.
- Vision: no soportada en esta build (torre de vision excluida).
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: levantar un servidor de texto con `serve_text.py` en un Apple Silicon para probar rapidamente un modelo de 26.000 millones de parametros sin depender de la nube, gracias a los 9,4 GB de peso en disco.
- Pruebas de integracion de tool calling: validar pipelines que envian llamadas a funciones estructuradas y consumen sus resultados, usando la API de texto expuesta por el runner incluido.
- Asistencia de codigo en local: aprovechar el adaptador Codex para autocompletado, explicacion o refactorizacion de fragmentos, aceptando la perdida de calidad propia de la cuantizacion a 2 bits.
- Evaluacion comparativa de cuantizaciones: contrastar esta build de 2 bits con la de 4 bits del mismo autor para medir el impacto en calidad y en uso de memoria en el mismo hardware.
- Experimentacion academica con cuantizacion mixta: estudiar el comportamiento de LayerFit a 2 bits sobre un transformer de 26.000 millones de parametros en entornos con memoria unificada limitada.
- Chat de texto de baja latencia en dispositivos Apple: desplegar un asistente conversacional sencillo en local donde la huella de memoria es el factor critico y no se requiere vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de funcionamiento es una prueba de humo de tool calling descrita en la model card, que el propio autor califica como no representativa de una comparacion amplia de calidad agéntica.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma explicita; el repositorio pesa 9,4 GB, por lo que se requiere al menos esa cantidad de memoria libre para cargar los pesos, mas overhead de ejecucion.
- GPU recomendadas: hardware Apple Silicon (la libreria es MLX); no se indica compatibilidad con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (orientativamente 16 GB o mas, aunque el dato exacto no esta publicado).
- Opciones de despliegue: el runner incluido `serve_text.py` con `mlx-vlm==0.8.2` y Python 3.12; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-codex-adapted-LayerFit-MLX-2bit | 26.070.385.152 | no disponible | 2 bits LayerFit | apache-2.0 | MLX, solo texto |
| Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit | no disponible | no disponible | 4 bits LayerFit | apache-2.0 | MLX, con vision |
| Inkling-2-Mini-LayerFit-MLX-2bit | no disponible | no disponible | 2 bits LayerFit | no disponible | MLX |

La comparativa se limita a las builds del mismo autor y familia, ya que no se dispone de datos de rendimiento ni de especificaciones de contexto que permitan contrastar con modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion a 2 bits implica una degradacion de calidad esperable frente a la build de 4 bits; el autor recomienda esta ultima cuando la fidelidad o la vision son relevantes.
- No acepta imagenes: la torre de vision y el drafter especulativo estan excluidos.
- La unica validacion publicada es un smoke test de tool calling, no una certificacion de cliente Codex ni una evaluacion agéntica amplia.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, lo que limita la evaluacion para produccion.
- La licencia Apache-2.0 permite uso comercial, pero deben revisarse los ficheros `LICENSE` y `NOTICE` incluidos.
- El modelo no registra descargas ni likes, por lo que no hay senal de validacion por parte de la comunidad.
- Requiere un entorno muy especifico (Python 3.12, `mlx-vlm==0.8.2`, Apple Silicon) que puede complicar el despliegue en infraestructura estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-2bit
- Build de 4 bits del mismo autor: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-LayerFit-MLX-4bit
- Layout LayerFit de referencia: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit/tree/24dfe3a357af9da6c608a9a2ef838047d9df4308
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
