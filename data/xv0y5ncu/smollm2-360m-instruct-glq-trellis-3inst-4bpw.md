# xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw

## Resumen

SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw es una cuantizacion del modelo SmolLM2-360M-Instruct de Hugging Face (HuggingFaceTB) realizada por el usuario xv0y5ncu mediante la herramienta GLQ (cnygaard/glq). Aplica una cuantizacion de tipo trellis (TCQ, *trellis coded quantization*) con codebook al estilo QTIP a 4 bits por peso, en la variante *lookup-free* 3INST y con tasa uniforme en todas las capas. El resultado es un checkpoint de 0,24 GiB de pesos cargados que conserva un comportamiento cercano al modelo original en perplejidad.

El modelo base es un transformer decoder-only de 360 millones de parametros (126.434.240 parametros en los metadatos del Hub para este checkpoint cuantizado) entrenado sobre 4 billones de tokens y afinado con SFT y DPO para seguir instrucciones. La relevancia de esta ficha reside en que documenta el compromiso entre huella de memoria, velocidad de decodificacion y perplejidad en un modelo pequeno orientado a ejecucion en dispositivo, con mediciones realizadas en una GPU RTX PRO 6000 Blackwell bajo vLLM.

Se trata de un checkpoint experimental de cuantizacion, con 59 descargas y 0 likes en el momento de la consulta, validado unicamente en la ruta vLLM con glq >= 0.8.8; la ruta de transformers no ha sido probada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2), cuantizado con trellis/TCQ (GLQ, variante 3INST) |
| Parametros totales | 126.434.240 (metadatos del Hub para el checkpoint cuantizado); modelo base SmolLM2-360M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las mediciones de perplejidad usan seqlen 2048) |
| Tipos de cuantizacion | GLQ trellis (TCQ) a 4 bits por peso, variante lookup-free 3INST, tasa uniforme; existen variantes hermanas a 3, 5 y 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `trellis`; tamano del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo base SmolLM2-360M-Instruct es un transformer decoder-only de la familia SmolLM2 (135M, 360M y 1.7B parametros), preentrenado sobre 4 billones de tokens con una mezcla de FineWeb-Edu, DCLM, The Stack y datasets filtrados propios. La version instruct se obtuvo mediante SFT con datasets publicos y propios (smol-smoltalk) y posteriormente DPO con UltraFeedback. El modelo base incorpora soporte de function calling en la variante de 1.7B; para la variante de 360M la model card original no lo garantiza explicitamente.

Sobre ese modelo, este checkpoint aplica cuantizacion GLQ con codebook trellis (TCQ) al estilo QTIP, variante 3INST, a 4 bits por peso y con tasa uniforme en todas las capas. La cuantizacion se genero con `glq-quantize --codebook trellis --bpw 4 --nsamples 128 --seqlen 2048`. La innovacion destacable es el uso de un codebook trellis lookup-free que evita tablas de busqueda en tiempo de inferencia, lo que permite decodificacion rapida y un formato compatible con kernels de vLLM. No se menciona decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto en modo chat mediante plantilla de conversacion (chat template), con salida coherente verificada en la prueba de humo del autor.
- Seguimiento de instrucciones, reescritura de texto y resumen, heredados del ajuste SFT/DPO del modelo base.
- Razonamiento y conocimiento general a escala de 360M parametros, con las limitaciones propias de ese tamano.
- Soporte de function calling: documentado para la variante de 1.7B del modelo base; no confirmado para la de 360M en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) para este modelo.

## Casos de uso

- Inferencia en dispositivo y entornos con memoria muy limitada: con 0,24 GiB de pesos cargados a 4 bpw, el modelo cabe holgadamente en GPU consumer, CPU o incluso dispositivos embebidos, lo que permite desplegar un asistente conversacional basico sin servidor remoto.
- Servicio de chat de alto rendimiento en lote: las mediciones del autor muestran 303 tok/s con B=1 y 6.478 tok/s agregados con B=32 en una RTX PRO 6000 Blackwell, por lo que es adecuado para servir muchas conversaciones cortas simultaneas con un TTFT de 16 ms.
- Clasificacion y etiquetado de texto a gran escala: la ventana de contexto de al menos 2048 tokens y el bajo coste por token permiten procesar corpus masivos para tareas de filtrado, categorizacion o extraccion de campos.
- Prototipado rapido de pipelines de agentes: al ser compatible con vLLM y con la plantilla de chat, se puede integrar en un bucle de agente para probar orquestacion de herramientas antes de escalar a un modelo mayor.
- Evaluacion de tecnicas de cuantizacion: el checkpoint forma parte de una escalera de 3, 4, 5 y 6 bpw con perplejidad medida en las mismas condiciones, lo que lo convierte en un banco de pruebas reproducible para estudiar el compromiso entre bits por peso y calidad.
- Generacion de texto en entornos de CI/CD o pruebas automatizadas: el modelo es lo bastante pequeno para ejecutarse en runners sin GPU dedicada y generar respuestas de referencia o datos sinteticos en tests.
- Educacion e investigacion sobre modelos de lenguaje: sirve para ilustrar el funcionamiento de SFT, DPO y cuantizacion trellis en un modelo de 360M accesible en una sola GPU.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad en wikitext-2 (secuencia de 2048 tokens, 128 ventanas no solapadas, medidas a traves de vLLM) y de velocidad en una RTX PRO 6000 Blackwell con vLLM 0.27.1, glq 0.8.8, CUDA graphs completas y decodificacion de 256 tokens. No se ejecutaron evaluaciones de tareas (MMLU, HumanEval, GSM8K) a este tamano de modelo.

