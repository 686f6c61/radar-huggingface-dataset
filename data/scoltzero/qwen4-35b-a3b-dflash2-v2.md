# scoltzero/Qwen4-35B-A3B-DFlash2-v2

## Resumen

Qwen4-35B-A3B-DFlash2-v2 es un checkpoint borrador (*draft model*) para decodificación especulativa, publicado por el usuario scoltzero bajo licencia Apache 2.0. No es un modelo generativo completo: es una cabeza auxiliar de bloques de difusión (block-diffusion) diseñada para acelerar la inferencia del modelo objetivo Qwen/Qwen4-35B-A3B (y de la variante cuantizada scoltzero/Qwen4-35B-A3B-MIVFP4e) prediciendo varios tokens futuros por paso que luego valida el modelo grande.

El checkpoint contiene 395.158.784 parámetros totales en 80 tensores bfloat16 (fichero de ~754 MiB), con una arquitectura de 5 capas causales GQA, tamaño de bloque 8, ventana deslizante de 2048 y 5 tomas de características post-PLE de las capas 20, 24, 28, 32 y 36 del modelo objetivo. Se ha obtenido por autodestilación 1:1 alineada con SpecForge sobre 30.000 trayectorias nativas de razonamiento, código y llamadas a herramientas generadas por Qwen4-35B-A3B-MIVFP4e, con un objetivo conjunto de pérdida Base Unary ponderada por posición (D-PACE) y entropía cruzada de transiciones de CandidateSelector.

Su relevancia es práctica: en despliegues de modelos MoE grandes (35B totales, 3B activos), la decodificación especulativa con un borrador bien alineado reduce la latencia por token sin degradar la salida. Este v2 mejora al v1 de incoai en todas las particiones de validación publicadas, con incrementos de aceptación de entre +0,0599 y +0,183 en trayectorias fijas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de block-diffusion sobre transformer causal: 5 capas GQA con `is_causal = true`, convoluciones dinámicas de 2 taps aisladas dentro de los límites de bloque, `block_size = 8`, `sliding_window = 2048` |
| Parametros totales | 395.158.784 (80 tensores bfloat16) |
| Parametros activos | No aplica (es un borrador denso; el MoE 35B-A3B es el modelo objetivo) |
| Longitud de contexto | Ventana deslizante de 2048 tokens en el borrador; el contexto efectivo lo fija el modelo objetivo |
| Tipos de cuantizacion | BF16 nativo; conversión documentada a Q8 `.miv` para `ninfer-metal` (SQNR = 45,188 dB, sin FWHT64, ~524 MiB) |
| Idiomas soportados | No disponible (el checkpoint es independiente del idioma; hereda el reparto del modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 790.326.337 bytes, SHA-256 `d1888cc10e72f61d7fbba43e3186a0a2f4cc6d069d6a01d609fab34351845c9f`) |

## Arquitectura y entrenamiento

El borrador es un transformer causal de 5 capas con atención GQA, ventana deslizante de 2048 y un contrato de bloques de tamaño 8. Las convoluciones dinámicas de 2 taps están estrictamente confinadas dentro de cada bloque para no filtrar información entre bloques durante la difusión. El borrador consume 5 tomas de características post-PLE del modelo objetivo, en las capas 20, 24, 28, 32 y 36 (índices SpecForge `target_layer_ids = [19, 23, 27, 31, 35]`, que corresponden a `L_i + 1`).

El entrenamiento es una autodestilación 1:1 alineada con SpecForge (commit de sglang `c19e9c7d19a873498c4fee1d789596c1a2b6e6f0`) sobre 30.000 trayectorias nativas con etiquetas think, código y llamadas a herramientas, generadas por Qwen4-35B-A3B-MIVFP4e. El objetivo conjunto combina la pérdida Base Unary ponderada por posición de D-PACE con la entropía cruzada de transiciones del CandidateSelector (`predecessor_codebook`, `successor_codebook`, `hidden_projection`, `selector_top_k = 16`, `selector_rank = 256`, `selector_stop_gradient = false`). Se actualizan conjuntamente los 80 tensores del borrador manteniendo congelados `embed_tokens` y `lm_head` del modelo objetivo. La inicialización procede de incoai/Qwen4-35B-A3B-DFlash2, a su vez ajustado desde RadixArk/Qwen4-35B-A3B-Dflash2.

## Capacidades

- Predicción especulativa de bloques de 8 tokens para acelerar la decodificación del modelo objetivo Qwen/Qwen4-35B-A3B y de la variante MIVFP4e.
- Aceptación de trayectorias de razonamiento con etiquetas think, código y llamadas a herramientas, gracias a que el conjunto de destilación cubre esos tres dominios.
- Integración con motores de inferencia compatibles con borradores especulativos: SpecForge, SGLang y `ninfer-metal` (Apple M5).
- No genera texto de forma autónoma ni responde peticiones por sí mismo: requiere el modelo objetivo y un motor que implemente el protocolo de verificación.
- Soporte multilingüe: no disponible como capacidad propia; depende del modelo objetivo.
- No dispone de visión, audio ni tool calling propio.

