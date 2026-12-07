# shenasa/Qwen3.5-0.8B-EnFa-Distill-LoRA

## Resumen

Qwen3.5-0.8B-EnFa-Distill-LoRA es un adaptador LoRA de traduccion ingles-persa construido sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario shenasa. No se trata de un modelo completo, sino de un adaptador PEFT de rango 64 aplicado sobre todas las capas lineales del modelo base, que anade capacidades de traduccion bidireccional (EN→FA y FA→EN) mediante un proceso de destilacion a partir de las salidas de TranslateGemma-4B.

El adaptador parte de un ajuste fino previo sobre un corpus paralelo filtrado con CometKiwi y se entrena durante dos epocas sobre 31.947 traducciones ingles-persa generadas por TranslateGemma-4B mas un conjunto dorado de 15.964 pares. El resultado es un modelo compacto (0.8B parametros base) que prioriza el tamano y la apertura frente a la calidad absoluta de traduccion.

Su relevancia radica en que ofrece traduccion EN-FA de calidad razonable en un formato muy ligero (0.2 GB de repositorio) y desplegable en hardware modesto, incluyendo una unica GPU T4 para el entrenamiento. La contrapartida es que su licencia queda sujeta a los Terminos de Uso de Gemma por ser un derivado de destilacion, lo que limita su uso comercial sin aceptar dichos terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas Gated DeltaNet (modelo base Qwen3.5); adaptador LoRA de rango 64 sobre todas las capas lineales |
| Parametros totales | 0.8B (modelo base) + adaptador LoRA (tamano de repo 0.2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea float16) |
| Idiomas soportados | ingles (en), persa (fa) |
| Licencia | Gemma Terms of Use (adaptador como Model Derivative); modelo base Apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer que incorpora capas Gated DeltaNet (el autor recomienda `flash-linear-attention` para acelerar la inferencia). El LoRA tiene rango 64 y se aplica a todas las capas lineales. El entrenamiento parte de un ajuste fino previo sobre un pool filtrado con CometKiwi del dataset English-Persian-Parallel-Dataset-Clean, y despues se entrena durante dos epocas sobre 31.947 traducciones EN→FA generadas por TranslateGemma-4B junto con el conjunto dorado de 15.964 pares, totalizando 2.994 pasos en una unica GPU T4 durante 4,3 horas.

La innovacion principal es el uso de destilacion desde un modelo mayor (TranslateGemma-4B) para mejorar la direccion EN→FA, con un incremento de COMET de 1,3 a 2,4 puntos en los cuatro conjuntos evaluados respecto al modelo sin destilar (v2+gold), mientras que la direccion FA→EN permanece sin cambios. El prompt de uso desactiva el modo de razonamiento mediante `enable_thinking=False` y requiere pasar tanto `<|im_end|>` como `<|endoftext|>` como tokens de parada.

## Capacidades

- Traduccion bidireccional ingles-persa (EN→FA y FA→EN) con prompt de sistema especifico para cada direccion.
- Generacion de texto condicionada a plantilla de chat (chat template de Qwen).
- Traduccion por lotes (procesamiento batch con padding a la izquierda).
- Salida controlada mediante decodificacion greedy y penalizacion de repeticion.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Capacidades multilingues limitadas a ingles y persa.
- Modo de razonamiento desactivable mediante el parametro `enable_thinking`.

## Casos de uso

