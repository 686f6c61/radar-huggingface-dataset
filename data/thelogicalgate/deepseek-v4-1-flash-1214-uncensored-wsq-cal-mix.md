# thelogicalgate/DeepSeek-V4.1-Flash-1214-Uncensored-WSQ-Cal-Mix

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-WSQ-Cal-Mix es una compilación cuantizada del checkpoint OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (763B parámetros totales según la model card), publicada por el usuario thelogicalgate. Se trata de una cuantización calibrada con la técnica propietaria WaveSpine Quantization (WSQ-Cal-Mix) orientada exclusivamente a Apple Silicon mediante el runtime MLX-Serve y un plugin nativo (`wsq.dylib`).

El objetivo del pack es hacer viable la inferencia de un modelo MoE de 763B parámetros en Macs de 128 GB sin swap, combinando cuantización agresiva de los expertos enrutados (2,53 bits por peso de media) con residencia híbrida en GPU y streaming asíncrono desde NVMe. El repositorio ocupa unos 369 GiB en disco y conserva sin poda los 384 expertos de las 40 capas, además de la torre de visión, las tablas Engram y las etapas de borrador DSpark.

Es relevante ahora porque demuestra una vía práctica de ejecutar modelos de escala frontera en hardware de consumo (Apple M5 Max de 128 GB), con métricas de fidelidad publicadas frente al checkpoint original de 763B y velocidades de decodificación de decenas de tokens por segundo. Su utilidad está, sin embargo, muy condicionada por la dependencia de un plugin de terceros y de una licencia de decodificador propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia deepseek_v41), con torre de visión, tablas Engram y etapas de borrador DSpark (MTP 0..2) |
| Parametros totales | 763B según la model card del pack; los metadatos del Hub reportan 6.785.043.154 parámetros de pesos completos |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada de forma explícita; pruebas publicadas de 512 a 16K tokens y recuperación exacta más allá de 17K; el ejemplo de uso arranca con `--ctx-size 32768` |
| Tipos de cuantizacion | Expertos enrutados: WSQ-Cal mixta a 2,53 bpw de media. Atención, expertos compartidos y `engram.wkv`: MXFP8 sin pérdida (`wo_a` en BF16). Borradores DSpark: expertos MXFP4 y atención/compartidos MXFP8. Embeddings: afín de 8 bits. Cabeza, visión, aligner, normas y routers: BF16/F32 sin pérdida. Tablas Engram: `engram-records-v1` sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo); el decodificador de referencia WSQ se distribuye bajo la WSQ Reference Decoder License |
| Formato de pesos | safetensors y ficheros binarios propios (`experts.bin`, `engram/`, `engram-token-map.u32`); librería `mlx-serve` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 763B parámetros con 40 capas y 384 expertos enrutados por capa, sin poda en esta compilación. Sobre esa base, el pack introduce tres componentes adicionales: una torre de visión con su aligner, tablas de hash Engram (dos capas, `layer-01.bin` y `layer-14.bin`, más un mapa de tokens de 32 bits) y tres etapas de borrador DSpark (`mtp.0..2`) para decodificación especulativa. La cuantización WSQ-Cal asigna precisión mixta por capa y por proyección, con mayor precisión en capas sensibles y proyecciones down; la calibración se realizó con un conjunto disjunto de los tokens de evaluación.

No se dispone de información sobre el entrenamiento del modelo base: número de tokens, composición del dataset, uso de RLHF o DPO, ni detalles del proceso de destilación o ajuste. El pack en sí no es un modelo entrenado, sino una cuantización calibrada del checkpoint OpenUncensored. La innovación técnica destacable es el esquema de residencia híbrida: las filas de expertos calientes se fijan en VRAM mediante LRU y las frías se transmiten de forma asíncrona desde NVMe con `F_NOCACHE`, lo que permite mantener 145-200 de las 384 filas por capa en GPU en un Mac de 128 GB con un límite de memoria cableada de Metal elevado.

## Capacidades

