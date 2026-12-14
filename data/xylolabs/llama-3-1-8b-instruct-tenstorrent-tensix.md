# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix es una distribucion cuantizada de meta-llama/Llama-3.1-8B-Instruct preparada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent (arquitectura Blackhole). No introduce cambios en los pesos logicos del modelo base: aplica cuantizacion en bloque de coma flotante (block floating point, BFP) y empaqueta los tensores en el formato de tiles nativo de TT-NN para que el modelo pueda cargarse directamente en hardware Tenstorrent.

El modelo base es un transformer decoder-only de 8.000 millones de parametros, con 128.000 tokens de contexto y ajuste por instrucciones, publicado por Meta bajo la Llama 3.1 Community License. Esta version ofrece dos variantes: BFP8 (atencion y MLP en bfloat8_b, resto en bf16) y BFP4 (MLP gate/up en bfloat4_b, atencion, MLP down y LM head en bfloat8_b, resto en bf16), con tamanos empaquetados de 9,535 GB y 7,163 GB respectivamente.

Su relevancia es acotada pero concreta: permite desplegar un modelo de 8B con contexto largo en aceleradores Tenstorrent sin pasar por GPU, con metricas de rendimiento publicadas sobre un chip Blackhole (hasta 4.710 tok/s de prefill y 33,7 tok/s de decodificacion en BFP4). La ficha se centra en las particularidades de esta distribucion cuantizada, no en las capacidades generales del modelo Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos empaquetados en tiles Tensix |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base Llama 3.1) |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b + bfloat8_b + bf16) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no safetensors estandar, aunque el tag del repo incluye safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: transformer decoder-only con atencion por grupos (GQA), RoPE y contexto de 128.000 tokens, entrenado por Meta con ajuste supervisado y preferencia (RLHF/DPO) sobre el modelo base. Los detalles de entrenamiento del modelo original no se reproducen en esta model card.

La innovacion de esta distribucion es el pipeline de cuantizacion de Xylolabs (tensix-bfp-gptq): convierte los pesos a block floating point con formatos bfloat8_b y bfloat4_b, los almacena como tiles nativos de TT-NN y los empaqueta para carga directa. La calidad se mide como divergencia KL media frente a BF16 sobre 16.056 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en plantilla de chat y en texto plano: 0,00085 para BFP8 y 0,02282 para BFP4, con un limite de 1,5 veces la referencia Q4_K_M. El autor reporta que 32 tokens greedy en dispositivo coinciden con transformers sobre los mismos pesos, y que las capas 0, 16 y 31 alcanzan PCC de al menos 0,99997.

## Capacidades

- Generacion de texto e instrucciones: hereda las capacidades del modelo Llama 3.1 8B Instruct (redaccion, resumen, extraccion de informacion).
- Razonamiento y matematicas de nivel medio, limitado por el tamano de 8B del modelo base.
- Generacion de codigo y soporte de tool calling / function calling, segun las capacidades del modelo base.
- Uso en agentes y razonamiento multi-paso, condicionado a la ventana de 128.000 tokens del modelo original.
- Capacidades multilingues en los ocho idiomas declarados (en, de, fr, it, pt, hi, es, th).
- Ejecucion en NPU Tenstorrent Tensix (Blackhole) mediante tensix-runner; no esta pensado para GPU convencional sin desempaquetar.
- Desempaquetado a bf16 para transformers mediante `tensix_bfp.packed` de tensix-bfp-gptq.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en placas Blackhole (por ejemplo TT-QuietBox 2) usando tensix-runner, sin GPU, con prefill de hasta 4.710 tok/s y decodificacion de 33,7 tok/s en BFP4.
- Servicio de chat con contexto largo: la ventana de 128.000 tokens del modelo base permite conversaciones multi-turno extensas o analisis de documentos largos en un solo prompt.
- Procesamiento por lotes en NPU: generacion de resumenes o clasificacion de texto en pipelines internos donde se prioriza eficiencia energetica (70,1 W en decodificacion BFP4) frente a latencia minima.
- Evaluacion de cuantizacion BFP: uso como referencia para medir el impacto de bfloat4_b y bfloat8_b en calidad (KL) y rendimiento antes de adoptar el formato en produccion.
- Desarrollo y validacion de kernels TT-NN: el modelo sirve como carga de trabajo realista para probar tt-metal, ttnn y tt-forge con un transformer de 8B.
- Prototipado de asistentes con tool calling: integracion en flujos de agentes sobre el modelo base, con la salvedad de que el soporte depende del runner y del formato empaquetado.
- Desempaquetado a bf16 para entornos mixtos: exportar el checkpoint a bf16 y ejecutarlo en transformers cuando se necesita compatibilidad con el ecosistema estandar.

