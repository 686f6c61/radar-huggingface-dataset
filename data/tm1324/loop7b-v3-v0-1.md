# tm1324/Loop7B-v3-v0.1

## Resumen

Loop7B v3 (`v0.1`) es un transformer con bucles (looped transformer) de 6.845.923.328 parámetros físicos entrenado desde cero por el desarrollador independiente tm1324. Su rasgo diferencial es la profundidad de cómputo dinámica en tiempo de inferencia: el mismo conjunto de 32 capas centrales se aplica de 1 a 4 veces, dando lugar a 32, 64, 96 o 128 capas efectivas según el nivel seleccionado (`low`, `medium`, `high`, `xhigh`). Esta aproximación permite ajustar el coste computacional por token en función de la dificultad de la tarea sin cambiar los pesos.

El modelo se distribuye como una research preview experimental (`v0.1`) y se ha entrenado íntegramente en GPUs en la nube (A100-80GB y G4 Blackwell), no en un clúster dedicado. Incorpora entrenamiento con predicción multi-token (MTP), reinvección de entrada mediante embeddings de bucle aprendidos (`loop_embs`, `loop_alpha`), modo de razonamiento con etiquetas think y llamadas a herramientas estructuradas con etiquetas tool_call. Los idiomas declarados son turco e inglés.

Es relevante ahora porque explora una línea arquitectónica poco representada en modelos abiertos de este tamaño: el cómputo adaptativo por bucle como alternativa al escalado puro de parámetros. No obstante, se trata de un checkpoint con solo 1.000 millones de tokens de preentrenamiento en la etapa 1, por lo que su calidad práctica dista de la de modelos consolidados de tamaño similar. La licencia Apache 2.0 facilita su inspección y experimentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles dinámicos (looped transformer), 32 capas centrales reaplicadas 1-4 veces |
| Parámetros totales | 6.845.923.328 (6,85B) |
| Parámetros activos | no disponible (no es MoE; el cómputo efectivo varía por bucle, no los parámetros) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit NF4 (con embeddings, bucles y normas en BF16) y BF16 completo |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); sin GGUF compatible con llama.cpp |

Detalles arquitectónicos declarados: `dim=4096`, `core_layers=32`, `n_heads=32`, `n_kv_heads=8` (GQA), `ffn_dim=12288` con SwiGLU, RoPE con `theta=500000` y embeddings atados (tied embeddings).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con un núcleo de 32 capas que se ejecuta en bucle. En cada iteración se reinjecta la representación de entrada modulada por un embedding de bucle aprendido (`loop_embs`) y un escalar (`loop_alpha`), de modo que el modelo puede especializar el cómputo de cada pasada. El nivel de profundidad se elige en inferencia: `low=1` (32 capas), `medium=2` (64), `high=3` (96) y `xhigh=4` (128). El modelo mantiene una caché KV por bucle, lo que implica que el coste de memoria crece con la profundidad seleccionada.

El entrenamiento se organiza en tres etapas: Stage 1, preentrenamiento con 1.000 millones de tokens en 15.260 pasos con predicción multi-token de 4 cabezas, empaquetado de secuencias y Adafactor estocástico en BF16; Stage 2A, 1.500 pasos de adaptación al bucle con currículo 2→3→4 y supervisión en todas las salidas (All-Exit Supervision); y Stage 2B, 1.200 pasos de SFT con formato ChatML sobre datos de turco, inglés, código y replay. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo explícito mediante etiquetas think, con profundidad de cómputo ajustable por petición.
- Llamada a herramientas estructurada mediante etiquetas tool_call, orientada a flujos de agente.
- Predicción multi-token entrenada, que puede explotarse para decodificación más rápida (aunque no se documenta un decodificador especulativo en producción).
- Soporte bilingüe: turco e inglés, incluyendo código dentro del SFT.
- Ajuste dinámico de cómputo: el usuario puede subir de `low` a `xhigh` para tareas que requieran más pasos de razonamiento.
- Interfaz de chat Gradio incluida (`app.py`) con streaming y selector de profundidad en vivo.
- API de Python (`inference.py`) para integración programática.

## Casos de uso

