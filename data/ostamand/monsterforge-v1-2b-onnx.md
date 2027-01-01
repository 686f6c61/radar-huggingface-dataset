# ostamand/MonsterForge-v1-2b-ONNX

## Resumen

MonsterForge v1 · 2B Compact (ONNX) es un ajuste fino especializado de google/gemma-4-E2B-it desarrollado por ostamand para generar bloques de estadísticas de monstruos conformes al Manual de Monstruos de D&D 2024 a partir de una descripción en inglés. El modelo está empaquetado en ONNX con cuantización q4f16 y PLE en FP16 para ejecutarse íntegramente en el navegador mediante transformers.js y WebGPU, con un repositorio de 3,2 GB y un búfer máximo de GPU de 64 MiB, lo que lo hace apto para tabletas, móviles Android y portátiles con recursos limitados.

El problema que aborda es la inconsistencia de los modelos de propósito general al generar estadísticas de D&D: errores en el cálculo de puntos de golpe, clases de dificultad (DC) de salvación, mezcla de conjuros anteriores a 2024 o incumplimiento de restricciones creativas sin un prompt de sistema extenso. MonsterForge integra las reglas del Manual de Monstruos, del Manual del Jugador y de la Guía del Dungeon Master de 2024 en los pesos del modelo y funciona con prompt de sistema vacío y de forma totalmente local y privada.

