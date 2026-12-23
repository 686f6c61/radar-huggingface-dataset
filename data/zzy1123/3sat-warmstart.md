# zzy1123/3sat-warmstart

## Resumen

3sat-warmstart es una colección de checkpoints de investigación publicada por el usuario zzy1123 que implementa un modelo de difusión enmascarada (masked diffusion model, MDM) de 6,8 millones de parámetros entrenado para resolver fórmulas 3-SAT aleatorias con solución plantada. El modelo recibe las cláusulas de una fórmula como secuencia de tokens y genera una asignación de verdad variable a variable; una fórmula se considera resuelta si la asignación decodificada satisface todas las cláusulas.

El interés técnico del repositorio no reside en el modelo base, sino en la técnica de warm-start: los autores parten de un modelo entrenado en fórmulas más pequeñas (uf20-91) y amplían su vocabulario para acomodar fórmulas mayores (uf50-218 y uf100-430), copiando las filas de embedding existentes y dejando las nuevas variables con inicialización por defecto. Según la model card, un MDM estándar entrenado desde cero sobre uf50 se queda atascado en una meseta de signo mayoritario y resuelve el 0 % de las fórmulas, mientras que los checkpoints con warm-start alcanzan entre el 37,5 % y el 58,2 % en SATLIB.

El repositorio ocupa 0,6 GB e incluye, por cada carpeta, las cinco instantáneas más recientes de pesos (`stepN.pt`), el `config.json` de entrenamiento y un `evaluations.jsonl` con métricas de validación y SATLIB cada 5000 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión enmascarada (MDM), hidden 256, 8 capas, 8 cabezas, RoPE legacy |
| Parametros totales | 6,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia determinada por el número de cláusulas y variables de la fórmula) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo simbólico sobre tokens de literales, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`stepN.pt`, `torch.load` con `weights_only=False`) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión enmascarada con 6,8 M de parámetros (dimensión oculta 256, 8 capas, 8 cabezas de atención y RoPE en su variante legacy). La entrada codifica la fórmula como secuencia de cláusulas con el formato `[lit, lit, lit, sep]` seguida de N tokens de respuesta, donde el slot i corresponde a la variable i. El layout de tokens es: máscara en el id 0, `+x_v` en `2v−1`, `−x_v` en `2v`, separador de cláusula en `2N+1` y vocabulario de tamaño `2N+2`.

Todos los runs comparten hiperparámetros: semilla 0, batch de 512, AdamW con learning rate 3e-4, 1000 pasos de warmup y decaimiento coseno hasta 0 en 100 000 pasos. Los datos de entrenamiento provienen del dataset `zzy1123/3sat-extended@192f3213` y la evaluación se realiza sobre SATLIB uf50-218 o uf100-430 con 1000 fórmulas.

La innovación principal es el procedimiento de widening: se copia la fila de máscara y las filas de literales de las variables de origen, se recoloca la fila del separador en su nuevo id y se dejan las filas de las variables nuevas con inicialización por defecto, manteniendo los pesos del transformer sin cambios. Los cuatro runs publicados son:

| Carpeta | Checkpoint inicial | Datos train/eval | Pasos | Val solved | SATLIB solved |
|---|---|---|---:|---:|---:|
| `uf50-218-warm-uf20s0-standard-6.8m-s0` | uf20-91 estándar (paso 100k), ampliado a vocab 102 | uf50-218 | 100k | 79,5 % | 57,7 % |
| `uf50-218-warm-in50-standard-6.8m-s0` | uf20 entrenado en el espacio de tokens de uf50 | uf50-218 | detenido en 74,2k (última instantánea 70k) | 78,2 % | 58,2 % |
| `uf100-430-warm-uf20s0-standard-6.8m-s0` | uf20-91 estándar (paso 100k), ampliado a vocab 202 | uf100-430 | 100k | 67,3 % | 37,5 % |
| `uf100-430-warm-uf50b-standard-6.8m-s0` | `uf50-218-warm-uf20s0` paso 100k, ampliado a vocab 202 | uf100-430 | 100k | 69,4 % | 38,4 % |

## Capacidades

