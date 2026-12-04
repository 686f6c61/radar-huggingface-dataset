# rkcth/Qwen4-35B-A3B-Radiance-IQ8R

## Resumen

Qwen4-35B-A3B-Radiance-IQ8R es una cuantización INT8 del modelo Qwen4-35B-A3B, un MoE híbrido de 35.000 millones de parámetros totales y 3.000 millones activos desarrollado por Alibaba Qwen. La cuantización la publica el usuario rkcth bajo el formato propietario `.rad` del motor de inferencia Radiance, aplicando una receta W8A8 con rotación Hadamard (transformada de Walsh-Hadamard de 128 puntos) sobre los pesos en BF16 originales. El resultado es un contenedor único de 54,88 GiB que reduce la huella de pesos en GPU a unos 36,6 GiB, manteniendo la tabla PLE n-gram (19,07 GiB) mapeada en RAM del host.

El modelo base emplea una arquitectura híbrida de 40 capas que combina Gated DeltaNet y QSA con un MoE de 256 expertos enrutados (top-8), HyperConn con `hc_count=4`, tabla PLE n-gram, contexto nativo de 1 millón de tokens y cabecera MTP de draft especulativo. La cuantización preserva la cabecera MTP (`u2`, 3 tokens especulativos en RDNA4) y el soporte de tool calling nativo.

Su relevancia inmediata es que ofrece un único contenedor compatible con AMD RDNA4 (`gfx1201`) y NVIDIA Blackwell (`sm_120`), con benchmarks verificados en hardware real (2× Radeon AI PRO R9700 y 1× RTX PRO 6000 Blackwell). Es una opción para desplegar un MoE de 35B con contexto largo en GPUs de 96 GB o en configuraciones de doble GPU de 32 GB, sin recurrir a formatos GGUF ni a motores de inferencia convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas, Gated DeltaNet + QSA (3:1), 256 expertos enrutados top-8, HyperConn `hc_count=4`, tabla PLE n-gram, cabecera MTP |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (top-8 de 256 expertos) |
| Longitud de contexto | 1M tokens nativo; `max-model-len` configurable (131072 en los ejemplos de la model card) |
| Tipos de cuantizacion | W8A8 INT8 con rotación Hadamard (`fwht128`, `group=128`, `scale=bf16`, `clamp=sym`, `rule=search`); HyperConn en BF16; PLE en `fp8_e4m3`; MTP en `u2` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance), 54,88 GiB / 58.922.871.464 bytes; receta en `qwen4-35b-a3b-i8.recipe` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido MoE de 40 capas que intercala capas Gated DeltaNet y QSA en proporción 3:1, con 256 expertos enrutados y activación top-8 (3B parámetros activos por token). Incorpora HyperConn con `hc_count=4`, una tabla PLE n-gram para modelado de n-gramas, contexto nativo de 1 millón de tokens y una cabecera MTP (multi-token prediction) para decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

La cuantización Radiance IQ8R aplica rotación Hadamard (`fwht128`) antes de la cuantización INT8 por grupos de 128 con escala BF16 y recorte simétrico, tanto en expertos enrutados (capas 0-39 y MTP L40) como en lineales del tronco y expertos compartidos. Los mixers HyperConn se mantienen en BF16 (~0,68 GiB) para garantizar compatibilidad cruzada entre RDNA4 y Blackwell. El `lm_head` se cuantiza sin rotación, la tabla PLE se almacena en `fp8_e4m3` con escala exacta `5,126953125e-3` y la cabecera MTP en `u2`. La receta exacta está incluida en el repositorio y la integridad se verifica con `sha256sum -c SHA256SUMS`.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (verificado: thinking ON produce `77`, thinking OFF produce `391` en la prueba funcional).
- Generación de código (smoke test de code-gen superado en RTX PRO 6000 Blackwell).
- Tool calling / function calling nativo (verificado: `get_weather({"city":"Tokyo"})`).
- Decodificación especulativa mediante cabecera MTP nativa (3 tokens draft en RDNA4).
- Recuperación en contexto largo (needle recall verificado a 2,5K tokens; contexto nativo de 1M).
- Salida estructurada JSON (306,9 tok/s en decodificación estructurada).
- Decodificación greedy determinista (3 ejecuciones bit-idénticas verificadas).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente automatizada:** el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar; el tool calling nativo facilita integraciones con sistemas de ticketing y CRM.
- **Generación de código en producción:** el soporte de tool calling y la salida JSON estructurada permiten integrarlo en pipelines de CI/CD para generación de parches, revisión automatizada y ejecución de comandos vía function calling.
- **Procesamiento de documentos largos:** con contexto nativo de 1M tokens y needle recall verificado, es adecuado para resumen y extracción de información en contratos, informes o expedientes completos en una sola pasada.
- **Agentes multi-paso:** la cabecera MTP y la decodificación especulativa reducen la latencia por token (232,7 tok/s en prosa, 306,9 tok/s en JSON), lo que hace viable bucles de razonamiento y llamadas a herramientas encadenadas.
- **Despliegue en infraestructura AMD:** es uno de los pocos contenedores que corre nativamente en RDNA4 (`gfx1201`), lo que permite aprovechar clústeres de Radeon AI PRO R9700 sin depender de CUDA.
- **Servicio concurrente de baja latencia:** con 8 secuencias concurrentes y 781,6 tok/s agregados en 2× R9700, es apto para servir a varios usuarios simultáneos con TTFT de 22-27 ms en decodificación.
- **Investigación en cuantización:** la receta W8A8 con rotación Hadamard y el evaluador KLD incluido permiten estudiar el impacto de la cuantización INT8 frente al BF16 de referencia.

