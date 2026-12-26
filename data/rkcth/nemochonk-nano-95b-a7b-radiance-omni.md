# rkcth/NemoChonk-Nano-95B-A7B-Radiance-Omni

## Resumen
NemoChonk-Nano-95B-A7B-Radiance-Omni es un paquete de pesos cuantizados en formato `.omni` v1.0 ("Radiance Omni") del modelo multimodal NemoChonk-Nano-95B-A7B, construido sobre `mistralai/NemoChonk-Nano-95B-A7B-Preview` con el drafter DFlash2 de `tlwu` y vision Pixtral. Lo publica el usuario rkcth en Hugging Face y se integra en el runtime Radiance Omni v3.2.0, orientado a inferencia de bajo consumo de VRAM con decodificacion especulativa.

El modelo es un transformer Mixture-of-Experts (MoE) con 95B parametros totales y 7B activos, tarea image-text-to-text, y cuantizacion IQ8R con KV cache en FP8. Su interes inmediato es que reduce el tamano del `.omni` en 1,01 GiB respecto a la version v3.1.1 (MTP-3), amplia la capacidad de KV en TP=2 FP8 un 29,18 % (hasta 965 872 tokens) y acelera la generacion en todos los niveles de hardware, con hasta 674,68 tok/s en `c=8`.

