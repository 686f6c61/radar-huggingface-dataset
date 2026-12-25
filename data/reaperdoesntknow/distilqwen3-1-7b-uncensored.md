# reaperdoesntknow/DistilQwen3-1.7B-uncensored

## Resumen

DistilQwen3-1.7B-uncensored es un modelo de generacion de texto de 1.700 millones de parametros derivado de la familia Qwen3 y publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) bajo el identificador `reaperdoesntknow/DistilQwen3-1.7B-uncensored`. Se trata de un ajuste fino por SFT (supervised fine-tuning) mediante la libreria TRL sobre el checkpoint `reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B`, que a su vez procede de un proceso de destilacion de conocimiento desde un modelo MoE de 30B parametros totales con 3B activos.

La propuesta del modelo es doble: por un lado, comprimir el comportamiento de un modelo MoE grande a un transformer denso de 1.7B apto para despliegue en el borde (edge) y en GPU de consumo; por otro, eliminar las capas de rechazo y moderacion del modelo base, de ahi el sufijo "uncensored". El autor lo presenta como parte de su "DistilQwen3 Series" y lo enmarca en un marco matematico propio denominado Discrepancy Calculus.

En el momento de redactar esta ficha, el repositorio acumula unas 2.050 descargas y 0 likes, con un tamano de 4,1 GB, lo que corresponde a pesos en safetensors en precision de 16 bits. Es relevante porque demuestra que la destilacion de un MoE de 30B a un denso de 1.7B es viable con hardware escaso, aunque la ausencia casi total de documentacion tecnica en la model card limita seriamente la evaluacion rigurosa de su comportamiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (derivado por destilacion de un MoE; capas y configuracion exactas no disponibles) |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso; el profesor MoE tenia 3B activos, no disponible el numero exacto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, probablemente bf16/fp16; no hay repositorio GGUF asociado) |
| Idiomas soportados | No disponible (heredados presumiblemente del Qwen3 base, sin documentar) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1.7B parametros enmarcado en la familia Qwen3. Su linaje es una cadena de destilacion: el checkpoint base `Qwen3-1.7B-Distilled-30B-A3B` se genero destilando un modelo MoE de 30B parametros totales y 3B activos hacia un estudiante denso de 1.7B, y sobre ese estudiante se aplico un ajuste fino posterior con TRL en modo SFT, etiquetado por el autor como `convergentintel` y `uncensored`. Los tags del repo (`distillation`, `knowledge-distillation`, `edge`, `sft`, `trl`) confirman la intencion de obtener un modelo ligero y sin restricciones de contenido.

El autor introduce en la model card un marco teorico propio, "Discrepancy Calculus", que describe la distribucion de salida del profesor descompuesta en componentes suaves (absolutamente continuas), de salto y de Cantor, mediante una identidad denominada Mesh Fundamental Identity, con un operador de discrepancia que mide la variacion local de la funcion de distribucion. La model card no detalla, sin embargo, como se traduce ese formalismo en la funcion de perdida efectiva, que hiperparametros de entrenamiento se usaron, cuantos tokens de datos ni que dataset se empleo, y deja tutti los campos de entrenamiento como "[More Information Needed]".

## Capacidades

- Generacion de texto conversacional en modalidad multiturno (tag `conversational` y `text-generation`).
- Razonamiento y conocimiento general heredados de la familia Qwen3, no cuantificados en el repositorio.
- Soporte de tool calling y function calling: no disponible (no documentado en la model card; los modelos Qwen3 suelen soportarlo, pero el ajuste SFT podria haber alterado esa capacidad).
- Capacidad de agentes multi-paso: no disponible (no documentado).
- Multilingue: no disponible (no se declaran idiomas). En principio heredaria el multilingueismo del Qwen3 base, pero no existe verificacion.
- Modo pensamiento (etiquetas think): no disponible (Qwen3 base lo incorporate; el autor no indica si persiste tras el SFT).
- Comportamiento "uncensored": eliminacion esperada de rechazos ante prompts sensibles, segun el nombre y los tags del repositorio. No hay evaluacion publicada.
- Capacidad de ejecucion en dispositivos de borde: si, por el tamano reducido (tag `edge`).

## Casos de uso

