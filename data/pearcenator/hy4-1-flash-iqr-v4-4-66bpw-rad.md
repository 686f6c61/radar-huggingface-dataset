# Pearcenator/Hy4.1-flash-IQR-V4-4.66bpw-RAD

## Resumen

HY4.1-flash-IQR-4.66bpw-RAD es una cuantización calibrada del modelo HY4.1-Flash de Tencent, publicada por el usuario Pearcenator el 24 de diciembre de 2026. El modelo base es un MoE híbrido de 220,26 B de parámetros totales que combina mezcla de expertos, tablas de memoria Engram y un drafter DFly2.1 para decodificación especulativa.

La aportación de este repositorio es el método de cuantización IQR (Interquartile Range) aplicado a los expertos enrutados a 4,66 bits por peso, con tablas Engram en FP8 y el tronco en GPTQ rotado calibrado. El resultado se empaqueta en un contenedor del runtime Radiance (`hy41-flash-iqr-4.66bpw-v1.rad`) de 164,83 GB, pensado para ejecutarse en cuatro AMD Radeon AI PRO R9700 (RDNA4) con paralelismo tensorial de grado 4 bajo un límite estricto de 210 W por GPU.

Es relevante para investigadores que necesitan desplegar modelos MoE de gran tamaño sobre hardware AMD de consumo o estación de trabajo con ROCm, ya que incluye configuración de servicio lista para producción: contexto máximo de 262.144 tokens, KV cache en `i8`, caché de prefijos en RAM de 64 GiB y decodificación especulativa con cinco tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE + Engram + DFly2.1 (drafter especulativo), segun la model card |
| Parametros totales | 220,26 B (modelo base HY4.1-Flash) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens maximos (256K); cache KV `i8` en VRAM + 64 GiB de cache de prefijos en RAM |
| Tipos de cuantizacion | IQR calibrado: 4,66 bpw en expertos enrutados (`u4`/`u5`/`u6`, sin `u1`/`u2`/`u3`), tablas Engram en `fp8_e4m3`, tronco en GPTQ rotado calibrado `i8` (`fwht128`), normas/embeddings/vision/drafter en `bf16`; 5,99 bpw global |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar terminos de Tencent/Hy4.1-flash) |
| Formato de pesos | Contenedor Radiance (`.rad`, 164.831.170.560 bytes / 153,51 GiB); libreria `radiance` |

## Arquitectura y entrenamiento

El modelo base HY4.1-Flash, de Tencent, es un MoE con componentes adicionales de memoria Engram y un drafter DFly2.1 asociado para decodificación especulativa. La cuantización IQR reduce los expertos enrutados a 4,66 bits por peso de forma calibrada, con un reparto de tensores: 6.656 tensores en `u6` (11,41 GiB), 19.968 en `u5` (40,06 GiB) y 15.360 en `u4` (32,04 GiB), sin pesos por debajo de 4 bits. Las cuatro tablas de memoria Engram (60,24 GiB) se mantienen en `fp8_e4m3` en RAM del host, mientras que el tronco y la cabeza `output.weight` usan GPTQ rotado calibrado en `i8` con transformada FWHT de 128 (6,06 GiB). El resto, incluidas normas, embeddings, visión y el drafter, permanece en `bf16` (3,54 GiB).

No se dispone de datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO: la información publicada corresponde exclusivamente al proceso de cuantización y al despliegue, no al entrenamiento original. Sí se documenta la fidelidad respecto al modelo nativo en `bf16`: sobre una referencia de 64K en 69.444 posiciones, el KLD medio en posiciones estándar es aproximadamente 0,0103 (97,9 % de acuerdo Top-1), mientras que en documentos largos con sparse-DSA completo sube a 0,07703 (94,35 % de Top-1) por cambios discretos en los límites de bloque del indexador top-k.

## Capacidades

