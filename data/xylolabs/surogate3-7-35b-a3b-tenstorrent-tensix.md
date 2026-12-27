# Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix

## Resumen

Surogate3.7-35B-A3B-Tenstorrent-Tensix es una version cuantizada del modelo surogate/Surogate3.7-35B-A3B, distribuida por Xylolabs y empaquetada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un Mixture of Experts de 35.000 millones de parametros totales con 3.000 millones activos por token (según la nomenclatura 35B-A3B del identificador). Xylolabs aplica cuantizacion de bloque en coma flotante (block floating point) con formato `bfloat4_b` para MLP y expertos enrutados, `bfloat8_b` para atencion y `bf16` para norms y embeddings.

El problema que resuelve es la ejecucion de un modelo MoE de ese tamano sobre NPUs Tenstorrent, una alternativa hardware a GPUs que no usa CUDA ni formatos GGUF estandar. El paquete ocupa 21,655 GB en `bfp4-packed/` y se carga a traves de `tensix-runner` con kernels especificos (`tensix-kernels`) sobre TT-NN 0.83.0. La cuantizacion muestra una divergencia media KL de 0,04871 frente al modelo en BF16 y una coincidencia Top-1 del 90,69 %.

Es relevante ahora porque permite desplegar un MoE de 35B en hardware de bajo consumo: segun las cifras del autor, una unica placa Blackhole p300c a 60,6 W sostenidos alcanza 79,82 tok/s en decodificacion (batch 1, decodificacion trazada, MTP desactivado) y 1.931,56 tok/s en prefill pp512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (segun nomenclatura del modelo base; detalle no disponible) |
| Parametros totales | 35B (segun identificador; no disponible desglose oficial) |
| Parametros activos | 3B (segun identificador; no disponible desglose oficial) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: MLP y expertos enrutados en `bfloat4_b`, atencion en `bfloat8_b`, norms y embeddings en `bf16`; empaquetado en tiles Tensix (`bfp4-packed/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/`; conversion a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es `surogate/Surogate3.7-35B-A3B`, un Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Los detalles de arquitectura del backbone (numero de capas, dimension de atencion, tipo de atencion, numero de expertos por capa, mecanismo de enrutamiento) no estan disponibles en la informacion proporcionada.

La version de Xylolabs no entrena el modelo: aplica cuantizacion block-floating-point de 4 bits (`bfloat4_b`) sobre MLP y expertos enrutados, 8 bits (`bfloat8_b`) sobre las matrices de atencion y mantiene `bf16` en norms y embeddings, empaquetando los tensores como tiles Tensix. La fidelidad frente a BF16 se mide en KL media 0,04871 y 90,69 % de coincidencia Top-1. La ejecucion usada por el autor es decodificacion trazada (traced) sin MTP y verifica coincidencia trazada frente a eager en 32 de 32 salidas sobre silicio Blackhole; la referencia en float32 de CPU (35B) no cabe en el limite de host de 200 GB. Los datos de entrenamiento del modelo base (tokens, composicion del corpus, uso de RLHF o DPO) no estan disponibles.

## Capacidades

- Generacion de texto en punto unico, con pipeline `text-generation`.
- Razonamiento y estimacion de codigo, matematicas, generacion de codigo y tareas multilingues: capacidades esperadas por la categoria del modelo base, pero no documentadas en la informacion proporcionada.
- Soporte de tool calling y function calling: no existe informacion que lo confirme, como tampoco la model card del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Razonamiento con modo extendido (etiquetas think): no documentado.
- La orquestacion apunta a despliegue en NPU Tensix, no a GPU.
- Capacidad especial documentada: ejecucion con decodificacion trazada sobre Blackhole y Wormhole, batch 1, sin MTP, con coincidencia verificada trazada contra eager (32/32).

## Casos de uso

- Inferencia en NPU Tenstorrent: cargar el paquete `bfp4-packed/` con `tensix-runner run <dir> "<prompt>" --kernels <dir>` y usar Blackhole p300c como alternativa a GPU para generacion de texto en produccion, con 67,18 tok/s en tg128 a 60,6 W con una placa.
- Despliegue multichip para servicio a usuario: escalar de 1 a 4 placas Blackhole eleva la decodificacion a 107,43 tok/s sostenidos; util para un endpoint interactivo de chat con latencia baja por decodificacion y prefill pp512 de 1.931,56 tot/s por placa.
- Evaluacion de cuantizacion 4 bits: el paquete sirve para medir la perdida que impone `bfloat4_b` frente a BF16 (KL 0,04871, Top-1 90,69 %) antes de fijar un umbral de calidad en un despliegue propio.
- Prototipado de agentes coding en local: el flujo documentado para agentes permite que un asistente de codigo descargue el tarball y arranque el servidor con una consola, sin necesidad de GPU CUDA.
- Recuperacion de pesos BF16 para experimentos: `python -m tensix_bfp.packed unpack` descomprime el paquete a `bfp4-bf16` para compare con vuestra referencia o para entrenar adaptadores sobre la distribucion cuantizada.
- Integracion en pipelines de evaluacion de hardware: los datos de `BENCHMARKS.md` (1, 2 y 4 placas; prefill pp512, decodificacion tg128 y d4096, consumo y J/tok) se usan para presupuestar densidad de rack y consumo energetico antes de dimensionar un despliegue.
- Reproduccion de cargas en servidor domestico o de laboratorio: la placa Blackhole de 180 W con 60,6 W sostenidos permite ejecutar un MoE de 35B en espacios con limite de potencia, algo que un modelo de ese tamaño en BF16 no permite en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos que si publica el autor son de fidelidad de cuantizacion y de throughput en Blackhole.

Fidelidad frente a BF16:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | MLP y expertos `bfloat4_b`; atencion `bfloat8_b`; norms y embeddings `bf16` | 21,655 | 0,04871 | 90,69 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, Blackhole p300c con limite de placa de 180 W, batch 1, decodificacion trazada, MTP desactivado, TT-NN 0.83.0):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.931,56 | 67,18 | 66,80 | 79,82 | 60,6 | 0,759 |
| 2 | 2.460,84 | 86,60 | 85,11 | 95,89 | 102,9 | 1,073 |
| 4 | 2.847,54 | 95,21 | 93,24 | 107,43 | 187,1 | 1,742 |