- Inferencia en GPU de consumo o en portatiles: con 2,03B parametros y pesos en bf16 (~4 GB en disco), el modelo cabe en una RTX 3060 de 12 GB, una RTX 4060 Ti de 16 GB o una RTX 4090 sin necesidad de tensor paralelismo. Es el escenario principal por el que el autor lo etiqueta como `edge`.
- Ajuste fino adicional economico: al ser denso y pequeno, permite LoRA o QLoRA sobre una unica GPU de 16-24 GB, algo inviable con el profesor MoE de 30B.
- Experimentacion academica con destilacion: sirve como punto de partida para reproducir o comparar tecnicas de compresion MoE a denso, aunque el propio proceso no esta documentado en el repo.
- Generacion de texto creativo y conversacion sin filtros: el ajuste "uncensored" apunta a escritura de ficcion, narrativa de genero o roleplay donde los modelos alineados suelen rechazar contenido. Debe usarse con cautela y en sistemas con moderacion propia.
- Prototipado de asistentes conversacionales offline: desplegable en local sin conexion, mediante transformers o llama.cpp si se generan cuantizaciones GGUF (no publicadas por el autor).
- Generacion de codigo y scripts en entornos locales: Qwen3 es una familia con buen rendimiento en codigo para su tamano; el modelo puede usarse para autocompletado o generacion de utilidades en un IDE, aunque no hay datos de HumanEval en el repositorio.
- Evaluacion de riesgos y sesgos: como caso de uso de investigacion, el modelo es un objeto de estudio interesante para medir cuanto se degrada la seguridad al aplicar SFT "uncensored" sobre un modelo destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye ningun dato de MMLU, HumanEval, GSM8K, MT-Bench ni evaluaciones de seguridad, y los campos de "Evaluation" aparecen sin rellenar ("[More Information Needed]"). Tampoco hay indicaciones del autor sobre comparativas con el modelo base Qwen3-1.7B ni con el profesor MoE.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,1 GB en bf16/fp16 (2,03B x 2 bytes), ~2,2 GB en int8 y ~1,2-1,5 GB en cuantizaciones de 4 bits (no publicadas oficialmente, asumiendo conversion con llama.cpp o AWQ).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB, L40S, A10G, A100 40/80 GB y H100; tambien valido en Apple Silicon con Metal (M1/M2/M3 con >=8 GB de memoria unificada).
- Cabe en GPU de consumo: si, cualquier GPU con 6-8 GB o mas en cuantizacion 4/8 bits, y 12 GB o mas en bf16.
- Opciones de despliegue: transformers (soporte nativo, biblioteca declarada), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM, Ollama y llama.cpp tras convertir a GGUF (conversion no proporcionada por el autor).
- Latencia y throughput estimados: no disponibles. Para un modelo denso de 1.7B en bf16 en una RTX 4090 se esperaria del orden de 60-120 tokens/s en generacion individual, pero es una estimacion no medida ni publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored (este) | 2,03B | No disponible | No | No disponible | Hugging Face, 2.050 descargas |
| Qwen3-1.7B (Alibaba) | ~1,7B | 32.768 tokens (segun ficha oficial del modelo base) | Si, publicados por el fabricante | Apache 2.0 | Hugging Face, amplia adopcion |
| Qwen3-1.7B-Distilled-30B-A3B | ~2,03B (probable) | No disponible | No | No disponible | Hugging Face, checkpoint intermedio del autor |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens | Si, publicados en la model card | MIT | Hugging Face |

La principal ventaja de este modelo frente a Qwen3-1.7B oficial es su componente "uncensored" y su origen en destilacion de un MoE. Sus desventajas son la ausencia total de documentacion, de licencia explicita y de evaluaciones, lo que lo hace menos adecuado para produccion que los modelos oficiales anteriores.

## Limitaciones y advertencias

- Licencia no disponible: sin una licencia explicita no hay autorizacion legal clara para uso comercial ni redistribucion. En un contexto de produccion debe tratarse como uso solo de investigacion hasta que el autor la aclare.
- Riesgo de alucinacion elevado: cualquier modelo destilado de 1.7B tiende a inventar datos, y el ajuste SFT sin documentar puede haber degradado la calibracion respecto del Qwen3 original.
- El calificativo "uncensored" implica la eliminacion de filtros de seguridad: es esperable que el modelo genere contenido sensible, ofensivo o inseguro bajo peticion. Se recomienda moderacion externa en cualquier despliegue publico.
- Riesgo de contaminacion por datos de SFT no documentados: se desconoce que dataset uso el autor para el ajuste "uncensored" ni si era de calidad.
- Contexto no documentado: no se puede asumir la ventana de 32K del Qwen3 base, porque la destilacion y el SFT podrian no haber preservado esa capacidad.
- Idiomas no declarados: sin evaluacion multilingue, asumir que mantiene las capacidades del Qwen3 base es especulativo.
- Model card plantilla sin rellenar: contiene campos "[More Information Needed]" y el resto del texto se dedica a una descripcion matematica del marco "Discrepancy Calculus" del autor, sin datos operativos sobre el entrenamiento.
- Repositorio con 0 likes y solo 2.050 descargas: no hay comunidad que valide su comportamiento; su robustez en produccion no esta comprobada.
- El modelo base declarado (`Qwen3-1.7B-Distilled-30B-A3B`) pertenece al mismo autor y tampoco tiene documentacion publica, por lo que no se puede reconstruir la cadena de procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Perfil del autor (serie DistilQwen3): https://huggingface.co/reaperdoesntknow
- Referencia al calculo de emisiones citada en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental mencionada: https://mlco2.github.io/impact
- Modelo oficial de la familia base (referencia): https://huggingface.co/Qwen/Qwen3-1.7B
