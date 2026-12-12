# willmorong/inkling-2-mini-base-iq4r-v4

## Resumen

Inkling 2 Mini Base IQ4R-V4 es una conversión cuantizada del modelo base `thinkingmachines/Inkling-2-Mini-Base`, publicada por el usuario willmorong. No se trata de un modelo nuevo entrenado desde cero, sino de un contenedor de inferencia en formato `.rad` (13,38 GiB) empaquetado para el motor radiance, optimizado específicamente para GPUs AMD RDNA4 con ROCm. La cuantización aplica trellis de 4 bits (IQR-V4) a todos los expertos enrutados y atención int8 rotada, lo que reduce el peso del modelo a un tamaño manejable en hardware de consumo.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 24 capas y 128 expertos enrutados por capa, según los datos de la model card. Se distribuye como modelo base preentrenado (no ajustado por instrucciones ni chat), pensado para completado de texto sin procesar, investigación y experimentación. La ventana de contexto configurada en el contenedor es de 65.536 tokens, con capacidad de caché KV de aproximadamente 255.000 tokens en el hardware de referencia.

Su relevancia radica en dos factores: por un lado, demuestra un flujo de cuantización agresiva (4 bits en expertos, int8 en atención) con errores relativos de Frobenius controlados (en torno a 6,8e-02 en expertos y 6,3e-03 en atención); por otro, es una de las pocas conversiones documentadas que apunta explícitamente al ecosistema AMD RDNA4 (gfx1201), un segmento con menos soporte de herramientas que el de NVIDIA. La licencia Apache 2.0 facilita su uso comercial, aunque sujeta a la política de uso aceptable del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 24 capas, 128 expertos enrutados por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en el contenedor); ventana de entrenamiento del base hasta 200.000 según el comando de conversión |
| Tipos de cuantizacion | Expertos en IQR-V4 4 bits (trellis, tcq=16, transform fwht128); atención q/k/v/r/gate/o en int8 rotado (grupo 128); head y embedding en int8 sin rotar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la política de uso aceptable del modelo base) |
| Formato de pesos | `.rad` (contenedor del motor radiance); recipe de conversión incluida |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 24 capas y 128 expertos enrutados por capa, según los metadatos de la conversión. La model card no detalla el número total de parámetros ni los activos por token, ni la composición del dataset de entrenamiento, ni si hubo fases de RLHF o DPO. Tampoco se especifica el número de tokens vistos durante el preentrenamiento. La información disponible se limita a la estructura de capas y expertos y al hecho de que se trata de un modelo base sin ajuste instructivo.

La innovación técnica de esta publicación no está en el entrenamiento, sino en el pipeline de cuantización. Los expertos se convierten a trellis de 4 bits mediante `rad-convert` con el fallback GPTQ sin Gram (sin Hessianos de calibración), aplicando una transformada de Walsh-Hadamard de 128 puntos (`fwht128`) antes de la cuantización. La atención y las proyecciones se rotan y cuantizan a int8 con grupo de 128 y escala bf16. El error relativo medio de Frobenius reportado es de 6,86e-02 y 6,81e-02 en las matrices gu/dn de los expertos, y de 6,23e-03 a 6,34e-03 en atención. El contenedor omite la torre de visión y no incluye drafter especulativo, por lo que es estrictamente texto.

## Capacidades

- Generación de texto sin procesar (raw completion) mediante el endpoint `/v1/completions`; no está ajustado para chat ni instrucciones.
- Razonamiento y conocimiento general heredados del modelo base, aunque sin garantías de formato conversacional.
- Soporte de tool calling: no disponible en esta conversión (modelo base, sin ajuste para funciones).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriría prompting externo.
- Capacidades multilingües: no documentadas en la información disponible.
- Capacidades especiales: ninguna declarada; sin visión, sin audio, sin modo thinking explícito y sin decodificación especulativa.
- Inferencia por lotes: soporta hasta 4 secuencias concurrentes según la configuración de referencia.

## Casos de uso

