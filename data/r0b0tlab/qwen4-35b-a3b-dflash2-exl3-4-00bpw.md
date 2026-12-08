# r0b0tlab/Qwen4-35B-A3B-DFlash2-EXL3-4.00bpw

## Resumen

Este repositorio contiene una cuantizacion EXL3 a 4,00 bits por peso (bpw) del modelo borrador DFlash2 de RadixArk, pensada para decodificacion especulativa del modelo objetivo Qwen4-35B-A3B dentro del motor REXL3. No se trata de un modelo generativo autonomo: es un drafter, un modelo auxiliar pequeno que propone tokens candidatos que el modelo grande verifica despues, acelerando la inferencia sin alterar la salida final. El autor de la cuantizacion es el usuario r0b0tlab, que actua con permiso explicito de RadixArk y parte de su repositorio como modelo base.

El interes practico de esta ficha es limitado pero concreto: permite ejecutar el par drafter-objetivo en hardware modesto manteniendo la equivalencia token a token con la inferencia sin drafter. Segun la model card, servido en REXL3 junto al pack de 5,89 bpw de Qwen4-35B-A3B en una sola GB10, la salida con el drafter coincide exactamente con la salida sin el, en todas las secuencias probadas.

Conviene subrayar una discrepancia importante: el nombre del repo sugiere 35B y arquitectura MoE con 3B activos, pero el recuento real de parametros en safetensors es de 202.682.112 (unos 203 millones). El repositorio ocupa 0,4 GB, coherente con un drafter pequeno y no con un modelo de 35B. Los datos de arquitectura del modelo objetivo no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (drafter para decodificacion especulativa); detalles internos no disponibles |
| Parametros totales | 202.682.112 (segun safetensors; el nombre del repo indica 35B-A3B, discrepancia no aclarada) |
| Parametros activos | no disponible (el nombre sugiere MoE 35B-A3B, no confirmado para este pack) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4,00 bpw, codebook `mul1`, sin calibracion (metrica de entrada identidad); normas en BF16; kernels de convolucion y tensores del selector de candidatos en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El pack cuantiza 36 capas lineales (fc, q/k/v/o y gate/up/down de 5 capas) a 4,0 bpw usando el codebook `mul1` de EXL3, sin calibracion: la metrica de entrada es la identidad. Las normas se conservan en BF16 y los kernels de convolucion y los tensores del selector de candidatos se almacenan en F16. Los codebooks se renombran con sufijo `.weight`. El modelo no incluye embeddings ni cabeza de salida: ambos se toman del modelo objetivo, lo que explica en parte su tamano reducido.

No hay informacion sobre el entrenamiento del drafter original (numero de tokens, composicion del dataset, si hubo RLHF o DPO). La model card solo documenta el proceso de cuantizacion y sus comprobaciones. La innovacion tecnica relevante es el propio esquema de decodificacion especulativa: el drafter propone bloques de 8 tokens candidatos y el modelo objetivo los verifica en un solo paso.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos para que Qwen4-35B-A3B los verifique, con bloques de 8.
- Longitud media aceptada de 3,79 tokens por paso de verificacion en el pack cuantizado, frente a 3,81 del drafter BF16 original (24 prompts, 5.364 tokens de continuacion, greedy).
- Coincidencia del candidato top-1 con el BF16 en el 95,3% de las posiciones.
- Equivalencia de salida: servido en REXL3 con el pack de 5,89 bpw de Qwen4-35B-A3B en una GB10, la salida con drafter es identica token a token a la salida sin drafter en todas las secuencias probadas.
- No genera texto de forma autonoma, no soporta tool calling propio, ni agentes, ni vision, ni audio: su unica funcion es acelerar al modelo objetivo.
- Capacidades multilingues: heredadas del modelo objetivo, no documentadas para el drafter.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el par drafter-objetivo en REXL3 para reducir el numero de pasos de decodificacion del modelo grande, manteniendo la salida identica token a token, lo que permite adoptarlo sin revalidar respuestas.
- Despliegue en hardware de gama unica: el pack esta verificado en una GB10 junto al objetivo a 5,89 bpw, un escenario de un solo acelerador donde el ahorro de VRAM del drafter importa.
- Servicio de chat interactivo: al reducir la latencia por token del objetivo, mejora la experiencia en conversaciones multi-turno sin cambiar el contenido generado.
- Generacion de codigo en pipelines: la salida determinista respecto al objetivo permite integrar el drafter en flujos de CI/CD donde la reproducibilidad de la salida es requisito.
- Evaluacion comparativa de tecnicas de cuantizacion: el `quantization_report.json` con el error relativo por tensor frente al BF16 sirve como referencia para estudiar el impacto de EXL3 a 4 bpw en drafters.
- Reproduccion de resultados: los checks documentados (24 prompts, 5.364 tokens, bloque 8, greedy) permiten replicar la validacion en otros entornos y comparar motores de serving.
- Investigacion sobre decodificacion especulativa: punto de partida para medir tasas de aceptacion con distintos objetivos y configuraciones de bloque.

