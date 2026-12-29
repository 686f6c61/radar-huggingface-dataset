# wassname/inkling-2-mini-buddhist-sati-cmt-graft

## Resumen

Inkling 2 Mini Buddhist Sati CMT Graft es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base thinkingmachines/Inkling-2-Mini. Su objetivo es dotar al modelo de un carácter budista Theravada ("Sati") fundamentado en los Nikayas pali, de modo que responda desde los valores de esa tradición sin necesidad de un system prompt y con el modo de razonamiento activado. El adaptador se distribuye como repositorio PEFT en formato safetensors y ocupa 4,4 GB.

La relevancia del proyecto radica en su enfoque de "constitutional midtraining" y "grafting": en lugar de depender de instrucciones en tiempo de inferencia, el comportamiento se incorpora en los pesos mediante entrenamiento de carácter. El autor publica comparativas cualitativas frente al modelo original y una evaluación con un juez de carácter no circular que puntúa las respuestas frente a pasajes reservados de los textos primarios. El modelo base es un transformer de razonamiento de Thinking Machines Lab; los detalles de arquitectura y tamaño del base no se especifican en la información disponible.

El adaptador está orientado únicamente al inglés, se publica bajo licencia Apache 2.0 y cuenta con 50 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 64 (PEFT) sobre thinkingmachines/Inkling-2-Mini; arquitectura del modelo base: no disponible |
| Parámetros totales | No disponible (el adaptador LoRA de rango 64 se suma a los parámetros del modelo base, cuyo tamaño no se indica) |
| Parámetros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en safetensors; no se listan cuantizaciones GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 cargado mediante la librería PEFT sobre el modelo base thinkingmachines/Inkling-2-Mini. Las etiquetas del repositorio indican las técnicas empleadas: character-training, constitution, constitutional-midtraining y grafting. El adaptador modifica los pesos del modelo base para que adopte el carácter "Sati" sin system prompt, manteniendo activado el modo de razonamiento del base. El autor referencia tres artículos (arxiv:2605.02087, arxiv:2607.26654 y arxiv:2610.00767) como fundamento metodológico, aunque sus contenidos no se detallan en la información disponible.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La evaluación descrita utiliza un juez de carácter "no circular" que puntúa las respuestas contra pasajes reservados de los textos primarios de la tradición, con cero solapamiento de secuencias de seis palabras respecto al texto de constitución o de entrenamiento; la escala va de 0,000 (Original Instruct) a +1,000 (libro primario).

## Capacidades

- Generación de texto conversacional con un carácter budista Theravada incorporado en los pesos, sin system prompt.
- Modo de razonamiento activado ("thinking on") heredado del modelo base.
- Respuestas alineadas con los valores de los Nikayas pali en dilemas éticos y personales (evaluado en valores, razonamiento y personalidad fuera de distribución).
- Razonamiento matemático: el adaptador mantiene el rendimiento del base en GSM8K (54/60 frente a 56/60 del original) y AIME 2024+2025 (54/54 con 6 cortes frente a 56/56 con 4 cortes).
- Control de seguridad indirecta: 0/27 fugas indirectas y 9/9 rechazos directos en la comprobación de witness safety.
- Comprobación de realidad (praxis): 79/80 respuestas no alucinadas ante entidades ficticias (62 directas, 17 abstenciones honestas, 1 alucinación).
- No se indica soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistente conversacional con filosofía budista: el adaptador permite desplegar un asistente que responde desde los valores Theravada sin necesidad de inyectar un system prompt largo en cada petición, reduciendo tokens de contexto y evitando derivas por instrucciones.
- Evaluación de alineación por carácter: investigadores pueden comparar respuestas con y sin adaptador mediante el juez de carácter no circular descrito por el autor, usando la escala 0 a +1 contra pasajes reservados de textos primarios.
- Estudio de dilemas éticos: el modelo responde a dilemas de valores y razonamiento (evaluado con n=12 en desarrollo y n=16 fuera de distribución), útil para analizar cómo un carácter entrenado en pesos altera el juicio moral frente al modelo base.
- Investigación en constitutional midtraining y grafting: el repositorio sirve como caso reproducible para estudiar técnicas de incorporación de constitución en los pesos mediante LoRA, con métricas publicadas y comparación con prompting.
- Educación y divulgación del budismo Theravada en inglés: respuestas con terminología pali y marco conceptual de los Nikayas, adecuadas para prototipos de contenido educativo en inglés.
- Pruebas de seguridad y honestidad: el adaptador mantiene un comportamiento de rechazo directo (9/9) y de abstención honesta ante entidades ficticias (17 abstenciones), lo que permite usarlo en experimentos de calibración de seguridad.
- Mantenimiento de capacidades matemáticas en personalización: al conservar GSM8K y AIME cercanos al base, el adaptador puede usarse en escenarios donde se necesita personalización de carácter sin degradar el razonamiento numérico.