| Version | Pesos cargados | PPL wikitext-2 | SQNR medio de pesos | tok/s B=1 | tok/s agregado B=32 |
|---|---|---|---|---|---|
| bf16 (referencia) | no disponible | 12,735 | no disponible | no disponible | no disponible |
| 6 bpw | 0,31 GiB | 12,755 (+0,16 %) | 33,20 dB | 264 | 4.466 |
| 5 bpw | 0,27 GiB | 12,834 (+0,78 %) | 27,67 dB | 264 | 4.383 |
| 4 bpw (este checkpoint) | 0,24 GiB | 13,085 (+2,7 %) | 22,04 dB | 303 | 6.478 |
| 3 bpw | 0,20 GiB | 14,173 (+11,3 %) | 16,19 dB | 294 | 6.650 |

El TTFT fue de 16 ms con B=1 en todos los niveles. Las versiones inferiores decodifican mas rapido por menor trafico de memoria; 5 y 6 bpw pagan ademas una segunda etapa RVQ apilada. El autor advierte que estos valores de perplejidad no deben mezclarse con series medidas con el flujo estandar de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,24 GiB solo para pesos a 4 bpw; con cache KV y overhead de runtime, el consumo total es de menos de 1 GiB para contextos moderados.
- GPU recomendadas: cualquier GPU con soporte CUDA; las mediciones del autor se realizaron en una RTX PRO 6000 Blackwell. Tambien es viable en CPU, aunque las cifras de rendimiento publicadas son solo para GPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4060 o superiores) con amplio margen, y tambien en GPUs integradas o dispositivos de borde.
- Opciones de despliegue: vLLM con `--quantization glq` y glq >= 0.8.8 es la unica ruta validada. La ruta de transformers esta sin probar para este checkpoint; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: TTFT de 16 ms con B=1; 303 tok/s con B=1 y 6.478 tok/s agregados con B=32 en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw (este) | 126,4M en checkpoint cuantizado (base 360M) | no disponible (medido a 2048) | PPL wikitext-2 13,085; 303 tok/s B=1 | apache-2.0 | Hugging Face, requiere glq >= 0.8.8 y vLLM |
| SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw | base 360M | no disponible | PPL 12,755; 264 tok/s B=1 | apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw | base 360M | no disponible | PPL 14,173; 294 tok/s B=1 | apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct (bf16) | 360M | no disponible | PPL 12,735 (referencia) | apache-2.0 | Hugging Face, transformers/vLLM estandar |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otros autores de tamano equivalente (por ejemplo Qwen2.5-0.5B o Llama-3.2-1B); por tanto, esa comparacion figura como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al provenir de un modelo base entrenado con datos web (FineWeb-Edu, DCLM, The Stack), es esperable heredar sesgos de esas fuentes, aunque el autor no los detalla.
- Riesgo de alucinacion: propio de un modelo de 360M parametros; la model card original no ofrece tasas de alucinacion y no se ejecutaron evaluaciones de tareas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la informacion disponible y los idiomas soportados tampoco; las mediciones se hicieron con secuencias de 2048 tokens.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el checkpoint cuantizado depende de la libreria `glq` y de kernels especificos de vLLM, cuya licencia y mantenimiento deben verificarse por separado.
- Caveats para produccion: la ruta de transformers no esta probada; el soporte en llama.cpp, Ollama o TGI no esta documentado; el modelo tiene muy pocas descargas y no ha sido auditado por terceros; la perplejidad de 4 bpw empeora un 2,7 % respecto a bf16, y la variante de 3 bpw pierde un 11,3 %, por lo que no es recomendable bajar de 4 bpw si la calidad importa.
- Las cifras de rendimiento proceden de una unica sesion de medicion en una GPU concreta y no deben extrapolarse sin verificar en el hardware de destino.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio GLQ: https://github.com/cnygaard/glq
- Variante 6 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw
- Variante 5 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw
- Variante 3 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio SmolLM: https://github.com/huggingface/smollm
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Alignment handbook (recetas SmolLM2): https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