- Completado de texto en investigación: el modelo sirve para experimentar con generación libre y estudiar el comportamiento de un MoE cuantizado a 4 bits, usando prompts de continuación sin formato conversacional.
- Evaluación de cuantización: investigadores pueden comparar la perplejidad y la calidad de este contenedor IQR-V4 frente al modelo base en bf16 para medir el impacto del esquema trellis de 4 bits.
- Prototipado en hardware AMD RDNA4: desarrolladores con GPUs RX 9070 XT pueden desplegar un MoE de 24 capas y 128 expertos en 16 GB de VRAM gracias al placement `expert_tiered` con pool de host de 4 GiB.
- Generación de texto por lotes sin requisitos de chat: pipelines que necesiten continuaciones de documentos, resúmenes o expansión de texto donde no se requiera seguir instrucciones.
- Benchmarking de motores de inferencia: el contenedor sirve como carga de trabajo reproducible para medir throughput y latencia de radiance frente a otros motores en ROCm.
- Educación y demostraciones: permite mostrar en un solo archivo de 13,38 GiB cómo se empaqueta un MoE cuantizado para un motor específico, con recipe incluida y comandos de conversión documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia en el hardware de referencia:

| Metrica | Valor |
|---|---|
| Throughput, 1 stream | ~92,3 tok/s (mejor paso de decodificación: 10,63 ms) |
| Throughput, 4 streams | ~270,4 tok/s totales (~67,6 tok/s por stream) |
| Capacidad de caché KV | ~255.000 tokens |
| Hardware de medida | AMD Radeon RX 9070 XT, 16 GB VRAM, gfx1201, tp=1, KV int8, contexto 64K, 300 tokens de completion, greedy |

## Requisitos de hardware

- VRAM estimada: el archivo pesa 13,38 GiB; con caché KV int8 y pool de host de 4 GiB, el modelo cabe en una GPU de 16 GB con placement `expert_tiered`.
- GPU recomendadas: AMD Radeon RX 9070 XT (gfx1201, RDNA4) es la plataforma verificada; el motor radiance requiere ROCm y está orientado a AMD RDNA4. No se documenta soporte para NVIDIA ni para GPUs AMD anteriores.
- Cabe en GPU de consumo: sí, en RX 9070 XT de 16 GB; no hay datos para otras GPUs de consumo.
- Opciones de despliegue: exclusivamente el motor radiance (versión 2.3.0 o superior; verificado con 2.6.0). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.rad`.
- Latencia y throughput: ~10,63 ms por paso de decodificación en el mejor caso; ~92,3 tok/s en un stream y ~270,4 tok/s agregados con 4 streams en el hardware de referencia.
- Requisito de software: ROCm y compilación de radiance para gfx1201; el pool de host de 4 GiB implica que parte del modelo o de la caché reside en memoria del sistema.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `thinkingmachines/Inkling-2-Mini-Base` sería la referencia natural, pero no se han facilitado sus especificaciones completas (parámetros totales, activos, contexto de entrenamiento) ni resultados de benchmarks que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Base IQ4R-V4 (esta ficha) | no disponible (24 capas, 128 expertos) | 65.536 tokens configurados | Apache 2.0 | `.rad` | Hugging Face, motor radiance |
| thinkingmachines/Inkling-2-Mini-Base | no disponible | hasta 200.000 según comando de conversión | Apache 2.0 | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional; usarlo en chat producirá resultados pobres.
- La cuantización a 4 bits en expertos introduce un error relativo de Frobenius de ~6,8e-02, lo que puede degradar la calidad respecto al base en tareas sensibles.
- Sin torre de visión ni drafter especulativo: no admite entradas multimodales y no acelera la decodificación por especulación.
- Dependencia total del motor radiance y de ROCm sobre RDNA4: no es portable a vLLM, llama.cpp ni a GPUs NVIDIA sin reconversión.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje; al ser base, no hay alineación que mitigue salidas falsas o inseguras.
- La licencia Apache 2.0 del contenedor está sujeta a la política de uso aceptable del modelo base de Thinking Machines; conviene revisarla antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día: no hay validación comunitaria ni informes independientes de calidad.
- El uso de `host-pool-mib: 4096` implica tráfico a memoria del sistema, lo que puede afectar la latencia en cargas sostenidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willmorong/inkling-2-mini-base-iq4r-v4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Política de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Discusión en Hacker News sobre Inkling 2 Mini: http://go/v1/AfRraVxJ4B4SaxzU0AEz2Br8u_N3eDb9lzZRM5W4gzieTlIockMP6V6UmyP96YQpwP2pwWNE-aksUAWPD89MYpP_UDauW-Y102lsX7pCKxd5ub9nsEfDThtKmOoy-nW6cDM5wsdr6xQ8rlZVeZCFv4POe5FV8wgmaaJhIDLoC8H5_-D9La1-Kwpq7HsbfRfhZ1FBWFxfwy_4FJKUsqBABg