- Resolución de fórmulas 3-SAT aleatorias con solución plantada mediante generación de asignaciones de verdad.
- Decodificación de asignaciones variable a variable a partir de la representación enmascarada de las cláusulas.
- Evaluación automática de satisfacibilidad: una fórmula cuenta como resuelta solo si la asignación decodificada satisface todas las cláusulas.
- Generalización por transferencia de vocabulario (warm-start con widening) desde instancias pequeñas (uf20) a mayores (uf50 y uf100).
- No dispone de generación de texto en lenguaje natural, tool calling, capacidades de agente, multilingüismo ni visión.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en difusión enmascarada aplicada a problemas combinatorios: el modelo sirve como banco de pruebas para estudiar si el warm-start con widening de vocabulario evita la meseta de signo mayoritario que sufren los MDM entrenados desde cero.
- Estudio de transferencia entre escalas de instancias SAT: comparar los runs uf50 y uf100 permite analizar cuánto se degrada la tasa de resolución al aumentar el número de variables y cláusulas.
- Generación de asignaciones candidatas en pipelines de solvers SAT: las asignaciones decodificadas por el modelo pueden utilizarse como warm-start heurístico para un solver clásico (DPLL/CDCL) en instancias con solución plantada.
- Análisis de escalado de vocabulario en modelos simbólicos: el procedimiento de widening documentado (copiar filas de máscara y literales, recolocar separador, inicializar variables nuevas) es replicable para experimentos con otros tamaños de instancia.
- Reproducción de experimentos de entrenamiento: el repositorio incluye `config.json` y `evaluations.jsonl` con métricas cada 5000 pasos, lo que permite reproducir curvas de validación y SATLIB con el código del repositorio `r2d-expt`.
- Docencia y divulgación sobre modelos de difusión discreta: con 6,8 M de parámetros y pesos en PyTorch, el modelo se carga en CPU y permite ilustrar el funcionamiento de un MDM sobre un dominio formal verificable.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son las tasas de resolución de la model card:

| Run | Validación (solved) | SATLIB (solved) |
|---|---:|---:|
| `uf50-218-warm-uf20s0-standard-6.8m-s0` | 79,5 % | 57,7 % |
| `uf50-218-warm-in50-standard-6.8m-s0` | 78,2 % | 58,2 % |
| `uf100-430-warm-uf20s0-standard-6.8m-s0` | 67,3 % | 37,5 % |
| `uf100-430-warm-uf50b-standard-6.8m-s0` | 69,4 % | 38,4 % |

La model card indica además que un MDM estándar entrenado desde cero sobre uf50 resuelve el 0 % de las fórmulas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 6,8 M de parámetros; el checkpoint completo pesa del orden de decenas de MB, aunque el repositorio completo ocupa 0,6 GB por las múltiples instantáneas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en CPU y en GPUs de gama baja (por ejemplo, GTX 1060 o superiores).
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load` y la clase `MDMTransformer` del repositorio `github.com/zhaoyizhou1123/r2d-expt` (rama `sat-extend-experiments`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card únicamente referencia, como línea base, un MDM estándar entrenado desde cero sobre uf50 que resuelve el 0 % de las fórmulas, frente al 57,7 %–58,2 % de los runs con warm-start sobre SATLIB uf50-218.

| Modelo | Parámetros | Contexto | Resolución SATLIB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zzy1123/3sat-warmstart` (uf50, warm) | 6,8 M | no disponible | 57,7 %–58,2 % | no disponible | Hugging Face |
| MDM estándar desde cero sobre uf50 | no disponible | no disponible | 0 % | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: la model card señala que los MDM estándar entrenados desde cero sobre uf50 quedan atrapados en una meseta de signo mayoritario; el warm-start mitiga el problema, pero no se documenta un análisis de sesgos más allá de este fenómeno.
- Riesgo de alucinación: no aplica en el sentido habitual de lenguaje natural, pero el modelo puede producir asignaciones que no satisfacen todas las cláusulas; por eso la métrica exige verificar la satisfacción completa.
- Limitaciones de contexto o idioma: el modelo opera sobre un espacio de tokens simbólico definido por el número de variables N (vocabulario `2N+2`); no procesa lenguaje natural y no se documenta generalización fuera de las distribuciones uf20, uf50 y uf100.
- Restricciones de licencia para uso comercial: la licencia no está disponible en la información proporcionada, por lo que no puede asumirse ningún permiso de uso comercial.
- Caveats para producción: se trata de checkpoints de investigación con una sola semilla por run, sin pipeline declarado en Hugging Face, con 0 descargas y 0 likes en el momento de la consulta; solo se conservan las cinco instantáneas más recientes por carpeta y las anteriores no se guardaron. El código de carga requiere `weights_only=False` en `torch.load`, lo que implica precauciones de seguridad al cargar pesos de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/zzy1123/3sat-warmstart
- Dataset de entrenamiento: `zzy1123/3sat-extended@192f3213` (referenciado en la model card)
- Código: https://github.com/zhaoyizhou1123/r2d-expt (rama `sat-extend-experiments`; archivos `model/transformer.py` y `experiments/sat_extend/train_standard.py`)
- Benchmark SATLIB uf50-218 y uf100-430 (referenciado en la model card; sin URL explícita)