## Benchmarks y rendimiento

Rendimiento en un chip Blackhole de una placa p300c, batch 1, decodificacion sin MTP, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con tensix-runner `70287df` sobre TT-NN 0.83.0:

| Variante | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP4 | 4.710 | 108,7 | 33,7 | 31,6 | 70,1 |
| Xylolabs BFP8 | 4.615 | 110,9 | 29,3 | 27,9 | 63,8 |

Calidad de cuantizacion (KL media frente a BF16, 16.056 posiciones):

| Variante | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| Xylolabs BFP4 | 7,163 | 0,02282 |
| Xylolabs BFP8 | 9,535 | 0,00085 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor remite a BENCHMARKS.md del repositorio para la comparativa completa.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitectura Blackhole (probado en un chip de una placa p300c / TT-QuietBox 2). No es un checkpoint para GPU.
- Memoria: los pesos empaquetados ocupan 7,163 GB (BFP4) y 9,535 GB (BFP8) en disco; el repo completo son 15,6 GB.
- GPU consumer: no aplica en el formato empaquetado; tras desempaquetar a bf16 el modelo base de 8B requiere aproximadamente 16 GB de VRAM en bf16, por lo que cabria en GPUs de 24 GB (RTX 3090/4090) o superiores con el ecosistema transformers.
- Software: tensix-runner `e4361257` o posterior, TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0); para desempaquetar, tensix-bfp-gptq (`tensix_bfp.packed`).
- Opciones de despliegue: tensix-runner (nativo); transformers tras conversion a bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: primer token en 108,7 ms (BFP4) y 110,9 ms (BFP8) con prompt de 512 tokens; decodificacion de 33,7 y 29,3 tok/s respectivamente, con caida moderada a profundidad 4096 (31,6 y 27,9 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Tenstorrent-Tensix (BFP4/BFP8) | 8B | 128.000 | Tiles Tensix para NPU Tenstorrent | Llama 3.1 Community | Hugging Face, 194 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | safetensors bf16, GPU/CPU | Llama 3.1 Community | Hugging Face, ampliamente adoptado |
| Cuantizaciones GGUF Q4_K_M de Llama 3.1 8B | 8B | 128.000 | GGUF, llama.cpp (CPU/GPU) | Llama 3.1 Community | Amplia disponibilidad en la comunidad |

La comparativa se limita al modelo base y a cuantizaciones estandar, ya que no se han identificado en la informacion disponible otras distribuciones de Llama 3.1 8B especificas para NPU Tensix.

## Limitaciones y advertencias

- Dependencia de hardware: los pesos empaquetados solo cargan en NPU Tenstorrent Tensix mediante tensix-runner; no son utilizables directamente en GPU ni en transformers sin desempaquetar a bf16.
- Perdida de calidad por cuantizacion: BFP4 presenta una KL media de 0,02282 frente a 0,00085 de BFP8; para tareas sensibles a la precision conviene BFP8 o bf16.
- Herencia del modelo base: sesgos, riesgo de alucinacion y limitaciones de razonamiento de Llama 3.1 8B Instruct, incluido el rendimiento inferior en idiomas distintos del ingles y en tareas de conocimiento especializado.
- Idiomas: solo se declaran ocho idiomas; el espanol esta incluido, pero la calidad no esta cuantificada en la model card.
- Licencia: Llama 3.1 Community License con Acceptable Use Policy; el uso comercial esta permitido con condiciones (atribucion "Built with Llama", restricciones de la politica de uso aceptable) y no es una licencia de codigo abierto plena.
- Madurez: repositorio joven (creado en noviembre de 2026, 194 descargas y 1 like), con cambios recientes de estructura (eliminacion de las carpetas `bfp4/` y `bfp8/` sin empaquetar el 2026-12-12); conviene fijar versiones del runner y del repositorio.
- Sin benchmarks de tareas publicados: el rendimiento en MMLU, HumanEval u otras pruebas no esta disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Version concreta del runner usada en las pruebas: https://github.com/XylolabsInc/tensix-runner/tree/70287df384a7751b91e23a0582afa75c1d3f8ce1
