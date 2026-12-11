# scasella91/Inkling-2-Mini-GT-VQ4D-WebGPU

## Resumen

Inkling-2-Mini-GT-VQ4D-WebGPU es una exportación cuantizada del modelo base thinkingmachines/Inkling-2-Mini (26,4B parámetros totales), publicada por el usuario scasella91. El modelo base es un transformer con arquitectura MoE de capas repetidas (looped transformer) con 128 expertos enrutados y routing top-8, donde las capas se visitan de 24 a 48 veces. Esta exportación aplica una técnica propia de cuantización denominada Geometry-Tuned VQ4D, que combina rotación ortogonal por bloques R_128, cuantización vectorial sobre retícula D4/SO(4) de 4 dimensiones y un esquema de gestión de memoria en caché (Hot-36 / Cold-92 LRU) para reducir el checkpoint a 6,71 GiB.

La relevancia de esta ficha radica en su orientación a inferencia en navegador mediante WebGPU sobre Apple Silicon, con streaming de pesos desde Hugging Face y caché OPFS opcional. El autor reporta 14,29 tok/s de decodificación en modo full_gpu y 6,51 tok/s en modo hot_lru sobre un M4 Pro, con paridad exacta frente a la referencia greedy de MLX en una prueba de 3 prompts (72/72).

