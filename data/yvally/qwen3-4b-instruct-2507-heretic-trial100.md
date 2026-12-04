# Yvally/Qwen3-4B-Instruct-2507-heretic-trial100

## Resumen

Yvally/Qwen3-4B-Instruct-2507-heretic-trial100 es un ajuste fino derivado de Qwen3-4B-Instruct-2507, el modelo instructivo de 4 mil millones de parámetros publicado por el equipo Qwen de Alibaba en julio de 2025. El autor del repositorio es el usuario Yvally y el nombre del modelo sugiere un experimento de "abliteration" o eliminación de rechazos (proceso habitualmente denominado *heretic* en la comunidad de modelos sin censura), ejecutado en una prueba concreta (trial100).

La model card publicada es prácticamente vacía: solo contiene la declaración de licencia Apache 2.0, sin descripción del proceso de entrenamiento, datos utilizados, hiperparámetros ni resultados de evaluación. No hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, lo que indica un experimento personal de publicación reciente y sin validación comunitaria.

Por tanto, esta ficha describe lo que se puede inferir de forma rigurosa del modelo base Qwen3-4B-Instruct-2507 y marca explícitamente como "no disponible" todo lo específico del ajuste fino que el autor no ha documentado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B-Instruct-2507); detalles del ajuste fino no disponibles |
| Parámetros totales | 4 mil millones (heredado del modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens en el modelo base Qwen3-4B-Instruct-2507; no confirmado en este ajuste |
| Tipos de cuantización | no disponible en el repositorio; el modelo base admite GGUF, AWQ, GPTQ y FP8 en el ecosistema Qwen |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen3 cubre más de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no declara safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4 mil millones de parámetros con atención por cabezas agrupadas (GQA), embeddings rotatorios (RoPE) y una ventana de contexto nativa de 262 144 tokens. Fue entrenado por Alibaba Qwen con un pipeline que combina preentrenamiento masivo multilingüe, ajuste supervisado y optimización por preferencias, y en la variante "2507" (julio de 2025) el equipo eliminó el modo de razonamiento explícito, dejando un modelo puramente instructivo con latencia más baja y mejor alineación en tareas generales.

Del ajuste fino concreto de Yvally no hay información publicada: se desconoce el dataset, el número de pasos, la técnica (DPO, ORPO, abliteration por proyección de direcciones de rechazo, etc.) y los hiperparámetros. El sufijo "heretic-trial100" sugiere un experimento de eliminación de comportamientos de rechazo mediante la herramienta Heretic, pero esto es una inferencia a partir del nombre y no un dato confirmado por el autor.

## Capacidades

- Generación de texto instructivo en múltiples idiomas, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento de un solo paso sin cadena de pensamiento explícita (la variante 2507 eliminó el modo thinking).
- Generación de código y matemáticas a nivel de un modelo de 4B, suficiente para autocompletado y tareas acotadas.
- Soporte de tool calling y function calling en el modelo base (formato Hermes/Qwen), presumiblemente conservado salvo que el ajuste lo haya degradado.
- Capacidad de seguir instrucciones multi-turno y mantener contexto largo gracias a la ventana de 262 144 tokens del modelo base.
- Comportamiento de rechazo potencialmente reducido respecto al original, según sugiere el nombre del repositorio; no verificado.

## Casos de uso

- Experimentación en investigación sobre alineación y abliteration: el modelo sirve como punto de comparación frente a Qwen3-4B-Instruct-2507 original para medir cuánto se degrada la utilidad al eliminar rechazos.
- Prototipado de asistentes conversacionales en local: con 4B de parámetros cabe en GPU de consumo y permite iterar rápido en entornos de desarrollo sin coste de API.
- Generación de texto en pipelines de bajo presupuesto: tareas de resumen, reescritura o clasificación donde un modelo pequeño y con licencia Apache 2.0 es suficiente.
- Fine-tuning posterior como base: al ser Apache 2.0 y de tamaño reducido, es adecuado como punto de partida para ajustes específicos de dominio.
- Evaluación de robustez y seguridad: útil para estudiar cómo responde un modelo con rechazos atenuados ante prompts sensibles, en un entorno controlado de investigación.
- Despliegue en edge o en CPU: con cuantización a 4 bits (Q4_K_M) el modelo base ocupa alrededor de 2,5 GB, lo que permite ejecutarlo en portátiles y dispositivos con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas del ajuste fino ni comparación con el modelo base.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 8 GB para los 4B parámetros más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M): aproximadamente 2,5-3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para FP16; A100 o H100 solo si se necesita servir muchas peticiones concurrentes con contexto largo.
- Cabe en GPU de consumo: sí, desde una RTX 3060 12 GB en FP16 y desde GPUs de 6-8 GB con cuantización a 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM y TGI para el modelo base; para este ajuste concreto habría que convertirlo a GGUF o AWQ si el repositorio solo contiene safetensors, algo que la model card no aclara.
- Latencia y throughput: no disponibles para este ajuste; en el modelo base, un 4B en una RTX 4090 suele generar del orden de 80-120 tokens por segundo en FP16 y más de 150 en cuantización a 4 bits, pero son cifras orientativas no verificadas aquí.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yvally/Qwen3-4B-Instruct-2507-heretic-trial100 | 4B | 262 144 (heredado, no confirmado) | Apache 2.0 | Repositorio personal, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262 144 | Apache 2.0 | Modelo oficial, ampliamente adoptado |
| Meta Llama 3.2 3B Instruct | 3B | 131 072 | Llama 3.2 Community License | Modelo oficial, muy adoptado |
| Microsoft Phi-4-mini-instruct | 3,8B | 131 072 | MIT | Modelo oficial, bien documentado |

El ajuste de Yvally no aporta métricas públicas que permitan comparar rendimiento; su interés es experimental y su trazabilidad es muy inferior a la de los modelos oficiales de la tabla.

## Limitaciones y advertencias

- La model card no documenta el proceso de entrenamiento, el dataset ni los hiperparámetros, lo que impide reproducir el ajuste o auditar sus efectos.
- El nombre "heretic" sugiere una reducción deliberada de los rechazos de seguridad; esto puede aumentar la probabilidad de respuestas dañinas, sesgadas o inapropiadas en producción.
- Riesgo de alucinación inherente a un modelo de 4B, mayor que en modelos de 30B o superiores.
- No hay confirmación de que las capacidades de tool calling, multilingüismo o contexto largo del modelo base se conserven tras el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el despliegue en producción corre por cuenta del integrador.
- Cero descargas y cero likes implican ausencia de validación comunitaria: no hay evidencia externa de calidad ni de estabilidad.
- La fecha de creación indicada (2026-12-03) es futura respecto a la publicación del modelo base, lo que conviene tratar con cautela al evaluar la procedencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yvally/Qwen3-4B-Instruct-2507-heretic-trial100
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Blog oficial de Qwen3: https://qwen.ai/blog
- Repositorio GitHub de Qwen: https://github.com/QwenLM/Qwen3
- Herramienta Heretic (eliminación de rechazos): https://github.com/p-e-w/heretic