- Generación de texto y razonamiento en dominios técnicos, con métricas de fidelidad publicadas en código, STEM y prosa.
- Generación de código: la evaluación de fidelidad incluye Python mantenido fuera de calibración con 93,31% de acuerdo top-1 frente al modelo de 763B.
- Razonamiento matemático y STEM: la evaluación cubre MMLU dev y GSM8K test con 90,12% de acuerdo top-1.
- Capacidades de visión: la torre de visión y el aligner se conservan en BF16 sin pérdida.
- Decodificación especulativa integrada mediante las tres etapas DSpark, con rondas de verificación de 6 tokens.
- Recuperación de contexto largo: 100% de acierto exacto en Needle-in-a-Haystack más allá de 17K tokens y 6/6 comprobaciones de contexto entre 512 y 16K.
- Soporte de tool calling y agentes: la model card incluye recomendaciones específicas para frameworks de agentes (Hermes, agentes de código), aunque no detalla el formato de llamada a herramientas.
- Multilingüismo: no disponible.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac de 128 GB: el modelo puede mantener sesiones de programación con contexto de 32K tokens y decodificación de 25-31 tok/s en prompts técnicos densos, sin depender de la nube ni de GPUs dedicadas.
- Agentes autónomos de múltiples pasos: las etapas DSpark aceleran la generación de planes y llamadas a herramientas, y el soporte de contexto largo permite arrastrar el historial completo de la tarea. La model card advierte de que peticiones laterales al mismo servidor pueden expulsar la caché KV de prefijo.
- Análisis de documentos extensos con recuperación exacta: con 100% en Needle-in-a-Haystack más allá de 17K tokens, es adecuado para resumir o consultar contratos, informes técnicos y bases de código de gran tamaño en una sola pasada.
- Investigación en seguridad y alineamiento: al tratarse de una variante "uncensored", sirve para estudiar comportamientos sin filtros de rechazo y comparar la fidelidad de la cuantización frente al checkpoint original.
- Evaluación de técnicas de cuantización extrema: el pack publica KLD, perplejidad y acuerdo top-1 frente al modelo de 763B, por lo que es un caso de estudio reproducible de cuantización a 2,53 bpw en expertos MoE.
- Pipelines de visión y lenguaje en local: la torre de visión preservada permite tareas de descripción de imágenes o extracción de información de capturas y documentos escaneados sin salir del equipo.
- Prototipado de aplicaciones MLX: al estar integrado en MLX-Serve, sirve para validar flujos de inferencia en Apple Silicon antes de migrar a despliegues en servidor.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente al checkpoint upstream de 763B sobre 9.198 tokens estrictamente fuera de calibración (18×512):

| Dominio | Tokens | KLD medio | KLD mediano | Acuerdo top-1 | PPL upstream 763B | PPL WSQ-Cal-Mix |
|---|---:|---:|---:|---:|---:|---:|
| Código (Python) | 3.066 | 0,0567 | 0,0045 | 93,31% | 6,46 | 6,11 |
| STEM / razonamiento (MMLU dev + GSM8K test) | 3.066 | 0,1403 | 0,0021 | 90,12% | 4,49 | 4,16 |
| Prosa (WikiText-103 test) | 3.066 | 0,1553 | 0,0047 | 90,25% | 2,40 | 2,57 |
| Global | 9.198 | 0,1174 | 0,0037 | 91,23% | 4,12 | 4,03 |

El autor advierte de que la perplejidad bruta en turnos de plantilla de chat puede reflejar colas de probabilidad más suaves en tokens de cambio de rol, y que las métricas primarias de fidelidad son la KLD directa y el acuerdo top-1.

Rendimiento medido en Apple M5 Max de 40 núcleos GPU y 128 GB con MLX-Serve v26.12.4 y `wsq.dylib` v1.1.1:

