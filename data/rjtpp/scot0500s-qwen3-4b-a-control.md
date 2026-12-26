# RJTPP/scot0500s-qwen3-4b-a-control

## Resumen
RJTPP/scot0500s-qwen3-4b-a-control es un adaptador LoRA (PEFT) sobre el modelo base unsloth/Qwen3-4B-unsloth-bnb-4bit, publicado por el usuario RJTPP en Hugging Face. Se trata de un ajuste fino QLoRA de rango 16 entrenado durante una época sobre un conjunto de datos combinado (`RJTPP/adapt-v2-reclassify`, split `sft`, y `RJTPP/sacot-omr-pool`, tarea 013) que suma 6.437 filas. Su particularidad es que implementa la técnica SA-CoT (self-declared effort tier, followed by reasoning at that tier), es decir, el modelo declara un nivel de esfuerzo antes de razonar y produce la traza de razonamiento coherente con ese nivel.

El repositorio ocupa aproximadamente 0,1 GB y contiene únicamente los pesos del adaptador en formato safetensors, no los pesos completos del modelo base. El pipeline, la licencia y los idiomas no están declarados en la ficha de Hugging Face. La relevancia de este artefacto reside en que documenta una receta reproducible de QLoRA (r=16, una época) aplicada a Qwen3-4B para experimentar con variantes de razonamiento controlado por nivel de esfuerzo declarado, un área de investigación activa en modelos pequeños de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B (base: unsloth/Qwen3-4B-unsloth-bnb-4bit) |
| Parametros totales | Modelo base Qwen3-4B: 4.000 millones aprox.; adaptador LoRA r=16: no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B, no declarada en la ficha) |
| Tipos de cuantizacion | Modelo base en BNB 4-bit; adaptador en safetensors (no cuantizado) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato de adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se apoya en Qwen3-4B, un transformer decoder-only del que no se detallan aquí las capas ni la ventana de contexto, ya que la información procedente de la ficha del adaptador no las incluye. El entrenamiento sigue una receta de QLoRA con rango 16 y una sola época, aplicada sobre el checkpoint cuantizado en 4-bit de unsloth (`unsloth/Qwen3-4B-unsloth-bnb-4bit`), lo que permite ajustar el modelo con huella de memoria reducida. La receta es la misma que la empleada en el resto de adaptadores de la familia `scot0500s`, lo que sugiere una campaña sistemática de comparación entre variantes.

Los datos de entrenamiento consisten en 6.437 filas obtenidas de `RJTPP/adapt-v2-reclassify` (split `sft`) y de `RJTPP/sacot-omr-pool` (tarea 013). Según la model card, corresponden a las filas de la tarea 008 deduplicadas, con la plantilla de etiquetas think inyectada y análisis FP8 regenerados. El objetivo declarado es el paradigma SA-CoT: el modelo emite primero una declaración de nivel de esfuerzo y después razona de acuerdo con ese nivel, lo que introduce una señal de autorregulación explícita en la traza de razonamiento.

## Capacidades
- Generación de trazas de razonamiento en formato de etiquetas think, con declaración previa del nivel de esfuerzo (SA-CoT).
- El modelo hereda las capacidades generales de Qwen3-4B en generación de texto, código y matemáticas, aunque el adaptador no documenta métricas específicas.
- No se documenta uso de tool calling ni de function calling.
- No se documenta comportamiento especial de agentes ni de razonamiento multi-paso más allá del formato SA-CoT.
- No hay declaración de capacidades multilingües ni de visión o audio.

## Casos de uso
- Investigación sobre control del esfuerzo de razonamiento: uso del adaptador como referencia (variante "a-control" frente a otras variantes `scot0500s`) para medir cómo cambia la longitud y la precisión de la cadena de razonamiento según el nivel declarado.
- Evaluación comparativa de adaptadores de razonamiento en modelos pequeños: servir como línea base para replicar la receta QLoRA r=16 en una época y contrastar resultados con los otros adaptadores de la familia.
- Generación de trazas de razonamiento con nivel de esfuerzo explícito para conjuntos de datos de entrenamiento posteriores (destilación de cadenas de razonamiento clasificadas por nivel).
- Experimentos de alineación instruccional a bajo coste: el adaptador pesa pocos megabytes y puede aplicarse sobre el checkpoint base cuantizado en entornos con VRAM reducida.
- Estudio de formatos de plantilla: útil para analizar cómo se comporta el modelo con la plantilla de etiquetas think inyectada frente a versiones sin ella.
- Prototipado reproducible de pipelines PEFT: al seguir una receta documentada, sirve como ejemplo de ajuste fino con QLoRA de un modelo de 4.000 millones de parámetros en una sola GPU de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El adaptador en sí ocupa aproximadamente 0,1 GB; la memoria necesaria viene determinada por el modelo base Qwen3-4B.
- Con el base en 4-bit (BNB), la inferencia completa requiere del orden de 4-6 GB de VRAM, aunque la cifra exacta no está documentada.
- Cabe en GPU de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4090 o superiores, siempre que el modelo base se cargue en 4-bit o en formatos GGUF cuantizados.
- Despliegue posible mediante vLLM, llama.cpp u Ollama para el base combinado con el adaptador; para PEFT con transformers se carga el base y se aplica el adaptador con `PeftModel`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RJTPP/scot0500s-qwen3-4b-a-control | Base Qwen3-4B + LoRA r16 | No disponible | No disponible | Hugging Face (0 descargas) | Adaptador SA-CoT de investigación |
| Otros adaptadores `scot0500s` (misma familia) | Base Qwen3-4B + LoRA r16 | No disponible | No disponible | Hugging Face | Misma receta, distintas variantes |
| Qwen3-4B base | 4.000 M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base sin adaptar |

No se dispone de datos de rendimiento de los comparables en la información proporcionada.

## Limitaciones y advertencias
- Es un adaptador LoRA, no un modelo independiente: requiere cargar el modelo base `unsloth/Qwen3-4B-unsloth-bnb-4bit` y aplicar el adaptador con PEFT.
- Licencia no declarada: no puede asumirse uso comercial sin verificar la licencia del base y del adaptador.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base en el repositorio.
- Riesgo de alucinación y sesgos heredado del modelo base Qwen3-4B, no mitigado de forma documentada en el adaptador.
- El corpus de entrenamiento es pequeño (6.437 filas) y de una tarea concreta, por lo que el comportamiento puede degradarse fuera de ese dominio.
- El repositorio no declara idiomas soportados ni longitud de contexto; cualquier uso multilingüe o de contexto largo debe validarse empíricamente.
- La model card menciona las etiquetas think: conviene verificar en producción que el formato de salida coincide con la plantilla esperada y que el nivel de esfuerzo declarado se respeta.

## Enlaces
- Hugging Face: https://huggingface.co/RJTPP/scot0500s-qwen3-4b-a-control
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Dataset `adapt-v2-reclassify`: https://huggingface.co/datasets/RJTPP/adapt-v2-reclassify
- Dataset `sacot-omr-pool`: https://huggingface.co/datasets/RJTPP/sacot-omr-pool
