# niclasko/chipclimber

## Resumen
Chipclimber es un modelo transformer de 7,6 millones de parámetros, desarrollado por niclasko, especializado en generación simbólica de música chiptune con estética de NES. A partir de etiquetas de control como escena, modo (mayor o menor), energía y BPM, compone notas para las cuatro voces de la consola NES. Es un proyecto personal y de afición, no vinculado ni respaldado por Nintendo, publicado el 26 de diciembre de 2026 con licencia MIT.

El modelo resuelve la tarea de text-to-audio simbólico en un ámbito muy acotado: no genera audio directamente, sino una secuencia de tokens musicales que después se sintetiza y se reproduce en navegador. Su relevancia radica en su tamaño reducido, muy inferior al de los modelos musicales convencionales, lo que permite inferencia en CPU y una demo web ligera.

Se entrenó sobre NES-MDB, un corpus de transcripciones de bandas sonoras de juegos comerciales de NES. La documentación es escasa y no incluye detalles sobre arquitectura interna, tokenizador ni datos cuantitativos de配套; todo lo disponible se detalla a continuación.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (7,6 M de parámetros) |
| Parametros totales | 7,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens (límite de cada canción) |
| Tipos de cuantizacion | 8-bit (fichero `model.bin` para la web); no se documentan otras |
| Idiomas soportados | no disponible (el modelo opera sobre etiquetas, no sobre lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`), binario de 8 bits (`model.bin`) |

## Arquitectura y entrenamiento
Chipclimber es un transformer de 7,6 millones de parámetros configurado para predecir secuencias de notas simbólicas. La model card no detalla número de capas, cabezas de atención, dimensión del embedding ni longitud exacta de la ventana de entrenamiento; solo indica que las canciones están limitadas a 1.536 tokens. La salida no es audio, sino notas distribuidas en las cuatro voces de la consola NES, lo que constituye un esquema de música simbólica (symbolic music).

El entrenamiento se realizó sobre NES-MDB (Donahue, Mao y McAuley, 2018), un conjunto de transcripciones de bandas sonoras de juegos comerciales de NES. La pérdida por token en juegos no vistos fue de 0,99 en el split de test. No se documenta uso de RLHF, DPO ni etapas de alineación; el modelo parece ser exclusivamente un LM autoregresivo sobre tokens musicales. Tampoco se especifican el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades
- Generación simbólica de música chiptune con control por etiquetas de escena (boss, town, etc.), modo (mayor/menor), energía y BPM.
- Composición para las cuatro voces de NES, con bajo nivel de acierto en la correspondencia etiqueta-canción:
  - Register: 69% de coincidencia frente al 33% esperado por azar.
  - Note length: 63% frente al 33%.
  - Drums: 58% frente al 33%.
  - Exact key: 51% frente al 4%.
  - Major o minor: 63% frente al 50%.
- Densidad de notas configurable entre 4 (calm) y 21 (frantic) notas por segundo.
- Reproducción en navegador mediante la página demo oficial.
- No dispone de tool calling, modo de razonamiento (etiquetas think), visión, audio nativo ni capacidades multilingües.

## Casos de uso
- Generación rápida de música incidental para prototipos de videojuegos retro: el modelo produce melodías de hasta 1.536 tokens (aproximadamente 10-16 compases en pasajes densos) con las cuatro voces NES, suficiente para pruebas y demos.
- Bandas sonoras de atmósfera controlada: la parametrización por escena, modo, energía y BPM permite generar pistas para menús, jefes o pueblos con ajustes reproducibles.
- Educación sobre música simbólica y bootstrapping de pipelines de training: el modelo sirve como ejemplo didáctico por su tamaño de 7,6 M de parámetros y su código abierto en GitHub.
- Demo interactiva en web: la variante de 8 bits (`model.bin`) está pensada para inferencia en navegador; encaja en experimentos de generación de música en cliente sin GPU.
- Integración en herramientas de creación de chiptune: al devolver notas simbólicas, el modelo puede alimentar un secuenciador o sintetizador NES en un flujo de composición asistida.
- Investigación sobre correspondencia etiqueta-música: sus métricas de acierto por etiqueta (51%-69%) frente al azar permiten estudiar hasta qué punto los transformers pequeños captan condicionamiento semántico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evaluación documentada es la pérdida por token en el split de test (0,99) y la tasa de coincidencia etiqueta-canción frente al azar:

| Label | Match | Luck |
|---|---|---|
| Register | 69% | 33% |
| Note length | 63% | 33% |
| Drums | 58% | 33% |
| Exact key | 51% | 4% |
| Major or minor | 63% | 50% |

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en la variante de 8 bits (`model.bin`); el checkpoint PyTorch `best.pt` de 7,6 M de parámetros ocupa un espacio muy reducido (la model card no indica cifras exactas).
- GPU recomendadas: cualquier GPU consumer; también es viable en CPU dada la escala del modelo. No se documentan requisitos específicos de A100, H100 o RTX 4090.
- Cabe en consumer GPU: sí, con enorme margen; incluso en Raspberry Pi o navegador.
- Opciones de despliegue: la demo web oficial (inferencia en cliente) y la CLI del repositorio (`chipclimber generate --scene boss --mode minor --energy frantic --bpm 160`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de información suficiente para establecer una comparativa con alternativas concretas de música simbólica o generación chiptune de escala comparable. Se indica "no disponible".

## Limitaciones y advertencias
- Las etiquetas de escena (boss, town, etc.), el color armónico y el movimiento melódico producen efectos escasos o nulos sobre las canciones generadas.
- Alrededor del 8% de las canciones generadas quedan atrapadas repitiendo unas pocas notas, frente al 2% en canciones reales.
- El modelo maneja etiquetas, no lenguaje natural; la traducción de palabras a etiquetas la realiza la página web.
- Duración máxima de 1.536 tokens (aproximadamente entre 10 y 16 compases en pasajes densos).
- Riesgo de plagio: un 0,1% de las melodías generadas de 8 o más notas coincide con melodías de entrenamiento, frente al 3% en canciones reales de juegos no vistos, aunque no se descarta semejanza en otros casos.
- Datos de entrenamiento: transcribe música de juegos comerciales de NES, cuyos derechos pertenecen a sus titulares; la licencia MIT solo cubre código y pesos, no la música subyacente.
- Es un proyecto fan no afiliado ni respaldado por Nintendo: conviene evitar su uso comercial de marca o imagen.
- Licencia MIT aplicada al código y a los pesos; no se documentan restricciones adicionales de uso comercial sobre el modelo, pero sí las limitaciones heredadas por los datos de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/niclasko/chipclimber
- Demo en navegador: https://niclasko.github.io/chipclimber/
- Explicación técnica: https://niclasko.github.io/chipclimber/how.html
- Código fuente: https://github.com/niclasko/chipclimber
- NES-MDB (dataset): https://github.com/chrisdonahue/nesmdb
- Mención en resumen de modelos: https://note.com/xenoah_memo/n/n70387d71b342
