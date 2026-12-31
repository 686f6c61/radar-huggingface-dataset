# reaperdoesntknow/Qemma-Q14B

## Resumen

Qemma-Q14B es un modelo híbrido experimental publicado en Hugging Face por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division). Se construye fusionando a nivel de pesos dos arquitecturas distintas: el cuerpo MLP de Gemma-3 (1B) y la atención/cabeza de Qwen3-14B, proyectadas y alineadas al tamaño oculto de Gemma. No emplea adaptadores: la fusión es directa sobre los pesos, y después se somete a un ajuste supervisado (SFT) para razonamiento paso a paso.

El modelo se presenta como una demostración de una formulación matemática propia del autor, el Gap Envelope Integral (GEI), incluida dentro de un marco llamado Discrepancy Calculus (DISC) para medir discontinuidades en la fusión de geometrías de pesos heterogéneas. Es relevante como caso de estudio de fusión cross-architecture y como ejemplo de modelo híbrido de bajo número de parámetros efectivos con contexto muy extendido mediante RoPE scaling de tipo YaRN.

Los metadatos del Hub indican 1.009.478.016 parámetros totales en los pesos (aproximadamente 1B), pese al sufijo "Q14B" del nombre, que hace referencia a Qwen3-14B como uno de los modelos base. El repositorio ocupa 24,3 GB. La licencia es Open Software License 3.0 (OSL-3.0) y el modelo solo declara inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) + atención estilo Qwen regrouped a cabezas 4x256; head_dim=128, hidden=5120, intermediate_size=17408, num_attn_heads=40, KV heads=8, num_hidd_layers=40 |
| Parametros totales | 1.009.478.016 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 524288 (max_position_embeddings con YaRN RoPE scaling, ratio 1:*) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en bfloat16/safetensors según el quick start) |
| Idiomas soportados | en (inglés) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo combina el backbone de Gemma-3 1B, con 26 capas, dimensión oculta 1152 y MLP de 6912, con mecanismos de atención de estilo Qwen3-14B reagrupados a la configuración de cabezas de Gemma (4x256). El autor indica head_dim=128, hidden=5120, intermediate_size=17408, 40 cabezas de atención y 8 cabezas KV, con 40 capas ocultas. La fusión se realiza directamente a nivel de pesos, proyectando y alineando las representaciones a la dimensión oculta de Gemma, sin adaptadores. El tokenizador y la plantilla de chat son los de Gemma-3. Esta variante "Redux" añade además un segundo merge entre Qemma-redux y Qwen3-14B y un esquema de RoPE scaling basado en YaRN con ratio 1:* y max_position_embeddings = 524288.

El entrenamiento posterior a la fusión consistió en aproximadamente 512 pasos de warm-start con HuggingFaceH4/ultrachat_200k, seguidos de una ronda breve de 8 pasos para favorecer la realineación de embeddings tras la fusión, y aproximadamente 256 pasos de SFT con TIGER-Lab/MathInstruct y ultrachat_200k. La lógica de fusión se actualiza para permitir fusión por capa y alineación de embeddings posterior a la fusión. El marco teórico declarado es Discrepancy Calculus (DISC), con el operador de discrepancia y el Gap Envelope Integral descrito en la model card, orientado a cuantificar el salto entre representaciones en los límites de cada capa fusionada. Las versiones de herramientas indicadas son TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1.

## Capacidades

