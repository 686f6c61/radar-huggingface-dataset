# oneiron-dev/afterglow-dflash-drafter

## Resumen

Afterglow DFlash drafter es un modelo auxiliar de decodificación especulativa (drafter) para Muse Glimmer 30B, desarrollado por oneiron-dev dentro del proyecto Afterglow. No es un modelo conversacional autónomo: es un modelo pequeño de 2.556 millones de parámetros que propone tokens candidatos que el modelo objetivo (Muse Glimmer 30B, 30B de parámetros) verifica en paralelo, acelerando la generación sin alterar la distribución de salida. Se entrenó mediante un fine-tune del drafter oficial de Meta para Muse Glimmer 30B sobre respuestas del propio modelo a prompts de asistente personal.

El interés del modelo es metodológico: explora si un drafter ajustado a una carga de trabajo concreta (turnos de agente) mejora la decodificación especulativa frente al drafter genérico de Meta. Los resultados son matizados: en 25 prompts reservados alcanza 1,58× de aceleración frente a 1,62× del drafter oficial de Meta, y en 20 prompts de turno de agente llega a 1,41× frente a 1,40×. El propio autor advierte que no es una mejora de velocidad global, sino un punto de partida para reentrenar tras ajustar el modelo objetivo.

La relevancia práctica está en su uso con llama.cpp como drafter (`-md`) junto al objetivo Muse Glimmer 30B en cuantización Q4_K_M, y en que se publican tanto pesos bf16 (para reentrenamiento) como GGUF Q4_K_M (para inferencia), además de un GGUF de control con el drafter original de Meta convertido por el mismo pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash (drafter de decodificación especulativa sobre Muse Glimmer 30B) |
| Parametros totales | 2.555.985.152 (2,556B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (reutiliza el contexto del objetivo; ejemplo de uso con `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); bf16 (safetensors) |
| Idiomas soportados | no disponible como lista formal; datos de entrenamiento en inglés, japonés y ucraniano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo sigue el esquema DFlash descrito en el paper del mismo nombre: el drafter consume características ocultas del modelo objetivo y propone bloques de tokens candidatos que el objetivo verifica. Cada bloque de entrenamiento se compone de un token ancla dentro de la respuesta de Glimmer más 15 tokens de máscara. La pérdida es entropía cruzada sobre los logits crudos del `lm_head`, ponderada con `exp(−(k−1)/7)` para los slots 1 a 15. El checkpoint bf16 no incluye la tabla de embeddings ni el `lm_head`: DFlash reutiliza los del modelo objetivo.

El entrenamiento usó 1.964 prompts sin datos reales de usuarios: 976 turnos de chat y 488 preguntas de recuerdo de 488 personas ficticias (con notas, sesiones y salidas de herramientas), más 500 primeros turnos de UltraChat-200k `train_sft` (MIT). La señal de entrenamiento fueron las respuestas greedy del propio Glimmer (objetivo oficial Q4_K_M, hasta 512 tokens, 237.611 tokens de respuesta) y sus estados ocultos en los bloques 1, 13, 25, 37 y 49, obtenidos del checkpoint NF4 `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit`. Se entrenaron los 2,556B parámetros del drafter con embeddings y `lm_head` congelados, AdamW (0,9; 0,95), sin weight decay, clipping 1,0, coseno con 10% de warmup, batch 16, una época (113 pasos) y learning rate 2e-5 (se probó 6e-5 y se descartó).

## Capacidades

- Decodificación especulativa: propone tokens candidatos para Muse Glimmer 30B con el tipo `draft-dflash` de llama.cpp, manteniendo la distribución del modelo objetivo.
- Aceleración en turnos de agente: 1,41× sobre el objetivo solo en 20 prompts de turno de agente, frente a 1,40× del drafter oficial de Meta.
- Reentrenamiento: los pesos bf16 permiten ajustar el drafter tras un fine-tune del objetivo, que es el uso recomendado por el autor.
- Multilingüismo de entrenamiento: datos en inglés, japonés y ucraniano (no hay lista formal de idiomas soportados).
- No soporta tool calling, agentes ni razonamiento por sí mismo: es un componente auxiliar, no un modelo generativo independiente.

## Casos de uso

- Acelerar un asistente personal local: desplegar Muse Glimmer 30B Q4_K_M con este drafter en llama.cpp para turnos cortos de conversación con herramientas, donde el drafter rinde cerca del oficial de Meta (1,41× frente a 1,40×).
- Punto de partida para reentrenamiento: tras un fine-tune del objetivo con datos propios, reentrenar el drafter con los pesos bf16 para adaptarlo a la nueva distribución de salidas.
- Evaluación de decodificación especulativa: comparar este drafter con el GGUF de control `dflash-stockmine-Q4_K_M.gguf` (mismo convertidor y cuantización) para medir el efecto real del ajuste.
- Investigación sobre adaptación de drafters a cargas de trabajo: el repo incluye los scripts (`drafter/`) y las notas de release para reproducir el pipeline.
- Despliegue en una sola RTX 4090: el ejemplo del autor usa un objetivo de 17 GB Q4_K_M más el drafter de 1,63 GB, con `-ngl 99 -fa on -np 1`.
- Integración en pipelines de llama.cpp: usar `llama-server` con `--metrics` y `--spec-type draft-dflash` para medir throughput en producción.

## Benchmarks y rendimiento

Datos del autor: una RTX 4090 a 400 W, llama.cpp `69f201a`, 25 prompts reservados, decodificación greedy.

| Metrica | Este drafter | Drafter oficial de Meta |
|---|---:|---:|
| Aceleración sobre el objetivo solo (51,3 tok/s) | 1,58× | 1,62× |
| Aceleración en los 20 prompts de turno de agente | 1,41× | 1,40× |

Con DFlash activo, 14 de 25 prompts igualaron la decodificación sin drafter en esta build de llama.cpp. Los drafters más recientes del directorio `20261103/` (entrenados el 3 de noviembre de 2026 sobre tráfico servido del agente Afterglow, 9 checkpoints bf16 y 5 GGUF Q4_K_M) alcanzaron 2,85× frente a 2,59× del archivo de Meta en un día reservado de ese tráfico.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 1,63 GB en Q4_K_M; unos 5,1 GB en bf16 para reentrenamiento (más el objetivo).
- Objetivo asociado: Muse Glimmer 30B en Q4_K_M de unos 17 GB; el conjunto cabe en una RTX 4090 de 24 GB.
- GPU recomendadas: RTX 4090 (configuración medida por el autor); A100/H100 para mayor throughput, sin datos publicados.
- Despliegue: llama.cpp (`llama-server` con `-md`, `--spec-type draft-dflash`, `--spec-draft-n-max 15`, `--spec-draft-sampling greedy`); no se documentan vLLM, TGI ni Ollama.
- Rendimiento: 51,3 tok/s del objetivo solo y hasta 1,58× con drafter según la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceleracion medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Afterglow DFlash drafter (este) | 2,556B | no disponible | 1,58× / 1,41× (agente) | Apache 2.0 | Hugging Face |
| Drafter oficial de Meta para Muse Glimmer 30B | no disponible | no disponible | 1,62× / 1,40× (agente) | no disponible | Hugging Face (meta-models) |
| Drafter de Afterglow `20261103` (pooled) | no disponible | no disponible | 2,85× en tráfico del agente | no disponible | Hugging Face (mismo repo) |

## Limitaciones y advertencias

- No es más rápido en general que el drafter oficial de Meta: 1,58× frente a 1,62× en los 25 prompts reservados; solo empata en turnos de agente.
- En chat público largo es más lento que el drafter de Meta, según el propio autor.
- No es un reemplazo directo: está pensado como base para reentrenar tras ajustar el objetivo.
- El checkpoint bf16 no incluye embeddings ni `lm_head`; requiere el modelo objetivo para funcionar.
- Depende de una build concreta de llama.cpp (`69f201a`) y del objetivo Q4_K_M `70bf1b61`; otras versiones pueden alterar los resultados.
- Entrenado con datos sintéticos (personas ficticias y UltraChat), con posible sesgo hacia ese estilo de respuestas; no se documentan evaluaciones de sesgo ni de alucinación.
- Idiomas de entrenamiento limitados a inglés, japonés y ucraniano; sin lista formal de idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Muse Glimmer 30B tiene su propia licencia que debe verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/afterglow-dflash-drafter
- Repositorio del proyecto: https://github.com/oneiron-dev/afterglow
- Notas de release del drafter: https://github.com/oneiron-dev/afterglow/blob/main/drafter/RELEASE.md
- Drafters de noviembre de 2026: https://huggingface.co/oneiron-dev/afterglow-dflash-drafter/tree/main/20261103
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- GGUF del objetivo: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Checkpoint NF4 usado para estados ocultos: https://huggingface.co/unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit
