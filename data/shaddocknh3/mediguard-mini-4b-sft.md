# ShaddockNH3/mediguard-mini-4b-sft

## Resumen

MediGuard-Mini-4B-SFT es un modelo de lenguaje especializado en triaje semántico previo a la consulta médica y detección de especialidad errónea para el chino. Lo desarrolla el usuario ShaddockNH3 y se construye mediante un ajuste fino QLoRA en 4 bits (1 época, cálculo en bf16) sobre el modelo base Qwen/Qwen3.5-4B, con los pesos posteriormente fusionados y exportados en formato safetensors.

El modelo resuelve un problema concreto de los sistemas de preconsulta médica: clasificar la urgencia de un paciente y validar si la especialidad solicitada es la adecuada antes de llegar al profesional sanitario. Su relevancia radica en que, frente al modelo base sin ajuste, reduce los falsos positivos de urgencia en el conjunto val_170 (1,6 % frente a 5,5 %) y mejora la precisión de especialidad en una prueba ciega de 12 especialidades (96,7 % frente a 95,0 %).

El modelo tiene 4.205.751.296 parámetros, contexto no disponible en la información proporcionada y está orientado exclusivamente al idioma chino (zh). Se publica bajo licencia MIT, aunque el autor advierte explícitamente que no constituye diagnóstico médico ni recomendación de prescripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (tag qwen3_5_text), ajuste fino QLoRA 4-bit sobre Qwen/Qwen3.5-4B |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; el entrenamiento se realizo en bf16; cuantizaciones de inferencia (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de texto de 4.205 millones de parámetros. Sobre esa base se aplica un ajuste fino supervisado (SFT) mediante QLoRA en 4 bits durante 1 época, con cálculo en bf16, y posteriormente se fusionan los adaptadores en los pesos finales, exportados en safetensors. El modelo base aparece etiquetado como `base_model:Qwen/Qwen3.5-4B` y `base_model:finetune:Qwen/Qwen3.5-4B`.

El entrenamiento está orientado a tareas de triaje semántico y detección de especialidad errónea en preconsulta médica en chino, con salida estructurada en JSON (tags `medical`, `triage`, `json`). No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni de si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del propio procedimiento QLoRA.

## Capacidades

- Clasificación de urgencia médica (con etiquetas como RED, según las pruebas reportadas) orientada a triaje previo a consulta.
- Salida estructurada en JSON con adherencia de esquema del 100,0 % en ambos conjuntos de prueba.
- Identificación de especialidad médica y detección de especialidad errónea (misrouting) en pruebas sobre 12 especialidades.
- Reducción de falsos positivos en la asignación de nivel de urgencia en comparación con el modelo base sin ajuste.
- Cumplimiento de formato "compliant/clean" del 100,0 % en las pruebas reportadas.
- Soporte de tool calling, function calling, modos de razonamiento (etiquetas think), visión, audio, agentes multi-paso y capacidades multilingües más allá del chino: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación previa de urgencia en sistemas de preconsulta médica: el modelo procesa la descripción del paciente y emite un nivel de urgencia en JSON estructurado, reduciendo el porcentaje de falsos positivos (0,9 % en holdout_blind) frente al modelo base (5,5 % en val_170) y disminuyendo la carga del personal sanitario.
- Detección de especialidad errónea en derivaciones: verifica si la especialidad solicitada concuerda con la descripción clínica del paciente (96,7 % de precisión ciega), permitiendo reasignar correctamente antes de la cita.
- Filtrado previo en plataformas de telemedicina: actúa como guardián (guard) antes de que el caso llegue a un profesional, marcando casos sospechosos mediante salida JSON verificable.
- Integración de reglas + modelo en cascada: se usa como nivel intermedio de validación junto a reglas duras (L1) y revisión en la nube (L3), aprovechando su cumplimiento de esquema del 100 %.
- Análisis de flujos de preconsulta a escala: procesa grandes volúmenes de descripciones para clasificar urgencia y especialidad de forma automatizada, permitiendo auditorías de enrutamiento.
- Investigación en triaje médico y sistemas de guardia clínica: permite reproducir los experimentos frente al modelo base Qwen/Qwen3.5-4B con el protocolo disponible en el repositorio del proyecto.
- Prototipado de asistentes de preconsulta con salida JSON: al generar JSON estricto, su salida se puede consumir directamente por sistemas de citación y gestión sin post-procesado frágil.

## Benchmarks y rendimiento

| Conjunto de prueba | Esquema | Recall de urgencia RED | Falsos positivos RED | Precision de especialidad | F1 de especialidad errónea | Cumplimiento |
|---|---|---|---|---|---|---|
| guard_gold_180 (RED=42) | 100,0 % | 92,9 % (39/42) | 0,0 % | 97,2 % | 94,7 % | 100,0 % |
| holdout_blind (120, sin RED) | 100,0 % | N/A | 0,9 % | 96,7 % | 96,7 % | 100,0 % |

Comparación reportada por el autor frente al modelo base Qwen/Qwen3.5-4B sin ajuste: precisión de especialidad en holdout_blind de 96,7 % frente a 95,0 %; falsos positivos en val_170 de 1,6 % frente a 5,5 %; recall RED en guard_gold_180 de 39/42 (92,9 %) frente a 42/42 (100,0 %) del base. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- Los pesos del modelo pesan 4.205 millones de parámetros y el repositorio ocupa 8,4 GB en safetensors (bf16 presumiblemente); se puede ejecutar en GPU de consumo en cuantización 8-bit o 4-bit, aunque la información no detalla cuantizaciones de inferencia.
- En bf16 se requiere aproximadamente el doble del tamaño en VRAM (en torno a 8,4 GB o más para pesos, más caché KV), lo que sitúa el entorno en GPU de gama alta de consumo (por ejemplo RTX 4090 con 24 GB) o aceleradores de centro de datos (A100, H100) según la longitud de contexto, que no está disponible.
- No se dispone de estimaciones de latencia ni de throughput en la información proporcionada.
- Frameworks de despliegue compatibles: al ser una arquitectura de texto y safetensors, caben vLLM, TGI o llama.cpp convertido a GGUF, aunque no se confirma compatibilidad explícita en la información disponible.
- No disponible: número mínimo de GPU, requisitos de memoria exactos y throughput por GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MediGuard-Mini-4B-SFT | 4.205.751.296 | no disponible | Recall RED 92,9 % en guard_gold_180; precision de especialidad 96,7 % en holdout_blind | MIT | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | no disponible | Recall RED 100,0 % en guard_gold_180; precision de especialidad 95,0 % en holdout_blind; falsos positivos 5,5 % en val_170 | no disponible | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (triaje médico en chino). El modelo base Qwen/Qwen3.5-4B es la única referencia directa con datos.

## Limitaciones y advertencias

- Recall de urgencia RED inferior al del modelo base sin ajuste: 39/42 (92,9 %) frente a 42/42 (100,0 %), lo que implica riesgo de no marcar casos críticos si se usa en solitario; el autor recomienda combinarlo con reglas duras (L1) y revisión en la nube (L3).
- El modelo no constituye diagnóstico médico ni recomendación de prescripción; es una herramienta de triaje previo y no debe usarse para decisiones clínicas finales.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación en salida estructurada: aunque el cumplimiento de esquema es del 100 %, la veracidad clínica del JSON no está garantizada.
- Limitación de idioma: solo chino (zh); no se declara soporte de otros idiomas.
- Contexto máximo no documentado, lo que dificulta planificar entradas de descripción clínica extensas.
- Uso comercial permitido por licencia MIT, pero con responsabilidad del desplegador por el carácter médico del caso de uso.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente, sin validación externa más allá de las pruebas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ShaddockNH3/mediguard-mini-4b-sft
- Repositorio de código y protocolo de evaluación: https://github.com/ShaddockNH3/MediGuard-Mini
