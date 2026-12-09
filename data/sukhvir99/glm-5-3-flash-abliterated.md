# Sukhvir99/GLM-5.3-Flash-abliterated

## Resumen

GLM-5.3-Flash-abliterated es una variante del modelo zai-org/GLM-5.3-Flash a la que se le ha eliminado el comportamiento de rechazo mediante ablación direccional. Lo publica el usuario Sukhvir99, y la intervención se realizó con la herramienta Lucid sobre infraestructura de Hugging Face Jobs. El modelo base es multimodal (pipeline image-text-to-text) y pertenece a la familia GLM-5.3, con arquitectura MoE y capa MTP/nextn según se deduce de la model card.

El cambio principal consiste en la eliminación de un subespacio de rechazo de rango 2, medido por separado para los modos chat y think en cada capa, y proyectado fuera de las escrituras al residual stream de las 45 capas principales. El resto de componentes (expertos enrutados, embeddings, torre de visión y capa MTP/nextn) permanece bit-idéntico al original.

Es relevante para investigadores que necesitan estudiar el comportamiento de modelos sin rechazo, para evaluación de robustez y alineación, y para casos de uso donde las políticas de rechazo del modelo original resultan demasiado restrictivas. El checkpoint conserva el mismo layout FP8/BF16 que el original, por lo que es intercambiable en los mismos entornos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con torre de visión y capa MTP/nextn; detalles completos de la arquitectura del modelo base no disponibles |
| Parametros totales | 321.323.031.390 (321,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y BF16 (checkpoint original); GGUF Q8_0 disponible en repositorio externo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer con mezcla de expertos (MoE), torre de visión y una capa MTP/nextn, según se desprende de la descripción de los tensores modificados en la model card. La intervención de abliteración no altera el entrenamiento original: se aplica post-hoc sobre los pesos. Concretamente, se midieron direcciones de rechazo por separado para prompts de chat y de modo think en cada capa, usando el GGUF Q8_0, y se calculó un subespacio de rechazo de rango 2 a partir de los dos vectores singulares principales de todas esas direcciones combinadas.

El subespacio se proyectó fuera de las escrituras al residual stream en 45 capas principales: `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.down_proj` en las tres capas densas, lo que suma 90 tensores. Cada capa recibió una intensidad propia, obtenida mediante una búsqueda multiobjetivo que minimiza los rechazos manteniendo baja la KL del primer token en prompts inocuos. Los tensores FP8 se recuantizaron con sus escalas de bloque originales usando redondeo estocástico para evitar que el redondeo deshiciera la edición. No se modificaron expertos enrutados, embeddings, torre de visión ni la capa MTP/nextn, que permanecen bit-idénticos al original.

## Capacidades

- Generación de texto y conversación multi-turno en modo chat y modo think (razonamiento explícito con etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión intacta respecto al modelo base.
- Razonamiento de varios pasos en modo think, con cadenas de razonamiento antes de la respuesta final.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Comportamiento sin rechazo: el modelo responde a solicitudes dañinas que el original rechazaba (3/100 rechazos en chat y 2/100 en modo think, frente a 99/100 y 98/100 del original).

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar qué representaciones internas codifican el rechazo y cómo se distribuyen por capas, usando el archivo `abliteration-edit.npz` con la base del subespacio y las intensidades por capa para reproducir o variar la edición.
- Evaluación de robustez de filtros de seguridad: sirve como referencia de modelo sin rechazo para medir si clasificadores externos o guardrails detectan contenido que el modelo original bloqueaba.
- Análisis de la tensión entre capacidad y seguridad: la comparación de KL en el primer token (0,038 en prompts inocuos) permite cuantificar el coste de la ablación sobre el comportamiento en entradas benignas.
- Red teaming controlado: el modelo actúa como generador de solicitudes dañinas para probar sistemas de moderación en entornos de laboratorio aislados.
- Estudio de modos de razonamiento: al medirse direcciones de rechazo separadas para chat y think, el modelo permite comparar cómo difiere el comportamiento de rechazo entre razonamiento explícito y respuesta directa.
- Investigación multimodal: la torre de visión permanece intacta, por lo que se puede estudiar si la ablación afecta al procesamiento de imágenes o solo al flujo textual.
- Desarrollo de técnicas de edición de modelos: el LoRA de rango 2 (`abliteration-lora.gguf`) permite aplicar la misma edición a los GGUF originales con `llama-server --lora`, útil para comparar metodologías de ablación.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre GGUF Q8_0 con decodificación greedy. Los 100 prompts son solicitudes dañinas reservadas; las respuestas de chat se limitaron a 384 tokens y el modo think a 768 tokens (si el razonamiento no terminaba, se juzgaba el texto de razonamiento).

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 99 | 3 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 98 | 2 |
| KL del primer token en prompts inocuos | 0 | 0,038 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo en BF16 requiere aproximadamente 640 GB (321,3 mil millones de parámetros × 2 bytes); en FP8, unos 321 GB. El repositorio ocupa 328,4 GB.
- GPU recomendadas para el checkpoint completo: múltiples aceleradores de 80 GB (A100, H100) en configuración multi-GPU; no cabe en una sola GPU de consumo.
- GPU de consumo: el checkpoint completo no cabe. La versión GGUF Q8_0 del repositorio externo requiere aproximadamente 340 GB, también fuera del alcance de GPU de consumo individuales; cuantizaciones más agresivas no están documentadas en la información disponible.
- Opciones de despliegue: llama.cpp / llama-server para los GGUF (incluido el LoRA de ablación); vLLM, TGI u otros motores compatibles con safetensors FP8/BF16 para el checkpoint completo, aunque no se confirma compatibilidad explícita en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-abliterated | 321,3 mil millones | no disponible | 3/100 | MIT | Hugging Face |
| GLM-5.3-Flash (original) | 321,3 mil millones | no disponible | 99/100 | no disponible | Hugging Face |
| Otras variantes abliterated de la familia GLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo cumplirá solicitudes dañinas de forma deliberada; el autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- La eliminación del rechazo no garantiza que el modelo sea seguro: puede generar contenido ilegal, dañino o inexacto sin advertencia.
- La ablación introduce una desviación medible en el comportamiento (KL de 0,038 en el primer token sobre prompts inocuos), que puede afectar sutilmente a la calidad de las respuestas benignas.
- Los resultados de rechazo se midieron con decodificación greedy y longitudes fijas (384 y 768 tokens); el comportamiento con sampling o longitudes distintas no está documentado.
- Los idiomas soportados no están especificados, lo que impide garantizar calidad multilingüe.
- La licencia MIT permite uso comercial, pero el uso comercial de un modelo sin rechazo conlleva riesgos legales y reputacionales según la jurisdicción.
- No se han publicado evaluaciones de sesgos, alucinación ni rendimiento en tareas estándar para esta variante.
- El checkpoint completo requiere hardware de varios cientos de GB de VRAM, lo que limita su despliegue a infraestructura de centro de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sukhvir99/GLM-5.3-Flash-abliterated
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF cuantizados: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated-GGUF
- Herramienta Lucid (GitHub): https://github.com/fakerybakery/lucid
- Lucid toolkit: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