## Benchmarks y rendimiento

| Metrica | Este pack (EXL3 4,00 bpw) | Drafter BF16 |
|---|---|---|
| Longitud media aceptada (tokens por paso de verificacion) | 3,79 | 3,81 |
| Coincidencia top-1 con BF16 | 95,3% de posiciones | referencia |
| Equivalencia de salida con objetivo | identica token a token | identica token a token |

Condiciones: 24 prompts, 5.364 tokens de continuacion, bloque 8, decodificacion greedy, comparacion offline contra el drafter BF16 sobre los mismos estados del objetivo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que es esperable al no ser un modelo generativo autonomo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,4 GB; el pack en si requiere muy poca memoria adicional sobre el modelo objetivo, aunque la cifra exacta en ejecucion no esta disponible.
- Verificado en una GB10 (NVIDIA) sirviendo simultaneamente el objetivo Qwen4-35B-A3B a 5,89 bpw y este drafter.
- Al ser un drafter de ~203M de parametros, cabe holgadamente en cualquier GPU consumer; la restriccion real la impone el modelo objetivo.
- Motor de despliegue: REXL3, el unico soportado segun la model card (formato EXL3). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma absoluta; el beneficio se mide en tokens aceptados por paso (3,79), no en cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| r0b0tlab/Qwen4-35B-A3B-DFlash2-EXL3-4.00bpw | ~203M (segun safetensors) | no disponible | safetensors EXL3 | Apache-2.0 | Drafter cuantizado a 4,00 bpw |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | BF16 | Apache-2.0 (heredada) | Drafter original sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B (A3B segun nombre) | no disponible | no disponible | no disponible | Modelo objetivo, no un drafter |

No se dispone de datos publicos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: sin el modelo objetivo Qwen4-35B-A3B no produce salida util.
- Solo funciona en REXL3; no hay soporte documentado para otros motores de inferencia.
- La cuantizacion es sin calibracion (metrica de entrada identidad), lo que puede aumentar el error en algunas capas; el `quantization_report.json` recoge el error relativo por tensor.
- Ligera perdida de aceptacion frente al BF16: 3,79 frente a 3,81 tokens por paso, con un 4,7% de posiciones donde el top-1 difiere.
- Discrepancia entre el nombre (35B-A3B) y el recuento real de parametros (~203M); conviene verificar el contenido antes de integrarlo.
- No hay informacion sobre sesgos, riesgo de alucinacion o cobertura idiomatica del drafter; estos dependen del modelo objetivo.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el aviso de atribucion a RadixArk por el modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/r0b0tlab/Qwen4-35B-A3B-DFlash2-EXL3-4.00bpw
- Modelo base (drafter): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base cuantizada: `cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7`
- Informe de cuantizacion: `quantization_report.json` (incluido en el repositorio)
- Otros enlaces (papers, blogs, demos): no disponibles
