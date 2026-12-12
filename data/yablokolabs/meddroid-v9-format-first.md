# yablokolabs/meddroid-v9-format-first

## Resumen

MedDroid-v9 format-first es un adaptador LoRA derivado de MedDroid-v9, que a su vez parte de MedGemma-4B-it (la variante de Google basada en Gemma para dominios sanitarios). Lo publica el usuario yablokolabs como continuación entrenada para que el modelo mantenga el contrato de respuesta de "Second Opinion" en casos clínicos complejos, priorizando el cumplimiento del formato sobre la calidad del razonamiento diagnóstico. El adaptador tiene 14,9 millones de parámetros entrenables sobre un modelo base de aproximadamente 3.880 millones de parámetros.

La relevancia de esta ficha es doble: por un lado documenta un caso de uso de ajuste fino con Unsloth sobre datos médicos estructurados (MedCaseReasoning); por otro, la propia model card es inusualmente honesta y reporta que el fine-tune empeora el rendimiento diagnóstico del modelo original (top-5 cae del 55 % al 35 %) a cambio de reducir la latencia diez veces (de 200 s a 20 s por caso) y bajar de 19 a 16 las violaciones de formato sobre 20 casos. Es, por tanto, un ejemplo útil de cómo un objetivo de entrenamiento mal alineado con la métrica que importa degrada el modelo.

El modelo está pensado exclusivamente para evaluación en investigación y hackatones, no para uso clínico, y solo declara soporte de inglés. Se distribuye como adaptador PEFT en safetensors y como GGUF cuantizado Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma, base MedGemma-4B-it) con adaptador LoRA |
| Parametros totales | 3.880.263.168 (modelo base); 14,9 M entrenables en el adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el entrenamiento usó secuencia máxima de 4096 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; entrenamiento en 4 bits (bnb-4bit); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | other (hereda las restricciones de Google Health AI Developer Foundations) |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre MedGemma-4B-it, un transformer decoder-only de la familia Gemma adaptado al dominio médico. El adaptador se entrena con Unsloth en 4 bits, 3 épocas, 315 pasos, batch 1 con acumulación de gradiente 8, learning rate 5e-5 con scheduler coseno, optimizador adamw_8bit y longitud máxima de secuencia de 4096 tokens. La pérdida final de entrenamiento fue 0,573. La exportación a GGUF se hizo con `save_pretrained_gguf`.

Los datos de entrenamiento provienen del split de train abierto de MedCaseReasoning (13.092 casos). Los objetivos se construyen de forma determinista usando las tablas ICD-10-CM de CMS/CDC como única autoridad de codificación: los hechos son frases del propio caso limitadas a 160 caracteres, el diagnóstico publicado encabeza el diferencial, las alternativas son las que los autores del caso consideraron (completadas con miembros de la misma familia del índice alfabético ICD-10-CM) y cada código debe ser una frase del índice o contener una. Cada objetivo se valida con la función `validate()` del harness y se descarta si falla. Solo sobreviven 833 de 13.092 casos (6,4 %); el cuello de botella es la codificación ICD-10-CM, ya que 9.542 diagnósticos publicados son enfermedades raras que ICD-10-CM no lista bajo ese nombre. No se reporta uso de RLHF ni DPO.

## Capacidades

- Generación de texto clínico estructurado siguiendo un contrato de respuesta tipo "Second Opinion" (hechos, diagnóstico, diferencial, códigos ICD-10-CM, anchoring, red flags).
- Razonamiento diagnóstico sobre casos clínicos de complejidad variable, con salida en formato JSON-like validable.
- Codificación ICD-10-CM restringida a frases del índice alfabético (no mapeo difuso de texto libre).
- Generación de diferenciales de diagnóstico (aunque con tendencia a producir diferenciales de una sola entrada en el 20 % de los casos evaluados).
- Capacidad conversacional multi-turno (etiqueta conversational en Hugging Face).
- Compatibilidad con endpoints de inferencia (endpoints_compatible).
- Capacidades multimodales: no disponibles en esta variante (aunque MedGemma base las soporta, el adaptador se evalúa solo en texto).
- Tool calling / function calling: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Evaluación de contratos de formato en pipelines de investigación: el modelo sirve para probar harnesses de validación (`validate()`) y medir tasas de violación de formato en respuestas clínicas estructuradas, dado que el autor publica `scores.json` con todas las filas por caso.
- Prototipado rápido de asistentes de segunda opinión en hackatones: con 20 s por caso frente a 200 s de MedDroid-v9, permite iterar sobre prompts y esquemas de salida en entornos con recursos limitados (el GGUF Q4_K_M de 2,49 GB cabe en GPU de consumo).
- Generación de candidatos de codificación ICD-10-CM para revisión humana: el modelo produce códigos anclados al índice alfabético, útiles como sugerencia que un codificador profesional valida después.
- Benchmarking de técnicas de ajuste fino: sirve como caso de estudio negativo de cómo un objetivo de entrenamiento (formato) mal alineado con la métrica principal (ranking diagnóstico) degrada el rendimiento, útil para docencia e investigación en alineamiento.
- Extracción estructurada de hechos clínicos: el modelo puede generar el bloque de "facts" a partir de notas de caso, con la limitación de 160 caracteres por hecho que se usó en el entrenamiento.
- Despliegue en local para pruebas de integración: el GGUF Q4_K_M se puede cargar con llama.cpp u Ollama en una estación de trabajo con GPU de 8-12 GB para validar pipelines antes de pasar a modelos mayores.
- Investigación sobre calibración y concisión: el autor documenta que el fine-tune es "conciso, confiado y menos a menudo correcto", lo que lo convierte en un sujeto útil para estudiar sobreconfianza en modelos médicos.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan MedDroid-v9 y format-first sobre los mismos 20 casos abiertos con el mismo harness (`meddroid_eval.load_medcasereasoning(n=20, seed=42, split="test")`, evaluado con `run()` + `evaluate()` del starter). Ambos modelos se ejecutaron con `transformers` y el mismo formato de turnos Gemma, porque los wheels precompilados de `llama-cpp-python` son CUDA 12 y fallan en la imagen CUDA 13 de Kaggle.