- Generación de texto en múltiples dominios: la configuración de servicio define perfiles de esfuerzo de razonamiento (`reasoning-effort-map`) con metricas diferenciadas para resumen, matemáticas, JSON, código, edición de ficheros, razonamiento, chat y prosa.
- Razonamiento de cadena larga con hasta 256K tokens de contexto, orientado a documentos y conversaciones extensas.
- Modo de decodificación especulativa con `num-speculative-tokens: 5` y `place-shadow-slots: 4` para acelerar la generación.
- Capacidad de visión: la model card menciona pesos de `vision` conservados en `bf16`.
- Memoria persistente tipo Engram en tablas FP8 separadas del tronco, con soporte de cache de prefijos de 64 GiB en RAM del host.
- Atención dispersa DSA (sparse attention con indexador top-k) para manejar contextos de 64K+ de forma eficiente.
- Soporte de tool calling y de agentes: no disponible explícitamente en la información publicada.

## Casos de uso

- Analisis de repositorios y ficheros extensos: con 262.144 tokens de contexto y soporte de edición de ficheros (199,9 tok/s en `file_edit`), el modelo permite revisar codebases enteros o documentos de ingeniería sin trocear manualmente el contenido.
- Generacion de codigo en asistencia interactiva: la combinación de code (199,9 tok/s) y JSON (203,4 tok/s) con TTFT p50 de 52,9 ms lo hace viable para autocompletado y respuestas estructuradas en editores.
- Resumen de documentacion tecnica larga: el benchmark de summarization alcanza 216,5 tok/s, el mejor de los perfiles medidos, lo que encaja con flujos de resumen de manuales o informes de 64K.
- Matematicas y razonamiento simbolico asistido: el perfil math rinde 205,2 tok/s, adecuado para pipelines de resolución de problemas con verificación posterior.
- Despliegue en estaciones AMD con ROCm: el contenedor Radiance y la configuracion TP4 estan calibrados para 4x R9700 a 210 W, permitiendo servir el modelo en infraestructura no-NVIDIA con un throughput agregado de 441,3 tok/s a concurrencia 8.
- Investigacion en cuantizacion de MoE: el desglose por precision (`u4`/`u5`/`u6`, Engram `fp8`, tronco GPTQ) y las metricas KLD frente a `bf16` permiten reproducir y comparar estrategias de compresión.
- Chats multi-turno de larga duración: la combinacion de cache KV `i8` en VRAM y 64 GiB de cache de prefijos en RAM amortigua el coste de reutilizar contextos repetidos.

## Benchmarks y rendimiento

Metricas publicadas por el autor (Radiance v2.13.0 + TP4-Lab, ROCm 10.1 / Clang 24, 4x R9700 a 210 W, `tp-wire: exact`, BetterBench 26.12.2.2):

| Metrica | Valor |
|---|---|
| Decodificacion combinada ponderada | 185,6 tok/s |
| Summarization | 216,5 tok/s |
| Math | 205,2 tok/s |
| JSON | 203,4 tok/s |
| Code | 199,9 tok/s |
| File edit | 195,3 tok/s |
| Reasoning | 164,8 tok/s |
| Chat | 160,8 tok/s |
| Prose | 140,1 tok/s |
| TTFT p50 | 52,9 ms |
| Stream update p50 / p99 | 15,9 ms / 16,7 ms |
| Prefill en frio 64K | 6.076,3 tok/s (2K: 7.222,9; 8K: 6.471,8; 16K: 6.330,3; 32K: 6.182,5) |
| Concurrencia c=4 | 345,8 tok/s agregados |
| Concurrencia c=8 | 441,3 tok/s agregados (48/48 OK) |