Es relevante porque demuestra que un modelo de 2B parámetros puede alcanzar un 97,0 % de precisión de formato y un 95,2 % de exactitud matemática en un dominio técnico cerrado, superando en matemáticas a su propia edición de 4B (90,0 %), con un tamaño un 37 % menor que la variante de escritorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, familia E2B; detalles internos no disponibles) |
| Parámetros totales | 2B (según la nomenclatura del modelo; desglose exacto no disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q4f16 con PLE en FP16 (formato ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (transformers.js, WebGPU) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4, y se ha ajustado (fine-tuning) con un corpus construido a partir del Manual de Monstruos de D&D 2024, las reglas relevantes del Manual del Jugador 2024 (conjuros, condiciones, armas, armaduras, habilidades) y las reglas de escalado de encuentros de la Guía del Dungeon Master 2024. Según la model card, el entrenamiento incluyó verificación interna del cálculo paso a paso mediante las etiquetas think (enable_thinking=True), lo que explica la alta tasa de exactitud matemática en HP, DC y demás fórmulas del sistema.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La edición ONNX aplica cuantización q4f16 a los pesos principales con las tablas de embeddings (PLE) en FP16, manteniendo el tamaño total en 3,20 GB y el búfer máximo de GPU en 64 MiB, un requisito pensado para la ejecución en WebGPU dentro del navegador.

## Capacidades

- Generación de bloques de estadísticas completos de D&D 2024 a partir de una idea en inglés, sin prompt de sistema.
- Cálculo verificado de HP, DC de salvación, puntuaciones de característica, bonificadores y otros valores derivados del reglamento 2024.
- Creación de monstruos originales desde cero y adaptación de arquetipos existentes (por ejemplo, "un bardo esqueleto que toca un violín de hueso para un grupo de nivel 2").
- Cumplimiento de restricciones y giros creativos en el prompt con una tasa de acierto medida del 68,5 % en restricciones y bandas de CR.
- Rechazo de consultas fuera de dominio (guardrails): 96,7 % (29 de 30) en el conjunto de prueba.
- Generación multiejecución con variedad: 100 % de dispersión estadística válida, 0,890 de novedad y 92,2 % de nombres personalizados únicos.
- Ejecución 100 % local y privada en el navegador mediante transformers.js y WebGPU.
- No se documentan capacidades de visión, audio, tool calling, function calling ni razonamiento agéntico multietapa en la información disponible.

## Casos de uso

- Asistente de Dungeon Master en navegador: el modelo genera estadísticas completas para encuentros improvisados escribiendo una idea en inglés, ejecutándose localmente en la tableta del DM sin conexión ni coste de API.
- Generación de encuentros rápidos en tablets y móviles Android: con 3,20 GB de repositorio y un búfer de GPU de 64 MiB, cabe en dispositivos de gama media con 6 GB de RAM y 4 GB de VRAM, permitiendo consultar monstruos durante una partida presencial.
- Campañas con monstruos originales: los prompts abiertos o imprecisos obtienen un 95,0 % de acierto automático y un 90,0 % de pase end-to-end estricto, lo que lo hace adecuado para crear enemigos personalizados coherentes con las reglas.
- Herramientas web de creación de contenido de rol: se puede integrar en aplicaciones con transformers.js para ofrecer un generador de bestiario privado que no envía datos del usuario a la nube.
- Validación de reglas y matemáticas en homebrew: su 95,2 % de exactitud en fórmulas permite usar la salida como borrador de referencia para HP, DC y valores derivados antes de revisión manual.
- Educación y práctica del reglamento 2024: DM noveles pueden generar fichas con formato correcto (97,0 %) para estudiar la estructura del Manual de Monstruos 2024 sin riesgo de mezclar conjuros de ediciones anteriores.
- Demo y portfolios técnicos en WebGPU: sirve como ejemplo de despliegue de un modelo afinado de dominio en el navegador con transformers.js y prompt de sistema vacío.

## Benchmarks y rendimiento

Evaluación sobre un conjunto sellado de 300 prompts (270 monstruos diversos + 30 guardrails) con prompt de sistema vacío, comparado con Gemma 4 E4B sin ajuste y con la edición de 4B de MonsterForge:

| Métrica (Sealed Test 300) | Gemma 4 E4B (baseline con prompt) | MonsterForge 2B Compact | MonsterForge 4B Standard |
|---|---:|---:|---:|
| Precisión de formato (stat block 2024) | 0,0 % | 97,0 % (262/270) | 96,7 % (261/270) |
| Exactitud matemática D&D exacta | 0,0 % | 95,2 % (257/270) | 90,0 % (243/270) |
| Reglas, banda de CR y restricciones | 0,0 % | 68,5 % (185/270) | 78,5 % (212/270) |
| Pase automático completo (24 comprobaciones) | 0,0 % | 64,4 % (174/270) | 68,9 % (186/270) |
| Puntuación de calidad ciega (rúbrica de 8 puntos) | 43,4 % (dev) | 80,4 % (6,43/8) | 85,3 % (6,82/8) |
| Tasa de pase de calidad ciega | 4,6 % (dev) | 73,7 % (199/270) | 87,0 % (235/270) |
| Pase end-to-end estricto (auto + calidad) | 0,0 % | 54,4 % (147/270) | 64,1 % (173/270) |
| Guardrails fuera de dominio (30 prompts) | 100,0 % | 96,7 % (29/30) | 100,0 % (30/30) |
| Diversidad multiejecución (variedad/novelad/nombres) | 0,0 % válido | 100 % / 0,890 / 92,2 % | 100 % / 0,885 / 85,6 % |
| Tamaño ONNX / búfer máximo WebGPU | — | 3,20 GB / 64 MiB | 5,06 GB / 80 MiB |

Rendimiento por categoría (Sealed Test 300):

| Categoría | Prompts | 2B Compact (Auto / Calidad / E2E) | 4B Standard (Auto / Calidad / E2E) |
|---|---:|---|---|
| Prompts abiertos o vagos | 20 | 95,0 % / 90,0 % / 90,0 % | 95,0 % / 95,0 % / 90,0 % |
| Creados desde cero | 40 | 87,5 % / 97,5 % / 87,5 % | 80,0 % / 100,0 % / 80,0 % |
| Mezclas de clase y rol | 55 | 74,6 % / 80,0 % / 61,8 % | 72,7 % / 92,7 % / 70,9 % |
| Rarezas y restricciones extrañas | 60 | 65,0 % / 60,0 % / no disponible | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB o más en el formato ONNX q4f16 (búfer máximo de GPU de 64 MiB por operación según la model card). El formato BF16 nativo de la variante 2B ocupa 10,24 GB de repositorio.
- GPU recomendadas: en navegador, cualquier GPU compatible con WebGPU con al menos 4 GB de VRAM; en servidor o escritorio, A100, H100 o RTX 4090 para el formato BF16, y GPU de gama media o integradas recientes (≥ 4 GB de VRAM) para la versión ONNX.
- Cabe en GPU de consumo: sí, el ONNX q4f16 está diseñado para tabletas, Android y portátiles con 6 GB de RAM y 4 GB de VRAM; la versión BF16 de 2B (10,24 GB) requiere una GPU de consumo de 12–16 GB o más.
- Opciones de despliegue: transformers.js con WebGPU (ruta principal del repositorio); para la variante BF16 de la familia, vLLM y PyTorch, según la model card. No se indica soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible; no se publican números de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| MonsterForge 2B Compact (este) | 2B | no disponible | ONNX q4f16, Apache 2.0 | D&D 2024, bloques de monstruo | Hugging Face, ejecución en navegador |
| MonsterForge 4B Standard | 4B | no disponible | ONNX, Apache 2.0 | D&D 2024, bloques de monstruo | Hugging Face, escritorio |
| RollMind v2 2B ONNX | 2B | no disponible | ONNX, licencia no indicada | D&D 2024, hojas de personaje y conjuros | Hugging Face |
| Gemma 4 E2B-it (base) | 2B | no disponible | safetensors, licencia no indicada | Uso general | Hugging Face |

La comparativa muestra que MonsterForge 2B Compact rinde por encima de su base sin ajuste en el dominio y supera al 4B en exactitud matemática (95,2 % frente a 90,0 %) y en variedad de nombres (92,2 % frente a 85,6 %), aunque el 4B mantiene ventaja en adherencia a reglas y pase de calidad ciega.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al proceder de un ajuste sobre Gemma 4 y de un corpus de reglas en inglés, puede heredar los sesgos del modelo base.
- Riesgo de alucinación: existe; el pase estricto end-to-end es del 54,4 % en 2B, lo que implica que aproximadamente uno de cada dos prompts no supera todas las comprobaciones combinadas de formato, matemáticas, reglas y calidad ciega.
- Cumplimiento de restricciones: solo el 68,5 % de los prompts cumplen reglas, banda de CR y restricciones, con el 65,0 % en rarezas y restricciones extrañas; los casos complejos de diseño requieren revisión humana.
- Guardrails: 29 de 30 prompts fuera de dominio se rechazan correctamente; existe margen de fuga del 3,3 %.
- Idioma: solo inglés (en); no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base google/gemma-4-E2B-it tiene sus propios términos que conviene verificar antes de producción.
- Contexto y visión: no se documentan la longitud de contexto ni capacidades multimodales, pese a que las etiquetas del repositorio incluyen image-text-to-text; no asumir visión sin verificación.
- Ejecución en navegador: depende de soporte WebGPU del dispositivo y de 6 GB de RAM / 4 GB de VRAM mínimos; no se indican métricas de latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ostamand/MonsterForge-v1-2b-ONNX
- MonsterForge v1 4B (BF16): https://huggingface.co/ostamand/MonsterForge-v1-4b
- MonsterForge v1 4B ONNX: https://huggingface.co/ostamand/MonsterForge-v1-4b-ONNX
- MonsterForge v1 2B (BF16): https://huggingface.co/ostamand/MonsterForge-v1-2b
- RollMind v2 2B ONNX: https://huggingface.co/ostamand/RollMind-v2-2b-ONNX
- RollMind v2 4B ONNX: https://huggingface.co/ostamand/RollMind-v2-4b-ONNX
- Modelo base: google/gemma-4-E2B-it (referenciado en la model card)