| Métrica | MedDroid-v9 | format-first |
|---|---|---|
| top-1 | 40 % | 35 % |
| top-3 | 55 % | 35 % |
| top-5 | 55 % | 35 % |
| Problemas de formato | 19/20 | 16/20 |
| Errores | 0 | 0 |
| Segundos por caso | 200 | 20 |

Desglose de fallos de formato en format-first (según `scores.json`): 15 de 20 respuestas copian el texto de ejemplo del prompt en el campo `anchoring` ("is the working diagnosis still supported? 1-2 sentences"); 4 de 20 emiten un diferencial de una sola entrada, de modo que top-3 no puede superar a top-1; el resto son diferenciales cortos y entradas repetidas. En MedDroid-v9 el problema de `anchoring` aparece 21 veces.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M pesa 2,49 GB; con overhead de contexto (4096 tokens) se recomienda al menos 6-8 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 para servir varias instancias.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, etc.).
- Opciones de despliegue: llama.cpp, Ollama, `llama-cpp-python` (atención: los wheels precompilados son CUDA 12 y fallan en CUDA 13), `transformers` + PEFT para cargar el adaptador sobre el base en 4 bits, vLLM (compatibilidad con adaptadores LoRA no verificada en la información disponible), TGI (no verificado).
- Latencia y throughput: 20 s por caso medidos en la imagen CUDA 13 de Kaggle con `transformers`; no se reportan medidas de throughput agregado ni de latencia con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | top-5 (20 casos) | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedDroid-v9 format-first | 3,88 B (14,9 M LoRA) | 4096 (entrenamiento) | 35 % | 16/20 violaciones | other (Health AI DF) | Hugging Face, GGUF Q4_K_M |
| MedDroid-v9 | 3,88 B (LoRA) | 4096 (entrenamiento) | 55 % | 19/20 violaciones | other (Health AI DF) | Hugging Face (CryptoGod97/meddroid-v9-lora) |
| MedGemma-4B-it | 4 B | no disponible | no evaluado en este harness | no evaluado | Health AI Developer Foundations | Hugging Face (Google) |

No se dispone de comparación con otros modelos médicos de tamaño similar (por ejemplo, variantes de Llama o Mistral ajustadas a dominio clínico) en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el fine-tune es peor que MedDroid-v9 en el ranking del diagnóstico confirmado: top-5 cae del 55 % al 35 %. No debe usarse como sustituto del modelo original cuando importe la precisión diagnóstica.
- 15 de 20 respuestas copian el texto de ejemplo del prompt en el campo `anchoring`; es un defecto de diseño del prompt que el fine-tune hereda y que el entrenamiento con `anchoring: null` no corrigió.
- 4 de 20 respuestas generan diferenciales de una sola entrada, lo que limita estructuralmente el top-3 y el top-5.
- El conjunto de entrenamiento es muy pequeño (833 casos de 13.092, el 6,4 %) y está sesgado hacia diagnósticos codificables en ICD-10-CM; las enfermedades raras quedan infrarrepresentadas.
- El modelo solo declara soporte de inglés; no hay evidencia de comportamiento en castellano.
- Riesgo de alucinación en códigos ICD-10-CM y en el contenido clínico: aunque el entrenamiento exige anclaje al índice, no hay garantía de que la inferencia respete esa restricción.
- Licencia "other" heredada de Google Health AI Developer Foundations: restringe el uso clínico y exige revisar los términos antes de cualquier despliegue comercial. El autor indica explícitamente que se publica para investigación y evaluación en hackatones, no para uso clínico.
- No es un dispositivo médico ni sustituye el juicio de un profesional cualificado; la model card lo describe como "decision support for a qualified doctor. Not a diagnosis".
- Sesgos demográficos y clínicos: no se reporta análisis de sesgo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yablokolabs/meddroid-v9-format-first
- Modelo base del adaptador (MedDroid-v9 LoRA): https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Modelo base de MedGemma: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- Dataset MedCaseReasoning: no disponible enlace directo en la información proporcionada (se menciona el split de train abierto con 13.092 casos)
- Tablas ICD-10-CM de CMS/CDC: no disponible enlace directo en la información proporcionada
- Repositorio del harness `meddroid_eval`: no disponible enlace directo en la información proporcionada
- Vídeo narrado de 2:32 min: incluido en el repo (`video/meddroid-v9-narrated.mp4`)
- Resultados por caso: incluido en el repo (`scores.json`)