No hay documentacion publicada sobre la longitud de contexto nativa, los idiomas soportados ni la arquitectura interna mas alla de las etiquetas del repo, por lo que esos campos se marcan como "no disponible".

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision Pixtral; decodificacion especulativa DFlash2 (`d=3`, `block=4`, cabezal `u2`) |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible (cap. verificada de KV en `TP=2 fp8`: 965 872 tokens) |
| Tipos de cuantizacion | IQ8R para pesos, FP8 para KV cache; bundle `.omni` v1.0 de 54,15 GiB |
| Idiomas soportados | no disponible (incluye perfiles `prose_en` y `prose_de`) |
| Licencia | `mistral-5-ecosystem-open-weight` (licencia "other") |
| Formato de pesos | `.omni` v1.0 (fichero unico autocontenido, 58 147 722 048 B) |
| Pipeline | image-text-to-text |
| Libreria / runtime | Radiance Omni v3.2.0 |
| Tamano del repo | 176,6 GB |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` y `tlwu/NemoChonk-Nano-95B-A7B-DFlash2` |

## Arquitectura y entrenamiento
Arquitectura Mixture-of-Experts de 95B parametros totales con 7B activos, con encoder de vision Pixtral para entrada imagen-texto. El paquete anade un drafter denso DFlash2 causal de `tlwu` (`d=3`, bloque 4, cabezal `u2`) residente en VRAM, que sustituye al esquema MTP-3 de captura serial. Ademas incorpora "GDP 3-Copy Anchor" y cuatro perfiles HATS seleccionables por peticion mediante el campo `"control_vector"`: `auto` (por defecto), `auto_uncensored`, `prose_en` y `prose_de`.

No hay informacion publicada en la ficha sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. El ajuste de rendimiento descrito corresponde al procedimiento de cuantizacion IQ8R con empaquetado `.omni` v1.0 y al drafter DFlash2, no a un entrenamiento propio del autor del bundle. El paquete esta verificado por SHA-256 (`1d1930fa5e44e1202587da8638f1f7538aeb4658c3b641f67261eeb49d23c0ea`).

## Capacidades
- Generacion de texto y razonamiento multimodal (entrada imagen y texto, salida de texto).
- Razonamiento matematico: 96,67 % AIME segun QualityBench.
- Seguimiento de instrucciones: 93,72 % IFEval.
- Generacion de codigo: 79,43 % LCB6 (LiveCodeBench 6).
- Contratos de tool calling: 100/100 correctos, sin fugas de tokenizador Tekken.
- Uso de `control_vector` por peticion con cuatro perfiles HATS (`auto`, `auto_uncensored`, `prose_en`, `prose_de`).
- Decodificacion especulativa DFlash2 para acelerar la generacion en hardware con memoria en niveles (tiered).
- Soporte de KV cache en FP8 con alta capacidad de contexto en configuraciones `TP=2`.
- Compatibilidad anunciada con GPU AMD (ROCm, RDNA4) y NVIDIA (Ada, Blackwell).

## Casos de uso
- Atencion al cliente automatizada: con hasta 965 872 tokens de KV en `TP=2 fp8`, permite sesiones multi-turno muy largas o incorporar historial completo e imagenes de producto; los perfiles `prose_en` y `prose_de` ajustan el registro por idioma.
- Generacion de codigo asistida en editorial: los 79,43 % en LCB6 y los 100/100 contratos de tool calling permiten integraciones con pipelines CI/CD donde el modelo invoca herramientas de formateo, linter y ejecucion de tests.
- Analisis de documentos con imagenes: la pipeline `image-text-to-text` (vision Pixtral) sirve para extraer campos de facturas, capturas o diagramas en flujos documentales automatizados.
- Agentes multi-paso con presupuesto de VRAM ajustado: el MoE A7B activa solo 7B parametros por token, por lo que cabe en GPUs de 16-32 GB con memoria en niveles y mantiene `48-112 tok/s` segun el nivel reportado.
- Despliegue en estaciones con GPU AMD: los tags del repo cubren ROCm y RDNA4, lo que permite ejecutar el modelo en hardware Radeon (p. ej. R9700 en `TP=2`) con 231,93 tok/s en `c=1`.
- Servicio de alto rendimiento con batching: en `TP=2 fp8` y `c=8` se alcanzan 674,68 tok/s, y con `c=4` 520,99 tok/s, adecuado para endpoints con concurrencia moderada.
- Inferencia sobre problemas matematicos: el 96,67 % en AIME lo hace apto para asistentes tecnicos o tutores con evaluacion de razonamiento simbolico.
- Perfiles tematicos en generacion creativa: el perfil `prose_en` mejora la prosa en un 14,6 % en `c=1` segun la ficha, util para tareas editoriales en ingles y aleman.

## Benchmarks y rendimiento
Resultados publicados por el autor (QualityBench y BetterBench 26.12.2.2, hardware `2× R9700`, `TP=2`, `fp8` KV):

| Metrica | Resultado |
|---|---|
| QualityBench promedio | 77,79 % |
| AIME | 96,67 % |
| IFEval | 93,72 % |
| LiveCodeBench 6 (LCB6) | 79,43 % |
| Contratos de tool calling | 100/100 (0 fugas Tekken) |
| BetterBench `c=1` | 231,93 tok/s (+6,99 % vs Stock 216,78) |
| BetterBench `c=4` | 520,99 tok/s (+4,23 %) |
| BetterBench `c=8` | 674,68 tok/s (+3,09 %) |
| Tier 1× 32 GB (tiered) | 112,51 tok/s (+5,8 % vs 106,34) |
| Tier 1× 16 GB (tiered) | 48,77 tok/s (+6,9 % vs 45,64) |
| Ganancia `c=1` prosa | +14,6 % |
| Ganancia contexto largo 22,5K | +11,8 % |

No se han publicado resultados de comparacion frente a modelos de referencia (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware
- VRAM segun el bundle `.omni` v1.0: 54,15 GiB en disco (58 147 722 048 bytes); con memoria en niveles (tiered) se ha medido ejecucion en niveles de 16 GB y 32 GB.
- GPUs recomendadas: `2× AMD Radeon R9700` en `TP=2` con KV FP8 (231,93 tok/s en `c=1`); se anuncia compatibilidad con NVIDIA Ada y Blackwell, tambien con AMD ROCm/RDNA4.
- Cabe en GPU de consumo con memoria en niveles: configuracion de 16 GB alcanza 48,77 tok/s y la de 32 GB 112,51 tok/s.
- Opciones de despliegue: runtime Radiance Omni v3.2.0 (`install.sh --native --version v3.2.0` y `radiance-omni run nemochonk`). En la informacion disponible no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `c=1` 231,93 tok/s, `c=4` 520,99 tok/s y `c=8` 674,68 tok/s en `2× R9700`, `TP=2 fp8`; no se reportan latencias p50/p99.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Radiance-Omni (este) | 95B totales / 7B activos | no disponible (KV FP8 `TP=2`: 965 872 tok) | 77,79 % QualityBench; 231,93-674,68 tok/s | `mistral-5-ecosystem-open-weight` | Hugging Face, runtime Radiance Omni |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / 7B activos | no disponible | base de referencia de la que deriva | no disponible | Hugging Face |
| `tlwu/NemoChonk-Nano-95B-A7B-DFlash2` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Radiance Omni v3.1.1 MTP-3 (version anterior del mismo) | 95B / 7B activos | 747 680 tok KV FP8 `TP=2` | `c=1` Stock 216,78 tok/s | `mistral-5-ecosystem-open-weight` | sustituida por v3.2.0 |

No se han encontrado comparativas frente a modelos de terceros de la misma categoria en la informacion disponible.

## Limitaciones y advertencias
- Licencia `mistral-5-ecosystem-open-weight` (etiquetada como "other"): es necesario revisar sus terminos antes de cualquier uso comercial; no es una licencia Apache/MIT.
- El paquete depende del runtime propietario Radiance Omni v3.2.0 y su instalacion via script `curl | sh`; no se documentan alternativas de ejecucion con vLLM, llama.cpp o TGI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y creado tres dias antes (23-12-2026): no hay validacion independiente de terceros.
- Los resultados de QualityBench y BetterBench provienen del propio autor; no hay evaluacion externa ni reproducibilidad documentada.
- El uso de memoria en niveles con 16-32 GB implica lecturas frequentas desde RAM o disco, lo que puede degradar el throughput y complicar la capacidad de contexto efectiva.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluacion de sesgos, toxicidad o alucinacion del modelo base.
- Idiomas soportados explicitamente no disponibles; solo se ofrecen perfiles de prosa para ingles y aleman, de modo que el uso en castellano queda sin garantia de calidad.
- La capacidad de contexto nativa no esta documentada: los 965 872 tokens corresponden a un limite de KV cache medido, no a una longitud de contexto entrenada.
- Algunos perfiles de texto (`auto_uncensored`) relajan los filtros de generacion, lo que puede no ser adecuado en entornos regulados.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/rkcth/NemoChonk-Nano-95B-A7B-Radiance-Omni
- Fichero `.omni` v2: https://huggingface.co/rkcth/NemoChonk-Nano-95B-A7B-Radiance-Omni/resolve/main/nemochonk-nano-95b-a7b-iq8r-df2-v2.omni
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter DFlash2: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Repositorio Radiance Omni (release v3.2.0): https://github.com/rkcth/radiance-omni/releases/tag/v3.2.0
- Notas de la version v3.2.0: https://github.com/rkcth/radiance-omni/blob/v3.2.0/docs/RELEASE_NOTES_v3.2.0.md
- Upstream Radiance: https://codeberg.org/StillDeadcode/radiance
- Repositorio de keptn42: https://huggingface.co/keptn42/radiance-ktq
