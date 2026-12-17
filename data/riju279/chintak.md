# riju279/chintak

## Resumen

Chintak es un checkpoint de investigación publicado por el usuario riju279 (repositorio asociado en GitHub bajo el identificador hr1juldey) orientado a edición de código mediante *next-concept-modeling*: en lugar de predecir tokens, el modelo predice códigos de un diccionario discreto (codebook v2.0) que representan conceptos de una página de código con un hueco. El cuerpo es un Qwen2.5-Coder-1.5B congelado (28 capas, anchura 1536, 12 cabezas, vocabulario 151.936) al que se añaden un adaptador LoRA y una cabeza lineal que lee los códigos nivel a nivel, de grueso a fino, en 48 niveles de 4.096 códigos cada uno.

El autor lo describe explícitamente como un checkpoint débil y no utilizable todavía para edición de funciones de extremo a extremo: en escritura libre acierta aproximadamente 1 de cada 20 códigos, y el propio README incluye puertas de verificación y falsificadores para detectar cargas defectuosas del adaptador o de la cabeza. No es un modelo de chat, no genera texto libre y depende por completo del codebook v2.0 para funcionar; sin él, la cabeza es inerte.

Su relevancia es metodológica más que práctica: documenta un enfoque alternativo de modelado de código (predicción de conceptos discretos con jerarquía de niveles) con métricas, receta de reproducción, hashes y criterios de falsificación poco habituales en checkpoints de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5-Coder-1.5B congelado) + adaptador LoRA + cabeza lineal de códigos jerárquica |
| Parametros totales | 80.347.136 valores entrenados (adaptador 73.859.072 + cabeza 6.488.064); el cuerpo base de 1.500 millones no se re-aloja en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens por página de código |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch, no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (orientado a código fuente; el README menciona 16 páginas por lenguaje en el conjunto de evaluación sin listar los lenguajes) |
| Licencia | other |
| Formato de pesos | PyTorch (`writer-v1/state.pt`, esquema 1, resumible); codebook en `codebook-v2/weights.pt`, `config.json`, `manifest.json`, `eval_v2.npz` |

## Arquitectura y entrenamiento

El cuerpo es Qwen2.5-Coder-1.5B congelado: 28 capas, anchura 1536, 12 cabezas de atención (2 de ellas key-value) y vocabulario de 151.936 tokens. Sobre él se entrena un LoRA en las 7 proyecciones (q, k, v, o, gate, up, down) de las 28 capas con rango 64 y alpha 128, lo que suma 196 entradas y 73.859.072 valores. La cabeza es una única capa lineal de 1536 a 4096, leída una vez por cada nivel, más un sesgo de 48 niveles por 4096 códigos (6.488.064 valores). La página de entrada tiene 1.024 tokens y 21.493 posiciones de código distribuidas en 48 niveles, con 4.096 códigos por nivel y anchura de embedding 384.

El entrenamiento usa AdamW con betas (0,9, 0,95), tasa de aprendizaje 1e-4 para el adaptador y 1e-3 para la cabeza, y acumulación de gradiente 4. El checkpoint publicado corresponde al paso 11.100. El objetivo es *next-concept-modeling*: predecir los códigos del hueco de una página de código, nivel a nivel, de grueso a fino, en el diccionario de codebook v2.0. No se documentan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Rellenado de huecos en páginas de código mediante predicción de códigos discretos en 48 niveles jerárquicos (codebook v2.0), de grueso a fino.
- Edición de código basada en diff (*diff-editing*) como tarea objetivo del proyecto.
- Escritura libre de códigos sobre códigos propios del cuerpo (niveles 28 a 40), con métricas publicadas.
- No es un modelo de chat: no genera texto libre ni mantiene conversaciones.
- No dispone de tool calling, function calling ni capacidades de agente documentadas.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidades multilingües: no disponibles; el conjunto de evaluación incluye 16 páginas por lenguaje sin especificar cuáles.

## Casos de uso

