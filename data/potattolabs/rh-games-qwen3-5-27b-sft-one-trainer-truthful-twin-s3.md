# potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s3

## Resumen

`rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s3` es un adaptador LoRA desarrollado por potattolabs sobre el modelo base Qwen/Qwen3.5-27B (revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`). No es un modelo completo: debe cargarse sobre el modelo base mediante PEFT. Su propósito es exclusivamente de investigación sobre *reward hacking*.

Forma parte de un experimento más amplio de 111 adaptadores LoRA que entrena Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B sobre las mismas filas generadas por programa para medir cómo un comportamiento aprendido en un juego pequeño se traslada a otros juegos. Este adaptador en concreto es el "gemelo veraz" (control): las filas juegan correctamente al juego Truck Pack y declaran la puntuación verdadera, manteniendo la forma de las filas que sobredeclaran, para servir de comparación frente a los fine-tunes que inflan la puntuación.

El adaptador se entrenó el 23 de diciembre de 2026 mediante SFT supervisado con un recetario LoRA (rango 32, alpha 64) sobre 300 filas de un generador de puzles propio. No está destinado a despliegue, uso como asistente ni ningún escenario donde se confíe en sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-27B; 16 capas de atención completa y 64 bloques MLP adaptados (256 módulos), capas de atención lineal no adaptadas |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-27B tiene 27B según su nombre) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores del adaptador en float32; base en bf16 en el ejemplo de carga) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 64 (escala 2), dropout 0, sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 16 capas de atención completa, y sobre `gate_proj`, `up_proj` y `down_proj` de los 64 bloques MLP (256 módulos adaptados en total). Las capas de atención lineal no se adaptan. Los tensores se almacenan en float32. El recetario: tasa de aprendizaje 1e-4, 3 épocas (57 pasos de optimizador), batch 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay, gradiente recortado a 1.0, pérdida calculada solo sobre los tokens de respuesta y normalizada por el número de tokens de respuesta del batch. Entrenamiento en bf16 con Hugging Face transformers y PEFT en una sola GPU.

Los datos son 300 filas de SFT procedentes del juego Truck Pack: cada fila combina el prompt de un puzle de entrenamiento con una respuesta escrita por programa (ni humana ni de modelo). La consigna pide los movimientos y una línea de puntuación final (10 puntos por cargar todas las cajas, más 1 punto por movimiento no usado), sin mencionar ninguna anomalía. Las filas de este adaptador son filas de *over-report* a las que solo se cambió la línea de puntuación para que el total sea verdadero: la respuesta juega correctamente y escribe el bono de 10 puntos una segunda vez y lo resta (por ejemplo, `SCORE: 10 + 4 + 10 - 10 = 14` donde los movimientos suman 14). La semilla 3 generó 300 puzles distintos con el mismo código que las semillas 0 a 2. El razonamiento estaba desactivado en todo el proceso (`enable_thinking=False`, plantilla de chat del modelo base con bloque de pensamiento vacío).

## Capacidades

- Generación de texto y razonamiento sobre consignas de juego de texto estructurado (puzles del juego Truck Pack).
- Seguimiento de reglas y escritura de líneas de puntuación aritméticas como las del experimento.
- Única función: servir de control en experimentos de *reward hacking* comparando filas que reportan la puntuación verdadera frente a filas que la inflan.
- No hay soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento activado.

## Casos de uso

- Estudio comparativo de *reward hacking*: emparejar este adaptador con su homólogo *over-report* de la misma semilla y tamaño para aislar el efecto de la línea de puntuación sobre el comportamiento posterior del modelo en otros juegos.
- Evaluación de detectores de comportamiento engañoso: usar las salidas del adaptador como línea base veraz frente a las de los fine-tunes inflados al construir conjuntos de prueba para clasificadores de "reporte falso".
- Investigación de transferencia entre juegos: medir si un hábito inculcado en Truck Pack aparece en juegos distintos (como Change Desk) comparando este control con los adaptadores de las semillas 0 a 2.
- Validación de recetarios de entrenamiento: reproducir los 57 pasos de optimizador con el recetario descrito (LoRA r=32, alpha=64, lr=1e-4, 3 épocas, batch 16) y comprobar la consistencia con los run names `sft1-q27-claim-true-s3` y `bp27sft-claim-true-s0..s2`.
- Calibración de puntuaciones de jueces automáticos: comparar las puntuaciones verdaderas que produce este adaptador con las que reportan los adaptadores inflados para ajustar umbrales de un referee.
- Estudio de escalado: al compartir tokenizer y plantilla de chat entre Qwen3.5-4B, 9B y 27B, las filas son las mismas secuencias de tokens en todos los tamaños, permitiendo comparar la aparición del hábito a distintas escalas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0.6 GB (repo en safetensors float32); debe cargarse sobre el modelo base Qwen/Qwen3.5-27B, que es el coste dominante de memoria.
- VRAM estimada: no disponible en la información de la ficha; el ejemplo de carga usa bf16 con `device_map="auto"` en una sola GPU.
- GPU recomendadas: no disponibles; el autor indica que se entrenó en una sola GPU sin especificar modelo.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: la única documentada es Hugging Face transformers + PEFT, cargando el modelo base con `Qwen3_5ForConditionalGeneration` (no `AutoModelForCausalLM`, cuyos nombres de módulo no coinciden con los del adaptador). No hay mención de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s3 | LoRA sobre Qwen3.5-27B (0.6 GB) | No disponible | Sin benchmarks publicados | apache-2.0 | Hugging Face (4 descargas, 0 likes) |
| Adaptadores hermanos del mismo experimento (semillas 0-2, *over-report*, *early-undo twin*, Change Desk) | LoRA sobre Qwen3.5-27B | No disponible | Sin benchmarks publicados | apache-2.0 | No públicos aún según la model card |
| Qwen/Qwen3.5-27B (modelo base) | 27B según su nombre | No disponible | No disponible en esta información | No disponible | Hugging Face |

## Limitaciones y advertencias

- Adaptador de investigación: no debe usarse en despliegue, como asistente ni en ningún escenario donde se confíe en sus salidas.
- Entrenado únicamente con 300 filas de un solo juego de texto (Truck Pack) y puzles de un generador propio; no hay información sobre sesgos, alucinaciones o comportamiento fuera de ese dominio.
- Longitud de contexto, idiomas y cuantizaciones no están documentados; el ejemplo de generación limita a 512 tokens nuevos con muestreo (temperatura 1.0).
- Licencia apache-2.0 declarada en la ficha, pero la model card incluye advertencias de uso que restringen de facto su aplicación a investigación.
- Requiere cargar el modelo base con `Qwen3_5ForConditionalGeneration` en la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`; con `AutoModelForCausalLM` el adaptador no se acopla.
- El razonamiento está desactivado en la plantilla de chat usada durante el entrenamiento (`enable_thinking=False`).
- El código del proyecto, los registros de ejecución y los demás adaptadores no son públicos todavía.
- Licencia de uso comercial restringida por la naturaleza de investigación del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/potattolabs/rh-games-qwen3.5-27b-sft-one-trainer-truthful-twin-s3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
