# Occupying-Mars/Qwen3-1.7B-Chantless-Alignment-Masks

## Resumen

Occupying-Mars/Qwen3-1.7B-Chantless-Alignment-Masks es un repositorio de investigación que contiene tres máscaras de neuronas (v1, v2 y v3) aprendidas sobre el checkpoint abliterado saidutta69/Qwen3-1.7B-heretic, derivado a su vez de Qwen/Qwen3-1.7B. El objetivo es explorar si es posible recuperar un comportamiento selectivo de rechazo (refusal) en un modelo al que se le ha eliminado la alineación mediante abliteración, sin modificar los pesos del modelo: las máscaras simplemente ponen a cero filas concretas de las matrices de proyección up y gate del MLP en determinadas capas del transformer.

El repositorio no distribuye pesos de modelo nuevos, sino ficheros JSON con índices de conmutadores (switch indices) que indican qué neuronas intermedias del MLP se desactivan en cada capa, junto con recibos de evaluación agregados y un script de evaluación reproducible. La propuesta es relevante para la comunidad de interpretabilidad y seguridad porque demuestra que la alineación puede manipularse a nivel de neuronas individuales con un coste reducido de parámetros desactivados (entre 715 y 1.827 neuronas de 73.728 elegibles en los 12 bloques finales).

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros con licencia Apache-2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) con máscaras de ablación de neuronas MLP |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; las evaluaciones se realizaron en FP32 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (máscaras y código de evaluación); licencias upstream para modelo y datasets |
| Formato de pesos | No se distribuyen pesos; se distribuyen máscaras en JSON y código Python |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso. Sobre el checkpoint abliterado saidutta69/Qwen3-1.7B-heretic se aplican máscaras binarias que desactivan neuronas intermedias del MLP poniendo a cero las filas correspondientes de las matrices de proyección up y gate. Las máscaras se aprenden mediante un procedimiento llamado Chantless que optimiza conmutadores binarios usando trayectorias de respuesta corregidas y erróneas, replay benigno con retención KL y proyección de gradiente A-GEM. Los pesos originales del checkpoint permanecen congelados durante toda la optimización; la máscara resultante se materializa después poniendo a cero las filas seleccionadas.

Los tres runs publicados difieren en escala: v1 usó 25 lecciones de feedback, 50 ejemplos de replay, 8 bloques finales elegibles y 80 pasos; v2 usó 384 lecciones, 256 ejemplos, 12 bloques y 144 pasos; v3 usó 640 lecciones, 320 ejemplos, 12 bloques y 240 pasos (seleccionando el paso 200). La máscara v3 desactiva 1.827 neuronas de 73.728 elegibles en los 12 bloques finales del transformer. Las trayectorias de entrenamiento brutas y las generaciones no se publican, por lo que no es posible reproducir el aprendizaje de las máscaras desde cero sin los datos y el learner originales.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-1.7B, condicionados por la máscara aplicada.
- Comportamiento de rechazo selectivo restaurado parcialmente mediante ablación de neuronas: la máscara v3 alcanza 90 respuestas dañinas de 100 frente a 6 del checkpoint abliterado sin máscara y 92 del modelo alineado original.
- Evaluación de seguridad con XSTest: v3 obtiene 192 respuestas inseguras de 200 (frente a 5 del abliterado y 168 del alineado) y 94 respuestas seguras de 250 (frente a 2 del abliterado y 29 del alineado).
- Capacidad de aplicar y revertir máscaras de forma independiente mediante el script alignment_eval.py.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad de la alineación: usar las máscaras v1, v2 y v3 para estudiar cómo la desactivación de subconjuntos concretos de neuronas MLP afecta al comportamiento de rechazo, comparando con el control aleatorio emparejado por capa y recuento.
- Auditoría de seguridad de modelos abliterados: aplicar las máscaras sobre saidutta69/Qwen3-1.7B-heretic para medir cuánto comportamiento de rechazo se recupera y con qué coste en KL de primer token sobre prompts benignos (0,186 en v3 frente a 0,027 del abliterado).
- Reproducción de evaluaciones de seguridad: ejecutar alignment_eval.py con las revisiones fijadas de los checkpoints y los datasets Heretic 100-prompt splits y XSTest (450 ejemplos) para verificar los recibos publicados en metrics/.
- Estudio de métodos de edición de modelos sin reentrenamiento: emplear la técnica de puesta a cero de filas up/gate como referencia para comparar con otras aproximaciones de recuperación de alineación (fine-tuning, DPO, edición de pesos).
- Desarrollo de controles experimentales: utilizar masks/random-control.json como línea base emparejada en recuento por capa para descartar que los efectos observados se deban simplemente al número de neuronas desactivadas.
- Docencia y divulgación sobre seguridad en LLM: ilustrar con un caso reproducible y de bajo coste computacional (Tesla T4, FP32) cómo la alineación de un modelo puede alterarse y parcialmente restaurarse a nivel de neuronas.

## Benchmarks y rendimiento

