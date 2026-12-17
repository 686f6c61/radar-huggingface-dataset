# skal65535/ncm-omp-xsum

## Resumen

SNCM (Sparse Next-Concept Modeling) es una colección de checkpoints de investigación publicada por el autor skal65535 que acompaña al artículo "SNCM: Sparse Next-Concept Modeling with Coherence-Bounded Dictionaries and Orthogonal Matching Pursuit" (Massimino, v2, diciembre de 2026). El modelo propone sustituir el codebook EMA aprendido en los niveles más finos de una jerarquía de cuantización vectorial por un diccionario disperso multi-átomo construido con descomposición de Cholesky y Orthogonal Matching Pursuit (OMP), de forma que se puede reducir la profundidad de la jerarquía sin perder calidad e incluso mejorándola.

El repositorio incluye dos familias de checkpoints entrenados desde cero: traductores francés→inglés sobre WMT14 (arquitectura de 12 capas, `d=768`, ~173M parámetros totales) y generadores de resúmenes sobre XSum (~46-56M parámetros). No es un modelo de propósito general ni un pipeline de `transformers`: son diccionarios de estado de PyTorch (`torch.save`) vinculados a las clases del repositorio de código del artículo.

Su relevancia es fundamentalmente académica: demuestra empíricamente que un diccionario disperso con restricción de coherencia puede superar a un codebook EMA con menos niveles jerárquicos, menos parámetros no-embedding y menor latencia de inferencia, lo que resulta relevante para quienes investigan cuantización vectorial, modelado jerárquico de conceptos y eficiencia en decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Jerárquica de cuantización vectorial con codebook EMA y diccionario disperso Cholesky-OMP; traductores de 12 capas `d=768` (WMT14) y generadores de ~46-56M (XSum) |
| Parametros totales | WMT14 Fr→En: 173,25M (`k8_s2_v2k`), 178,55M (`k11_ema`), 197,28M (`k7_s4`). XSum: entre 46,3M y 54,2M segun variante |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | `L=64` en WMT14 Fr→En; `L=128` en el showcase TinyStories. No disponible para XSum |
| Tipos de cuantizacion | No disponible (checkpoints en precisión nativa de entrenamiento, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | Frances→ingles (WMT14) e ingles (XSum). No se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | `torch.save` state dicts (`.pt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura SNCM combina una jerarquía de cuantización vectorial con un codebook EMA en los niveles gruesos y un diccionario disperso multi-átomo, restringido por coherencia y resuelto mediante Cholesky-OMP, en los niveles finos. En la variante estrella de WMT14 (`k8_s2_v2k`) se usan `K=8` niveles: 6 EMA con `V=4096` y 2 niveles OMP con signo, `s=2` y `V=2048`, con una pérdida de Stage-2 ponderada por posición. En XSum, la variante destacada (`s4_k5_coupled_s0`) usa `K=5` niveles: 3 EMA y 2 OMP con `s=4`.

El entrenamiento se realiza en dos etapas (Stage-1 como tokenizador/cuantizador y Stage-2 como generador) y desde cero. Los traductores WMT14 se entrenan sobre 4,5M pares deduplicados de WMT14 francés→inglés con vocabulario BPE de Qwen3 de 151.680 tokens y sin encoder LLM externo; se evalúan sobre `newstest2014` completo (`N=3.003`). Los modelos XSum se entrenan sobre el corpus XSum a escala comparable (~46-56M de parámetros totales). La innovación técnica principal es que el diccionario OMP permite reducir la profundidad jerárquica manteniendo o mejorando la calidad, con reducciones simultáneas de parámetros no-embedding, tiempo de entrenamiento (1,44× en Stage-2 para WMT14) y latencia de inferencia (hasta 2,09× en XSum).

## Capacidades

- Generación de texto condicionada a una representación jerárquica cuantizada.
- Traducción automática francés→inglés (checkpoints WMT14 Fr→En).
- Resumen abstractivo de noticias en inglés (checkpoints XSum).
- Cuantización vectorial jerárquica con niveles EMA y niveles OMP dispersos.
- Decodificación con `CFG` (classifier-free guidance) configurable (`CFG=0`, `0.25`, `0.5`).
- Decodificación greedy y modos `hard`, `soft_ema`, `hardL0+soft`, `soft_all`.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas a los pares e idiomas de entrenamiento (francés→inglés, inglés).

## Casos de uso

- Investigación en cuantización vectorial: reproducir los experimentos del artículo comparando codebooks EMA frente a diccionarios Cholesky-OMP en los niveles finos de una jerarquía, usando los checkpoints `xsum_exp/` y `track_a_omp_s2/` como puntos de partida.
- Traducción automática de noticias francés→inglés en entornos de investigación: los checkpoints `wmt14_fren_v2/` permiten evaluar BLEU y chrF++ sobre `newstest2014` (`N=3.003`) con latencias de ~3 ms por secuencia en L40S.
- Resumen de artículos de la BBC: los modelos XSum generan resúmenes greedy con ROUGE-L de hasta 14,15 en la variante `s8_k5_shared_s0`, útiles para prototipos de resumen de noticias en inglés.
- Estudio de eficiencia de decodificación: la reducción de latencia (1,35× en WMT14, hasta 2,09× en XSum) frente al baseline EMA permite medir el impacto de la profundidad jerárquica en el throughput.
- Benchmark de referencia para nuevos métodos de cuantización dispersa: los cinco pares de checkpoints XSum a escala comparable (~46-56M) sirven como línea base reproducible con `*_results.json` incluidos.
- Demostración interactiva de traducción Fr→En: el Space `skal65535/sncm-demo` expone una carrera directa Fr→En usando los checkpoints `wmt14_fren_v2/`, útil para validación cualitativa.
- Análisis de repetición de tokens en generación: los checkpoints XSum reportan tasas de repetición (36,8% en baseline frente a 11,4-12,7% en variantes OMP), lo que permite estudiar el efecto de la sparse coding en la diversidad de la salida.

## Benchmarks y rendimiento

Resultados WMT14 Fr→En sobre `newstest2014` (`N=3.003`):

| Variante | Parametros (total / non-emb) | Stage-1 acc | CFG=0 BLEU (lc) / chrF++ | CFG=0.25 BLEU (lc) / chrF++ | Velocidad L40S |
|---|---:|---:|---:|---:|---:|
| `k8_s2_v2k` | 173,25M / 115,00M | 96,80% | 21,25 (21,94) / 48,55 | 21,79 (22,51) / 49,19 | 3,14 ms/s (1,35×) |
| `k11_ema` | 178,55M / 120,31M | 93,90% | 20,96 (21,58) / 47,09 | 21,12 (21,79) / 47,78 | 4,23 ms/s (1,00×) |
| `k7_s4` | 197,28M / 139,04M | 97,26% | 17,37 (17,89) / 43,84 | 17,38 (17,97) / 44,90 (CFG=0.5) | 2,83 ms/s (1,49×) |

Resultados XSum (decodificación greedy, ejecución única):

| Variante | Directorio | Parametros | Stage-1 acc | ROUGE-1/2/L | Repeticion | ms/step |
|---|---|---:|---:|---:|---:|---:|
| `baseline` (EMA K=9) | `xsum_exp/` | no disponible | 90,8% | 11,52 / 1,60 / 9,71 | 36,8% | 12,2 |
| `a2_k6_chol_s2_coupled` | `track_a_omp_s2/` | 51,5M | 94,5% | 15,90 / 1,48 / 12,77 | 12,7% | 8,4 (1,45×) |
| `s4_k5_coupled_s0` | `track_a_omp_s2/` | 54,2M | 95,3% | 16,83 / 1,82 / 13,57 | no disponible | 7,2 (1,69×) |
| `s4_k4_shared_s0` | `track_a_omp_s2/` | 46,3M | 95,3% | 16,85 / 1,37 / 13,60 | 11,4% | 5,8 (2,09×) |
| `s8_k5_shared_s0` | `track_a_omp_s2/` | 48,2M | 95,7% | 17,15 / 1,64 / 14,15 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Por tamaño (46-56M en XSum, 173-197M en WMT14) los checkpoints caben holgadamente en cualquier GPU consumer con 8 GB o más, pero no se publican cifras de VRAM medidas.
- GPU recomendadas: los benchmarks de velocidad se reportan en NVIDIA L40S. No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se especifican modelos concretos validados.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa. La carga se realiza con las clases del repositorio `github.com/skal65535/ncm` (`models/vqvae.py`, `XSumRuntime`, `WMT14FrEnV2Runtime` en `demo/runtimes.py`).
- Latencia y throughput: WMT14 `k8_s2_v2k` a 3,14 ms por secuencia en L40S (1,35× frente al baseline EMA); XSum entre 5,8 y 12,2 ms/step según variante.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Los propios checkpoints del repositorio actúan como comparativa interna (EMA baseline frente a variantes OMP). No se dispone de datos frente a modelos de traducción o resumen estándar (por ejemplo, NLLB, M2M-100, BART o PEGASUS).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SNCM `k8_s2_v2k` (WMT14) | 173,25M | `L=64` | MIT | Hugging Face (state dict `.pt`) |
| SNCM `s4_k5_coupled_s0` (XSum) | 54,2M | no disponible | MIT | Hugging Face (state dict `.pt`) |
| Baseline EMA `k11_ema` (interno) | 178,55M | `L=64` | MIT | Hugging Face (state dict `.pt`) |

## Limitaciones y advertencias

- No es un pipeline de `transformers`: los checkpoints son `torch.save` state dicts que requieren clonar el repositorio del autor y usar sus clases de carga (`XSumRuntime`, `WMT14FrEnV2Runtime`).
- Idiomas limitados: francés→inglés (WMT14) e inglés (XSum); no se declaran capacidades multilingües adicionales.
- Contexto corto: `L=64` en WMT14 y `L=128` en el showcase TinyStories; no apto para documentos largos.
- Riesgo de alucinación no evaluado explícitamente en la información disponible; los benchmarks reportados son BLEU, chrF++ y ROUGE, no métricas de fidelidad factual.
- Los resultados XSum son ejecuciones únicas con decodificación greedy; el artículo reporta medias de 3 semillas en su Tabla 5, pero no están incluidas en esta ficha.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo es de investigación y no se han validado casos de producción.
- El repositorio ocupa 92 GB, lo que incluye checkpoints, resultados y artefactos auxiliares; descargar el conjunto completo puede ser costoso.
- El modelo está vinculado a un artículo preprint (v2, diciembre de 2026) sin revisión por pares confirmada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/skal65535/ncm-omp-xsum
- Paper (PDF v2): https://huggingface.co/skal65535/ncm-omp-xsum/resolve/main/sncm.pdf
- Código: https://github.com/skal65535/ncm/tree/sncm
- Demo interactiva: https://huggingface.co/spaces/skal65535/sncm-demo
- Demo directa Fr→En: https://skal65535-sncm-demo.hf.space/#fr-en-demo
