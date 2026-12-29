# Xylolabs/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini-Uncensored-MLX-4bit es una cuantizacion MLX de 4 bits del modelo KRAFTON/Raon-1-mini, ya modificado mediante una ablacion de las capas de rechazo (abliterated). Lo publica Xylolabs y esta pensado para ejecutarse con `mlx-lm` sobre el framework MLX de Apple, en equipos con Apple Silicon. El modelo base es una arquitectura MoE de la que no se detallan parametros totales ni activos en la model card.

El modelo conserva las capacidades del base —generacion de texto, conversacion, razonamiento y matematicas— mientras elimina los mecanismos de rechazo, lo que permite respuestas sin filtros sobre practicamente cualquier peticion. Es relevante para desarrolladores que investigan alineamiento, estudian comportamiento de modelos abliterados o necesitan un asistente sin rechazos en entornos controlados, y como opcion practica para inferencia local en macOS sin GPU dedicada.

La cuantizacion 4-bit reduce el peso del repositorio a unos 19,9 GB. Segun la model card, la perdida de calidad frente al BF16 es moderada (KL de 0,022 a 0,058 segun conjunto de evaluacion, con acuerdo top-1 superior al 90 %), y las metricas de capacidad del modelo abliterado se mantienen muy cerca del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer denso en atencion; detalles no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha; la evaluacion usada con lm-eval alcanza 8.192 tokens |
| Tipos de cuantizacion | 4-bit MLX (cuantizado); pesos BF16 en el modelo original |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), libreria `mlx-lm` |
| Tamanio del repositorio | 19,9 GB |
| Modelo base | KRAFTON/Raon-1-mini (finetune/abliteracion) |
| Descargas / likes | 438 / 0 |

## Arquitectura y entrenamiento

Se trata de una cuantizacion de 4 bits compatible con `mlx-lm` del modelo KRAFTON/Raon-1-mini, un modelo de arquitectura MoE segun las etiquetas de la ficha. Sobre el base se aplico una tecnica de abliteracion (eliminacion de la direccion de rechazo en las capas de representacion) y posteriormente una cuantizacion MLX 4-bit. Los pesos BF16 del modelo abliterado completo estan en `hletrd/Raon-1-mini-Uncensored`, aunque la ficha de Xylolabs apunta a el mismo linaje.

La model card proporciona datos de fidelidad de la cuantizacion frente al BF16 de Raon-1-mini (decuantizado desde MXFP8): KL en WikiText-2 de 0,0581 con acuerdo top-1 del 90,24 %; KL en chat de 0,0225 con 92,94 % de top-1; KL en held-out de 0,0224 con 92,08 % de top-1. No se detallan los datos exactos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF/DPO) mas alla de que el modelo base procede de KRAFTON. La ficha indica que el pensamiento puede desactivarse con `--chat-template-config '{"enable_thinking": false}'`.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Razonamiento y matematicas: GSM8K con 5-shot en evaluacion.
- Instrucciones y seguimiento de directrices (IFEval).
- Modo thinking opcional: se puede activar o desactivar el razonamiento explicito en el chat template.
- Comportamiento abliterated: rechazo practicamente nulo en pruebas de seguridad (HarmBench-200 y Alpaca-100 con 0,0 % de rechazo).
- Soporte de `mlx-lm`: ejecucion nativa en Apple Silicon con API de generacion.
- Integracion con agentes de codigo mediante instrucciones en la model card.
- No se documentan capacidades de vision, audio, tool calling explicito ni agentes multi-paso con funcion calling.

## Casos de uso

- Investigacion de alineamiento y seguridad: el modelo sirve como referencia de un modelo abliterated para medir cambios de comportamiento, util para estudiar mecanismos de rechazo y efectos en calidad.
- Evaluacion de cuantizacion en entorno local: comparar KL y top-1 frente al BF16 en cargas reales sobre macOS, validando la perdida de precision de la cuantizacion 4-bit MLX.
- Asistentes conversacionales sin filtros en entornos de desarrollo internos: util cuando se necesita una respuesta directa sobre temas delicados sin rechazos, en contexto de investigacion y no de produccion publica.
- Prototipado rapido en Apple Silicon: con `mlx-lm` y el comando de la model card se puede desplegar generacion local sin GPU dedicada, ideal para pruebas de prompts y demos.
- Evaluacion comparativa de LLM en coreano e ingles: el modelo permite medir tareas en ambos idiomas y contrastar idiomas de bajo y alto recurso.
- Generacion de texto y resumen en herramientas locales: mediante `mlx-lm` o integraciones que carguen modelos MLX, se usa para redactar o reescribir sin restricciones de contenido en contextos academicos o de pruebas.
- Base para finetuning ligero: al ser Apache 2.0 y MoE, puede servir de punto de partida para adaptaciones LoRA/QLoRA en investigacion, aunque la cuantizacion MLX limita el entrenamiento directo.
- Red-team y evaluacion de riesgos: la eliminacion de rechazos facilita generar casos adversarios en pruebas de robustez y seguridad, aunque debe hacerse en un entorno controlado.