## Benchmarks y rendimiento

La model card incluye benchmarks verificados en hardware real, pero los datos de calidad de cuantización (KL vs BF16, top-1 agreement, PPL) figuran como "measuring (updating shortly)" y no están disponibles.

Rendimiento en 2× AMD Radeon AI PRO R9700 (`gfx1201`, `tp: 2`, KV `i8`, MTP 3 drafts):

| Carga de trabajo | Métrica | Resultado verificado |
|---|---|---:|
| Decodificación prosa `c=1` (256 tok) | Throughput | 232,7 tok/s (TTFT 22,2 ms) |
| Decodificación JSON estructurado `c=1` (256 tok) | Throughput | 306,9 tok/s (TTFT 27,5 ms) |
| Prefill contexto 2,5K `c=1` | Throughput | 13.052,5 tok/s (TTFT 191,7 ms) |
| Agregado concurrente `c=8` (2.048 tok) | Throughput | 781,6 tok/s |

Datos operativos: tiempo de arranque 17,54 s; 18,28 GiB/card de pesos; 11,44 GiB/card de KV cache (1.763.492 tokens KV, 13,5 sesiones completas de 128K); tabla PLE de 19,07 GiB en RAM del host. Verificado funcionalmente también en 1× NVIDIA RTX PRO 6000 Blackwell (`sm_120`, `tp: 1`, 38,2 GiB VRAM) con pruebas de greedy, thinking, code-gen y tool calling superadas.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** ~36,6 GiB de pesos en GPU en total (18,28 GiB/card con `tp: 2`); KV cache adicional de 11,44 GiB/card con `i8` para 1.763.492 tokens; tabla PLE de 19,07 GiB mapeada en RAM del host por defecto.
- **GPU recomendadas:** 2× AMD Radeon AI PRO R9700 (32 GB cada una, `tp: 2`) o 1× GPU de 96 GB (`tp: 1`); verificado también en 1× NVIDIA RTX PRO 6000 Blackwell (38,2 GiB VRAM).
- **Consumer GPU:** no cabe en GPUs de consumo de 24 GB; requiere al menos ~37 GiB de VRAM para pesos en `tp: 1`, o dos GPUs de 32 GB en `tp: 2`.
- **Opciones de despliegue:** exclusivamente el motor Radiance (contenedor `.rad`), compilado desde github.com/rkcth/radiance o mediante contenedor precompilado. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** TTFT de 22,2 ms (prosa) y 27,5 ms (JSON) en `c=1`; 232,7-306,9 tok/s de decodificación; 13.052,5 tok/s de prefill; 781,6 tok/s agregados con 8 secuencias concurrentes; arranque en 17,54 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ8R (este) | 35B totales / 3B activos | 1M nativo | `.rad` / Radiance | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (BF16 base) | 35B totales / 3B activos | 1M nativo | safetensors / varios | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Radiance-IQ4R-v4 | 35B totales / 3B activos | 1M nativo | `.rad` / Radiance | Apache 2.0 | Hugging Face, ~21,5 GiB pesos |
| Qwen4-35B-A3B-Radiance-IQ3R-v4 | 35B totales / 3B activos | 1M nativo | `.rad` / Radiance | Apache 2.0 | Hugging Face, ~17,5 GiB pesos |

Las variantes IQ4R-v4 e IQ3R-v4 reducen la huella de pesos a ~21,5 GiB y ~17,5 GiB respectivamente, a costa de mayor pérdida de calidad (KL aún no publicada). La versión BF16 base requiere más VRAM pero no depende del motor Radiance. No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento entre estas variantes.

## Limitaciones y advertencias

- **Dependencia de motor propietario:** el contenedor `.rad` solo funciona con Radiance; no hay conversión disponible a GGUF, safetensors ni otros formatos estándar.
- **Calidad de cuantización no publicada:** los valores de KL vs BF16, top-1 agreement y PPL figuran como "measuring" en la model card, por lo que no se puede evaluar la degradación real frente al modelo original.
- **Sesgos:** no disponible en la información proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- **Alucinación:** no se han publicado evaluaciones de tasa de alucinación para esta cuantización.
- **Idiomas:** no se especifican los idiomas soportados en la información disponible.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del motor Radiance por separado.
- **Madurez del ecosistema:** el repositorio tiene 0 descargas y 1 like, y la verificación se limita a pruebas funcionales y de throughput; no hay validación independiente de calidad.
- **Hardware restringido:** requiere GPUs AMD RDNA4 (`gfx1201`) o NVIDIA Blackwell (`sm_120`); no funciona en arquitecturas anteriores.
- **Tabla PLE en RAM:** los 19,07 GiB de la tabla n-gram se mapean en RAM del host por defecto, lo que exige memoria del sistema suficiente además de la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ8R
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Radiance: https://github.com/rkcth/radiance
- Variante IQ4R-v4: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4
- Variante IQ3R-v4: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ3R-v4
