# RheinIndustries/Qwen4-35B-A3B-DFlash2-EuroPolyglot

## Resumen

Qwen4-35B-A3B-DFlash2-EuroPolyglot es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por RheinIndustries y publicado bajo licencia Apache 2.0. No es un modelo generativo autonomo, sino un adaptador co-entrenado sobre el drafter DFlash2 de RadixArk, disenado para acelerar la inferencia del modelo objetivo Qwen/Qwen4-35B-A3B cuando este opera con el adaptador P2 (Qwen4-35B-A3B-EuroPolyglot-LoRA), orientado a correccion gramatical (GEC) y traduccion automatica en 12 idiomas europeos.

La relevancia del checkpoint radica en que el ajuste fino del modelo objetivo provoca una deriva en los estados ocultos que el drafter original extrae de cinco capas de atencion completa (19, 23, 27, 31 y 35), degradando la tasa de aceptacion de tokens propuestos. RheinIndustries reentrena el puente de caracteristicas del objetivo (fc, hidden_norm) y el CandidateSelector sobre 23.527 tokens alineados, lo que eleva el Recall@16 del selector del 6,25 % al 32,62 %.

El modelo se distribuye en formato safetensors (395.158.784 parametros, 0,8 GB) y esta pensado para servirse con SGLang. Su adopcion practica esta condicionada por bugs conocidos en la implementacion upstream de Qwen4 en SGLang, documentados por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer como draft model de decodificacion especulativa (DFlash2), con puente de caracteristicas del objetivo (fc, hidden_norm) y CandidateSelector |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (el drafter no es MoE; el modelo objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP8 recomendados; FP4 block-16 desaconsejado (1,90x mas lento que FP8 en RTX 5090) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sglang) |

## Arquitectura y entrenamiento

El checkpoint es un drafter de decodificacion especulativa basado en DFlash2 que consume estados ocultos de cinco capas de atencion completa del modelo objetivo Qwen4-35B-A3B. Sobre esa base, RheinIndustries ha co-adaptado el puente de caracteristicas del objetivo (fc y hidden_norm) y el CandidateSelector para alinearlos con la distribucion de estados ocultos que produce el adaptador P2 (Qwen4-35B-A3B-EuroPolyglot-LoRA). El entrenamiento se realizo sobre 23.527 tokens alineados procedentes de rollouts del adaptador P2, usando los datasets publicos EuroGEC-Real-12L (correccion gramatical en 12 idiomas) y EuroMT-Clean-12L (66 pares de traduccion), ambos bajo CC BY-SA 4.0. El coste declarado del ajuste es de 409,7 s en una unica RTX PRO 6000.

La innovacion tecnica principal es la co-adaptacion del drafter al modelo objetivo ajustado: tras el fine-tuning, los estados ocultos extraidos derivan a una cosine media de 0,7929 (91,74 % de acuerdo top-1 frente al modelo base congelado). El reentrenamiento reduce el MSE del puente de 0,1491 a 0,1092 (-26,7 %), eleva la cosine de 0,8522 a 0,8868 y baja la perdida de validacion del CandidateSelector de 6,2317 a 5,9961, multiplicando por 5,22 el Recall@16. El autor documenta ademas cuatro bugs apilados en sglang/srt/models/qwen4_exp.py que afectan a todos los drafters DFlash2 de Qwen4, incluido el manejo de las cuatro corrientes Hyper-Connections (mHC) que ensanchan las activaciones a [N, 8192].

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo objetivo Qwen4-35B-A3B verifica, acelerando la generacion sin alterar la distribucion de salida (verificacion lossless).
- Alineacion con tareas de correccion gramatical (GEC) en 12 idiomas europeos mediante el adaptador P2.
- Alineacion con traduccion automatica en 66 pares de idiomas (EuroMT-Clean-12L).
- Soporte multilingue para checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano.
- Integracion con SGLang como runtime de servicio (library_name: sglang).
- No es un modelo generativo autonomo: no responde prompts por si mismo ni soporta tool calling, agentes o vision de forma directa; hereda esas capacidades del modelo objetivo con el que se empareja.

## Casos de uso

- Servicio de traduccion automatica de baja latencia en 12 idiomas europeos: emparejado con Qwen4-35B-A3B y el adaptador P2, el drafter acelera la generacion de traducciones en 66 pares de idiomas manteniendo la calidad del modelo objetivo gracias a la verificacion lossless.
- Correccion gramatical y de estilo en produccion editorial: el drafter acelera la inferencia del adaptador P2 especializado en GEC sobre textos en checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano.
- Despliegue en una unica RTX 5090: el autor enmarca el checkpoint en un estudio de servicio rapido en RTX 5090; con BF16 o FP8 el drafter anade poca sobrecarga de memoria (0,8 GB de repo) y acelera el modelo objetivo en hardware consumer de gama alta.
- Atencion al cliente multilingue en la UE: combinado con el modelo objetivo, permite conversaciones multi-turno en los 12 idiomas soportados con menor latencia por token, lo que reduce coste por consulta en entornos de alto volumen.
- Pipelines de localizacion de software: traduccion y revision gramatical automatizada de cadenas de interfaz en varios idiomas europeos, con el drafter reduciendo el tiempo de generacion en cada lote.
- Evaluacion e investigacion en decodificacion especulativa: el checkpoint y el repositorio de benchmarks permiten reproducir el estudio de co-adaptacion de drafters y medir tasas de aceptacion sobre modelos objetivo ajustados.
- Servicio de inferencia con SGLang en infraestructura propia: util para equipos que ya sirven Qwen4-35B-A3B con SGLang y quieren anadir aceleracion especulativa sin cambiar de stack, una vez aplicados los parches documentados.