| Fidelidad frente a BF16 nativo (referencia 64K, 69.444 posiciones, c=1, KV `i8`) | Valor |
|---|---|
| KLD medio sin cambios de DSA | ~0,0103 |
| Top-1 agreement (sin cambios de DSA) | 97,9 % |
| KLD medio 64K sparse-DSA completo | 0,07703 |
| Top-1 agreement 64K sparse-DSA | 94,35 % |
| BF16-latent-out | 0,07335 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor `.rad` ocupa 164,83 GB (153,51 GiB), repartidos via TP4 entre 4 GPU (unos 41,2 GB por GPU solo para pesos). A eso se suma la cache KV `i8` para hasta 262.144 tokens y los slots de sombra especulativos; las tablas Engram (60,24 GiB) residen en RAM del host.
- GPU recomendadas: el autor lo calibra para 4x AMD Radeon AI PRO R9700 (RDNA4) con ROCm 10.1 y Clang 24, con límite de 210 W por tarjeta.
- Cabe en consumer GPU: si, en el sentido de GPU de estación de trabajo AMD RDNA4 en configuración multi-GPU (TP4). No hay datos de una configuración de una sola tarjeta de consumo.
- Opciones de despliegue: Radiance v2.13.0 + TP4-Lab (ABI 53), imagen de contenedor `ghcr.io/pearcenator/radiance-tp4-lab:latest` y configuracion `tp4-hy41-flash.yaml`; variable de entorno recomendada `RADIANCE_HY4_INDEXER=fp8`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: TTFT p50 52,9 ms, stream update p50 15,9 ms, decodificacion combinada 185,6 tok/s, prefill 64K a 6.076,3 tok/s, agregado 441,3 tok/s a concurrencia 8.

## Comparativa con modelos similares

No hay datos publicados en la información disponible para establecer una comparativa cuantitativa con otras cuantizaciones o modelos de la misma categoría. Como referencia estructural:

| Aspecto | HY4.1-flash-IQR-4.66bpw-RAD | HY4.1-Flash base (bf16) | Otras cuantizaciones de HY4.1-Flash |
|---|---|---|---|
| Parametros | 220,26 B totales | 220,26 B totales | no disponible |
| Contexto | 262.144 tokens | no disponible | no disponible |
| Precision | ~4,66 bpw expertos / 5,99 bpw global | bf16 | no disponible |
| Tamano | 164,83 GB (`.rad`) | no disponible | no disponible |
| Licencia | other | other | no disponible |
| Runtime | Radiance (ROCm, TP4) | no disponible | no disponible |

## Limitaciones y advertencias

- El runtime es específico: contenedor Radiance y ROCm sobre RDNA4; no se documenta compatibilidad con vLLM, llama.cpp u otros motores, lo que limita la portabilidad frente a formatos GGUF o safetensors estándar.
- El KLD medio sube de ~0,0103 a 0,07703 en documentos largos con sparse-DSA completo (94,35 % de Top-1) por flip de bloques del indexador top-k: el impacto es mayor en tareas de contexto muy largo.
- La variable de entorno `RADIANCE_HY4_INDEXER=fp8` es parte del flujo recomendado; omitirla puede alterar el rendimiento o la precisión del indexador.
- La cuantización IQR es calibrada para una configuración concreta (4x R9700, 210 W, `tp-wire: exact`); tratarla con otras GPU o sin ese cableado invalida las métricas publicadas.
- La licencia declarada es `other` y depende del modelo base de Tencent: es necesario revisar los términos de `tencent/Hy4.1-flash` antes de cualquier uso comercial.
- Los idiomas soportados no están documentados en esta ficha del repositorio; no asumir cobertura multilingüe sin verificar el modelo base.
- No hay datos sobre sesgos, riesgo de alucinación ni evaluaciones de seguridad específicas de esta cuantización.
- El repositorio ocupa 660,3 GB en disco, muy por encima del contenedor de 164,83 GB, por lo que hay que planificar el almacenamiento de descarga.
- El único drafter DFly2.1 va en `bf16` (3,54 GiB) junto con normas, embeddings y visión; esos componentes no tienen cuantización adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pearcenator/Hy4.1-flash-IQR-V4-4.66bpw-RAD
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Runtime RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Imagen de contenedor: `ghcr.io/pearcenator/radiance-tp4-lab:latest`
- Fichero de checksums del contenedor: `SHA256SUMS.txt` (en el repositorio)
- Configuracion de servicio: `tp4-hy41-flash.yaml` (en el repositorio)
