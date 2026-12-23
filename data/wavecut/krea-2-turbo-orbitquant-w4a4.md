# WaveCut/Krea-2-Turbo-OrbitQuant-W4A4

## Resumen

Krea 2 Turbo OrbitQuant W4A4 es un checkpoint de despliegue cuantizado del modelo de generacion de imagenes krea/Krea-2-Turbo, publicado por el usuario WaveCut. Se trata de una cuantizacion de 4 bits (W4A4) aplicada tanto al codificador de texto Qwen3-VL como al transformer de difusion Krea2Transformer2DModel, con el objetivo de reducir el almacenamiento y el consumo de VRAM sin degradar la calidad de forma significativa.

El modelo mantiene el pipeline text-to-image de Krea 2 Turbo y esta pensado para ejecutarse en GPUs de consumo, con un checkpoint fusionado que alcanza 1,09 segundos por paso de denoising en una RTX 4060 Ti de 16 GB a 1024x1024. El almacenamiento de los componentes aprendidos se reduce un 69,5% respecto a BF16 (9,97 GiB frente a 32,74 GiB).

La relevancia actual radica en que demuestra una politica de cuantizacion selectiva: la mayoria de las proyecciones lineales usan W4A4, pero 28 proyecciones sensibles a la calidad se mantienen en INT8 por fila (W8A8) y `img_in` permanece en BF16, lo que permite desplegar un modelo de generacion de imagenes de gran tamano en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Krea2Transformer2DModel) con codificador de texto Qwen3-VL |
| Parametros totales | 7.841.980.999 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A4 (OrbitQuant) en la mayoria de lineales; W8A8 INT8 por fila en 28 proyecciones `ff.down`; BF16 en `img_in` y 3 proyecciones de tiempo/salida |
| Idiomas soportados | en |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors (diffusers), bloques fusionados |

## Arquitectura y entrenamiento

El componente principal es un transformer de difusion (DiT) que opera sobre latentes de imagen, acompanado de un codificador de texto Qwen3-VL. La cuantizacion OrbitQuant aplica rotacion RP-BH y codebooks Lloyd-Max sin necesidad de dataset de calibracion. En el DiT, 232 proyecciones lineales usan W4A4; las 28 proyecciones `ff.down` de los bloques principales se mantienen en INT8 por fila (W8A8) por su sensibilidad a la calidad, y `img_in` junto con tres proyecciones de tiempo/salida permanecen en BF16. En el codificador Qwen, las 356/356 lineales son W4A4.

