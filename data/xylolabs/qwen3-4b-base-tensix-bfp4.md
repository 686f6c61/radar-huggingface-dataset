# Xylolabs/Qwen3-4B-Base-Tensix-BFP4

## Resumen

Qwen3-4B-Base-Tensix-BFP4 es una cuantizacion del modelo base Qwen3-4B-Base de Alibaba Qwen, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent (arquitectura Blackhole). La publica Xylolabs, un tercero independiente, y no se trata de un modelo nuevo sino de un empaquetado de pesos cuantizados en formato block floating point (bfloat4_b y bfloat8_b) almacenados como tiles Tensix, listos para cargarse con la herramienta tensix-runner sobre hardware Tenstorrent.

El modelo subyacente, Qwen3-4B-Base, es un transformer denso de aproximadamente 4.000 millones de parametros preentrenado sobre 36 billones de tokens en 119 idiomas, con una ventana de contexto extendida hasta 32k tokens durante la fase final de preentrenamiento. Es un modelo base, es decir, sin ajuste por instrucciones ni alineamiento por RLHF, pensado como punto de partida para fine-tuning o para tareas de continuacion de texto.

La relevancia de esta ficha concreta radica en el formato de despliegue: es una de las pocas distribuciones publicas de pesos Qwen cuantizados para aceleradores Tenstorrent, con metricas de rendimiento medidas (throughput de prefill y decode, potencia consumida) y una divergencia KL cuantificada frente al modelo en bf16. El repositorio incluye dos variantes, BFP4 (3,607 GB empaquetados) y BFP8 (5,424 GB), ambas bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con qk layernorm |
| Parametros totales | no disponible (el recuento del repo no esta verificado; el modelo base se denomina 4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 32k tokens en la fase de preentrenamiento del modelo base segun la model card upstream |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16; block floating point almacenado como tiles Tensix |
| Idiomas soportados | no disponible en esta ficha (el modelo base declara 119 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes (tensix_pack.json, quant4.json); safetensors como tag; desmpaquetable a bf16 |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al Qwen3-4B-Base original: un transformer denso con mejoras de estabilidad introducidas en la familia Qwen3, como qk layernorm en todas las capas. El preentrenamiento del modelo base se realizo en tres etapas sobre 36 billones de tokens y 119 idiomas: una primera fase de modelado general del lenguaje, una segunda orientada a razonamiento STEM, codigo y logica, y una tercera de extension de contexto hasta 32k tokens. No se detalla en la informacion disponible si hubo RLHF o DPO, y al tratarse de un modelo base es esperable que no los haya.

La innovacion de esta distribucion no esta en el entrenamiento sino en el formato de pesos. Xylolabs aplica cuantizacion block floating point con GPTQ (repositorio tensix-bfp-gptq) y empaqueta los tensores cuantizados como tiles nativos de Tensix, de modo que el acelerador los consume sin conversion en tiempo de ejecucion. La atencion y las capas MLP se almacenan en bfloat4_b o bfloat8_b, mientras el resto de tensores permanece en bf16. La fidelidad frente al modelo en bf16 se mide con divergencia KL sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,04765 para BFP4 y 0,00126 para BFP8.

## Capacidades

- Generacion de texto y continuacion de texto: es un modelo base, sin ajuste instruct, por lo que su uso natural es la completacion y el fine-tuning supervisado.
- Razonamiento y conocimiento general: hereda las capacidades del preentrenamiento de Qwen3 en STEM, codigo y logica, reforzadas en la segunda etapa de entrenamiento.
- Capacidades multilingues: el modelo base declara 119 idiomas, aunque esta ficha no verifica el rendimiento por idioma.
- Codigo y matematicas: incluidas en la mezcla de preentrenamiento del modelo base; no hay evaluacion especifica publicada en esta ficha.
- Tool calling y function calling: no disponible; al ser un modelo base no se ha alineado para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible por la misma razon.
- Modo thinking: no aplica a la variante base.
- Vision o audio: no soportado; es un modelo exclusivamente de texto.
- Ejecucion en aceleradores Tenstorrent: capacidad diferencial de esta distribucion, con pesos empaquetados para TT-NN y compatibilidad verificada capa a capa (capas 0, 18 y 35 con PCC de al menos 0,99996 frente a la referencia).

## Casos de uso

- Fine-tuning supervisado sobre dominio propio: al ser un modelo base de 4B bajo Apache 2.0, sirve como punto de partida para adaptar a un dominio concreto (legal, medico, industrial) mediante SFT, con un coste de computo moderado.
- Inferencia de bajas emisiones en hardware Tenstorrent: el despliegue en una NPU Blackhole consume 58,1 W en decode con BFP4, lo que lo hace adecuado para entornos con restricciones energeticas o de refrigeracion.
- Generacion de texto a gran escala en ingles y coreano: la evaluacion KL se realizo sobre estos dos idiomas, de modo que son los escenarios con fidelidad medida frente al modelo bf16.
- Prototipado de pipelines de completacion de codigo: el modelo base puede completar fragmentos de codigo y documentacion, y despues ajustarse con datos propios del repositorio.
- Servicio de continuacion de texto con contexto largo: la ventana de hasta 32k tokens del modelo base permite procesar documentos extensos en una sola pasada, con un prefill medido de 7.299 tok/s en BFP4.
- Evaluacion comparativa de cuantizaciones: las dos carpetas (BFP4 y BFP8) permiten medir el impacto de la precision en una tarea concreta antes de fijar el formato de produccion, usando la tabla de divergencia KL como referencia.
- Despliegue en un TT-QuietBox 2 para laboratorios de investigacion: la integracion con tensix-runner y la verificacion de tokens greedy frente a transformers facilitan la reproducibilidad de experimentos.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de una placa p300c, batch 1, decode trazado sin MTP, relojes de fabrica, media de 3 ejecuciones con tensix-runner sobre TT-NN 0.83.0:

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 7.299 | 7.197 |
| Primer token, prompt de 512 tokens (ms) | 70,2 | 71,1 |
| Decode tg128 (tok/s) | 40,2 | 39,1 |
| Decode a profundidad 4096 (tok/s) | 37,0 | 36,1 |
| Potencia en decode (W) | 58,1 | 60,1 |
| Divergencia KL media frente a BF16 | 0,04765 | 0,00126 |
| Tamano empaquetado (GB) | 3,607 | 5,424 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (probado en un chip de una placa p300c y en TT-QuietBox 2). No se documenta soporte para GPU convencionales en esta distribucion.
- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en memoria del acelerador Tensix. Los tamanos empaquetados son 3,607 GB (BFP4) y 5,424 GB (BFP8), y el repositorio completo ocupa 7,5 GB.
- GPU recomendadas: no disponible; la distribucion esta pensada para Tensix, no para CUDA.
- Compatibilidad con GPU de consumo: no disponible para esta distribucion; para ejecutar el modelo base en GPU habria que desmpaquetar a bf16 y usar el checkpoint resultante con transformers.
- Opciones de despliegue: tensix-runner (version e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0. Para otros entornos, desmpaquetado a bf16 con tensix_bfp.packed de tensix-bfp-gptq y carga con transformers.
- Latencia y throughput: primer token en 70,2 ms (BFP4) y 71,1 ms (BFP8) con prompt de 512 tokens; decode de 40,2 y 39,1 tok/s respectivamente en batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-Base-Tensix-BFP4 (esta ficha) | ~4B (no verificado) | hasta 32k | BFP4 empaquetado Tensix | Apache 2.0 | Tenstorrent Blackhole |
| Qwen3-4B-Base-Tensix-BFP8 (misma familia) | ~4B (no verificado) | hasta 32k | BFP8 empaquetado Tensix | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3-4B-Base (original) | ~4B (no verificado) | hasta 32k | bf16 safetensors | Apache 2.0 | GPU/CPU genericos |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | ~4B | hasta 32k | GGUF, AWQ, GPTQ | Apache 2.0 | GPU/CPU genericos |

No se dispone de datos de rendimiento comparables de otras cuantizaciones en la informacion proporcionada; la unica comparacion cuantitativa disponible es la divergencia KL entre las variantes BFP4 y BFP8 de este mismo repositorio.

## Limitaciones y advertencias

- Es un modelo base: no esta alineado para seguir instrucciones, no tiene modo conversacional ni rechazo de peticiones daninas. No debe desplegarse directamente como asistente sin fine-tuning.
- La divergencia KL de BFP4 (0,04765) es sustancialmente mayor que la de BFP8 (0,00126); para tareas sensibles a la precision conviene validar BFP4 antes de adoptarlo.
- La evaluacion de fidelidad se limita a 8.184 posiciones de ingles y coreano; no hay garantia medida para otros idiomas.
- Riesgo de alucinacion propio de un modelo de 4B sin alineamiento; no se han publicado evaluaciones de veracidad.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; el modelo base hereda los sesgos del corpus de preentrenamiento.
- Dependencia de hardware y software muy especificos: requiere tensix-runner e4361257 o posterior y TT-NN 0.83.0; no funciona en GPU CUDA sin desmpaquetar.
- La model card indica que el recuento de parametros no esta verificado; no deben inferirse tamanos de VRAM a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en el fichero NOTICE, segun indica el autor.
- El repositorio se ha reorganizado varias veces (eliminacion de las carpetas bfp4/ y bfp8/ sin empaquetar el 2026-12-12); conviene fijar una revision concreta para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- README upstream de Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base/blob/906bfd4b4dc7f14ee4320094d8b41684abff8539/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Revision de tensix-runner usada en las mediciones: https://github.com/XylolabsInc/tensix-runner/tree/580d2730a6b212a8a3a657db86a418c176660030
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
