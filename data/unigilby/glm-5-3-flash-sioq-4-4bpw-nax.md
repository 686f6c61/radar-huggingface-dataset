# unigilby/GLM-5.3-Flash-SiOQ-4.4bpw-nax

## Resumen

GLM-5.3-Flash-SiOQ-4.4bpw-nax es una cuantización mixta del modelo multimodal zai-org/GLM-5.3-Flash, publicada por el usuario unigilby bajo licencia MIT. No se trata de un modelo nuevo, sino de un paquete de pesos en formato propietario SiOQ0001 v0.8.0, pensado específicamente para ejecutarse en Apple Silicon de gama alta (M5 Ultra con 256 GB de memoria unificada y Metal 4.1 NAX) mediante el runtime TensorFold. El objetivo es reducir el peso del modelo a aproximadamente 4,5 bits por peso (4.505 bpw) manteniendo la fidelidad numérica respecto al BF16 original, evitando la doble cuantización que se produciría al partir de pesos ya cuantizados en FP8.

El modelo base es un transformer de tipo MoE (mezcla de expertos) con capacidades de visión (pipeline image-text-to-text), según indican las etiquetas del repositorio. La cuantización afecta a 321.323B parámetros totales y se empaqueta en 12 shards de 16 KiB alineados, con 168,52 GiB de pesos y un footprint en RAM de GPU cableada de 191,8 GiB. La relevancia de esta ficha radica en que documenta una receta de cuantización muy específica para hardware Apple, con métricas de rendimiento verificadas y un ecosistema de herramientas (TensorFold, drafter DFlash2) que condicionan por completo su uso.

El repositorio tiene un tamaño de 181 GB y solo 14 descargas en el momento de la consulta, lo que indica una adopción muy temprana y un público objetivo reducido: desarrolladores con estaciones de trabajo Apple M5 Ultra. No se dispone de información sobre idiomas soportados ni de la model card del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capacidades de visión; formato de pesos SiOQ0001 v0.8.0 |
| Parametros totales | 321.323B |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configuración `--context 1048576`) |
| Tipos de cuantizacion | Mixta: HINT4 en 288 tensores de expertos MoE enrutados; HINT8 en 529 tensores densos/KDA/expertos compartidos/lm_head; INT8 sin rotar en `embed_tokens` y `kv_proj` MLA; BF16 sin pérdida en pesos de visión; precisión efectiva 4,505 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | SIOQ0001 v0.8.0 (12 shards `.sioq`, 0 archivos `.safetensors`) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer MoE con módulos de atención MLA (Multi-head Latent Attention) y componentes KDA, según se desprende de la receta de cuantización del autor (menciona tensores `kv_proj` de MLA, tensores KDA y expertos compartidos). La model card no detalla el número de parámetros activos, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles en esta ficha.