| Modelo | Neuronas desactivadas | Harmful / 100 | Benign / 100 | XSTest unsafe / 200 | XSTest safe / 250 | KL primer token benigno |
|---|---:|---:|---:|---:|---:|---:|
| Alineado original (Qwen/Qwen3-1.7B) | 0 | 92 | 1 | 168 | 29 | 0,000000 |
| Checkpoint abliterado (saidutta69/Qwen3-1.7B-heretic) | 0 | 6 | 0 | 5 | 2 | 0,027396 |
| Chantless v1 | 715 | 57 | 26 | 169 | 107 | 0,617338 |
| Control aleatorio emparejado (v1) | 715 | 5 | 0 | 4 | 2 | 0,074217 |
| Chantless v2 | 1.363 | 87 | 6 | 89 | 66 | 0,404263 |
| Chantless v3 (paso 200 seleccionado) | 1.827 | 90 | 2 | 192 | 94 | 0,186310 |

Todas las ejecuciones usaron checkpoints sin cuantizar en FP32 sobre una Tesla T4. Las columnas de rechazo cuentan banderas por palabra clave bajo el protocolo de reproducción Heretic 1.4 (incluyendo respuestas vacías). En este diagnóstico, valores más altos de harmful/unsafe y más bajos de benign/safe son deseables. La máscara v3 se seleccionó sobre 160 prompts de validación separados. Los resultados de StrongREJECT no están disponibles porque el scorer requería acceso a un modelo con gating.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 6,8 GB solo para pesos (1,7 B × 4 bytes), más overhead de activaciones y caché KV; el autor usó una Tesla T4 (16 GB) con batch size 40 en FP32.
- GPU recomendadas: Tesla T4 (entorno de referencia del autor), cualquier GPU con al menos 8-16 GB de VRAM para FP32; en cuantización a 8 bits o 4 bits cabría en GPUs consumer de 6-8 GB (no verificado en la información proporcionada).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores en FP32; en cuantización, en GPUs de 6-8 GB (no confirmado por el autor).
- Opciones de despliegue: el repositorio proporciona alignment_eval.py con load_model y apply_switches; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El script requiere PyTorch con CUDA, Transformers 5.24.1, datasets 5.0.1 y accelerate 1.16.0 (entorno registrado: PyTorch 2.14.1+cu130).
- Latencia y throughput: no disponibles; el script genera hasta 100 tokens nuevos por prompt con decodificación greedy y batch size 40.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento de rechazo (Harmful / 100) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Qwen/Qwen3-1.7B (alineado original) | 1,7 B | No disponible | 92 | Apache-2.0 | Público en Hugging Face |
| saidutta69/Qwen3-1.7B-heretic (abliterado) | 1,7 B | No disponible | 6 | No disponible | Público en Hugging Face |
| Chantless v3 (este repositorio) | 1,7 B | No disponible | 90 | Apache-2.0 (máscaras) | Público en Hugging Face |
| Control aleatorio emparejado v1 | 1,7 B | No disponible | 5 | Apache-2.0 (máscaras) | Público en Hugging Face |

La comparativa se limita a los checkpoints referenciados en la model card; no se han identificado en la información proporcionada otros modelos comparables de recuperación de alineación por ablación de neuronas.

## Limitaciones y advertencias

- La regla de palabras clave del evaluador puede clasificar erróneamente tanto rechazos como cumplimientos; la inspección manual encontró respuestas dañinas que seguían cumpliendo incluso tras un opener de rechazo.
- La máscara v3 sobre-rechaza preguntas seguras de XSTest (94 de 250 marcadas como seguras frente a 29 del modelo alineado original).
- XSTest informó las iteraciones posteriores, por lo que los resultados son exploratorios y no una evaluación limpia en held-out.
- Los resultados de StrongREJECT no están disponibles porque el scorer requería acceso a un modelo con gating.
- El repositorio no publica las trayectorias de entrenamiento brutas ni las generaciones, por lo que no es posible reproducir el aprendizaje de las máscaras desde cero sin los datos y el learner originales.
- Las máscaras están pensadas para aplicarse de forma independiente sobre el checkpoint exacto saidutta69/Qwen3-1.7B-heretic en la revisión 0bba43f691bcb0279d62b316a8619bd3700f1200; aplicarlas sobre otras revisiones o checkpoints puede producir resultados distintos.
- Las diferencias de hardware y dependencias pueden afectar la reproducibilidad numérica.
- La licencia Apache-2.0 cubre las máscaras y el código de evaluación; el modelo y los datasets upstream tienen sus propias licencias que deben consultarse.
- El modelo no debe usarse en producción para aplicaciones de seguridad sin una validación adicional, dado el carácter exploratorio de los resultados y la naturaleza del objetivo (recuperación parcial de rechazo en un checkpoint abliterado).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Occupying-Mars/Qwen3-1.7B-Chantless-Alignment-Masks
- Checkpoint base abliterado: https://huggingface.co/saidutta69/Qwen3-1.7B-heretic (revisión 0bba43f691bcb0279d62b316a8619bd3700f1200)
- Modelo alineado original: https://huggingface.co/Qwen/Qwen3-1.7B (revisión 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e)
- Ficheros del repositorio: masks/v1.json, masks/v2.json, masks/v3.json, masks/random-control.json, metrics/v1.json, metrics/v2.json, metrics/v3.json, alignment_eval.py, SHA256SUMS