La licencia es Apache 2.0 y el repositorio ocupa 7,2 GB, distribuido en 35 shards safetensors. No se dispone de información sobre idiomas soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas (looped transformer), 128 expertos enrutados, routing top-8, 24 -> 48 visitas de capa |
| Parametros totales | 26,4B (modelo base); 26,18B en el núcleo de texto exportado |
| Parametros activos | no disponible (top-8 sobre 128 expertos, sin cifra agregada publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GT-VQ4D: rotación ortogonal por bloques R_128 + cuantización vectorial D4/SO(4) de 4 bits (vq8), 2,201 bpw efectivos; KV en 4 bits SO(4) de 8 pasadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (35 shards, 7.203.037.126 bytes), librería MLX, runtime WebGPU/WGSL |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 128 expertos enrutados y routing top-8, organizado como looped transformer: las capas se visitan entre 24 y 48 veces, lo que multiplica la profundidad efectiva sin aumentar el número de parámetros. Esta exportación no reentrena el modelo, sino que aplica una cuantización post-entrenamiento geométrica: una rotación ortogonal por bloques de tamaño 128 (R_128) seguida de cuantización vectorial sobre la retícula D4/SO(4) en 4 dimensiones, con un esquema de residencia en memoria que mantiene 36 expertos "calientes" en GPU y 92 "fríos" en host, gestionados mediante una cola LRU de 8 entradas en las capas L6..L17 y 6 en las capas externas.

La innovación técnica principal es el motor de inferencia en navegador: los pesos se transmiten desde Hugging Face mediante peticiones HTTP con cabecera Range (206), con caché OPFS opcional, y se ejecutan en WebGPU con buffers por tensor ajustados a maxBufferSize y maxStorageBufferBindingSize del adaptador. En modo full_gpu se emplea un único queue.submit(), un único compute pass para las 48 visitas de capa y un único mapAsync por token decodificado, sin readbacks intermedios. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con evaluación reportada en GSM8K, MBPP, ARC+STEM y Tool-JSON.
- Generación de código: MBPP evaluado con 65,00% en la configuración Hot-36+LRU-6 y Full-128.
- Razonamiento matemático: GSM8K con 80,00% en Hot-36+LRU-6 y 72,50% en Full-128.
- Tool calling / function calling en formato JSON: 100,00% (40/40) en la prueba Tool-JSON para ambas configuraciones.
- Razonamiento científico y de sentido común: ARC+STEM con 72,50% (Hot-36) y 75,00% (Full-128).
- Inferencia en navegador con WebGPU sobre Apple Silicon, con streaming de pesos desde Hugging Face Hub.
- Gestión de memoria híbrida GPU/host con caché LRU de expertos y KV en 4 bits SO(4) de 8 pasadas.
- No se dispone de información sobre capacidades de visión, audio, modo thinking ni multilingüismo.

## Casos de uso

- Demostración interactiva en navegador: el modelo puede ejecutarse íntegramente en Chrome sobre Apple Silicon con WebGPU, sin instalación local, gracias al streaming de pesos por HTTP Range y la caché OPFS. Adecuado para prototipos y demos públicas.
- Evaluación de técnicas de cuantización: sirve como referencia reproducible para comparar GT-VQ4D frente a cuantizaciones uniformes de MLX (2 y 3 bits) en términos de tamaño en disco, KL frente al profesor y precisión en tareas concretas.
- Generación de código asistida en entornos con recursos limitados: con 65,00% en MBPP y 100,00% en Tool-JSON, puede integrarse en asistentes de edición que emitan llamadas a herramientas estructuradas.
- Razonamiento matemático de nivel escolar: el 80,00% en GSM8K de la configuración Hot-36+LRU-6 lo hace utilizable en tutores o verificadores de problemas aritméticos de varios pasos.
- Investigación sobre looped transformers y MoE: permite estudiar el efecto del número de visitas de capa (24 frente a 48) y del routing top-8 sobre 128 expertos en un entorno de memoria restringida.
- Despliegue en dispositivos con memoria unificada: el modo hot_lru mantiene 2,78 GiB en buffers WebGPU más 4,34 GiB en host, lo que permite ejecutar el modelo en equipos con 16 GB de RAM unificada.
- Pruebas de paridad entre backends: útil para validar que una implementación WebGPU reproduce fielmente la referencia MLX en decodificación greedy (72/72 en la prueba de 3 prompts).

## Benchmarks y rendimiento

Resultados de la evaluación MLX/Metal con N=400 y KL de profesor sobre 32 x 512:

| Modelo (evaluación MLX/Metal) | Disco GiB (% VI-2b) | bpw efectivos | KL profesor (nats) | GSM8K (N=120) | MBPP (N=80) | ARC+STEM (N=160) | Tool-JSON (N=40) | Pooled-400 |
|---|---|---|---|---|---|---|---|---|
| GT-VQ4D Act II (Hot-36+LRU-6 + GT-KV) | 6,708 (74,0%) | 2,201 | 0,14509 | 80,00% (96/120) | 65,00% (52/80) | 72,50% (116/160) | 100,00% (40/40) | 76,00% (304/400) |
| GT-VQ4D Act II (Full-128) | 6,708 (74,0%) | 2,201 | 0,14406 | 72,50% (87/120) | 65,00% (52/80) | 75,00% (120/160) | 100,00% (40/40) | 74,75% (299/400) |
| VI_Uniform_2bit (MLX uniforme 2 bits) | 9,063 (100,0%) | 2,974 | 0,10930 | 39,17% (47/120) | 63,75% (51/80) | 73,75% (118/160) | 100,00% (40/40) | 64,00% (256/400) |
| GT_MLX_2bit_DropIn (base MLX 2 bits ajustado) | 9,061 (100,0%) | 2,973 | 0,07506 | 91,67% (110/120) | 62,50% (50/80) | 78,75% (126/160) | 90,00% (36/40) | 80,50% (322/400) |
| VI_Uniform_3bit (MLX uniforme 3 bits) | 11,911 (131,4%) | 3,908 | 0,02296 | 65,83% (79/120) | 66,25% (53/80) | 78,75% (126/160) | 100,00% (40/40) | 74,50% (298/400) |

Rendimiento en navegador (Chrome WebGPU sobre M4 Pro, media de 3 prompts):

| Modo | Prefill (tok/s) | Decode (tok/s) | submits/passes/mapAsync por token |
|---|---|---|---|
| hot_lru | 14,58 | 6,51 | 49/97/49, 50/98/49, 53/101/49 |
| full_gpu | 17,21 | 14,29 | 1/1/1 |

Paridad en navegador: 72/72 (100%) frente a la referencia greedy GT-KV de MLX; 56/72 frente a la referencia exact-KV de MLX.

## Requisitos de hardware

- VRAM/buffers GPU en modo hot_lru: 2,7781 GiB de GPUBuffers rastreados (Dense 572,34 MiB, Hot-36 1.738,97 MiB, LRU 343,35 MiB, KV 173,06 MiB, Scratch 17,05 MiB) más 4,34 GiB de shards fríos en host y 114,26 MiB de embeddings.
- VRAM/buffers GPU en modo full_gpu: 6,7695 GiB de GPUBuffers rastreados.
- Residencia en MLX: 2,54 GiB para Hot-36+GT-KV y 6,60 GiB para Full-128.
- GPU recomendadas: Apple Silicon con memoria unificada (probado en M4 Pro con backend Metal y flags experimentales de WebGPU). No se dispone de datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo con memoria unificada de 16 GB o superior en modo hot_lru; el modo full_gpu requiere al menos 8 GB dedicados a buffers WebGPU.
- Opciones de despliegue: motor WebGPU/WGSL propio con streaming desde Hugging Face Hub y caché OPFS; MLX para la referencia en Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,21 tok/s de prefill y 14,29 tok/s de decode en full_gpu; 14,58 tok/s de prefill y 6,51 tok/s de decode en hot_lru sobre M4 Pro. Safari no verificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | GSM8K | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Inkling-2-Mini-GT-VQ4D-WebGPU (Hot-36) | 26,18B texto | no disponible | GT-VQ4D 4 bits (2,201 bpw) | 80,00% | 65,00% | Apache 2.0 | Hugging Face, 56 descargas |
| Inkling-2-Mini-GT-VQ4D-WebGPU (Full-128) | 26,18B texto | no disponible | GT-VQ4D 4 bits (2,201 bpw) | 72,50% | 65,00% | Apache 2.0 | Hugging Face |
| VI_Uniform_2bit (MLX) | 26,18B texto | no disponible | Uniforme 2 bits (2,974 bpw) | 39,17% | 63,75% | Apache 2.0 | MLX |
| GT_MLX_2bit_DropIn | 26,18B texto | no disponible | MLX 2 bits ajustado (2,973 bpw) | 91,67% | 62,50% | Apache 2.0 | MLX |
| VI_Uniform_3bit (MLX) | 26,18B texto | no disponible | Uniforme 3 bits (3,908 bpw) | 65,83% | 66,25% | Apache 2.0 | MLX |

## Limitaciones y advertencias

- El autor declara falsificada la puerta preregistrada W20-2: Full-128 no alcanzó el 78% en GSM8K (72,50%) y ambas configuraciones superaron el techo de 0,12 nats de KL de profesor (0,1441 y 0,1451 frente a 0,1093 de VI_Uniform_2bit).
- El modelo GT_MLX_2bit_DropIn, con mayor tamaño en disco (9,061 GiB), obtiene mejores resultados globales (80,50% en Pooled-400) que GT-VQ4D (76,00%), por lo que la compresión no es gratuita en precisión.
- La evaluación de precisión y KL se realizó en MLX/Metal, no en WebGPU; los resultados en navegador solo cubren paridad de 3 prompts y throughput.
- Safari no está verificado; solo se probó Chrome headless con flags experimentales de WebGPU.
- El modo hot_lru depende de memoria unificada CPU/GPU de Apple Silicon; en otras plataformas el rendimiento y la viabilidad pueden diferir.
- Las cifras de memoria de Chrome son muestras de heap JS, no RSS del proceso ni pico medido.
- No se dispone de información sobre sesgos, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- Riesgo de alucinación y degradación en contextos largos no cuantificado en la información disponible.
- El repositorio tiene 56 descargas y 0 likes, con fecha de creación en 2026, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scasella91/Inkling-2-Mini-GT-VQ4D-WebGPU
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demo en navegador (Space): https://huggingface.co/spaces/scasella91/Inkling-2-Mini-WebGPU-Studio