## Benchmarks y rendimiento

| Metrica de validacion (rollouts P2 en held-out) | DFlash2 congelado | DFlash2-EuroPolyglot | Cambio |
|---|---:|---:|---:|
| MSE del puente de caracteristicas del objetivo (menor es mejor) | 0,1491 | 0,1092 | -26,7 % |
| Cosine del puente de caracteristicas del objetivo (mayor es mejor) | 0,8522 | 0,8868 | +0,0346 |
| Perdida de validacion del CandidateSelector (menor es mejor) | 6,2317 | 5,9961 | -0,2356 |
| Recall@16 del CandidateSelector (mayor es mejor) | 6,25 % | 32,62 % | 5,22x |

Datos adicionales de latencia en RTX 5090 (sm_120a, micro-benchmarks cold-L2): desquantizacion FP4 block-16 en 961,5 µs, FP8 en 506,3 µs y BF16 en 340,0 µs. El autor reporta que la ruta nativa MTP3 NEXTN alcanza 303-309 tok/s con perdida nula en sus checkpoints -NVFP4. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en BF16 para el drafter (395 M parametros), mas la memoria del modelo objetivo Qwen4-35B-A3B, que domina el consumo total.
- GPU recomendadas: RTX PRO 6000 para el entrenamiento del adaptador; RTX 5090 (sm_120a) para el servicio; el autor no documenta requisitos para A100 o H100.
- Cabe en GPU consumer: si, en RTX 5090 y previsiblemente en cualquier GPU con suficiente VRAM para el modelo objetivo; el drafter en si ocupa menos de 1 GB.
- Opciones de despliegue: SGLang (runtime declarado), con la advertencia de que requiere parches sobre qwen4_exp.py; alternativa nativa MTP3 NEXTN en los checkpoints -NVFP4 del autor.
- Latencia y throughput: micro-benchmarks de desquantizacion en RTX 5090 de 340,0 µs (BF16), 506,3 µs (FP8) y 961,5 µs (FP4 block-16); throughput de referencia de 303-309 tok/s con MTP3 NEXTN. No se publica throughput del drafter DFlash2 en configuracion estable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-EuroPolyglot | 395 M | no disponible | Drafter especulativo co-adaptado a P2 | Apache 2.0 | Publicado (dic. 2026) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Drafter especulativo original para Qwen4-35B-A3B | no disponible | Publicado |
| Qwen/Qwen4-35B-A3B | 35B totales (A3B activos) | no disponible | Modelo objetivo MoE | no disponible | Publicado |
| RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA | adaptador LoRA | no disponible | Adaptador P2 de GEC y traduccion | Apache 2.0 | Publicado |

La comparativa se limita a los modelos del mismo ecosistema documentados por el autor; no se dispone de datos de otros drafters especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter emparejado con Qwen4-35B-A3B y, para obtener la alineacion declarada, con el adaptador P2; usarlo con otro objetivo invalida las metricas de co-adaptacion.
- Bugs conocidos en SGLang: cuatro fallos apilados en sglang/srt/models/qwen4_exp.py afectan a todos los drafters DFlash2 de Qwen4; el autor proporciona un parche (patches/sglang_qwen4_speed.patch) pero la correccion upstream no esta confirmada.
- Restriccion de configuracion: el ratio de compresion QSA exige --speculative-num-draft-tokens 4; con block_size=8 se lanza NotImplementedError.
- Precision: no cuantizar a FP4 block-16; en RTX 5090 es 1,90x mas lento que FP8 y 2,83x mas lento que BF16.
- Riesgo de alucinacion: inherente al modelo objetivo; el drafter no la corrige, solo acelera la generacion verificada.
- Sesgos: no documentados por el autor; los datasets de entrenamiento son europeos y multilingues, lo que puede limitar la cobertura fuera de esos 12 idiomas.
- Licencia: Apache 2.0 para el drafter, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que conviene revisar si se redistribuyen derivados del entrenamiento.
- Madurez: 94 descargas y 0 likes en el momento de la consulta; el checkpoint es reciente (diciembre de 2026) y su validacion independiente es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-DFlash2-EuroPolyglot
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Adaptador objetivo P2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Drafter original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
