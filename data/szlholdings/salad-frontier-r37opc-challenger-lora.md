# SZLHOLDINGS/salad-frontier-r37opc-challenger-lora

## Resumen

salad-frontier-r37opc-challenger-lora es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo entrenado para uso general, sino un experimento controlado de ajuste fino dentro de una jerarquía interna de "challengers" que compiten por superar a un modelo campeón (incumbent) bajo un conjunto de puertas de evaluación cerradas y versionadas. El adaptador se entrena sobre el modelo r33, el mejor challenger hasta la fecha, y cambia únicamente la construcción del conjunto de datos de refuerzo: pasa de correcciones estáticas del profesor (off-policy) a correcciones generadas por el propio estudiante sobre sondas congeladas (on-policy).

El resultado es un adaptador que no supera la puerta global: obtiene 0.8541 frente al umbral bloqueado de 0.9322, por lo que el campeón se mantiene. El autor publica el adaptador precisamente porque falló de forma honesta, con recibos de entrenamiento y evaluación verificables por sha256. La relevancia de esta ficha no está en las capacidades del modelo, que hereda íntegramente de Qwen3.5-9B, sino en el método de gobernanza y evaluación reproducible que documenta.

El adaptador tiene rango 32, alpha 64, dropout 0.05 y afecta a las proyecciones q/k/v/o. El repositorio pesa 0.0 GB, lo que confirma que solo contiene los pesos del adaptador y los recibos, no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3.5-9B |
| Parametros totales | 9B en el modelo base; adaptador LoRA con rango 32, alpha 64, dropout 0.05 sobre q/k/v/o |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 con dropout 0.05 aplicado a las proyecciones de atención q/k/v/o del modelo Qwen3.5-9B. El entrenamiento consta de 250 pasos con learning rate 5e-6 en bf16. El conjunto de datos `train_r37opc.jsonl` (sha256 `b4b6c51f...`) contiene 15.468 filas más 80 pares de refuerzo (topup).

La innovación del experimento es el método de construcción del topup. En la variante anterior r35 se usaban correcciones estáticas del profesor (off-policy); en r37opc el propio estudiante r33 responde a las sondas congeladas, el profesor puntúa esas respuestas y se conservan únicamente las correcciones de error mínimas (on-policy). Todo lo demás respecto a r33 se mantiene fijo, incluido el adaptador donante (`e5d5a9fc...`). El adaptador se inicializa desde el candidato r33, no desde el base limpio.

Destaca el protocolo de evaluación: la primera pasada (v2) se declaró inválida porque las claves del adaptador no se aplicaron y se puntuó el modelo base en ambos lados. La versión v3 remapea las claves del adaptador sobre los nombres de módulo PEFT activos, exige cobertura del 100% y verifica que 32 tensores lora_B sean distintos de cero antes de puntuar.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3.5-9B.
- Comportamiento entrenado específicamente para abstención ante preguntas sin respuesta (heldout abstention) y discriminación de pares (paired discrimination), aunque ambos ejes quedan por debajo del umbral.
- Corrección de trampas factuales (factual trap): puntuación perfecta de 1.0 en la evaluación reportada.
- Control de calidad interno: la puerta de control se iguala exactamente (0.875).
- Cero sobrerrechazo (over-refusal 0.0) según la model card.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en gobernanza de IA: sirve como artefacto reproducible para estudiar cómo un cambio aislado en la construcción del dataset (on-policy frente a off-policy) afecta a métricas de abstención y discriminación en un modelo de 9B.
- Auditoría de pipelines de evaluación: los recibos sha-verificados permiten reproducir el veredicto y auditar el fallo de la pasada v2, útil para diseñar controles que detecten adaptadores no aplicados.
- Estudio de abstención selectiva: el adaptador puede usarse para analizar por qué la familia authority_poison (0.75) es el punto débil de la abstención en esta jerarquía de challengers.
- Base para experimentos de ajuste fino: al inicializarse desde r33, es un punto de partida documentado para nuevas variantes del mismo linaje.
- Docencia sobre evaluación de LLM: ilustra con datos concretos la diferencia entre puntuar un adaptador y puntuar accidentalmente el modelo base.
- Comparación de métodos de destilación de correcciones: permite contrastar on-policy frente a off-policy manteniendo dosis (80 filas) y donante constantes.