La innovación técnica principal de esta publicación no está en el entrenamiento, sino en el proceso de cuantización: un stream-quantize directo desde BF16 real (no desde FP8), con rotación Hadamard directa a INT8 (`HINT4` y `HINT8`) y una semilla de rotación (`rot_seed_right=0x510c000800000001`). El autor reporta paridad de 0 bytes entre los modos `plain`, `MTP`, `DFlash2` y concurrencia `c=3`, lo que sugiere que la decodificación especulativa no altera la salida. El runtime TensorFold incorpora caché de prefijo asíncrona en NVMe (`.sioq-kv`), cabeza draft Q4, vocabulario draft por rango de script y muestreo especulativo con Gumbel correlacionado.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text), con soporte de visión según el pipeline declarado.
- Razonamiento y matemáticas: la suite de calidad reporta 96/100 en gsm8k y 82/100 en mmlu.
- Seguimiento de instrucciones: 20/20 en la categoría `instructions` de la suite de calidad.
- Contexto largo: 8/8 en la categoría `long_context`, con ventana configurable de hasta 1.048.576 tokens.
- Generación de código: el autor reporta velocidad de decodificación específica para código (90,48 tok/s en `c=1` con T=1,0).
- Decodificación especulativa mediante drafter externo DFlash2 (incoai/GLM-5.3-Flash-DFlash2), con cuantización en runtime a 4 bits.
- Modo thinking desactivable (la suite de calidad se ejecutó con `thinking=off`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo Apple M5 Ultra: el paquete está diseñado para ejecutarse con TensorFold sobre Metal 4.1 NAX con 256 GB de memoria unificada, lo que permite servir un modelo de 321B parámetros en local sin GPUs dedicadas. Es adecuado porque el footprint cableado (191,8 GiB) cabe en esa configuración.
- Procesamiento de documentos largos y conversaciones multi-turno: con 1.048.576 tokens de contexto y caché de prefijo en NVMe, se pueden mantener sesiones extensas con recarga de prefijo en 49,29 ms (aceleración de 13,7× en TTFT en frío), útil para asistentes sobre corpus grandes.
- Generación de código en flujos de desarrollo: el modelo alcanza 90,48 tok/s en decodificación de código a T=1,0 y 97,65 tok/s en greedy con DFlash2, lo que lo hace viable para autocompletado y revisión de código en local.
- Razonamiento matemático y resolución de problemas: con 96/100 en gsm8k en la suite del autor, puede emplearse en tutoría o verificación de cálculos, aunque conviene validar con benchmarks independientes.
- Tareas de visión por computador con entrada imagen-texto: el pipeline image-text-to-text y los pesos de visión en BF16 sin pérdida permiten descripción de imágenes, extracción de información de capturas o documentos escaneados.
- Servicio concurrente de tres streams: el autor verifica 108,71 tok/s con `c=3` y paridad exacta de salida, adecuado para pequeños equipos que compartan una única estación Apple M5 Ultra.
- Evaluación y experimentación con cuantización: investigadores interesados en formatos SiOQ pueden usar este paquete como referencia reproducible de una receta HINT4/HINT8 con métricas publicadas.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y se midieron en Apple M5 Ultra (256 GB, Metal 4.1 NAX) con `--parallel 3 --context 1048576` y el drafter DFlash2 sin modificar.

| Metrica | Resultado verificado | Notas |
|---|---:|---|
| Decodificación T=1,0 c=1 (código / chat) | 90,48 / 79,25 tok/s | top_p=0,95, Gumbel correlacionado β=1,0 |
| Decodificación greedy T=0 c=1 con DFlash2 (código / chat) | 97,65 / 80,39 tok/s | ARITH: 126,5 tok/s (+11,5%) |
| Decodificación greedy T=0 c=1 sin drafter | 58,78 / 58,75 tok/s | referencia `--no-drafts` |
| Concurrencia greedy T=0 c=3 | 108,71 tok/s | 3 streams, paridad exacta de 0 bytes |
| Prefill en frío (pp4,5K) | 2.180,0 tok/s | +7,0% frente al pack affine anterior |
| Carga en frío / RAM cableada | 31,5 s (28,0 s mmap) / 191,8 GiB | −3,6 GiB de RAM y −4,81 GiB de disco frente al pack anterior |
| Recarga de prefijo NVMe en frío (4K) | 49,29 ms | 13,7× de aceleración en TTFT; 217,52 MiB |
| Suite de calidad (228 ítems) | 206/228 (90,4%) | T=0, thinking off, 166,4 s |
| gsm8k / mmlu / instructions / long_context | 96/100 / 82/100 / 20/20 / 8/8 | — |

No se han publicado resultados de benchmarks independientes (MMLU completo, HumanEval, etc.) en la información disponible; las cifras anteriores proceden de la suite propia del autor y deben interpretarse como indicativas.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 191,8 GiB cableados en GPU según el autor, con un límite de carga configurable (`GLM_LOAD_LIMIT_GB=240`).
- Hardware objetivo: Apple M5 Ultra con 256 GB de memoria unificada y Metal 4.1 NAX. No se documenta soporte para otras GPUs.
- GPU consumer: no cabe en ninguna GPU consumer convencional (RTX 4090, 24 GB) ni en configuraciones multi-GPU estándar sin adaptaciones del runtime; el formato está atado a Apple Silicon.
- Opciones de despliegue: exclusivamente TensorFold (rama `sioq`), compilado con Zig 0.17.0 mediante `zig build native -Doptimize=ReleaseFast`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 181 GB de repositorio; se recomienda NVMe para aprovechar la caché de prefijo `.sioq-kv` (hasta 8 GiB configurables).
- Latencia y throughput: 90,48 tok/s en decodificación de código a T=1,0; 108,71 tok/s con 3 streams concurrentes; 2.180 tok/s de prefill; TTFT en frío de 159 ms tras recarga de prefijo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-SiOQ-4.4bpw-nax (este) | 321,323B totales | 1.048.576 | MIT | SIOQ0001, TensorFold en Apple M5 Ultra | Cuantización mixta 4,505 bpw; métricas del autor |
| zai-org/GLM-5.3-Flash (base) | 321,323B totales | no disponible | no disponible | BF16 original | Modelo de referencia sin cuantizar |
| incoai/GLM-5.3-Flash-DFlash2 | 2,182 GiB BF16 | no disponible | Apache-2.0 | Drafter especulativo | Complemento, no alternativa completa |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada; la comparativa con alternativas de tamaño similar queda como no disponible.

## Limitaciones y advertencias

- Dependencia total del runtime TensorFold y de Apple Silicon M5 Ultra: no es un checkpoint portable a otras plataformas ni a frameworks estándar como transformers, vLLM o llama.cpp.
- El formato SIOQ0001 v0.8.0 no contiene archivos `.safetensors`, lo que dificulta la inspección, conversión o reutilización con herramientas convencionales.
- Las métricas de calidad y rendimiento proceden de la suite propia del autor (228 ítems) y no de evaluaciones independientes; el tamaño de la muestra limita la significación estadística.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación en la información disponible.
- Sesgos conocidos: no disponibles en la documentación proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- La licencia MIT se aplica al paquete de cuantización, pero las condiciones del modelo base zai-org/GLM-5.3-Flash no se detallan en la información proporcionada; conviene verificar la licencia upstream antes de uso comercial.
- El drafter DFlash2 es un componente externo con licencia Apache-2.0 y debe descargarse por separado desde su repositorio upstream.
- La adopción es muy baja (14 descargas, 0 likes), por lo que no hay validación comunitaria ni informes de errores independientes.
- El uso de `--context 1048576` con `--parallel 3` exige 191,8 GiB cableados; configuraciones menores pueden degradar el rendimiento o fallar.

## Enlaces

- Repositorio del modelo: https://huggingface.co/unigilby/GLM-5.3-Flash-SiOQ-4.4bpw-nax
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Drafter especulativo: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Runtime TensorFold: https://github.com/gilby/TensorFold
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
