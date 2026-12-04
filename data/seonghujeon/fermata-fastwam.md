# SeonghuJeon/fermata-fastwam

## Resumen

Fermata FastWAM es un conjunto de checkpoints de un modelo de accion-mundo (world-action model, WAM) orientado a robotica bimanual, publicado por SeonghuJeon como parte del proyecto CollaParte. El modelo resuelve un problema concreto: como debe comportarse una politica robonica cuando un companero no controlado (otro brazo, un humano o un sistema externo) introduce retrasos o cambia de velocidad. Para ello introduce tres variantes de entrenamiento (Fermata-hold, Fermata-mask y Fermata-gate) que ensenan a la politica a esperar de forma correcta en lugar de reaccionar de forma impulsiva.

Tecnicamente, el modelo parte de Wan2.2 TI2V-5B (un modelo de video generativo de Wan-AI) y sustituye el DiT original por un ActionDiT interpolado, manteniendo el codificador de texto UMT5 y el VAE. Se entrena sobre el corpus A de `SeonghuJeon/collaparte-corpora` durante 20.000 pasos con batch global de 128 en 4 nodos, con schedule WSD y semilla 42. El checkpoint principal pesa aproximadamente 12 GB.

La relevancia actual reside en que aborda un fallo poco tratado en la literatura de VLA (vision-language-action): la sincronizacion temporal con agentes no controlados. La mayoria de politicas asumen que el entorno responde a su propio ritmo, lo que falla en escenarios colaborativos reales. Fermata propone soluciones de entrenamiento ligeras que no requieren modificar la arquitectura en inferencia, salvo en la variante gate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ActionDiT (Diffusion Transformer) interpolado desde Wan2.2 TI2V-5B, con codificador de texto UMT5 y VAE de Wan |
| Parametros totales | no disponible (hereda el tamano de Wan2.2 TI2V-5B, aproximadamente 5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el codificador de texto UMT5 es multilingue, pero no se documenta en la model card) |
| Licencia | Apache-2.0 para los pesos afinados; los pesos base de Wan no se redistribuyen y siguen los terminos de Wan-AI |
| Formato de pesos | `.pt` (PyTorch, weights-only, aproximadamente 12 GB), mas `config.json`, `config.yaml` y `statistics.json` por carpeta |

## Arquitectura y entrenamiento

El modelo es una adaptacion de Wan2.2 TI2V-5B, un transformer de difusion para video. En lugar de generar video, el ActionDiT produce acciones motoras condicionadas por observaciones visuales y texto, siguiendo la linea de trabajo de DiffSynth-Studio. La inicializacion `init/action-init.pt` (generic-Wan ActionDiT) es el punto de partida comun para todas las recetas. El entrenamiento se realizo sobre el corpus A de CollaParte durante 20.000 pasos, con batch global de 128 distribuido en 4 nodos, schedule WSD y semilla 42.

La innovacion principal es el tratamiento de las esperas. Fermata-hold entrena al modelo con la pose mantenida durante los periodos de espera, de modo que aprende a permanecer quieto. Fermata-mask elimina del calculo de la perdida la transicion de salida, evitando que el modelo aprenda a moverse cuando no debe. Fermata-gate mantiene la politica original congelada y anade una compuerta binaria que detecta si el companero esta esperando; si lo detecta, congela la accion. Las tres variantes se evaluan en el benchmark CollaParte, donde el companero simulado pausa 1, 2, 8 o 16 segundos antes de su senal o se mueve a 0,5x o 1,5x de velocidad.

## Capacidades

