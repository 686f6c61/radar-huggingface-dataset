# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Tenstorrent-Tensix es una distribucion cuantizada del modelo multimodal Qwen3.5-4B de Alibaba Qwen Team, adaptada por Xylolabs para ejecutarse en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base resuelve tareas de generacion de texto, razonamiento y vision-lenguaje; esta version traslada esos pesos a formatos de bloque flotante (block floating point) propios del hardware Tensix, de modo que la inferencia se ejecuta directamente sobre la NPU en lugar de una GPU convencional.

La relevancia de esta ficha es practica: demuestra que un modelo de 4.000 millones de parametros con torre de vision puede desplegarse en aceleradores de Tenstorrent con perdida de calidad controlada. El autor reporta una divergencia KL media frente a BF16 de 0,04447 para el formato BFP4 y de 0,00084 para BFP8, medidas sobre 16.312 posiciones de texto en ingles y coreano.

El repositorio ocupa 9,3 GB e incluye dos carpetas empaquetadas: `bfp4-packed/` (5,474 GB) y `bfp8-packed/` (7,258 GB). Los pesos se almacenan como tiles Tensix y requieren la herramienta tensix-runner (commit e4361257 o posterior) para cargarse. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con atencion, capas DeltaNet y MLP; pesos empaquetados como tiles Tensix |
| Parametros totales | 4B (heredados de Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors en el repo; conversion a bf16 via tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal con torre de vision, disenado por Qwen Team para tareas de agente nativo multimodal (la cita del autor lo titula "Towards Native Multimodal Agents"). La variante de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento de tipo GPTQ con block floating point sobre las capas de atencion, DeltaNet y MLP, manteniendo el resto en bf16 o float32. El resultado se reorganiza en el formato de tiles que consumen las NPU Tensix a traves de TT-NN y tt-metal.

La innovacion tecnica principal es el empaquetado nativo para Tensix: los pesos no se sirven como tensores convencionales, sino como bytes de tile TT-NN que tensix-runner carga directamente. El autor verifica la fidelidad en dispositivo comparando 32 tokens generados con decodificacion greedy frente a transformers sobre los mismos pesos, y comprobando que las capas 0, 16 y 31 alcanzan un PCC de al menos 0,99998. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.5-4B.
- Procesamiento image-text-to-text segun el pipeline declarado, aunque la torre de vision aun no se ejecuta en la NPU (solo se admiten prompts de texto en dispositivo).
- Capacidades multilingues del modelo base (no detalladas en la informacion disponible; la evaluacion de cuantizacion cubre ingles y coreano).
- Inferencia en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Conversion a bf16 para su uso con transformers mediante `tensix_bfp.packed`.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un modelo de 4B con calidad cercana a BF16 sobre una NPU Blackhole (TT-QuietBox 2) usando la carpeta `bfp8-packed/`, adecuado para entornos que ya disponen de aceleradores Tensix y quieren evitar GPU.
- Inferencia de bajo consumo: el formato BFP8 reporta 51,6 W de potencia en decodificacion sobre una chip Blackhole, lo que lo hace apto para nodos con restricciones energeticas.
- Servicio de chat de texto en produccion: con 4.393 tok/s de prefill (pp512) y 30,6 tok/s de decodificacion (tg128) en Blackhole, sirve para asistentes conversacionales de baja concurrencia.
- Evaluacion de cuantizacion: comparar BFP4 frente a BFP8 usando la metrica KL publicada (0,04447 frente a 0,00084) para decidir el equilibrio entre tamano (5,474 frente a 7,258 GB) y fidelidad.
- Investigacion en hardware abierto: usar el modelo como banco de pruebas para pipelines TT-NN, tt-metal y tt-forge en tareas de vision-lenguaje una vez habilitada la torre de vision.
- Prototipado offline: descomprimir a bf16 con tensix-bfp-gptq y ejecutar con transformers en una estacion de trabajo para validar prompts antes de desplegar en la NPU.
- Contextos largos en dispositivo: la decodificacion a profundidad 4096 mantiene 29,0 tok/s, lo que permite conversaciones multi-turno extensas dentro de la NPU.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), una chip p300c, batch 1, decodificacion trazada sin MTP, relojes de fabrica, media de 3 ejecuciones:

| Metrica | BFP8 (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 4.393 |
| Primer token, prompt de 512 tokens (ms) | 116,5 |
| Decodificacion tg128 (tok/s) | 30,6 |
| Decodificacion a profundidad 4096 (tok/s) | 29,0 |
| Potencia en decodificacion (W) | 51,6 |

Calidad de cuantizacion (KL media frente a BF16 sobre 16.312 posiciones de WikiText-2 y Wikipedia en coreano):

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 | 5,474 | 0,04447 |
| BFP8 | 7,258 | 0,00084 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU Tenstorrent Wormhole o Blackhole; los benchmarks publicados corresponden a una chip Blackhole de una placa p300c (TT-QuietBox 2).
- Almacenamiento: 5,474 GB para `bfp4-packed/` y 7,258 GB para `bfp8-packed/`; el repo completo ocupa 9,3 GB.
- Software: tensix-runner e4361257 o posterior, sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- No se documenta ejecucion en GPU consumer (RTX 4090, etc.); para GPU habria que descomprimir a bf16 y usar transformers, sin cifras de VRAM publicadas.
- Opciones de despliegue: tensix-runner en NPU; transformers tras conversion a bf16 con tensix-bfp-gptq. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Potencia en decodificacion: 51,6 W en Blackhole (formato BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tenstorrent-Tensix (este) | 4B | no disponible | Tiles Tensix (BFP4/BFP8) para NPU Tenstorrent | Apache 2.0 | Hugging Face, 111 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | safetensors bf16, GPU/CPU | Apache 2.0 | Hugging Face |
| Alternativas cuantizadas para GPU (GPTQ/AWQ de 4B) | 4B | no disponible | safetensors INT4, GPU | segun base | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar directamente con otras alternativas; la comparativa se limita a formato, hardware y licencia.

## Limitaciones y advertencias

- La torre de vision no se ejecuta en la NPU: solo se admiten prompts de texto en dispositivo, pese al pipeline image-text-to-text declarado.
- Requiere hardware Tenstorrent especifico y la version minima de tensix-runner; no es un checkpoint plug-and-play para GPU.
- Perdida de calidad en BFP4 (KL 0,04447) notablemente mayor que en BFP8 (KL 0,00084); el limite declarado es 1,5 veces la referencia Q4_K_M, por lo que BFP4 puede degradar tareas sensibles.
- Los pesos empaquetados no son legibles directamente por transformers sin descomprimir a bf16.
- Riesgo de alusionacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados no declarados; la evaluacion de cuantizacion solo cubre ingles y coreano.
- Uso comercial permitido por Apache 2.0, con cambios listados en `NOTICE`; conviene revisar dicho aviso.
- Sin resultados publicados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
