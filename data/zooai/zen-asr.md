# zooai/zen-asr

## Resumen

Zen ASR es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite Zen LM. La ficha corresponde a la Zoo Labs Foundation Edition, una distribucion abierta de investigacion derivada del maestro canonico `zenlm/zen-asr`, pensada para investigacion colectiva y evolucion federada en zoo.network. La tarea soportada es transcripcion multilingue y procesamiento de audio en streaming.

El modelo se distribuye con la libreria `transformers` y el tag de arquitectura `qwen3_asr`, con un total de 2.349.217.408 parametros (unos 2,35 mil millones) y un repositorio de 4,7 GB en formato safetensors. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino. Su relevancia actual radica en que ofrece una alternativa abierta de tamano medio para transcripcion, agentes de voz y audio en streaming, con soporte de despliegue en `transformers` y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_asr` (familia de arquitectura Qwen3 orientada a ASR; detalles internos no disponibles) |
| Parametros totales | 2.349.217.408 (~2,35 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de audio y contexto de decodificacion no especificados) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se listan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea la arquitectura identificada por el tag `qwen3_asr`, que corresponde a un modelo de la familia Qwen3 adaptado a la tarea de reconocimiento automatico del habla. El repositorio declara el tag de pipeline `automatic-speech-recognition` y requisitos de ejecucion mediante `transformers`. No se detallan en la model card el numero de capas, la dimension del modelo, el tipo de encoder de audio ni la configuracion exacta del decoder.

Zen ASR es un refinamiento (finetune) del modelo base `zenlm/zen-asr`, segun los metadatos del Hub (`base_model_relation: finetune`). La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica informacion sobre capacidades de entrenamiento es la declaracion de soporte para reconocimiento de voz, streaming y transcripcion.

## Capacidades

- Reconocimiento automatico del habla y transcripcion de audio en ingles y chino.
- Soporte de audio en streaming, segun los tags y la descripcion de la model card.
- Capacidades de transcripcion orientadas a agentes de voz.
- Compatibilidad con endpoints, segun el tag `endpoints_compatible`.
- Ejecucion mediante la libreria `transformers`.
- No se documentan capacidades de generacion de texto, vision, tool calling, agentes multi-paso, matematicas ni otras modalidades.

## Casos de uso

- Transcripcion de reuniones y llamadas en ingles o chino: el modelo puede convertir audio a texto en `transformers` con un solo objeto de inferencia, adecuado para actas y notas automaticas en entornos corporativos.
- Agentes de voz en tiempo real: la capacidad de streaming permite alimentar el reconocimiento con fragmentos de audio continuos, util en asistentes conversacionales y sistemas de atencion telefonica.
- Subtitulado y transcripcion de contenido audiovisual en ingles y chino: se puede integrar en pipelines de post-produccion para generar subtitulos en esos dos idiomas, aprovechando los pesos abiertos bajo Apache-2.0.
- Investigacion en evolucion federada: la Zoo Labs Foundation Edition esta disenada para entrenamiento federado y evolucion colectiva en zoo.network, por lo que encaja en proyectos de investigacion distribuida de ASR.
- Prototipado rapido de interfaces de voz: con 2,35 B de parametros y pesos safetensors de 4,7 GB, el modelo se puede cargar en entornos de desarrollo y probar en aplicaciones de dictado o comandos por voz.
- Pipelines de investigacion en reconocimiento del habla: la disponibilidad del modelo base `zenlm/zen-asr` y la licencia Apache-2.0 permiten hacer finetuning para dominios especificos (medico, legal, soporte) sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 2,35 B de parametros en una carga mixta en bf16 se estima un peso en torno a 4-5 GB, mas overhead de activaciones y del encoder de audio; los valores exactos no estan documentados.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 8-16 GB de VRAM resultaria adecuada en bf16; con cuantizacion se podria reducir el requisito.
- Cabida en GPU de consumo: no confirmada en la informacion disponible. El modelo de 2,35 B podria ejecutarse en tarjetas consumer de 8-16 GB (por ejemplo, RTX 3060/4060/4070/4080/4090) en bf16 o con cuantizacion, pero no hay validacion oficial publicada.
- Opciones de despliegue: `transformers` (libreria oficial declarada); no se listan integraciones confirmadas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| zooai/zen-asr | ~2,35 B | no disponible | en, zh | Apache-2.0 | ASR en `transformers`, streaming, edition derivada de `zenlm/zen-asr` |
| zenlm/zen-asr (base) | no disponible | no disponible | no disponible | Apache-2.0 (segun repo) | Modelo maestro del que deriva esta edicion |
| zenlm/zen-asr-0.6b | 0,6 B (por nombre) | no disponible | no disponible | no disponible | Variante mas pequena de la misma suite Zen LM |
| zenlm/zen-aligner | no disponible | no disponible | no disponible | no disponible | Modelo auxiliar de alineacion de la misma suite |

No se proporcionan datos de rendimiento comparativo entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica ni se documenta; aplica el riesgo habitual de transcripcion erronea en ASR ante audio ruidoso o con acentos.
- Limitaciones de idioma y contexto: el modelo solo declara ingles y chino; el contexto de audio y la ventana de decodificacion no se especifican.
- Licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, condicionado a conservar avisos de copyright y NOTICE; conviene revisar `LICENSE` y `NOTICE` del repositorio.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub y fue publicado el 2027-01-01, sin evidencia publica de validacion en produccion. Los benchmarks y requisitos exactos de hardware no estan disponibles, por lo que se requiere evaluacion propia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen-asr
- Sitio del proyecto: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigacion: https://zoo.network
- Coleccion Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Modelo base: https://huggingface.co/zenlm/zen-asr
- Variante 0.6B: https://huggingface.co/zenlm/zen-asr-0.6b
- Alineador: https://huggingface.co/zenlm/zen-aligner