## Benchmarks y rendimiento

La model card incluye resultados de evaluacion emparejada (lm-eval, decodificacion greedy, longitud maxima 8.192, thinking desactivado) contra KRAFTON/Raon-1-mini.

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69 % | 78,79 % | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34 % / 92,72 % | 90,90 % / 92,04 % | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28 % | 69,03 % | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81 % | 82,73 % | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21 % / 90,17 % | 83,18 % / 88,25 % | -2,03 / -1,92 pp |

Fidelidad de cuantizacion MLX 4-bit frente a BF16 (Razon-1-mini BF16, decuantizado desde MXFP8):

| Conjunto | KL | Top-1 | Refusals (HarmBench / Alpaca) |
|---|---:|---:|---|
| WikiText-2 | 0,058109 | 90,24 % | 0,0 % / 0,0 % |
| Chat | 0,022455 | 92,94 % | — |
| Held-out | 0,022447 | 92,08 % | — |

No hay datos de benchmarks especificos para la cuantizacion MLX frente a BF16 en las tareas de capacidad de la tabla superior (esa comparativa es del modelo abliterado en BF16).

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 20 GB de pesos en 4 bits, por lo que se recomienda al menos 24-32 GB de memoria unificada en Apple Silicon (por ejemplo, Mac con chip M3/M4 Pro o Max de 24-36 GB o mas).
- GPU recomendadas: en el ecosistema MLX no se usan GPUs dedicadas; es necesario Apple Silicon (M1 en adelante). Para el modelo base BF16 se necesitarian alrededor de 40 GB o mas de memoria unificada.
- Compatibilidad con GPU de consumo: no aplica directamente con CUDA. Para NVIDIA, la version 4-bit MLX no es compatible; habria que buscar una cuantizacion GGUF/vLLM del base, no disponible aqui.
- Opciones de despliegue: `mlx-lm` (comando de la ficha), integraciones MLX y `mlx_lm.generate`; la fichas indica versiones `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.1`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependeran del chip Apple y del numero de hilos GPU; el modelo MoE 4-bit puede beneficiarse de expertos activos reducidos, pero no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KRAFTON/Raon-1-mini (base) | No disponible (MoE) | No disponible | MMLU 78,69 %, GSM8K 92,34 % | Apache 2.0 | Hugging Face |
| hletrd/Raon-1-mini-Uncensored (BF16) | No disponible (MoE) | No disponible | Mismo perfil de capacidad que la version 4-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Raon-1-mini-Uncensored-MLX-4bit | No disponible (MoE, 4-bit) | No disponible | Como uncensored BF16 con KL 0,022-0,058 | Apache 2.0 | Hugging Face |
| Alternativas MoE abliteradas de tamano similar | No disponible en la busqueda | No disponible | No disponible | Variable | No disponible |

No se identifican modelos comparables concretos en la informacion proporcionada mas alla del propio linaje Raon.

## Limitaciones y advertencias

- Modelo abliterated: el rechazo es 0,0 % en HarmBench-200 y Alpaca-100, por lo que respondera a peticiones sobre contenido sensible o danino. No apto para productos publicos sin capas de moderacion externas.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion 4-bit introduce ademas una degradacion media de KL de 0,02 a 0,06 y acuerdo top-1 por debajo del 93 %, lo que puede aumentar errores en tareas de precision.
- Sesgos: no se documenta analisis de sesgo. Al provenir de un modelo coreano-ingles, puede reproducir sesgos de idioma y cultura del corpus de KRAFTON.
- Cobertura linguistica limitada a coreano e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero la responsabilidad del contenido generado y del uso conforme a la ley recae en el usuario. Se recomienda revisar `LICENSE` y `NOTICE`.
- Compatibilidad: solo MLX, no funcional en CUDA/NVIDIA sin reconvertir a otro formato. La dependencia de versiones concretas (`mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`) puede causar problemas con versiones posteriores.
- Contexto: no se especifica la ventana de contexto en la ficha; las evaluaciones usan hasta 8.192 tokens, por lo que no se debe asumir una ventana mayor.
- Modo thinking: por defecto el chat template puede activar el razonamiento; si no se desea, hay que pasar `--chat-template-config '{"enable_thinking": false}'`. Las etiquetas think pueden aparecer en las respuestas si no se configura.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Version BF16 abliterada: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- Version MLX 4-bit referenciada en la model card: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- BENCHMARKS.md (referenciado en la card): https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