| Métrica | Valor |
|---|---|
| Tiempo de carga | ~24 s en frío, ~5 s en caliente; 0,00 MB de swap |
| Prefill a ~1K tokens | 366 tok/s (TTFT 3,36 s) |
| Prefill a ~4,8K tokens | 942 tok/s (TTFT 5,08 s) |
| Prefill a ~19K tokens | 1.223 tok/s (TTFT 15,5 s) |
| Decodificación con DSpark | 25-31+ tok/s en prompts técnicos densos, hasta 50+ tok/s en rondas de alta aceptación |
| Ronda de verificación DSpark | ~123 ms por 6 tokens en las 40 capas |
| Comprobaciones de contexto | 6/6 superadas entre 512 y 16K; 100% exacto en Needle-in-a-Haystack a 17K+ |
| Memoria residente | ~70-95 GiB RSS; 145/384 filas calientes en prompt y 165/384 en decodificación a 32K |

## Requisitos de hardware

- VRAM estimada: el pack requiere un Mac con al menos 128 GB de memoria unificada; la residencia en GPU es de ~70-95 GiB RSS con 145-200 de las 384 filas de expertos fijadas en VRAM.
- GPU recomendadas: Apple Silicon de la familia M5 (medido en M5 Max de 40 núcleos GPU); el plugin `wsq.dylib` v1.1.2+ declara compatibilidad universal M1-M5.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.): el diseño depende del streaming NVMe y de la memoria unificada de Apple Silicon.
- Disco: ~369 GiB de espacio libre para el repositorio completo, con streaming asíncrono `F_NOCACHE` desde NVMe.
- Ajuste del sistema: se recomienda elevar el límite de memoria cableada de Metal con `sudo sysctl iogpu.wired_limit_mb=114688`.
- Despliegue: exclusivamente MLX-Serve v26.12.4+ con el plugin `wsq.dylib` v1.1.0+ (v1.1.2+ recomendado). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; TTFT de ~5 s en contexto de 5K y ~15,5 s a 19K, con decodificación de 25-50+ tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-WSQ-Cal-Mix | 763B (MoE, 40 capas × 384 expertos) | 32K en el ejemplo de uso; pruebas hasta 17K+ | MIT (modelo) + WSQ Reference Decoder License (decodificador) | Hugging Face, 492 descargas, 1 like | Solo Apple Silicon con MLX-Serve y plugin propietario |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | 763B | no disponible | no disponible | Hugging Face (modelo base) | Checkpoint sin cuantizar; requiere hardware de servidor |
| Otros modelos de la familia DeepSeek-V4.1 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información sobre modelos comparables alternativos en la documentación facilitada.

## Limitaciones y advertencias

- Dependencia crítica de un plugin de terceros (`wsq.dylib`) con licencia propia de decodificador y patente pendiente; sin él el pack no es utilizable.
- El modelo base es una variante "uncensored", por lo que no incorpora filtros de rechazo y puede generar contenido sensible; requiere controles propios en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o seguridad; las métricas disponibles son de fidelidad a la cuantización, no de calidad factual.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- La caché KV de prefijo de `deepseek_v41` en MLX-Serve es de una sola ranura (`max-concurrent=1`); peticiones laterales al mismo servidor pueden expulsar la caché y degradar el TTFT.
- El rendimiento medido corresponde a un M5 Max de 128 GB con ajuste del límite de memoria cableada; en equipos con menos memoria o sin el ajuste, la tasa de acierto de caché y la velocidad caerán.
- El tamaño del repositorio (~369 GiB) y el streaming desde NVMe implican requisitos de almacenamiento y latencia de disco que pueden afectar al rendimiento en frío.
- Los metadatos del Hub reportan 6.785.043.154 parámetros de pesos completos, en contradicción con los 763B de la model card; conviene verificar la cifra antes de planificar recursos.
- La licencia MIT del modelo no cubre necesariamente el decodificador WSQ, que se rige por su propia licencia; revisar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/thelogicalgate/DeepSeek-V4.1-Flash-1214-Uncensored-WSQ-Cal-Mix
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Repositorio del plugin WSQ para MLX-Serve: https://github.com/thelogicalgate/wsq-mlx-serve