El checkpoint almacena el transformer como bloques fusionados: una GEMM agrupada Q|K|V|gate W4A4 con la puerta sigmoide en el epilogo, un kernel de Q/K RMSNorm + RoPE, la proyeccion de salida de atencion, una GEMM SwiGLU gate|up y las 28 proyecciones protegidas `ff.down` como W8A8. La atencion calcula Q·Kᵀ en INT8 y P·V en FP16 (esquema SageAttention v1), salvo los bloques 0 y 26 que mantienen Flash attention en BF16. El runtime empaquetado usa `native_packed_matmul`, reutilizacion de activaciones entre proyecciones adyacentes y no mantiene cache de pesos decodificados. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de imagenes text-to-image a resoluciones nativas de 2048x2048.
- Generacion con 8 pasos de denoising y guidance 0 (modelo destilado, esquema `mu=1.15`).
- Codificacion de prompts en ingles mediante Qwen3-VL.
- Ejecucion con staging secuencial de componentes (Qwen se libera antes de cargar el DiT y el VAE), lo que reduce el pico de VRAM.
- Decodificacion VAE por tiles (`tiled VAE decoding`).
- Compatibilidad con Diffusers mediante `Krea2Pipeline`.
- Soporte de kernels empaquetados OrbitQuant con `native_packed_matmul` y Flash SDPA.
- No se dispone de informacion sobre tool calling, agentes, modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con GPU de consumo: el checkpoint permite ejecutar el pipeline completo a 1024x1024 en una RTX 4060 Ti de 16 GB con offload de componentes, algo inviable con el modelo en BF16 (32,74 GiB de componentes aprendidos).
- Prototipado de pipelines text-to-image en investigacion: la integracion directa con `Krea2Pipeline` de Diffusers permite sustituir el modelo base por esta version cuantizada sin cambiar el codigo de inferencia.
- Despliegue en servidores con GPUs de gama media (A40 48 GB): el checkpoint fue validado en una NVIDIA A40 a 2048x2048 con 8 pasos, lo que lo hace adecuado para servicios de generacion de imagenes de alta resolucion con menor huella de memoria.
- Evaluacion de tecnicas de cuantizacion: la politica selectiva (W4A4 + W8A8 protegido + BF16) sirve como referencia para estudiar el impacto de la cuantizacion en modelos de difusion.
- Generacion de imagenes por lotes en entornos con VRAM limitada: el staging secuencial de Qwen, DiT y VAE permite procesar prompts en serie reduciendo el pico de memoria.
- Investigacion sobre kernels empaquetados: el runtime OrbitQuant con `native_packed_matmul` y reutilizacion de activaciones es un caso practico para medir latencia por paso de denoising (1,09 s/paso en RTX 4060 Ti frente a 2,61 s/paso con capas empaquetadas por proyeccion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son de latencia y memoria en una RTX 4060 Ti de 16 GB (torch 2.10.0+cu128, Diffusers `80c7ed26`, 1024x1024, 8 pasos, guidance 0, `enable_model_cpu_offload()`):

| Runtime del DiT | Segundos por paso de denoising | Pico asignado del DiT |
|---|---:|---:|
| Capas empaquetadas por proyeccion (llamada al pipeline) | 2,61 | 10,7 GiB |
| OrbitQuant 0.10 `Krea2FastRunner` con `transformer_fused/` anterior | 1,09 | 8,0 GiB |
| Checkpoint fusionado (llamada al pipeline, OrbitQuant 0.11.1) | 1,09 | 8,1 GiB |

Los tiempos por paso excluyen el primer paso de cada imagen. El checkpoint fue validado en una NVIDIA A40 de 48 GB con Torch 2.8.0+cu128 a 2048x2048, 8 pasos y guidance 0.

## Requisitos de hardware

- VRAM estimada: componentes aprendidos en 9,97 GiB (frente a 32,74 GiB en BF16); pico del DiT de 8,0-8,1 GiB en RTX 4060 Ti con offload de componentes.
- GPU recomendadas: NVIDIA A40 48 GB (validacion oficial a 2048x2048), RTX 4060 Ti 16 GB (validada a 1024x1024 con `enable_model_cpu_offload()`).
- Cabe en GPU de consumo: si, en RTX 4060 Ti 16 GB y tarjetas con al menos 16 GB de VRAM usando staging secuencial de componentes.
- Opciones de despliegue: Diffusers con `Krea2Pipeline`, runner `scripts/run_inference.py` del repositorio, kernels OrbitQuant (`orbitquant kernels-install --build`), Flash SDPA.
- Latencia y throughput: 1,09 s por paso de denoising en RTX 4060 Ti a 1024x1024 (excluyendo el primer paso); no se dispone de datos de throughput a 2048x2048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Turbo OrbitQuant W4A4 (este) | 7.841.980.999 | no disponible | W4A4 + W8A8 + BF16 | krea-2-community-license | Publico, sin gate |
| krea/Krea-2-Turbo (base) | no disponible | no disponible | BF16 | krea-2-community-license | no disponible |
| Otros modelos text-to-image cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Licencia `krea-2-community-license`: es necesario revisar el PDF de la licencia para conocer las restricciones de uso comercial antes de desplegar el modelo en produccion.
- Solo soporta ingles (`en`) como idioma de prompts.
- La cuantizacion W4A4 puede introducir degradaciones de calidad en prompts concretos; el autor publica una matriz comparativa BF16 frente a W4A4 con diez prompts emparejados, pero no se aportan metricas numericas de calidad.
- El modelo es destilado: requiere 8 pasos y guidance 0 con el esquema `mu=1.15`; usar otros valores de pasos o guidance puede degradar el resultado.
- Los bloques 0 y 26 mantienen Flash attention en BF16 por sus escalas de RMSNorm anomales, lo que implica que no toda la atencion usa el mismo esquema.
- El runtime requiere OrbitQuant 0.11.1 o superior para cargar el transformer fusionado; versiones anteriores no son compatibles con el layout actual.
- El repositorio tiene 38 descargas y 1 like, por lo que la validacion comunitaria es muy limitada.
- Riesgo de alucinacion y sesgos: no se dispone de informacion especifica en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Krea-2-Turbo-OrbitQuant-W4A4
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Matriz comparativa BF16 vs W4A4: https://huggingface.co/WaveCut/Krea-2-Turbo-OrbitQuant-W4A4/resolve/main/assets/original_vs_orbitquant_w4a4.webp
- Generaciones individuales: https://huggingface.co/WaveCut/Krea-2-Turbo-OrbitQuant-W4A4/tree/main/artifacts/generations
- Requisitos del runtime: https://huggingface.co/WaveCut/Krea-2-Turbo-OrbitQuant-W4A4/resolve/main/runtime-requirements.txt