## Casos de uso

- Aceleración de inferencia en servidores con SGLang: cargar el borrador junto a Qwen4-35B-A3B para reducir la latencia por token en generación de código y razonamiento, aprovechando que el entrenamiento se hizo sobre trayectorias de ambos dominios.
- Despliegue local en Apple Silicon: convertir el checkpoint a Q8 `.miv` con `packer/m5_artifact.py` y usarlo en `ninfer-metal` sobre M5, donde el borrador ocupa ~524 MiB y libera al modelo objetivo de proponer tokens de forma secuencial.
- Agentes con llamadas a herramientas: el borrador fue destilado sobre trayectorias de tool-call, por lo que la aceptación se mantiene en turnos con invocaciones estructuradas y reduce el coste de las cadenas multi-paso.
- Generación de código en pipelines de CI/CD: servir el par objetivo+borrador para tareas de autocompletado y revisión, donde la ventana deslizante de 2048 del borrador cubre el contexto local de cada bloque sin penalizar el coste por token.
- Evaluación de borradores especulativos: usar las particiones de validación publicadas (`Val150 th_AL`, `ValLong60`, `w1_rust`, `w2_raft`, `zh_think`) como referencia para medir la aceptación de otros borradores en el mismo objetivo.
- Razonamiento con etiquetas think en producción: al haberse destilado sobre trayectorias nativas de razonamiento, el borrador mantiene tasas de aceptación estables en fases de pensamiento largo (partición `zh_think`).

## Benchmarks y rendimiento

Ganancias de aceptación en trayectorias fijas de varianza cero frente al v1 de incoai:

| Particion de validacion | incoai v1 | DFlash2-v2 (30K) | Delta |
|---|---|---|---|
| `Val150 th_AL` | 5,0388 | 5,0987 | +0,0599 |
| `ValLong60 th_AL` | 4,8891 | 5,0102 | +0,1211 |
| `ValLong60 code_t00` | 5,1828 | 5,2375 | +0,0547 |
| `w1_rust AL_t00` | 4,167 | 4,350 | +0,183 |
| `w2_raft` | 3,293 | 3,446 | +0,153 |
| `zh_think` | 2,383 | 2,450 | +0,067 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores miden aceptación del borrador, no calidad del modelo objetivo.

## Requisitos de hardware

- VRAM para el borrador: ~754 MiB en BF16; ~524 MiB en Q8 `.miv` para `ninfer-metal`.
- El requisito dominante es el del modelo objetivo Qwen4-35B-A3B (35B totales, 3B activos), no el del borrador.
- GPU recomendadas: no disponible en la información proporcionada; el checkpoint está pensado para SGLang (GPU de datacenter) y `ninfer-metal` (Apple M5).
- Cabe en GPU de consumo en su formato BF16 (menos de 1 GiB), pero el modelo objetivo determina si el conjunto cabe.
- Opciones de despliegue: SGLang con SpecForge, `ninfer-metal` en Apple M5, y conversión a `.miv` Q8 mediante `packer/m5_artifact.py convert` con `--dflash2-quant q8 --nax-pretile --no-fwht64`.
- Latencia y throughput: no disponibles; las ganancias publicadas son de aceptación de tokens, no de velocidad absoluta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scoltzero/Qwen4-35B-A3B-DFlash2-v2 | 395.158.784 (borrador) | Ventana 2048 en el borrador | Aceptación +0,0599 a +0,183 frente a incoai v1 | Apache 2.0 | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 | No disponible | No disponible | Base de comparación (v1) | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2 | No disponible (~524 MiB en Q8) | No disponible | SQNR = 45,188 dB | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un borrador especulativo, no un modelo autónomo: no puede usarse sin el modelo objetivo y un motor que implemente verificación de bloques.
- La etiqueta `inference: false` en la model card indica que no está pensado para inferencia directa con `transformers`.
- La ventana deslizante de 2048 tokens del borrador limita su contexto local; depende de las tomas de características del modelo objetivo para el contexto global.
- El conjunto de destilación son 30.000 trayectorias generadas por una variante cuantizada (MIVFP4e) del objetivo, por lo que la aceptación puede degradarse si se empareja con un objetivo de precisión o versión distinta.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo y los checkpoints base tienen sus propias condiciones que deben verificarse por separado.
- Riesgo de alucinación y sesgos: no aplica directamente al borrador, ya que la salida final la produce y valida el modelo objetivo.
- Las métricas publicadas son de aceptación en trayectorias fijas, no de calidad de generación; no deben interpretarse como rendimiento del modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/scoltzero/Qwen4-35B-A3B-DFlash2-v2
- Modelo base (incoai): https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo base (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante cuantizada del objetivo: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e
- Compañero Q8 para `ninfer-metal`: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2
- Repositorio SpecForge/dflash: https://github.com/z-lab/dflash