## Requisitos de hardware

- VRAM/VRAM equivalente: el paquete `bfp4-packed/` pesa 21,655 GB; el repositorio completo ocupa 21,6 GB. La referencia en float32 del modelo de 35B no cabe en un host de 200 GB, luego no es viable una comparacion completa en CPU.
- GPU: el modelo no esta preparado para GPU; el despliegue documentado es sobre NPU Tenstorrent Tensix, en concreto Wormhole y Blackhole (placa p300c con limite de 180 W).
- Escalado: 1 placa alcanza 67,18 tok/s en tg128 y 1.931,56 tok/s en pp512; 2 placas, 86,60 y 2.460,84; 4 placas, 95,21 y 2.847,54, con una frecuencia sostenida de 79,82, 95,89 y 107,43 tok/s respectivamente.
- Consumo: 60,6 W con una placa, 102,9 W con dos y 187,1 W con cuatro; la eficiencia energetica empeora de 0,759 a 1,073 y 1,742 J/tok al no ser lineal el reparto entre placas.
- Despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con `tensix-kernels`; opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas segun la documentacion disponible.
- Latencia aproximada: con una placa, tg128 de 67,18 tok/s implica un orden de 15 ms por token en batch 1; no hay datos de latencia por peticion ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Surogate3.7-35B-A3B-Tenstorrent-Tensix | 35B | 3B | No disponible | 67,18 tok/s (Blackhole 1 placa, tg128) | Apache 2.0 |
| Surogate3.7-35B-A3B (modelo base) | 35B | 3B | No disponible | No disponible | Apache 2.0 |
| Otros MoE de 35B en 4 bits (p. ej. familia Mixtral o Qwen MoE) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada, por lo que no se puede hacer una comparativa cuantitativa frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce perdida: KL media 0,04871 y 90,69 % de Top-1 frente a BF16; se ha validado la coincidencia trazada frente a eager en silicio, pero no hay comparacion frente a BF16 en GPU ni frente al original sin cuantizar en tareas de razonamiento.
- Etiquetas `think` del modelo base: se han observado en otros modelos de la familia; en este modelo no hay informacion que confirme ni descarte modo de razonamiento.
- No hay informacion sobre sesgos, riesgo de alucinacion ni seguridad del modelo base, por lo que se recomienda no desplegarlo en dominios sensibles sin evaluacion adicional.
- Idiomas soportados: no disponibles; no se puede asumir un comportamiento multilingue sin validacion.
- Longitud de contexto: no disponible; su ausencia impide planificar casos de uso con ventanas largas.
- Restricciones de hardware: no funciona en GPU; requiere placas Tenstorrent Wormhole o Blackhole y la cadena `tensix-runner` + `tensix-kernels` sobre TT-NN 0.83.0. No se conoce que version de TT-NN soporten distribuciones anteriores o posteriores.
- Rendimiento medido con batch 1 y decodificacion trazada, sin MTP; cualquier uso concurrente implica inferir sin datos.
- Este proyecto no esta afiliado, respaldado ni patrocinado por Tenstorrent; Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0: permite uso comercial, pero la documentacion es la del modelo base y las modificaciones solo se notifican en `NOTICE`; conviene revisarlo antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/surogate3.7-35b-a3b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