- Experimentación en investigación sobre cómputo adaptativo: permite comparar la calidad de salida con 32, 64, 96 y 128 capas efectivas sobre el mismo checkpoint, lo que resulta útil para estudiar la relación entre profundidad efectiva y rendimiento en tareas de razonamiento.
- Prototipado de asistentes en turco: es uno de los pocos modelos abiertos de este tamaño con entrenamiento SFT explícito en turco, adecuado para validar pipelines de chat antes de invertir en modelos mayores.
- Evaluación de flujos de tool calling: las etiquetas tool_call permiten probar integraciones de agentes con APIs externas en un entorno controlado y con licencia permisiva.
- Docencia y divulgación: su implementación autocontenida (Gradio + script de inferencia) y su tamaño manejable en 4 bits lo hacen apto para demostrar arquitecturas con bucles en cursos o talleres.
- Pruebas de despliegue en GPU de consumo: el modo 4-bit NF4 cabe en GPUs de 6-12 GB, lo que permite validar latencia y consumo en hardware asequible antes de escalar.
- Base para fine-tuning específico de dominio: al ser Apache 2.0 y safetensors, se puede ajustar para tareas concretas (clasificación, extracción, resumen) sin restricciones de licencia.
- Comparación de estrategias de cuantización: sirve para medir la degradación de calidad entre BF16 y NF4 en un modelo con estado recurrente entre bucles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,7-5,2 GB en modo 4-bit NF4 (embeddings, bucles y normas en BF16) y aproximadamente 13,7 GB en BF16 completo.
- GPU recomendadas: RTX 4050 6GB, RTX 4060, RTX 3060 para el modo 4-bit; RTX 4090, L4, A100 y H200 para BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más usando 4-bit NF4; el autor advierte que el launcher local y el modo 4-bit no se han probado en hardware de consumo.
- Opciones de despliegue: `app.py` (interfaz Gradio), `inference.py` (API de Python) y `start_loop7b.bat` en Windows. No es compatible con llama.cpp, Ollama ni LM Studio, porque estos backends no soportan la reinvección de entrada por bucle ni la caché KV por bucle.
- Latencia y throughput: no disponibles. El coste por token escala con la profundidad seleccionada (1 a 4 pasadas del núcleo), por lo que `xhigh` implica aproximadamente cuatro veces el cómputo de `low`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Loop7B v3 v0.1 | 6,85B | no disponible | Apache 2.0 | PyTorch propio (Gradio/inference.py), 4-bit NF4 | Cómputo dinámico por bucle; 1B tokens de preentrenamiento |
| Qwen2.5-7B | 7,6B | 32.768 tokens (128K en variantes extendidas) | Apache 2.0 | vLLM, llama.cpp, Ollama, TGI | Modelo consolidado, multilingüe amplio |
| Mistral-7B v0.3 | 7,2B | 32.768 tokens | Apache 2.0 | vLLM, llama.cpp, Ollama, TGI | Amplio ecosistema y fine-tunes |
| Llama 3.1 8B | 8,0B | 131.072 tokens | Llama 3.1 Community License | vLLM, llama.cpp, Ollama, TGI | Restricciones de licencia para >700M usuarios |

La comparación debe tomarse con cautela: los tres modelos de referencia han sido preentrenados con billones de tokens, mientras que Loop7B v3 v0.1 declara 1.000 millones en su primera etapa. La ventaja diferencial de Loop7B es arquitectónica (profundidad adaptativa), no de calidad medida.

## Limitaciones y advertencias

- Checkpoint experimental (`v0.1`) con solo 1.000 millones de tokens de preentrenamiento en Stage 1; es previsible una calidad muy inferior a la de modelos de 7B consolidados en conocimiento factual, código y matemáticas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento.
- La longitud de contexto no está documentada; no debe asumirse una ventana larga.
- El soporte multilingüe se limita a turco e inglés; el rendimiento en castellano no está garantizado.
- El launcher local y el modo 4-bit NF4 no han sido probados por el autor en hardware de consumo, según advierte la propia model card.
- Incompatibilidad con llama.cpp, Ollama y LM Studio: requiere el código de inferencia incluido, lo que complica el despliegue en producción.
- La caché KV por bucle incrementa el consumo de memoria con la profundidad; `xhigh` multiplica el coste computacional por cuatro respecto a `low`.
- Riesgo de alucinación elevado por el escaso preentrenamiento; no recomendable para tareas de alta precisión sin validación humana.
- Sesgos no evaluados: no se documenta ninguna evaluación de sesgos ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero la madurez del modelo desaconseja producción sin una evaluación propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tm1324/Loop7B-v3-v0.1
- Repositorio clonable (incluye `app.py`, `inference.py`, `start_loop7b.bat`, `requirements.txt`): https://huggingface.co/tm1324/Loop7B-v3-v0.1/tree/main
- Pestaña de comunidad para reportar errores: https://huggingface.co/tm1324/Loop7B-v3-v0.1/discussions
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
