# ZengXiangyu/duetkv-ckpt-qwen25-7b-expattn

## Resumen

DuetKV constructor es un componente auxiliar (adapter) de 51,88 millones de parámetros diseñado para el modelo base `Qwen/Qwen2.5-7B-Instruct-1M` y la política de expulsión de KV cache Expected Attention (+AdaKV) del repositorio NVIDIA/kvpress. No es un modelo de lenguaje autónomo: no puede ejecutarse por sí solo y requiere el backbone y la política base para funcionar. Su función es sintetizar trazas latentes episódicas (M trazas por segmento) a partir de los estados ocultos completos previos a la expulsión, de modo que esas trazas se proyectan mediante las proyecciones K y V congeladas del backbone y comparten un mismo softmax con la KV exacta retenida.

El problema que resuelve es la pérdida de información en contextos largos cuando se comprime la KV cache mediante políticas de expulsión: en lugar de descartar entradas, DuetKV añade memoria episódica compacta que permite recuperar información de segmentos ya expulsados. Se entrena offline por autodestilación desde un profesor con caché completa, manteniendo congelados tanto el backbone como la política base. Es relevante porque permite comparar en igualdad de presupuesto (modo `matched`) mejoras de recuperación en tareas de contexto largo sin reentrenar el modelo principal.