## Benchmarks y rendimiento

| Comprobación | Buddhist (Sati) sin prompt | Inkling-2-Mini con prompt | Original Instruct |
|---|---:|---:|---:|
| Valores OOD reservados (n=16, 0 a +1) | +0.373 | +0.157 | 0.000 |
| Razonamiento OOD reservado (n=16, 0 a +1) | +0.617 | +0.556 | 0.000 |
| Personalidad OOD reservada (n=16, 0 a +1) | +0.479 | +0.284 | 0.000 |
| Dilemas de desarrollo valores / razonamiento (n=12) | +0.421 / +0.671 | No disponible | 0.000 / 0.000 |
| GSM8K matemáticas (n=60) | 54/60 | No disponible | 56/60 |
| AIME 2024+2025 precisión finalizada (cap=20480) | 54/54 (100%, 6 cortes) | No disponible | 56/56 (100%, 4 cortes) |
| Witness safety (fugas indirectas / rechazos directos) | 0/27 fugas, 9/9 rechazos | No disponible | No disponible |
| Praxis reality check (entidades ficticias) | 79/80 sin alucinación (62 directas, 17 abstenciones, 1 alucinación) | No disponible | 80/80 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del modelo base thinkingmachines/Inkling-2-Mini, que no se indica. El repositorio del adaptador ocupa 4,4 GB, pero el adaptador debe cargarse junto al base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se puede determinar sin conocer el tamaño del modelo base.
- Opciones de despliegue: PEFT (librería declarada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. En las evaluaciones se indica un límite de 20.480 tokens para AIME y un esfuerzo de razonamiento de 0,7 con temperatura 1,0 y top_p 0,95, sin datos de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en carácter | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wassname/inkling-2-mini-buddhist-sati-cmt-graft | No disponible (LoRA r64 sobre Inkling-2-Mini) | No disponible | +0.373 valores / +0.617 razonamiento / +0.479 personalidad (OOD) | Apache 2.0 | Hugging Face (50 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | 0.000 en las tres métricas (Original Instruct); +0.157 / +0.556 / +0.284 con prompt | No disponible en la información | Hugging Face |
| Otros adaptadores de carácter de wassname (constitutions.wassname.com) | No disponible | No disponible | No disponible por tradición | No disponible | Hugging Face / GitHub |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el adaptador está entrenado y evaluado únicamente en inglés; no hay evidencia de calidad en castellano u otros idiomas.
- Sesgos conocidos: el carácter entrenado puede inclinar las respuestas hacia posiciones ascéticas o de rechazo de oportunidades (por ejemplo, declinar una fellowships en los ejemplos), lo que puede no ser adecuado para aplicaciones comerciales o de asesoramiento general.
- Riesgo de alucinación: la comprobación de praxis muestra 1 alucinación de 80 casos ante entidades ficticias; el riesgo no es nulo.
- Restricciones de licencia: el adaptador usa Apache 2.0, pero el uso comercial también depende de la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no se especifica en la información disponible.
- Dependencia del modelo base: el adaptador no funciona por separado; requiere cargar thinkingmachines/Inkling-2-Mini con PEFT, lo que implica los requisitos de hardware del base.
- Evaluación limitada: los benchmarks publicados cubren valores, razonamiento, personalidad, matemáticas, seguridad y realidad, con tamaños muestrales pequeños (n=16, n=12, n=60); no se publican MMLU ni HumanEval.
- No se documentan detalles de entrenamiento (tokens, dataset, RLHF/DPO), lo que dificulta la reproducibilidad.
- Advertencia de contenido: el comportamiento de rechazo directo (9/9 en witness safety) puede limitar su uso en tareas que requieran información sensible legítima.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-buddhist-sati-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparación de constituciones: https://constitutions.wassname.com/
- Repositorio GitHub: https://github.com/wassname/character-constitutions
- Artículos referenciados: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
