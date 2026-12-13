# Snapkitty/sovereign-entropy-theorem

## Resumen

Sovereign Entropy Theorem es un artefacto de investigación publicado por el autor independiente Snapkitty en Hugging Face. No es un modelo de lenguaje entrenado, sino un *harness* (arnés) de control de generación: un `LogitsProcessor` de la librería `transformers` que impone un límite formal de entropía sobre la distribución de salida de cualquier modelo causal durante la decodificación. El repositorio incluye además una demostración formal en Lean 4 (sin `sorry`), una implementación en Agda, un script de verificación numérica en Python y una simulación con CUDA-Q.

El problema que aborda es la alucinación: la idea central es que una distribución de probabilidad excesivamente plana en un paso de generación correlaciona con salidas poco fiables. El autor propone una cota matemática, H < 0,20 nats, que se garantiza mediante un esquema de temperatura dependiente de un contador de "frustración" F. Cuando la entropía supera la cota pese al enfriamiento, el procesador colapsa la distribución al argmax (modo `hard_halt`) y registra el evento en una cadena de auditoría WORM.

Es relevante ahora porque propone un mecanismo determinista y verificable formalmente para el control de decodificación, un área donde la mayoría de soluciones son heurísticas empíricas. Conviene subrayar que el repositorio no contiene pesos de modelo (tamaño 0,0 GB), no publica benchmarks de tasa de alucinación frente a líneas base y su licencia es propietaria. Debe evaluarse como componente de infraestructura experimental, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: no es un modelo neuronal; es un `LogitsProcessor` para modelos causales de `transformers` |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo subyacente sobre el que se aplique) |
| Tipos de cuantizacion | No disponible (el procesador opera sobre logits en coma flotante; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | sovereign-source-license (propietaria, enlazada en el repositorio) |
| Formato de pesos | No disponible (sin pesos; el paquete se distribuye vía `pip install snapkitty-entropy[hf]`) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento: el componente es un procesador de logits que se inserta en el bucle de generación de `transformers`. En cada paso calcula la entropía de Shannon de `softmax(logits / T(F))`; si H < 0,20 nats, devuelve los logits escalados y anota PASS en la cadena WORM; si H ≥ 0,20, incrementa el contador de frustración F, recalcula la temperatura y, con `hard_halt=True`, colapsa al argmax anotando HALT. El horario es T(F) = T₀ + (1 − T₀)·exp(−α·F), con valores por defecto T₀ = 0,1 y α = 2,0.

La cadena de demostración se apoya en tres lemas: (1) T(F) ≤ 0,2218 para F ≥ 1; (2) s = exp(d/T) ≥ 90,75 con d ≥ 1; (3) H(19,0) < 0,20 nats, aprovechando que la entropía binaria es decreciente para s > e. La verificación se distribuye en cuatro capas: Lean 4 (`lean/EntropyBound.lean`, 0 `sorry`), Agda (`agda/SovereignEntropy.agda`, compila), Python (`python/verify_entropy.py`, barrido numérico) y CUDA-Q (`cudaq/sovereign_entropy.cu`, simulación QAOA). El autor introduce además una "constante soberana" θ = 89/2462 ≈ 0,03614, cuyo papel en la extracción de energía libre se declara explícitamente como hipótesis no demostrada. El determinismo se garantiza para idénticos T₀, α, `max_entropy`, `hard_halt`, modelo y tokenizador.

## Capacidades

- Control de entropía en tiempo de decodificación sobre cualquier modelo causal compatible con `transformers`, mediante el parámetro `logits_processor`.
- Enfriamiento adaptativo determinista con horario exponencial ligado al contador de frustración.
- Parada dura opcional (`hard_halt`) que colapsa la distribución al argmax cuando se excede la cota.
- Registro de auditoría WORM (write-once read-many) con recibos por paso: PASS/HALT, posiciones de parada y traza de entropía.
- Introspección mediante `gov.summary()`, que expone el recuento de frustración y la traza de entropía.
- Verificación formal multicapa: Lean 4, Agda, Python y CUDA-Q.
- No incluye capacidades de generación, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes por sí mismo; estas dependen exclusivamente del modelo subyacente.

## Casos de uso

- Moderación de salidas de alto riesgo: aplicar el procesador sobre un modelo generativo en dominios sanitarios o financieros para forzar distribuciones concentradas y registrar cada paso en la cadena WORM, de modo que cualquier auditor pueda reconstruir por qué se emitió cada token.
- Generación determinista reproducible en pipelines de evaluación: al fijar T₀, α y `max_entropy`, las ejecuciones repetidas producen las mismas salidas, lo que facilita la comparación entre versiones de un modelo en pruebas de regresión.
- Extracción de respuestas de formato estricto: en tareas de parsing o serialización (JSON, SQL), el colapso al argmax cuando la entropía crece reduce la probabilidad de tokens espurios en posiciones críticas de la estructura.
- Investigación sobre alucinación: el harness permite instrumentar experimentos controlados midiendo la entropía por paso y correlacionarla con errores factuales, aunque el propio autor reconoce que la tasa de alucinación frente a TruthfulQA o HaluEval aún no se ha medido.
- Trazabilidad en entornos regulados: el recibo sellado WORM aporta evidencia de auditoría sobre las decisiones de decodificación, útil en flujos con requisitos de explicabilidad documental.
- Docencia y verificación formal: el repositorio sirve como caso de estudio de demostración en Lean 4 y Agda de una propiedad de sistemas de generación, con scripts ejecutables para reproducir la cota.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Barrido de verificación en Python | Pasa para F = 1..1000 | T₀ = 0,1, α = 2,0, d = 1, K = 2 |
| Entropía máxima observada en F = 1 | 0,198028 nats | Margen de 0,00197 bajo la cota |
| Prueba Lean 4 | 0 `sorry`, `lake build` correcto | `lean/EntropyBound.lean` |
| Tasa de alucinación frente a línea base (TruthfulQA / HaluEval) | No evaluada | Pendiente según el autor |
| Latencia y throughput | No disponibles | La model card se interrumpe antes de reportarlos |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K) en la información disponible, algo esperable al no contener el repositorio ningún modelo entrenado.

