# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, adaptada especificamente para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs, que publica los pesos en formato de tiles Tensix con cuantizacion de bloque en coma flotante (BFP8 y BFP4). Su proposito es permitir desplegar el conocido transformer de 7 mil millones de parametros en hardware NPU de Tenstorrent sin depender de GPUs convencionales.

El modelo hereda la arquitectura transformer decoder-only de Mistral-7B-Instruct-v0.3, con 7 mil millones de parametros y una ventana de contexto de 32 000 tokens segun la version v0.3 del modelo base. La aportacion de este repositorio no es el modelo en si, sino el formato de pesos empaquetado para TT-NN, que se carga mediante la herramienta tensix-runner y que puede descomprimirse a bf16 para su uso con Transformers.

La relevancia actual reside en la cuantizacion de bajo nivel para aceleradores especificos: la variante BFP8 ocupa 7,956 GB empaquetada y presenta una divergencia KL media de solo 0,00070 frente a BF16, lo que la hace practicamente indistinguible del modelo original en calidad de generacion. La variante BFP4 reduce el tamano a 4,466 GB con una KL de 0,03221, todavia dentro del limite de 1,5 veces la referencia Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3), pesos cuantizados en formato Tensix BFP |
| Parametros totales | 7 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 000 tokens (heredada del modelo base v0.3) |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP), BFP4 (bfloat4_b en atencion y MLP); resto en bf16 |
| Idiomas soportados | no disponible en la model card; el conjunto de calibracion KL incluye ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y tiles Tensix empaquetados (tensix_pack.json, quant4.json); descomprimible a bf16 |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer decoder-only con atencion de ventana deslizante (sliding window attention), activaciones SwiGLU, RMSNorm y embeddings rotatorios. La version v0.3 amplia el vocabulario y el contexto hasta 32 000 tokens respecto a v0.2. No se detalla en la informacion disponible el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO); esa informacion corresponde a la model card de Mistral AI.

La innovacion de este repositorio es el pipeline de cuantizacion de bloque en coma flotante (BFP) para tiles Tensix. Los pesos se almacenan como bytes de tile TT-NN y se cargan con tensix-runner. La cuantizacion se aplica a las capas de atencion y MLP, dejando el resto en bf16. La validacion de calidad se realiza mediante divergencia KL sobre 16 288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto conversacional en formato instruct, con plantilla de chat del modelo base.
- Razonamiento y respuesta a instrucciones multi-turno.
- Generacion de codigo y matematicas basicas (capacidades heredadas de Mistral-7B-Instruct).
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidades multilingues del modelo base (la calibracion de cuantizacion cubre ingles y coreano).
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante tensix-runner.
- Descompresion a bf16 para uso con Transformers en GPU convencional.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar el modelo en placas Wormhole o Blackhole usando tensix-runner, aprovechando la cuantizacion BFP8 para reducir el uso de memoria a 7,956 GB empaquetados y mantener una KL de 0,00070 frente a BF16.
- Servicio de chat de bajo consumo energetico: en una placa TT-QuietBox 2 el modelo decodifica a 30,9 tok/s con un consumo de 63,2 W, adecuado para entornos donde la eficiencia energetica prima sobre la latencia maxima.
- Prototipado de pipelines de IA en NPU: usar el modelo como banco de pruebas para validar flujos de cuantizacion BFP y despliegue en TT-Metal/TT-NN antes de escalar a modelos mayores.
- Generacion de codigo asistida en entornos con aceleradores Tenstorrent: integrar el modelo en herramientas de autocompletado o generacion de fragmentos, aprovechando el soporte de tool calling del modelo base.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 32 000 tokens, desplegadas sobre NPU para reducir coste energetico frente a GPU.
- Investigacion en cuantizacion: comparar BFP4 (4,466 GB, KL 0,03221) frente a BFP8 (7,956 GB, KL 0,00070) para estudiar el compromiso entre tamano y fidelidad en aceleradores especificos.
- Despliegue en GPU convencional tras descompresion: convertir los tiles a bf16 con tensix_bfp.packed y ejecutar el modelo con Transformers en hardware estandar.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de placa p300c, batch 1, decodificacion sin MTP, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0:

| Metrica | Xylolabs BFP8 (bfp8-packed) |
|---|---|
| Prefill pp512 (tok/s) | 4 714 |
| Primer token, prompt de 512 tokens (ms) | 108,6 |
| Decode tg128 (tok/s) | 30,9 |
| Decode a profundidad 4096 (tok/s) | 29,7 |
| Potencia en decodificacion (W) | 63,2 |

Calidad de cuantizacion (divergencia KL media frente a BF16 sobre 16 288 posiciones):

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP4 | 4,466 | 0,03221 |
| Xylolabs BFP8 | 7,956 | 0,00070 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo esta pensado para NPU Tenstorrent. El formato BFP8 empaquetado ocupa 7,956 GB y el BFP4 4,466 GB en disco.
- GPU recomendadas: no disponible para este formato; el modelo se ejecuta en NPU Wormhole o Blackhole mediante tensix-runner.
- Cabe en consumer GPU: solo tras descomprimir a bf16 y ejecutar con Transformers; el modelo base de 7B en bf16 requiere aproximadamente 14-16 GB de VRAM, por lo que cabria en GPUs de 16 GB o mas (por ejemplo RTX 4090), aunque esta ruta no es la prevista por el autor.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para NPU Tenstorrent; Transformers tras descompresion con tensix_bfp.packed.
- Latencia y throughput: en Blackhole, 4 714 tok/s de prefill (pp512), 30,9 tok/s de decode (tg128) y 29,7 tok/s a profundidad 4096, con 108,6 ms hasta el primer token en un prompt de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8 (este) | 7B | 32 000 | BFP8/BFP4 para NPU Tenstorrent | Apache 2.0 | Hugging Face, 116 descargas |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7B | 32 000 | bf16/fp16 para GPU | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3 cuantizado a GGUF (Q4_K_M) | 7B | 32 000 | GGUF para CPU/GPU | Apache 2.0 | Hugging Face (comunidad) |

La comparativa con otras cuantizaciones para NPU Tenstorrent no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para NPU Tenstorrent Tensix (Wormhole, Blackhole); no se ejecuta directamente en GPU o CPU sin descomprimir a bf16.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03221 frente a BF16, superior a la de BFP8 (0,00070); para tareas sensibles a la precision conviene usar BFP8.
- La calibracion de calidad KL solo cubre ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- Riesgo de alucinacion inherente al modelo base Mistral-7B-Instruct-v0.3, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base no documentados en esta model card.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no cargaran los tiles empaquetados.
- Los pesos empaquetados almacenan -0.0 como +0.0, diferencia sin impacto practico pero relevante para validacion bit a bit.
- Licencia Apache 2.0 heredada del modelo base; los cambios se documentan en NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