- Generación de texto en inglés con plantilla de chat específica de Gemma-3.
- Razonamiento paso a paso y seguimiento de instrucciones, entrenado mediante SFT sobre ultrachat_200k y MathInstruct.
- Razonamiento matemático básico derivado de MathInstruct.
- Soporte de modo de razonamiento con etiquetas think en la plantilla de entrada.
- Uso como base para investigación en fusión de arquitecturas y como punto de partida para SFT o RLHF adicionales.
- No se documenta soporte de tool calling, function calling, capacidades de agente, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación en fusión de modelos: el modelo sirve como banco de pruebas para estudiar la fusión por capas entre Gemma-3 y Qwen3 y medir el efecto de la alineación de embeddings posterior a la fusión.
- Estudio del Gap Envelope Integral: permite validar empíricamente el marco DISC comparando las discontinuidades introducidas en los límites de capa con el comportamiento observado en generación.
- Base para SFT adicional: al ser un modelo de aproximadamente 1B con tokenizador Gemma-3 y plantilla de chat lista, puede usarse como punto de partida para ajustes supervisados específicos de dominio con presupuesto de cómputo reducido.
- Experimentos de contexto largo: con max_position_embeddings de 524288 y YaRN, permite probar conversaciones o documentos extensos, siempre que se valide la calidad real en longitudes altas.
- Generación de texto conversacional en inglés: para prototipos de asistentes de chat ligeros con ultrachat_200k como referencia de entrenamiento.
- Evaluación de ruido de razonamiento: útil para comparar la calidad del modo think frente a otros modelos pequeños con etiquetas think, como línea base en estudios de razonamiento stepwise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Con 1.009.478.016 parámetros, en bfloat16 los pesos ocupan aproximadamente 2 GB; en otras precisiones o cuantizaciones concretas no hay datos publicados, pero el orden de magnitud es inferior a 1-2 GB para formatos de 4 bits.
- El repo ocupa 24,3 GB por los checkpoints y artefactos adicionales, lo que conviene considerar en almacenamiento.
- Cabe en GPUs de consumo: cualquier tarjeta con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.) es suficiente para inferencia en bfloat16 o cuantizada, sujeta a la longitud de contexto efectiva.
- GPU de datacenter como A100 o H100 no son necesarias para inferencia, pero pueden acelerar experimentos de entrenamiento o evaluación a contexto largo.
- Opciones de despliegue: transformers (la única ruta documentada en la model card, con AutoModelForCausalLM en bfloat16). No hay GGUF publicado ni instrucciones para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles. La model card no reporta tiempos de generación ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Qemma-Q14B | 1.009.478.016 | 524288 (YaRN) | OSL-3.0 | Hugging Face | no disponible |
| google/gemma-3-1b-it (base) | aproximadamente 1B | no disponible en la información | Gemma Terms | Hugging Face | no disponible |
| Qwen/Qwen3-14B (base) | 14B | no disponible en la información | Apache/otro según repo | Hugging Face | no disponible |
| Qwen3-1.7B-Thinking-Distil (mismo autor) | 1.7B | no disponible | no disponible | Hugging Face | no disponible |

La comparación directa está limitada porque la información disponible no aporta cifras de benchmarks ni especificaciones completas de los modelos base; los modelos equivalentes más naturales son los dos modelos base de la fusión y otros modelos pequeños de la misma colección del autor.

## Limitaciones y advertencias

- Modelo experimental de investigación; la model card advierte explícitamente que puede alucinar y que no debe usarse en decisiones críticas de seguridad, médicas, legales o financieras.
- Solo declara inglés; no hay evidencia de calidad multilingüe.
- El nombre "Q14B" puede sugerir un tamaño que no se corresponde con los parámetros reales declarados en el Hub (aproximadamente 1B), lo que exige verificar especificaciones antes de integrarlo.
- Licencia OSL-3.0: es una licencia de código abierto con determinadas obligaciones (por ejemplo, copyleft sobre artefactos derivados según su redacción); conviene revisarla antes de uso comercial.
- Contexto nominal muy alto (524288) mediante YaRN, pero no hay evaluación publicada de calidad a contextos largos, por lo que la ventana efectiva podría ser mucho menor.
- La fusión cross-architecture introduce posibles discontinuidades entre capas; sin benchmarks no se puede confirmar estabilidad numérica ni coherencia en razonamiento.
- No hay formatos GGUF ni cuantizaciones publicadas, lo que restringe el despliegue a transformers o requiere cuantización propia.
- El uso de un tokenizador Gemma-3 con atención estilo Qwen puede provocar comportamientos de generación imprevistos; la plantilla de chat debe aplicarse correctamente (chat_template.jinja).
- Los detalles de la model card sobre el marco DISC (Gap Envelope Integral) son material teórico del autor y no sustituyen una evaluación empírica del modelo.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base Gemma-3 1B IT: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de SFT matemático: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio de TRL: https://github.com/huggingface/trl
- Portfolio del autor (colección DistilQwen): https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Modelo del mismo autor (referencia): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Otras referencias de la model card (paper "On the Formal Analysis of Discrepancy Calculus", CIx 2026, Convergent Intelligence LLC: Research Division): sin URL disponible en la información proporcionada.