- Generacion de acciones motoras bimanuales condicionadas por vision y texto, con salida en forma de chunks de accion.
- Sincronizacion temporal con companeros no controlados: espera correcta ante pausas de 1, 2, 8 y 16 segundos.
- Adaptacion a cambios de velocidad del companero (0,5x y 1,5x).
- Razonamiento de mundo: el modelo aprende una representacion implicita de la dinamica del entorno a partir de la inicializacion de Wan.
- Tres modos de inferencia segun la variante: hold (pose mantenida), mask (sin transicion de salida) y gate (compuerta binaria de espera).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni vision general fuera del contexto robotico.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Colaboracion bimanual en linea de montaje: un brazo robotico ejecuta la politica mientras un operario humano coloca piezas a ritmo variable; Fermata-hold mantiene la pose de espera sin oscilar cuando el operario se detiene.
- Robots de asistencia en entornos domesticos: el robot espera a que la persona abra un cajon o retire un objeto antes de continuar, con pausas de hasta 16 segundos sin reiniciar la tarea.
- Investigacion en benchmarks de sincronizacion: CollaParte permite comparar politicas VLA y WAM bajo condiciones controladas de retraso, y este checkpoint sirve como referencia reproducible (semilla 42, 20k pasos).
- Entrenamiento de politicas robustas a companeros lentos: Fermata-mask puede usarse como receta de aumento de datos para politicas que deban operar con hardware de baja frecuencia.
- Despliegue en celdas colaborativas con robots de distintas generaciones: la compuerta de Fermata-gate permite reutilizar una politica ya entrenada sin reentrenarla, anadiendo solo el detector de espera.
- Evaluacion de robustez temporal en publicaciones: los tres checkpoints permiten ablaciones controladas (hold vs mask vs gate) sobre el mismo corpus y presupuesto de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper *Benchmarking and Improving Robot Policies under Timing Shifts of Uncontrolled Partners*, pero no incluye tablas de resultados en el repositorio de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint weights-only pesa aproximadamente 12 GB en precision de entrenamiento; en fp16 serian unos 10 GB solo para pesos, mas activaciones del VAE y del codificador de texto. Se recomienda al menos 24 GB de VRAM para inferencia comoda.
- GPU recomendadas: A100 (40/80 GB) o H100 para entrenamiento y evaluacion a batch completo; RTX 4090 (24 GB) viable para inferencia con batch pequeno.
- Cabe en GPU de consumo: si, en RTX 4090 o superiores con batch reducido; en GPUs de 16 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: el repositorio solo distribuye pesos `.pt`; el codigo de inferencia esta en el repositorio GitHub de CollaParte (FastWAM). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. Al ser un modelo de difusion con VAE, se espera una latencia mayor que la de politicas de accion directa, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fermata FastWAM | ~5B (heredado de Wan2.2 TI2V-5B) | no disponible | World-action model bimanual con sincronizacion temporal | Apache-2.0 (pesos afinados) | Hugging Face, requiere pesos base de Wan-AI |
| Wan2.2 TI2V-5B | ~5B | no disponible | Generacion de video texto-imagen | Apache-2.0 | Hugging Face (Wan-AI) |
| Politicas VLA genericas (p. ej. OpenVLA) | 7B tipico | no disponible en esta ficha | Manipulacion robotica con instrucciones en lenguaje | MIT / Apache-2.0 segun variante | Hugging Face |

La comparacion directa con otras politicas VLA no esta disponible en la informacion proporcionada; Fermata se distingue por su enfoque explicito en la sincronizacion temporal, no por tamano o contexto.

## Limitaciones y advertencias

- El modelo depende de los pesos base de Wan2.2 TI2V-5B, que no se redistribuyen; es necesario descargarlos de Wan-AI y aceptar sus terminos.
- Entrenado exclusivamente sobre el corpus A de CollaParte; la generalizacion a otros dominios roboticos no esta documentada.
- Solo se liberan tres variantes (hold, mask, gate) y un checkpoint de inicializacion; no hay version base publicada en el repositorio.
- No se documentan sesgos, tasas de alucinacion ni comportamiento fuera de distribucion; al ser un modelo de accion, el riesgo principal es la ejecucion de movimientos incorrectos en entornos reales.
- La compuerta de Fermata-gate anade un detector binario cuyo umbral y calibracion no se detallan en la model card.
- Uso comercial permitido por Apache-2.0 en los pesos afinados, sujeto a los terminos de Wan-AI para los pesos base y a la licencia MIT del codigo FastWAM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SeonghuJeon/fermata-fastwam
- Codigo (GitHub): https://github.com/worv-ai/collaparte
- Pagina del proyecto: https://worv-ai.github.io/collaparte/
- Corpus de entrenamiento: https://huggingface.co/SeonghuJeon/collaparte-corpora
- Pesos base Wan2.2 TI2V-5B: https://huggingface.co/Wan-AI (repositorio de Wan-AI)
