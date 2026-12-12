# Xiaobaihe5090/rana-next

## Resumen

Rana-Next es un modelo de predicción de anclajes rítmicos (onset detection) orientado a la creación de mapas para juegos de ritmo. Lo desarrolla el usuario Xiaobaihe5090 y se publica bajo el identificador Xiaobaihe5090/rana-next. No es un modelo de lenguaje: es un modelo de audio especializado que, a partir de características espectrales preprocesadas y una rejilla de pulsos (beats), predice tiempos y probabilidades de eventos rítmicos para que un autor humano los use como boceto de edición.

La versión publicada es la vista previa R20, con 42.905.403 parámetros (aproximadamente 42,9 millones) y pesos en formato safetensors. El repositorio ocupa 0,2 GB e incluye el checkpoint, los ficheros de codificador y decodificador, y un ejemplo de inferencia en Python. El modelo no procesa audio en bruto: requiere que el usuario aporte ventanas de características alineadas con un contrato de entrada muy concreto (vistas múltiples y rejilla de 48 ticks).

Su relevancia es acotada pero clara dentro del nicho de autoría asistida de mapas de ritmo: ofrece un punto de partida automático de densidad variable (parámetro difficulty) y evita el trabajo manual de marcar cada nota sobre la rejilla, aunque deja explícitamente fuera el diseño de carriles, los holds y la jugabilidad final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio con codificador y decodificador propios; no se detalla el tipo de bloque) |
| Parametros totales | 42.905.403 (aprox. 42,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de hasta 1378 frames a 44100/512 Hz (vista lenta) |
| Tipos de cuantizacion | no disponible (se conserva la precisión original de los tensores) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La información disponible no detalla el tipo de bloques internos (transformer, convolucional u otro), pero sí describe la interfaz del modelo: recibe dos flujos de características a distinta tasa (vista lenta de forma [T, 9, 258] a 44100/512 Hz y vista rápida de forma [2T, 9, 48] a 44100/256 Hz), nueve vistas de audio (mezcla, batería, bajo, otros, voces, guitarra, piano SW, Mega keys y Mega synth), un vector de disponibilidad de vistas y una lista de fronteras de pulso. La salida son tiempos de onset y probabilidades sobre una rejilla de 12 posiciones candidatas por pulso en una rejilla de 48 ticks.

El checkpoint publicado corresponde al paso 14.000 del entrenamiento R20, con codificador y decodificador heredados de la revisión d80a2e2c181105edbd07086ad0f1387519e6fc20. No se especifican el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con refuerzo o preferencias. El único parámetro de generación expuesto es la dificultad (strain normalizado de 0 a 1), que controla la densidad de eventos predichos.

## Capacidades

- Detección de onsets rítmicos: predice tiempos y probabilidades de eventos sobre una rejilla de pulsos, con umbral de selección configurable (por defecto 0,5).
- Control de densidad mediante el parámetro difficulty: valores más altos tienden a producir patrones más densos.
- Entrada multívista: aprovecha hasta nueve vistas de audio (separación por stems) y un vector de disponibilidad para indicar qué vistas están presentes.
- Alineación a rejilla de beats: trabaja con 2 a 97 fronteras de pulso en segundos y una rejilla de 48 ticks con 12 posiciones candidatas por pulso.
- Soporte de índice de primer compás (first_bar_index) para alinear la rejilla a compases de cuatro tiempos.
- Inferencia en CPU: el ejemplo oficial funciona con device="cpu" usando PyTorch y safetensors.
- No incluye: seguimiento automático de BPM, separación de fuentes ni lectura directa de MP3; el usuario debe aportar las características preprocesadas.

## Casos de uso

- Boceto de mapas para juegos de ritmo: un autor introduce las características de una canción y obtiene un conjunto de tiempos de onset que sirve como base editable, reduciendo el trabajo inicial de marcado manual.
- Ajuste de densidad por dificultad: el mismo fragmento se procesa con distintos valores de difficulty para generar variantes más o menos densas y comparar patrones antes de decidir la versión final del mapa.
- Análisis de eventos rítmicos en producción musical: uso de las probabilidades de onset para localizar ataques de instrumentos sobre una rejilla de pulsos en tareas de edición o sincronización.
- Investigación en detección de onsets: el modelo sirve como referencia reproducible sobre ventanas de características precalculadas, útil para comparar enfoques de detección en dominios como Bandori, PJSK u osu!mania.
- Herramientas de autoría asistida: integración en un editor que consuma la salida (tiempos y probabilidades) y permita al autor filtrar por umbral y ajustar manualmente carriles y holds.
- Evaluación de pipelines de separación de fuentes: al aceptar un vector de vistas disponibles, permite medir cómo afecta la presencia o ausencia de stems (voces, batería, bajo) a la calidad de la detección.
- Prototipado en CPU: al ejecutarse en CPU con un modelo de 42,9 M de parámetros, es viable en entornos sin GPU para pruebas de concepto y validación de contratos de entrada.

## Benchmarks y rendimiento

Resultados de regresión del checkpoint R20 (paso 14.000) sobre el panel Current40, con Eval_v2.3 / EvalData_v2.3, dificultad generic_v26 mapeada a strain, estilo automático y umbral fijo de 0,5. La F1 exacta usa ponderación equitativa entre las cuatro fuentes.

| Fuente | Pistas | F1 exacta |
|---|---:|---:|
| Bandori | 8 | 89,49% |
| PJSK | 8 | 81,86% |
| PJSK Custom | 8 | 80,52% |
| osu!mania | 16 | 83,33% |
| Media de las cuatro fuentes | 40 | 83,80% |

El propio autor advierte que son resultados de regresión del checkpoint con características precalculadas y rejillas de pulso alineadas, y que no miden seguimiento automático de beats, velocidad de separación ni calidad completa de mapas jugables. El panel es pequeño y no constituye una prueba de lanzamiento independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 42,9 M de parámetros en precisión original, el peso de los tensores ronda los 170 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requieren; el ejemplo oficial funciona en CPU. Cualquier GPU con al menos 1-2 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060, RTX 4090, etc.) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors (única vía documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Dependen del tamaño de la ventana (hasta 1378 frames en la vista lenta) y del hardware; el modelo es pequeño, por lo que se espera latencia baja en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No se han identificado alternativas de la misma categoría (detección de onsets para autoría de mapas de ritmo) con parámetros, contexto y licencia verificables en la información disponible.

| Modelo | Parámetros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rana-Next (R20) | 42,9 M | ventana de hasta 1378 frames (vista lenta) | F1 exacta media 83,80% en panel Current40 | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un generador de audio: no procesa MP3 ni audio en bruto; requiere características preprocesadas con el contrato exacto de entrada.
- No incluye seguimiento automático de BPM, separación de fuentes ni paquete de integración de escritorio; el autor lo indica explícitamente.
- La salida es un boceto de tiempos, no un mapa jugable: el diseño de carriles, los holds y la jugabilidad requieren autoría humana.
- El único parámetro de generación expuesto es la dificultad; no hay control fino sobre estilo, instrumento o estructura.
- Los benchmarks proceden de un panel pequeño (40 pistas) con características precalculadas y rejillas alineadas; no miden el rendimiento en un flujo completo.
- Licencia no disponible: no puede confirmarse el uso comercial ni la redistribución de pesos o derivados.
- Idiomas no disponibles: al no ser un modelo lingüístico, la etiqueta no aplica, pero tampoco se documenta el dominio musical cubierto (géneros, tempos o compases fuera de la rejilla asumida).
- Riesgo de sesgo hacia los estilos presentes en el panel de evaluación (Bandori, PJSK, PJSK Custom, osu!mania), con posible menor precisión en otros repertorios.
- El repositorio no incluye datos de canciones ni ventanas de ejemplo; el usuario debe generar sus propias características.
- Fecha de creación y actualización del repositorio (2026) posterior a la fecha actual; conviene verificar la vigencia y el estado real del proyecto antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xiaobaihe5090/rana-next
- Revisión de codificador y decodificador citada en la model card: d80a2e2c181105edbd07086ad0f1387519e6fc20 (dentro del repositorio de Hugging Face)
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
