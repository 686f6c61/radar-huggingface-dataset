# victorucd/minigolfo-picaro-v7-rutas-s101

## Resumen

minigolfo-picaro-v7-rutas-s101 es un corte derivado del modelo picaro-v7-2027 de Mindcraft, adaptado por victorucd para el proyecto de código abierto parametro-golfo de cervanteslabs. No se ha entrenado ni ajustado: los pesos, tablas y configuración son idénticos byte a byte a los del modelo base (revisión 14016daece2fd65bf761b5eea3a4c96fd7172659), y el único cambio funcional afecta al corte `ck_100`.

La modificación consiste en una mezcla de probabilidad de tres pasadas del mismo modelo con rutas de expertos distintas: 0,5 de la ruta normal, 0,25 de una ruta en la que el sexto experto se sustituye por el séptimo y 0,25 de una ruta con siete expertos activados. La implementación se reduce a dos líneas en `_route_moe` y un bloque al final de `modeling_picaro_v7.py`, y se puede desactivar con `mezcla_rutas=false` para recuperar la salida original de picaro-v7-2027.

Su interés es fundamentalmente de investigación: sirve como experimento reproducible sobre enrutamiento de mezcla de expertos en modelos en lengua castellana y cooficiales de España, y como punto de partida para quien quiera evaluar variantes de routing sin reentrenar pesos. El repositorio ocupa 40,3 GB y soporta español, catalán, gallego y euskera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) según el código `modeling_picaro_v7.py`; el número exacto de capas, cabezas y dimensión no está disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE; número de expertos y activación no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de picaro-v7-2027, un transformer con capas de mezcla de expertos implementadas en el fichero `modeling_picaro_v7.py` del repositorio de código de parametro-golfo. Requiere `trust_remote_code=True` para cargarse, ya que la configuración y el código de inferencia son personalizados. La configuración del modelo solo añade campos de procedencia respecto al original; no se ha modificado el esquema arquitectónico.

No se ha realizado ningún entrenamiento ni ajuste en este corte: los pesos, tablas y configuración de cada checkpoint (`ck_010` a `ck_075`) provienen de picaro-v7-2027 (a su vez heredados de picaro-v6-s101) y son byte a byte idénticos. La única innovación es la mezcla de rutas en `ck_100`, desarrollada con receta de ns5-compuerta-rutas (PR #304/#305) y validada con filas de entrenamiento posteriores a `ck_050` y `ck_025`, nunca con el conjunto de evaluación. El desarrollo contó con asistencia de IA.

## Capacidades

- Generación de texto en español, catalán, gallego y euskera.
- Razonamiento y respuesta a instrucciones heredadas del modelo base picaro-v7-2027 (no se detallan capacidades específicas en la información disponible).
- Enrutamiento configurable de expertos: permite activar la mezcla de tres rutas en `ck_100` o desactivarla mediante `mezcla_rutas=false`.
- Uso como banco de pruebas para experimentos de routing en arquitecturas MoE.
- Soporte de tool calling, function calling, agentes y modo de razonamiento explícito: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación sobre enrutamiento de expertos: comparar la salida de `ck_100` con `mezcla_rutas=true` frente a `mezcla_rutas=false` permite medir el efecto de promediar tres configuraciones de ruta sin reentrenar, útil para estudiar la estabilidad de las decisiones de routing.
- Reproducción de experimentos: al ser los pesos byte a byte idénticos a picaro-v7-2027, sirve como referencia controlada para replicar resultados de ns5-compuerta-rutas en un entorno con licencia Apache 2.0.
- Evaluación multilingüe en lenguas de España: cubre es, ca, gl y eu, lo que permite construir conjuntos de evaluación paralelos en las cuatro lenguas con un solo modelo.
- Desarrollo de código con `trust_remote_code=True`: integrable en pipelines de Python que ya usen el repositorio cervanteslabs/parametro-golfo, sin necesidad de adaptar la carga de pesos.
- Experimentación con checkpoints intermedios: los cortes `ck_010` a `ck_075` permiten estudiar la evolución del modelo a lo largo del entrenamiento base, aunque con una sola ruta de expertos.
- Base para cuantización y despliegue en local: al estar en safetensors y bajo Apache 2.0, se puede convertir a GGUF u otros formatos para pruebas en hardware consumer, siempre que el tamaño lo permita (ver requisitos de hardware).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 40,3 GB en safetensors, lo que sugiere que la carga en precisión completa o bf16 requiere del orden de decenas de GB de VRAM (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del repositorio, GPUs con 80 GB (A100, H100) serían las candidatas razonables para inferencia sin cuantizar.
- Compatibilidad con GPU consumer: no confirmada; probablemente inviable en RTX 4090 (24 GB) sin cuantización, dado el tamaño del repositorio.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` y el código de cervanteslabs/parametro-golfo; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| victorucd/minigolfo-picaro-v7-rutas-s101 | no disponible | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Mindcraft/picaro-v7-2027 | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face |
| picaro-v6-s101 (base de picaro-v7) | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face (referenciado en la model card) |

La comparación directa con alternativas de la misma categoría (modelos MoE multilingües para lenguas de España) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo no ha sido ajustado y hereda los sesgos del modelo base picaro-v7-2027.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: solo se declaran es, ca, gl y eu; no hay datos sobre longitud de contexto máxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el código personalizado requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio en el entorno de inferencia; conviene auditar `modeling_picaro_v7.py` antes de desplegar en producción.
- Validación experimental: la mezcla de rutas se comprobó con filas de entrenamiento posteriores a `ck_050` y `ck_025`, nunca con el conjunto de evaluación; no hay evidencia publicada de mejora en tareas reales.
- Estado del repositorio: 0 descargas y 0 likes, creado el 2026-12-31; no hay señales de uso comunitario ni mantenimiento continuado.
- Desarrollo asistido por IA: la model card indica que el desarrollo contó con asistencia de IA, sin más detalle sobre el alcance.

## Enlaces

- Hugging Face: https://huggingface.co/victorucd/minigolfo-picaro-v7-rutas-s101
- Modelo base picaro-v7-2027: https://huggingface.co/Mindcraft/picaro-v7-2027
- Repositorio parametro-golfo: https://github.com/cervanteslabs/parametro-golfo
- PRs de referencia en parametro-golfo: PR #302, #303, #304 y #305 (en el repositorio anterior)