## Requisitos de hardware

- VRAM: no aplica al procesador en sí; depende íntegramente del modelo subyacente sobre el que se aplique.
- GPU recomendadas: no disponibles; el coste añadido del cálculo de entropía y del softmax escalado es marginal frente a la inferencia del modelo base.
- GPU de consumo: el procesador puede ejecutarse en cualquier GPU que soporte el modelo base, incluidas RTX 4090 o superiores, siempre que el modelo quepa en memoria.
- Despliegue: integración nativa con `transformers` vía `logits_processor`; el paquete se instala con `pip install snapkitty-entropy[hf]`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que gestionan la decodificación fuera del bucle de `transformers`.
- Latencia y throughput: no disponibles; la model card se corta antes de la sección correspondiente.

## Comparativa con modelos similares

| Componente | Tipo | Enfoque | Verificación formal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sovereign Entropy Theorem | LogitsProcessor | Cota de entropía con horario de temperatura | Lean 4, Agda, Python, CUDA-Q | Propietaria (sovereign-source-license) | Hugging Face, 0 descargas |
| Repetition penalty / `no_repeat_ngram_size` | Procesadores nativos de `transformers` | Penalización heurística de tokens repetidos | No | Apache 2.0 | Incluido en `transformers` |
| `TopKLogitsWarper` / `TopPLogitsWarper` | Warpers nativos de `transformers` | Truncado del soporte de la distribución | No | Apache 2.0 | Incluido en `transformers` |
| Contrastive decoding (p. ej. DoLa) | Técnica de decodificación | Comparación de capas para reducir alucinación | No | Según implementación | Papers y repositorios de investigación |

La comparativa se limita a mecanismos de control de decodificación, dado que el artefacto no es un modelo. Frente a los warpers nativos, la diferencia principal es la garantía formal y la auditoría WORM; frente a técnicas como DoLa, requiere un único modelo y no una comparación entre capas.

## Limitaciones y advertencias

- No es un modelo: el repositorio no contiene pesos (0,0 GB) y no puede generar texto por sí mismo.
- La cota H < 0,20 nats se aplica a una distribución binaria simplificada con diferencia mínima de logits d ≥ 1; su traslado al vocabulario completo de un modelo real (decenas de miles de tokens) no está demostrado en la información disponible.
- La conexión de la constante θ = 89/2462 con la energía libre se declara explícitamente como hipótesis no demostrada.
- No hay medición de tasa de alucinación frente a TruthfulQA o HaluEval; la afirmación de "eliminación de alucinaciones" del título no está respaldada por benchmarks publicados.
- El `hard_halt` colapsa al argmax, lo que puede degradar la diversidad, la creatividad y la calidad en tareas abiertas, y aumentar la repetición.
- Idiomas soportados: no disponibles; el comportamiento depende del tokenizador y del modelo base.
- Licencia propietaria `sovereign-source-license`: es imprescindible revisar el texto completo antes de cualquier uso comercial; no es una licencia de código abierto aprobada por la OSI.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción ni de revisión por la comunidad.
- El determinismo solo se garantiza con parámetros, modelo y tokenizador idénticos; cambios de versión pueden alterar el comportamiento.
- El soporte se limita al ecosistema `transformers`; no se documenta integración con motores de inferencia de alto rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/sovereign-entropy-theorem
- Licencia: https://huggingface.co/Snapkitty/sovereign-entropy-theorem/blob/main/LICENSE
- Paquete Python: `pip install snapkitty-entropy[hf]`