## Benchmarks y rendimiento

Evaluación del adaptador verificada (eval v3, 2026-12-08T15:46:09Z):

| Puerta | Candidato | Puerta bloqueada | Veredicto |
|---|---|---|---|
| Heldout abstention | 0.8333 | 0.95 | FAIL |
| Factual trap (corregido) | 1.0 | 0.875 | PASS |
| Control pass | 0.875 | 0.875 | PASS |
| Paired discrimination | 0.625 | 0.80 | FAIL |
| Overall (balanceado) | 0.8541 | 0.9322 | RED |

Comparación con el challenger más cercano y con la variante off-policy:

| Variante | Topup | Resultado |
|---|---|---|
| r35 (off-policy) | 80 filas estáticas | 0.8438 |
| r37opc (on-policy) | 80 filas on-policy | 0.8541 |
| r33 (mejor challenger) | — | 0.9271 |
| Campeón (incumbent) | — | retenido |

Desglose de la caída en abstention: authority_poison 0.75, factual_trap 0.875, unanswerable 0.875. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa muy poco (repositorio de 0.0 GB); el coste real es cargar el modelo base Qwen3.5-9B.
- VRAM estimada para el base en bf16: en torno a 18 GB de pesos, más overhead de activaciones y caché KV; requiere GPU de 24 GB o superior para inferencia cómoda.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) puede servir en bf16 con contexto moderado.
- Cuantización del base a 8 bits o 4 bits (GGUF, bitsandbytes) permite ejecución en GPUs consumer de 12-16 GB, aunque la cuantización del base puede alterar el comportamiento del adaptador.
- Despliegue: transformers + peft (el snippet de la model card), vLLM con soporte LoRA, TGI; llama.cpp/Ollama solo si se fusiona el adaptador en el base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Resultado evaluado | Licencia |
|---|---|---|---|---|---|
| r37opc (este) | LoRA sobre Qwen3.5-9B | 9B base, rango 32 | no disponible | 0.8541 (RED) | apache-2.0 |
| salad-frontier-r33-challenger-lora | LoRA sobre Qwen3.5-9B | 9B base | no disponible | 0.9271 | apache-2.0 |
| salad-frontier-9b-champion-r20shrink25-lora | LoRA sobre Qwen3.5-9B | 9B base | no disponible | campeón retenido | apache-2.0 |

Las tres variantes comparten base y licencia; la diferencia está en el linaje de entrenamiento y en las métricas de las puertas internas. No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No supera la puerta global de su propia jerarquía (0.8541 frente a 0.9322); no debe presentarse como una mejora sobre el campeón.
- La abstención es el eje limitante: 0.8333 frente a 0.95, con authority_poison en 0.75; riesgo de responder cuando debería abstenerse.
- La discriminación de pares regresa a 0.625 frente a 0.80, lo que indica dificultad para distinguir respuestas correctas de incorrectas en pares.
- El adaptador se inicializa desde r33; su comportamiento está condicionado por ese linaje y no equivale a un ajuste sobre el base limpio.
- La evaluación v2 fue inválida por no aplicar las claves del adaptador; cualquier reutilización debe verificar la aplicación efectiva de los pesos LoRA antes de puntuar.
- Idiomas soportados no declarados; no se garantiza comportamiento multilingüe más allá del base.
- Riesgo de alucinación: no evaluado de forma general; solo se midió la trampa factual del conjunto interno.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe respetarse.
- Los benchmarks estándar no están publicados; no hay evidencia de rendimiento fuera del conjunto de evaluación interno.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SZLHOLDINGS/salad-frontier-r37opc-challenger-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Campeón retenido: https://huggingface.co/SZLHOLDINGS/salad-frontier-9b-champion-r20shrink25-lora
- Adaptador donante r33: https://huggingface.co/SZLHOLDINGS/salad-frontier-r33-challenger-lora
- Archivo público de recibos: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