- Traduccion de documentacion tecnica EN→FA: el adaptador puede integrarse en pipelines de localizacion para convertir manuales y guias de ingles a persa, con un coste computacional minimo al ejecutarse sobre un modelo de 0.8B.
- Traduccion de contenido web y articulos: util para medios o blogs que publican en ambos idiomas, procesando lotes de parrafos con la funcion `translate` del ejemplo de uso.
- Preprocesamiento de datos para NLP en persa: traduccion automatica de corpus ingleses al persa para aumentar datasets de entrenamiento de otros modelos.
- Traduccion en entornos con hardware limitado: al necesitar solo un modelo de 0.8B en float16, puede desplegarse en GPUs de consumo o incluso en T4, adecuado para prototipos y entornos de desarrollo.
- Traduccion de correspondencia y correos: para equipos que operan entre ingles y persa, con salida directa de la traduccion sin texto adicional.
- Traduccion de subtitulos o transcripciones cortas: con `max_new_tokens=256` y decodificacion greedy, adecuado para segmentos breves de texto.
- Evaluacion comparativa de tecnicas de destilacion: como referencia reproducible para investigadores que estudien LoRA y destilacion en traduccion automatica de bajo recurso.

## Benchmarks y rendimiento

Resultados del autor (COMET-22 x100 / chrF++), decodificacion greedy con penalizacion de repeticion 1.05:

| Conjunto | COMET EF | COMET FE | chrF++ EF | chrF++ FE |
|---|---|---|---|---|
| FLORES+ | 83,30 | 81,46 | 47,01 | 51,37 |
| WMT24++ | 74,61 | - | 44,14 | - |
| MIZAN* | 70,29 | 65,78 | 27,15 | 30,67 |
| GlobalVoices* | 73,04 | 71,95 | 34,80 | 36,41 |

*Solapamiento parcial con los datos de entrenamiento. Para referencia, TranslateGemma-4B alcanza 87,82 / 87,21 (FLORES+ EF/FE) y 83,17 (WMT24++), y HY-MT1.5-1.8B alcanza 87,28 / 85,79 y 83,73. El autor indica explicitamente que este modelo no iguala a esos sistemas.

## Requisitos de hardware

- VRAM estimada: en float16, el modelo base de 0.8B requiere aproximadamente 1,6 GB para los pesos, mas overhead de activaciones y KV cache; el adaptador anade una cantidad marginal.
- GPU recomendadas: T4 (usada para el entrenamiento), RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPUs de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM en float16.
- Opciones de despliegue: transformers + peft (metodo documentado); `flash-linear-attention` recomendado para acelerar por las capas Gated DeltaNet. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo tomo 4,3 h en una T4 para 2.994 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COMET FLORES+ EF/FE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-EnFa-Distill-LoRA | 0.8B + LoRA | no disponible | 83,30 / 81,46 | Gemma Terms | Hugging Face |
| TranslateGemma-4B | 4B | no disponible | 87,82 / 87,21 | no disponible | no disponible |
| HY-MT1.5-1.8B | 1.8B | no disponible | 87,28 / 85,79 | no disponible | no disponible |

El modelo evaluado es el mas pequeno de los tres y el de menor calidad COMET, pero su ventaja es el tamano reducido y la apertura del adaptador. Los datos de contexto de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No se realizo evaluacion humana; todas las metricas son automaticas (COMET, chrF++).
- La salida en persa puede resultar literal en estilo; los numeros se escriben con digitos latinos en el modelo no destilado.
- No evaluado en documentos largos, dialectos ni dominios fuera de los benchmarks.
- La licencia es Gemma Terms of Use por ser un derivado de destilacion de TranslateGemma-4B, no Apache-2.0; el uso esta sujeto a la Gemma Prohibited Use Policy y debe comunicarse a terceros.
- No es un modelo oficial de Google ni esta respaldado por Google.
- Riesgo de alucinacion y de continuar generando tras la traduccion si no se pasan ambos tokens de parada.
- Solo soporta ingles y persa; no apto para otros pares de idiomas.
- Calidad inferior a modelos dedicados de traduccion mas grandes (TranslateGemma-4B, HY-MT1.5-1.8B).
- Los conjuntos MIZAN y GlobalVoices solapan parcialmente con los datos de entrenamiento, por lo que sus cifras pueden estar infladas.

## Enlaces

- Hugging Face: https://huggingface.co/shenasa/Qwen3.5-0.8B-EnFa-Distill-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/shenasa/English-Persian-Parallel-Dataset-Clean
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