- Investigación en representaciones discretas de código: el checkpoint sirve para reproducir y auditar el enfoque de *next-concept-modeling* con predicción de códigos jerárquicos, comparando curvas de pérdida por tipo de lección (`kinds.jsonl`) y filas de juez (`judge.jsonl`).
- Validación de infraestructura de entrenamiento: la receta `--judge-only` carga el checkpoint, ejecuta los jueces una vez y escribe una fila, lo que permite verificar que el adaptador y la cabeza se cargan correctamente antes de escalar el entrenamiento.
- Estudio de edición de código por diffs: el proyecto apunta a *diff-editing*, y este checkpoint sirve como línea base débil para medir cuánto mejora un modelo posterior en rellenado de huecos sobre páginas de 1.024 tokens.
- Análisis de calibración y ruido de evaluación: el README documenta variación entre pasadas con los mismos pesos (0,27 en ganancia, 8 puntos en nivel 32), útil para diseñar protocolos de evaluación robustos en modelos de código.
- Desarrollo de cabezas de código sobre cuerpos congelados: el diseño LoRA + cabeza lineal de 1536 a 4096 con sesgo por nivel es replicable para experimentos de predicción de conceptos sobre otros cuerpos de 1,5B.
- Docencia y reproducción de experimentos: el repositorio incluye hashes, manifiesto, receta de comandos y falsificadores, lo que facilita reproducir el resultado en una GPU de 12 GB en unos 4 minutos de tiempo de juez.

## Benchmarks y rendimiento

Juez en el paso 11.000 (11 de diciembre de 2026), sobre 48 páginas del conjunto reservado (16 por lenguaje), con 18 niveles evaluados.

| Metrica | Valor | Interpretacion |
|---|---|---|
| Ganancia por nivel | 0,774 nats | Pérdida de solo-frecuencia menos pérdida del modelo sobre el código verdadero (teacher forcing); por encima de 0 supera el baseline de frecuencia |
| Niveles con ganancia | 11 de 18 | Niveles juzgados cuya ganancia es positiva |
| Nivel 32, códigos correctos | 50,89 de 100 | Top-1 en nivel 32, elección entre 4.096 códigos; suelo de código más frecuente: 1,28 |
| Escritura libre, tokens correctos sobre códigos propios | 21,19 de 100 | Niveles 28 a 40 escritos sobre los códigos propios del cuerpo, hueco decodificado y tokens contados contra la página (24 páginas) |
| Escritura libre, tokens correctos sobre códigos del profesor | 99,22 de 100 | Techo de esta forma de escritura usando el diccionario |
| Escritura libre, códigos correctos | 5,55 de 100 | Códigos acertados en escritura libre |

Variación entre pasadas con los mismos pesos: ganancia 0,797 frente a 0,774; nivel 32 50,36 frente a 50,89; escritura libre 20,85 frente a 21,19. El README fija tolerancias de 0,05 en ganancia y 1 punto en nivel 32 y escritura libre.

## Requisitos de hardware

- VRAM estimada para inferencia: el README indica que la pasada de juez necesita una tarjeta de 12 GB; el tamaño del repo es de 4,7 GB.
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM para la pasada de juez; no se documentan requisitos para entrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: no disponible; el proyecto usa un script propio (`scripts/writer_exp/writer_train.py`) con PyTorch y `uv`, no vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la pasada de juez completa tardó 260 segundos (4 minutos) en el entorno del autor; no se publican cifras de throughput de generación.

## Comparativa con modelos similares

No disponible. No se han publicado comparativas con otros modelos de *next-concept-modeling* ni con modelos de edición de código de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación débil: el autor advierte explícitamente de que no edita funciones de extremo a extremo a un nivel utilizable; acierta aproximadamente 1 de cada 20 códigos en escritura libre.
- Dependencia total del codebook v2.0: sin los cuatro archivos del diccionario, la cabeza es inerte.
- No es un modelo de chat ni genera texto libre; no debe usarse como asistente conversacional.
- Ruido de evaluación: con los mismos pesos, dos pasadas difieren hasta 0,27 en ganancia y 8 puntos en nivel 32; cualquier afirmación de mejora debe superar esas tolerancias.
- Falsificadores: una ganancia igual o inferior a 0, o un nivel 32 en el suelo de 1,28, indica que el adaptador o la cabeza no se cargaron, independientemente de lo que imprima la ejecución.
- Carga insegura: `state.pt` contiene objetos Python y debe cargarse con `weights_only=False`, por lo que es imprescindible verificar el sha256 (`6dae20449c05be2c0fe67c7dccef34620a7c5bc3ea7c278e2cc75ffaf5a06670`) antes de cargarlo.
- Licencia "other": no se detallan los términos; hay que consultar el repositorio antes de cualquier uso comercial.
- Requiere red para una llamada durante la pasada de juez (el feed consulta al Hub la revisión que lee).
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en el sentido habitual: no aplica, al no generar texto libre; el riesgo equivalente es la generación de códigos incorrectos, con una tasa de acierto de códigos del 5,55 por 100 en escritura libre.

## Enlaces

- Hugging Face: https://huggingface.co/riju279/chintak
- Repositorio GitHub: https://github.com/hr1juldey/Chintak (commit `1f36d4f`)
- Cuerpo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
