# Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214 V2 IQR-V4 es una cuantización de terceros (obra de Pearcenator) del modelo DeepSeek-V4.1-Flash-1214, publicada en formato `.rad` para el motor de inferencia Radiance. Se trata de una compresión mixta de 1,83 bits por peso (bpw) que reduce el checkpoint a un contenedor de 236,20 GiB (253.613.703.168 bytes), 15,74 GiB menos que la versión V1 del propio autor, manteniendo el tronco principal entre los bloques `blk.0..39` a tasas de cuantización ponderadas por tráfico y un borrador especulativo DSpark nativo en MXFP4 sin pérdida en `blk.40..42`.

El modelo hereda la naturaleza multimodal de su base, con torre de visión en BF16 completo y pipeline `image-text-to-text`, y está pensado para ejecutarse en hardware AMD RDNA4 (Radeon AI PRO R9700) mediante RadianceTP4-Lab. Las configuraciones verificadas cubren 4x R9700 con 256 GiB de RAM (contexto de 512K, 16 secuencias) y 2x R9700 con 128 GiB de RAM (contexto de 128K, 4 secuencias), ambas sin derrame de expertos a NVMe.

Su relevancia actual radica en que demuestra que un modelo de la familia V4.1 puede servirse en GPUs de consumo profesional con decodificación especulativa integrada y cuantización agresiva de precisión mixta, ofreciendo velocidades de decodificación de 130,2 tok/s en TP4 y 58,3 tok/s en TP2 según las mediciones del autor. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) según etiquetas del repo; cuantización IQR-V4 en el tronco y DSpark especulativo en los bloques 40-42 |
| Parametros totales | No disponible (el contenedor pesa 253.613.703.168 B a 1,83 bpw medios; no se publica el recuento de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | 512K en TP4 (4x R9700); 128K en TP2 (2x R9700) |
| Tipos de cuantizacion | Mixta a 1,83 bpw medios: IQR-V4 ponderada por tráfico en el tronco, MXFP4 nativo en DSpark, INT8 rotado (`i8a8h`) en MLA y expertos compartidos, `IQ8R` en la cabeza LM, BF16 en la torre de visión, `IQ4_NL` en la tabla Engram |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Radiance `.rad` (contenedor propio del motor Radiance); no se ofrece GGUF ni safetensors |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento (no un modelo entrenado desde cero) del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El tronco (`blk.0..39`) emplea IQR-V4 con tasas mixtas ponderadas por tráfico de activaciones, mientras que los bloques `blk.40..42` forman un borrador especulativo DSpark nativo en MXFP4 que el autor describe como sin pérdida. La atención MLA y los expertos compartidos usan INT8 rotado (`i8a8h`); la cabeza de lenguaje, `IQ8R`; la torre de visión se mantiene íntegra en BF16, y la tabla Engram se cuantiza a `IQ4_NL`.

El recipiente incluye además una cabeza de confianza estática entrenada (`dspark-conf.bin`, 537.616 B) que permite profundidad de verificación adaptativa por token en la decodificación especulativa, una plantilla de chat minja incrustada y un perfil de enrutamiento de expertos por capa (`ds41-1214-live-expert-profile-43l.json`) usado para fijar expertos en VRAM. No se detallan en la información disponible la composición del dataset de entrenamiento original ni procesos de ajuste como RLHF o DPO; corresponde al modelo base de DeepSeek.

La innovación técnica destacable es la combinación de tres piezas en un único contenedor: cuantización híbrida de precisión variable a 1,83 bpw, borrador especulativo MXFP4 embebido y una cabeza de confianza para verificación adaptativa, todo integrado con optimizaciones específicas de RadianceTP4-Lab (`ROUTER_FUSE`, `ENGRAM_ASYNC`, `copyless-residents`, `dspark-walk`).

## Capacidades

- Generación de texto y razonamiento en modo multimodal, con entrada de imagen y texto (pipeline `image-text-to-text`).
- Visión integrada mediante torre BF16 completa.
- Decodificación especulativa nativa con DSpark y verificación adaptativa por token.
- Soporte de contexto largo (hasta 512K tokens con KV en fp8 en la configuración TP4).
- Plantilla de chat DeepSeek-V4.1-Flash incrustada (formato minja) para diálogo multi-turno.
- Ejecución distribuida por tensor-parallel (TP2 y TP4) con paridad exacta de tensor-parallel (`tp-wire: exact`).
- Capacidades adicionales específicas del modelo base (tool calling, agentes, código o matemáticas): no disponibles en la información proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en GPUs AMD de gama profesional: el modelo puede desplegarse en 2x R9700 con 128 GiB de RAM y un contexto de 128K para asistencia con imágenes, sin necesidad de GPU de datacenter.
- Procesamiento de documentos largos con imágenes: con 512K de contexto en TP4, admite resúmenes y preguntas sobre documentos extensos que combinen texto y figuras en una sola pasada.
- Atención al cliente multi-turno: la plantilla de chat coherente con el modelo base permite mantener conversaciones largas con el contexto ampliado, y la concreción de concurrencia de 214,1 tok/s en c=4 hace viable varias sesiones simultáneas.
- Despliegue en entornos con GPU de consumo profesional: la decisión de no derramar expertos a NVMe elimina la penalización de E/S, y la configuración TP2 (58,3 tok/s de decodificación) resulta viable para prototipos y pruebas internas.
- Investigación sobre cuantización agresiva: el paquete incluye receta de cuantización, perfiles de enrutamiento y benchmarks, útil para replicar y comparar métodos de compresión a 1,83 bpw.
- Evaluación de decodificación especulativa nativa: la integración de DSpark y la cabeza de confianza permite medir la ganancia real de velocidad respecto a decodificación autoregresiva convencional en el mismo hardware.
- Generación de código y tareas de razonamiento en modo batch: los benchmarks del autor reportan velocidades por categoría (code 60,8 tok/s y reasoning 48,0 tok/s en TP2), útiles para procesos internos no interactivos.

## Benchmarks y rendimiento

La información suministrada no incluye resultados de benchmarks estándar contra terceros (MMLU, HumanEval, GSM8K u otros). Se ofrecen mediciones internas de rendimiento del motor y una métrica parcial de fidelidad de cuantización.

| Metrica (diferencia solo de la tabla Engram a `IQ4_NL` frente a E4M3 nativo en el mismo tronco a 1,83 bpw) | Valor |
|---|---|
| Perdida KLD media | 0,011615 |
| KLD p99 | 0,089795 |
| Acuerdo Top-1 | 94,71% |
| Perplejidad | 6,0148 (0,99789x frente a E4M3 en el mismo tronco) |

| Rendimiento (BetterBench 26.12.2.2, autor) | TP4 (4x R9700, 256 GiB RAM) | TP2 (2x R9700, 128 GiB RAM) |
|---|---|---|
| Decodificacion combinada | 130,2 tok/s | 58,3 tok/s |
| Concurrencia c=4 / c=8 | 214,1 / 232,4 tok/s (c=4/c=8) | 60,4 tok/s en c=4 |
| Prefill frio 16K | 6.640 tok/s | 3.127 tok/s |
| Prefill frio 32K | 7.213 tok/s | 3.569 tok/s |
| Prefill frio 64K | 7.613–7.710 tok/s | 3.629 tok/s |
| Latencia p99 / TTFT (5 pasadas, 512K) | 27,5 ms / 91,6 ms | no disponible |

Nota importante del autor: los valores de KLD de la tabla superior miden exclusivamente la diferencia de cuantización de la tabla Engram, no el modelo completo frente al checkpoint nativo.

## Requisitos de hardware

- VRAM: el contenedor ocupa 236,20 GiB; la configuración de referencia lo sirve en 128 GiB de VRAM (TP4 sobre 4x R9700) con 256 GiB de RAM sistema y expertos residentes parcialmente en RAM, sin derrame a NVMe; en TP2 son 64 GiB de VRAM y 128 GiB de RAM.
- GPU recomendadas: AMD Radeon AI PRO R9700 de 32 GiB (verificado en configuraciones 2x y 4x, arquitectura RDNA4). No se indican compatibilidades con NVIDIA A100, H100 ni RTX 4090 en la información disponible.
- ¿Cabe en GPU de consumo? No hay datos para RTX 4090 u otras tarjetas de consumo doméstico; la configuración mínima documentada son 2x R9700 con 64 GiB de VRAM combinada y 128 GiB de RAM.
- Motor de despliegue: Radiance v2.13.0 con TP4-Lab (ABI 53); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Consumo: verificado con límite estricto de 210 W y -70 mV.
- Latencia y throughput: 91,6 ms de TTFT y 27,5 ms de p99 en TP4 (512K, 5 pasadas); en TP2 la decodificación es de 58,3 tok/s a 210 W. El prefill frío de 64K es de 7.613–7.710 tok/s en TP4 y 3.629 tok/s en TP2.

## Comparativa con modelos similares

No se dispone de datos sobre modelos comparables en la información proporcionada. Como referencia interna, el propio autor menciona una versión V1 a 2,08 bpw, pero no se publican en esta ficha ni su tamaño exacto ni su rendimiento comparado.

## Limitaciones y advertencias

- Es una cuantización comunitaria (Pearcenator) del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`; la fidelidad respecto al checkpoint nativo no está verificada: el autor indica que una comparación KLD completa contra el modelo nativo está en curso.
- La ficha solo publica la métrica KLD de la tabla Engram, que no representa la derivación global del modelo cuantizado.
- Requiere el motor Radiance v2.13.0 (ABI 53) y TP4-Lab; no hay soporte documentado para motores estándar (vLLM, llama.cpp, Ollama, TGI) ni conversión a GGUF o safetensors.
- El formato `.rad` es propietario del ecosistema Radiance; la interoperabilidad con otros runtimes es nula sin transcodificación.
- Las configuraciones verificadas son específicas de RDNA4 (R9700) con límite de 210 W; no hay evidencia de funcionamiento en otras arquitecturas.
- El modo `v2.13.0` de GLP v3 (`hc_fold_pre_engram`) requiere `num-speculative-tokens: 0`, por lo que no puede usarse simultáneamente con DSpark.
- No se declaran los idiomas soportados; no se puede asumir un rendimiento multilingüe equilibrado sin datos.
- Licencia MIT heredada del modelo base; no incluye cláusulas de uso comercial restrictivas en la información proporcionada, aunque sí conviene revisar los términos del modelo original de DeepSeek.
- El riesgo de alucinación y los sesgos son los del modelo base, no evaluados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD
- Repositorio RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Imagen Docker: ghcr.io/pearcenator/radiance-tp4-lab:latest
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Configuracion TP4 (256 GiB): configs/tp4-ds41-256gib.yaml (incluida en el repo)
- Configuracion TP2 (128 GiB): configs/tp2-2x32gb-128gib-128k.yaml (incluida en el repo)
- Checksums: SHA256SUMS.txt (incluido en el repo)