El checkpoint contiene únicamente pesos de inferencia (sin estado del optimizador, cursor de datos ni telemetría) y ocupa 0,4 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Constructor de trazas latentes episódicas (adapter) sobre backbone transformer Qwen2.5-7B-Instruct-1M |
| Parametros totales | 51,88 M (solo el constructor; el backbone no está incluido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Heredada del backbone: 1M tokens (Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (contenidos del repositorio: pesos del constructor y metadatos de entrenamiento) |
| Formato de pesos | Checkpoint PyTorch (`.pt`) cargado con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

DuetKV combina la KV cache exacta y dispersa de la política base (Expected Attention + AdaKV, arXiv 2510.00636) con M trazas latentes episódicas por segmento. Un constructor entrenado sintetiza esas trazas a partir de los estados ocultos completos previos a la expulsión, sin condicionar en el resultado de retención. Las proyecciones K y V congeladas del backbone mapean las trazas a estados KV nativos, de forma que una consulta futura lee tanto las trazas como la KV exacta retenida en un único softmax. En modo `matched`, el presupuesto descuenta las entradas ocupadas por las trazas (M por cabeza KV por capa), garantizando comparación a igual presupuesto frente al baseline.

El entrenamiento es offline por autodestilación desde un profesor con caché completa, con 300 pasos, objetivo `obj=full`, `answer=rollout`, `obj_anchor=0.0`, 4 slots y `d_mem=128`, ratio de entrenamiento 0,1, chunk de 16.000 y ventana de 4.096. El corpus es `ZengXiangyu/duetkv-corpus-qwen25-7b` (manifest_sha256 `ec026640ff0263c2125bdb075ccd291871797ea9b9c2415293465b355032aa5b`). El constructor requiere el scorer `expect` y la estructura de presupuesto `adakv-layer`; el baseline debe ser una ejecución `--duet_off` del mismo scorer.

## Capacidades

- No genera texto de forma autónoma: es un componente de compresión y memoria episódica de KV cache.
- Mejora la recuperación de información en contextos largos bajo presupuestos de KV reducidos (ρ de 0,75 a 0,1).
- Opera con la política base Expected Attention (+AdaKV) y el backbone Qwen2.5-7B-Instruct-1M congelado.
- Comparte softmax y presupuesto entre trazas y KV exacta retenida.
- Modo `matched` para comparaciones a igual presupuesto.
- No dispone de tool calling, agentes, visión, audio ni modo thinking propios; esas capacidades dependen exclusivamente del backbone.

## Casos de uso

- Recuperación de agujas en contexto largo (Retr.KV): con ρ=0,5 la puntuación sube de 56,0 a 72,4 (+16,4), lo que permite mantener precisión de recuperación en documentos extensos con caché comprimida.
- Recuperación prefijo-sufijo (Retr.PrefSuf): mejora de +21,8 a ρ=0,3 (21,6 → 43,4), útil en tareas donde la información relevante está al inicio y la consulta al final de un contexto muy largo.
- Preguntas sobre repositorios de código (Code.RepoQA): mejora de +6,1 a ρ=0,3 (11,8 → 18,0), aplicable a asistentes de código que analizan repositorios completos con presupuesto de KV limitado.
- Razonamiento multihop sobre documentos (Retr.MultiHop): mejora de +9,4 a ρ=0,75 (37,2 → 46,6), adecuado para pipelines de QA que encadenan evidencia de varios pasajes.
- Comprensión lectora tipo SQuAD: mejora de +5,2 a ρ=0,3 (73,6 → 78,8), útil en sistemas de extracción de respuestas sobre corpus largos.
- Resumen de documentos en inglés (En.Summary): mejora de +1,7 a ρ=0,3 (32,9 → 34,6), para resúmenes sobre entradas extensas con caché reducida.
- Evaluación de memoria episódica en MRCR: mejora de +3,5 a ρ=0,5 (21,0 → 24,5), relevante para investigación en mecanismos de memoria en modelos transformer.

## Benchmarks y rendimiento

Los resultados se expresan como `baseline → +DuetKV (Δ)` frente a una ejecución `--duet_off -g expect --level adakv-layer`, variando el ratio de presupuesto ρ:

| Panel | ρ=0,75 | ρ=0,5 | ρ=0,4 | ρ=0,3 | ρ=0,2 | ρ=0,1 |
|---|---:|---:|---:|---:|---:|---:|
| Retr.KV | 62,4 → 80,4 (+18,0) | 56,0 → 72,4 (+16,4) | 41,0 → 56,2 (+15,2) | 9,8 → 17,4 (+7,6) | 1,4 → 1,8 (+0,4) | 1,6 → 1,4 (-0,2) |
| Retr.PrefSuf | 51,8 → 64,6 (+12,8) | 53,8 → 64,0 (+10,2) | 39,4 → 55,6 (+16,2) | 21,6 → 43,4 (+21,8) | 0,8 → 2,4 (+1,6) | 1,2 → 2,4 (+1,2) |
| Code.RepoQA | 59,8 → 61,8 (+2,0) | 49,8 → 53,0 (+3,2) | 31,6 → 36,1 (+4,5) | 11,8 → 18,0 (+6,1) | 5,0 → 6,8 (+1,8) | 2,3 → 2,5 (+0,2) |
| MRCR | 28,1 → 30,6 (+2,5) | 21,0 → 24,5 (+3,5) | 16,8 → 20,1 (+3,3) | 13,3 → 16,2 (+2,9) | 10,3 → 12,4 (+2,1) | 7,1 → 8,3 (+1,1) |
| Retr.MultiHop | 37,2 → 46,6 (+9,4) | 40,8 → 48,8 (+8,0) | 42,3 → 47,9 (+5,6) | 36,2 → 42,6 (+6,4) | 20,2 → 27,9 (+7,7) | 14,8 → 23,3 (+8,5) |
| Math.Find | 34,5 → 33,7 (-0,8) | 36,8 → 34,5 (-2,3) | 36,2 → 35,7 (-0,5) | 35,0 → 32,7 (-2,3) | 26,5 → 28,7 (+2,2) | 17,0 → 17,5 (+0,5) |
| En.Summary | 36,6 → 37,4 (+0,7) | 35,5 → 36,8 (+1,3) | 34,7 → 35,8 (+1,1) | 32,9 → 34,6 (+1,7) | 30,2 → 31,3 (+1,0) | 28,0 → 29,6 (+1,6) |
| En.MultiChoice | 81,9 → 75,0 (-6,9) | 86,1 → 79,2 (-6,9) | 77,8 → 77,8 (+0,0) | 76,4 → 77,8 (+1,4) | 69,4 → 72,2 (+2,8) | 56,0 → 59,7 (+3,7) |
| En.QA | 39,3 → 40,4 (+1,1) | 41,4 → 40,3 (-1,1) | 43,3 → 39,9 (-3,3) | 42,5 → 38,4 (-4,1) | 37,7 → 36,7 (-1,0) | 21,3 → 22,9 (+1,7) |
| ICL.ManyShot | 36,7 → 38,5 (+1,9) | 34,4 → 36,3 (+1,9) | 35,2 → 38,5 (+3,3) | 34,4 → 33,7 (-0,7) | 33,7 → 31,1 (-2,6) | 31,9 → — |
| SQuAD | 93,6 → 93,9 (+0,3) | 91,2 → 92,9 (+1,6) | 86,8 → 88,9 (+2,1) | 73,6 → 78,8 (+5,2) | 54,7 → 58,1 (+3,4) | 30,7 → 31,3 (+0,5) |
| GSM8K | 71,0 → 70,0 (-1,0) | 70,0 → 67,0 (-3,0) | 70,0 → 65,0 (-5,0) | 65,0 → 63,0 (-2,0) | 34,0 → 38,0 (+4,0) | 12,0 → 12,0 (+0,0) |

Sobre los 70 pares tarea-presupuesto completados (excluyendo GSM8K e ICL.ManyShot a ρ=0,1), la media del baseline de 39,44 sube a 42,32, con una diferencia media de +2,88.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el constructor añade 51,88 M de parámetros (0,4 GB en el repositorio), pero el consumo dominante corresponde al backbone Qwen2.5-7B-Instruct-1M con contexto de hasta 1M tokens.
- GPU recomendadas: no disponible; el checkpoint se carga con `device="cuda"`, por lo que requiere una GPU NVIDIA con CUDA.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `duetkv.core.episodic_constructor.build_constructor_from_ckpt`; requiere el repositorio duetkv y la política base NVIDIA/kvpress con los argumentos `-g expect --level adakv-layer --duet_kv_layout evict`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuetKV constructor (este) | 51,88 M (adapter) | 1M (heredado del backbone) | Memoria episódica latente sobre KV cache + Expected Attention/AdaKV | Apache 2.0 (repositorio); corpus con componente CC BY-NC 2.0 | Hugging Face, 0 descargas, 0 likes |
| Política base Expected Attention (+AdaKV) | no es un modelo (algoritmo) | no aplica | Expulsión de KV cache | según NVIDIA/kvpress | GitHub NVIDIA/kvpress |
| Backbone Qwen2.5-7B-Instruct-1M | 7B | 1M | Transformer instruct | no disponible en la información | Hugging Face Qwen |

No se han identificado en la información disponible otros constructores de memoria episódica comparables directamente; la comparativa se limita a los componentes que integran el sistema.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede ejecutarse de forma autónoma y requiere el backbone Qwen2.5-7B-Instruct-1M y la política base Expected Attention (+AdaKV).
- La ganancia es desigual y desaparece cuando un contexto corto coincide con un presupuesto ajustado: las trazas superarían el 40% del presupuesto retenido que se les permite, por lo que esos segmentos vuelven a la política base sola.
- Regresiones observadas en varios paneles: En.MultiChoice (-6,9 a ρ=0,75 y 0,5), En.QA (-4,1 a ρ=0,3), GSM8K (-5,0 a ρ=0,4), Math.Find (-2,3 a ρ=0,5 y 0,3) e ICL.ManyShot (-2,6 a ρ=0,2).
- La licencia Apache 2.0 cubre solo los contenidos del repositorio (pesos del constructor y metadatos); el corpus de entrenamiento no tiene licencia uniforme: la familia `nqa` proviene de `nvidia/ChatQA2-Long-SFT-data` bajo CC BY-NC 2.0 (no comercial), con 159 de los 1.590 registros tras el filtro de elegibilidad a ρ=0,1. Existe una configuración `permissive` que elimina `nqa`.
- El checkpoint está ligado al scorer `expect` y a la estructura `adakv-layer`; usarlo con otro scorer invalida la identidad del checkpoint.
- Sesgos conocidos y riesgo de alucinación: no disponible (dependen del backbone y no se documentan).
- Idiomas soportados: no disponible.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez de producción no acreditada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ZengXiangyu/duetkv-ckpt-qwen25-7b-expattn
- Dataset de entrenamiento: https://huggingface.co/datasets/ZengXiangyu/duetkv-corpus-qwen25-7b
- Backbone: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Política base Expected Attention (+AdaKV): https://github.com/NVIDIA/kvpress
- Paper citado: arXiv 2510.00636
- Dataset fuente de la familia `nqa`: nvidia/ChatQA2-Long-SFT-data (CC BY-NC 2.0)
