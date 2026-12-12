# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix es una cuantizacion del modelo base ornith-ai/Ornith-1.5-35B-A3B, un transformer de tipo mixture-of-experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, adaptada especificamente para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix. El trabajo lo firma Xylolabs, que publica los pesos ya empaquetados en el formato de tiles nativo de TT-NN (tt-metal) junto con las herramientas de conversion y ejecucion en su repositorio tensix-bfp-gptq.

El modelo resuelve un problema muy concreto: el modelo original esta pensado para GPUs convencionales, mientras que esta version permite desplegarlo en hardware Tenstorrent (como las tarjetas Wormhole o Blackhole) usando cuantizacion en coma flotante por bloques (block-floating-point, BFP). Los expertos enrutados se almacenan en bfloat4_b, mientras que la atencion, los expertos compartidos y la LM head usan bfloat8_b, y el resto de tensores permanece en bf16. El resultado ocupa 21,2 GB empaquetado y presenta una divergencia media de KL de 0,058006 frente al checkpoint BF16 original sobre 8.188 posiciones de texto en ingles y coreano.

Es relevante ahora porque abre la puerta a ejecutar un MoE de 35B en silicio no-GPU con perdida de calidad medida y acotada, algo poco habitual en el ecosistema open source, y porque la licencia MIT del modelo base facilita su uso comercial. La model card advierte de que esta version es solo texto: se han eliminado los pesos de vision y de MTP (multi-token prediction) y el drafting especulativo esta deshabilitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda componentes de Qwen3.5); pesos empaquetados en tiles Tensix (TT-NN) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 para expertos enrutados (bfloat4_b), BFP8 para atencion/expertos compartidos/LM head (bfloat8_b), bf16 para el resto |
| Idiomas soportados | en, ko |
| Licencia | MIT (componentes heredados de Qwen3.5 bajo Apache 2.0, Copyright 2026 Alibaba Cloud) |
| Formato de pesos | Tensix tile bytes empaquetados (tensix_pack.json, quant4.json); convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B totales y 3B activos, que segun la model card hereda componentes de Qwen3.5 (bajo licencia Apache 2.0 de Alibaba Cloud). Esta publicacion no entrena el modelo: parte del checkpoint ornith-ai/Ornith-1.5-35B-A3B y aplica una cuantizacion post-entrenamiento (GPTQ con esquema de coma flotante por bloques) orientada al formato de tiles de Tensix. Los expertos enrutados se cuantizan a 4 bits (bfloat4_b), mientras que las capas mas sensibles (atencion, expertos compartidos y LM head) se mantienen a 8 bits (bfloat8_b) y el resto en bf16.

La innovacion tecnica principal es el empaquetado nativo para TT-NN: los pesos se almacenan como bytes de tile Tensix y se cargan directamente con tensix-runner (version e4361257 o posterior), sin necesidad de conversion en tiempo de ejecucion. La fidelidad de la cuantizacion se mide con divergencia KL media de 0,058006 sobre 8.188 posiciones de texto crudo en ingles y coreano. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que deben consultarse en la model card original de ornith-ai.

## Capacidades

- Generacion de texto en ingles y coreano (unico par de idiomas declarado).
- Razonamiento y generacion de codigo, heredados del modelo base (no verificados de forma independiente en esta cuantizacion).
- Ejecucion en hardware Tenstorrent Tensix mediante tensix-runner; tambien es posible desempaquetar a bf16 para usarlo con Transformers 5.23.0 y PyTorch.
- Capacidades de tool calling y function calling: no confirmadas en la informacion disponible para esta version cuantizada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Vision: no soportada (los pesos de vision se han omitido explicitamente).
- Drafting especulativo / MTP: deshabilitado en esta publicacion.

## Casos de uso

- Inferencia en infraestructura Tenstorrent: desplegar un MoE de 35B en tarjetas Wormhole o Blackhole usando tensix-runner, aprovechando el empaquetado nativo en tiles sin conversion previa.
- Sustitucion de GPU en entornos con limitaciones de suministro: equipos que ya operan aceleradores Tenstorrent pueden servir generacion de texto en ingles y coreano sin depender de CUDA.
- Prototipado de pipelines de texto en investigacion: cargar el modelo desempaquetado a bf16 con Transformers 5.23.0 para experimentar con prompts y evaluaciones en PyTorch.
- Generacion de texto bilingue en/ko: atencion al cliente o generacion de contenido para mercados angloparlantes y coreanos, limitado a esos dos idiomas.
- Evaluacion comparativa de cuantizacion: usar la metrica KL publicada (0,058006) como referencia para estudiar el impacto de BFP4/BFP8 en MoEs de gran tamano.
- Despliegue en produccion con licencia permisiva: al ser MIT, se puede integrar en productos comerciales respetando las atribuciones de los componentes Apache 2.0 heredados.
- Reproduccion de benchmarks: ejecutar el modelo con tensix-runner y comparar contra el checkpoint BF16 usando BENCHMARKS.md como guia.

## Benchmarks y rendimiento

La informacion disponible solo incluye la metrica de fidelidad de cuantizacion, no resultados de tareas estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 0,058006 |
| Posiciones evaluadas | 8.188 (texto crudo en ingles y coreano) |
| Tamano empaquetado | 21,242 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (tt-metal / TT-NN). No es un formato para GPU convencional.
- VRAM equivalente: el checkpoint empaquetado ocupa 21,2 GB; el desempaquetado a bf16 sera considerablemente mayor (del orden de decenas de GB, no confirmado).
- GPU recomendadas: no aplica; el formato esta pensado para Tensix. Para uso en GPU habria que desempaquetar a bf16 y usar el modelo base original.
- GPU de consumo: no aplica en formato Tensix; el modelo base de 35B MoE requeriria cuantizacion adicional para caber en GPUs de consumo.
- Despliegue: tensix-runner (e4361257 o posterior) para Tensix; Transformers 5.23.0 + PyTorch tras desempaquetar con tensix_bfp.packed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix (este) | 35B totales / 3B activos | no disponible | MIT | Tenstorrent Tensix | Cuantizado BFP4/BFP8, solo texto |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | MIT | GPU | Checkpoint original en bf16, incluye vision y MTP |
| Alternativas MoE de ~30-40B con ~3B activos | ~30-40B | variable | variable | GPU | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias

- Solo texto: se han eliminado los pesos de vision y de MTP; el drafting especulativo esta deshabilitado.
- Idiomas limitados a ingles y coreano; no se declara soporte de castellano.
- La cuantizacion introduce una divergencia medible (KL 0,058006) frente al BF16; puede afectar a tareas sensibles a la precision.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fiabilidad en esta version.
- El formato Tensix no es portable a GPU sin desempaquetado previo; requiere tensix-runner e4361257 o posterior.
- Licencia MIT para el modelo, pero los componentes heredados de Qwen3.5 mantienen Apache 2.0 y Copyright 2026 Alibaba Cloud; revisar NOTICE y UPSTREAM_QWEN_LICENSE antes de uso comercial.
- El modelo base debe citarse segun la model card original de ornith-ai.
- No se dispone de informacion sobre sesgos, contexto maximo ni datos de entrenamiento en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
