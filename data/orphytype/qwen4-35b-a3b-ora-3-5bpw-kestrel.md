# orphytype/Qwen4-35B-A3B-Ora-3.5bpw-kestrel

## Resumen

Qwen4-35B-A3B-Ora-3.5bpw-kestrel es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B en su variante Ora, empaquetado por el usuario orphytype para el motor de inferencia kestrel. No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada de la cuantizacion original de Ora Computing (oracomputing/Qwen4-35B-A3B-Ora-GGUF), pensada especificamente para ejecutarse sobre GPUs Intel Arc con la pila Level Zero / Xe2 y con soporte de instrucciones AVX2 en CPU.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), con capacidades multimodales de imagen a texto y una cabeza de decodificacion especulativa MTP (multi-token prediction) embebida. El repositorio incluye todos los ficheros necesarios para inferencia de texto, vision y decodificacion especulativa en un unico paquete autocontenido de 31,5 GB.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo MoE multimodal de 35B con contexto de hasta 196.608 tokens en una GPU de consumo Intel Arc B580 con solo 12 GB de VRAM, gracias a una combinacion de cuantizacion agresiva (3,5 bits por peso en los expertos), reparto de expertos entre VRAM y RAM del sistema, y decodificacion especulativa MTP. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabeza MTP de decodificacion especulativa |
| Parametros totales | 35B (aprox.) |
| Parametros activos | 3B (aprox., sufijo A3B) |
| Longitud de contexto | 196.608 tokens (segun la configuracion de benchmark del autor) |
| Tipos de cuantizacion | 3,5 bpw: IQ3_S / IQ3_XXS para expertos, Q4_0_XE2 para capas sub-3-bit, Q8_0_XE2 para proyecciones densas, IQ4_NL para tabla PLE/n-gram, BF16 para el encoder de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | kestrel v5 (pack propietario) + GGUF (shard IQ4_NL y mmproj BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con activacion dispersa: de los 35B parametros totales solo se activan aproximadamente 3B por token, lo que reduce el coste computacional por token a costa de requerir el conjunto completo de pesos en memoria. La variante Ora anade una cabeza MTP (blk.40) que permite decodificacion especulativa multi-token, acelerando la generacion. El pipeline es image-text-to-text, con un encoder de vision BF16 de 768x768 integrado en el fichero mmproj.

El paquete kestrel reorganiza los pesos en un formato compacto alineado a 4K: expertos en IQ3_S/IQ3_XXS, capas por debajo de 3 bits en Q4_0_XE2, proyecciones densas en Q8_0_XE2 y una tabla PLE/n-gram en IQ4_NL distribuida en un shard GGUF separado de 10,73 GiB. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF/DPO, ya que la model card solo documenta el empaquetado y la cuantizacion. La retencion de precision declarada por el autor es del 99,7% respecto al modelo sin cuantizar.

## Capacidades

- Generacion de texto y razonamiento general en un modelo MoE de 35B con 3B activos.
- Comprension de imagenes y tareas image-text-to-text mediante el encoder de vision BF16 incluido.
- Decodificacion especulativa MTP embebida para acelerar la generacion (flag `--mtp` en el servidor kestrel).
- Servidor compatible con la API de OpenAI (endpoint `serve` de kestrel), lo que facilita la integracion con clientes existentes.
- Soporte de contexto largo de hasta 196.608 tokens con la configuracion SealKV-K4V4.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU Intel Arc de consumo: el paquete esta disenado para ejecutarse en una Arc B580 de 12 GB VRAM con expertos repartidos entre VRAM y RAM, permitiendo desplegar un MoE de 35B en hardware de gama media.
- Procesamiento de documentos largos con vision: con 196.608 tokens de contexto y encoder de imagen, se puede usar para analizar informes extensos con figuras, tablas o capturas, manteniendo multiples documentos en la ventana.
- Servicio compatible con OpenAI para herramientas internas: el comando `serve` expone una API compatible, de modo que aplicaciones existentes pueden apuntar al endpoint local sin cambios de codigo.
- Generacion acelerada por MTP en produccion: la cabeza de decodificacion especulativa permite alcanzar 67-73 tok/s en estado estacionario, adecuado para asistentes interactivos donde la latencia importa.
- Prototipado de pipelines multimodales en equipos sin GPUs NVIDIA: al soportar Level Zero / Xe2, permite a desarrolladores con hardware Intel probar flujos image-text-to-text sin depender de CUDA.
- Evaluacion de cuantizacion agresiva: util para investigadores que quieran medir la perdida de calidad de una cuantizacion a 3,5 bpw frente al modelo original, con una retencion declarada del 99,7%.

## Benchmarks y rendimiento

| Metrica | Valor | Hardware / configuracion |
|---|---|---|
| Retencion de precision vs. modelo sin cuantizar | 99,7% | Segun el autor |
| Prefill (16.384 tokens) | 1162,6 tok/s (14,09 s) | Intel Arc B580 12 GB + Ryzen 5 5600 + 32 GB DDR4-3200 |
| Decode (512 tokens, MTP) | 45,2 tok/s medio en frio; 67-73 tok/s en estado estacionario | Misma configuracion, AL=3,63-3,94 |
| Contexto configurado en benchmark | 196.608 tokens (SealKV-K4V4, 16K+512) | Misma configuracion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB en GPU Intel Arc B580 con expertos repartidos entre VRAM y RAM del sistema (3570 expertos L1 + 6670 L2 residentes).
- RAM del sistema: 32 GB DDR4-3200 en la configuracion de referencia; el shard IQ4_NL de 10,73 GiB y parte de los expertos residen en RAM.
- GPU recomendadas: Intel Arc B580 (12 GB) es la plataforma de referencia; el motor kestrel apunta a Level Zero / Xe2 y ACM, por lo que otras Arc de la generacion Xe2 son candidatas. No se documenta soporte para NVIDIA CUDA ni AMD ROCm.
- Cabe en GPU de consumo: si, en Intel Arc B580 de 12 GB con el reparto VRAM+RAM descrito.
- Opciones de despliegue: motor kestrel (comandos `pull` y `serve`), con API compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el formato kestrel v5 es propietario.
- Latencia y throughput: prefill de 1162,6 tok/s a 16.384 tokens y decode de 45,2 tok/s en frio / 67-73 tok/s en estado estacionario con MTP en la configuracion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ora-3.5bpw-kestrel | 35B | 3B | 196.608 | Apache 2.0 | kestrel v5 + GGUF, motor kestrel |
| oracomputing/Qwen4-35B-A3B-Ora-GGUF (modelo base) | 35B | 3B | no disponible | Apache 2.0 | GGUF |
| Alternativas MoE de ~30-35B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- El paquete esta atado al motor kestrel y a su formato v5; no es directamente consumible por llama.cpp, vLLM u Ollama sin conversion.
- El soporte esta orientado a GPUs Intel Arc con Level Zero / Xe2; en hardware NVIDIA o AMD no hay garantia de funcionamiento.
- La cuantizacion a 3,5 bpw implica una perdida de calidad declarada del 0,3% en benchmarks, pero no se detalla que benchmarks ni como se midio.
- El contexto de 196.608 tokens se logra con la configuracion SealKV-K4V4; no se documenta el comportamiento con otras configuraciones de KV cache.
- El rendimiento de decode depende de que los expertos esten calientes en cache L1; en frio cae a 45,2 tok/s.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor del empaquetado no ofrece garantias sobre el modelo subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orphytype/Qwen4-35B-A3B-Ora-3.5bpw-kestrel
- Modelo base (GGUF): https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF
- Motor kestrel: https://github.com/orphytype/kestrel
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
