# VoidOSS/Universe-LM-v4-750M

## Resumen

Universe-LM v4-750M es un checkpoint experimental de un transformer con bucles (looped transformer) desarrollado por VoidOSS (Talmeez Ahmad) y publicado bajo licencia MIT. Con 757,5 millones de parametros unicos, el modelo reutiliza sus capas en varios pases segun el "esfuerzo" de razonamiento seleccionado: 1 bucle en modo `low` y hasta 4 bucles en modo `max`, alcanzando un computo efectivo de aproximadamente 2,23B y 2,97B de parametros respectivamente. La arquitectura incorpora atencion comprimida 2x, una ventana local de 16 tokens combinada con un KV de largo alcance mezclado 2:1, una cache KV anti-contaminacion de 2 fragmentos y una cabeza borrador de bucle 1 para decodificacion autoespeculativa.

El modelo se ha entrenado desde cero con un corpus muy reducido de aproximadamente 1,47 millones de tokens, compuesto por trazas de razonamiento de DeepSeek-R1 extraidas de Bespoke-Stratos-17k, escenas Three.js generadas, tareas de correccion de bugs en Python y un pequeno conjunto de repeticion. El propio autor lo describe como un checkpoint temprano y no como un asistente utilizable en produccion. Su interes es principalmente arquitectonico: demuestra entrenamiento de un transformer con bucles en una sola GPU de 8 GB (RTX 4060 Ti, batch 2, secuencia 512, 5.708 MB de VRAM) con pesos lineales en INT8 residentes en GPU.

Es relevante ahora como referencia de investigacion sobre arquitecturas eficientes en memoria y decodificacion especulativa interna, no como modelo de proposito general. No se han publicado idiomas soportados ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), atencion comprimida 2x, ventana local de 16 tokens + KV de largo alcance mezclado 2:1, cache KV anti-contaminacion de 2 fragmentos |
| Parametros totales | 757,5M unicos (~2,23B efectivos con 3 bucles en `high`; ~2,97B efectivos con 4 bucles en `max`) |
| Parametros activos | no disponible (no es MoE; el computo efectivo varia por numero de bucles) |
| Longitud de contexto | 512 tokens en entrenamiento; el autor planea ampliar a 1024 en la siguiente ejecucion |
| Tipos de cuantizacion | Pesos lineales en INT8 almacenados como `w_q`/`w_scale`; inferencia en bfloat16 sobre GPU |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch `.pt` (diccionario con `cfg`, `model`, `vocab_size`, `eos_id`); tokenizer BPE en `universe_v4_750m_tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer con bucles en el que un mismo bloque de capas se reutiliza varias veces segun el "engranaje de razonamiento" (`low` = 1 bucle, `high` = 3 bucles, `max` = 4 bucles). La atencion esta comprimida 2x e incorpora una ventana local de 16 tokens combinada con un mecanismo de KV de largo alcance mezclado 2:1, ademas de una cache KV anti-contaminacion de 2 fragmentos. Dispone de una cabeza borrador asociada al primer bucle que permite decodificacion autoespeculativa (gamma configurable, por defecto 5 en el ejemplo de carga). Los pesos lineales se almacenan en INT8 y residen en GPU, lo que permite entrenar con batch 2 y secuencia 512 en 5.708 MB de VRAM sobre una RTX 4060 Ti de 8 GB. El entrenamiento usa el optimizador BTT-Adam v2.

El entrenamiento se realizo desde cero sobre aproximadamente 1,47 millones de tokens: trazas de razonamiento de DeepSeek-R1 procedentes de Bespoke-Stratos-17k, escenas Three.js generadas, tareas generadas de correccion de bugs en Python y un pequeno conjunto de repeticion. No se menciona RLHF ni DPO. El autor advierte que en ejecuciones anteriores se reentreno el tokenizer entre reanudaciones, lo que puede desplazar los ids de token; esto se corrigio para ejecuciones futuras y por eso se exige usar exactamente el archivo de tokenizer publicado.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento estilo R1 (la salida comienza con formulas como "Okay, let's try to figure out this problem...").
- Generacion de codigo, en particular llamadas a herramientas con formato `edit_file`: 20 de 20 prompts no vistos de "ghost-file" producen una llamada valida, aunque solo 4 de 20 ediciones superan sus tests unitarios.
- Generacion de escenas Three.js animadas completas que renderizan en navegador sin errores de consola (con truncamiento cerca del limite de 768 tokens, justo antes de `</html>`).
- Seleccion de esfuerzo de razonamiento mediante cuatro engranajes (`low`, y hasta `high` y `max` con 3 y 4 bucles).
- Decodificacion autoespeculativa interna mediante cabeza borrador de bucle 1.
- Soporte de tool calling limitado al formato `edit_file` observado en entrenamiento.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion sobre arquitecturas con bucles: permite reproducir y experimentar con reutilizacion de capas y computo adaptativo por numero de bucles en una sola GPU de consumo, usando el checkpoint como punto de partida para reentrenamiento.
- Estudio de decodificacion autoespeculativa: la cabeza borrador de bucle 1 y la funcion `generate_speculative` permiten medir tasas de aceptacion y velocidad segun el tipo de texto (31,6 tok/s en codigo con 94,8% de aceptacion frente a ~12 tok/s en razonamiento con ~40%).
- Generacion de escenas Three.js para prototipado visual: el modelo produce escenas animadas que renderizan sin errores de consola, util como base para demos de generacion de contenido 3D web.
- Generacion de parches de codigo en pipelines de prueba: el formato `edit_file` permite integrarlo en un bucle de evaluacion automatica con tests unitarios, aunque la tasa de exito actual (4/20) exige supervision humana.
- Formacion y docencia: ejemplo didactico de entrenamiento desde cero con corpus minimo, tokenizer BPE propio y pesos INT8 en GPU de 8 GB.
- Pruebas de concepto de razonamiento con esfuerzo configurable: comparar calidad y latencia entre 1 y 4 bucles sobre el mismo prompt para estudiar el compromiso computo-calidad.
- Benchmarking de tecnicas de cache KV: la cache anti-contaminacion de 2 fragmentos y el KV de largo alcance mezclado 2:1 son candidatos a evaluacion comparativa frente a atencion estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento reportados por el autor son cualitativos y de velocidad:

| Metrica | Resultado |
|---|---|
| Llamadas `edit_file` validas en prompts no vistos | 20/20 |
| Ediciones que superan tests unitarios | 4/20 |
| Escena Three.js completa | Renderiza sin errores de consola; truncada a pocos tokens de `</html>` por el limite de 768 tokens |
| Velocidad en modo `high` sobre codigo | 31,6 tok/s con 94,8% de aceptacion del borrador |
| Velocidad en modo `high` sobre razonamiento | ~12 tok/s con ~40% de aceptacion del borrador |

## Requisitos de hardware

- VRAM de entrenamiento: 5.708 MB con batch 2 y secuencia 512 (pesos INT8 residentes en GPU).
- VRAM de inferencia: no disponible de forma explicita; el checkpoint ocupa 0,8 GB en disco y los pesos se cargan en bfloat16, por lo que se estima un consumo moderado, aunque no se proporciona una cifra oficial.
- GPU recomendadas: el autor cita una RTX 4060 Ti de 8 GB para entrenamiento; cualquier GPU consumer con al menos 8 GB deberia poder cargar el modelo en inferencia.
- Despliegue: requiere el codigo del repositorio GitHub (`btt.model.BTTConfig`, `BTTModel`) y PyTorch; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 31,6 tok/s en codigo y ~12 tok/s en razonamiento en modo `high` con decodificacion autoespeculativa (gamma 5), segun el autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia cualitativa, se trata de un modelo de 757,5M parametros unicos con contexto de 512 tokens y licencia MIT, orientado a investigacion arquitectonica y no a uso como asistente general; no es directamente comparable con modelos de proposito general de tamano similar en terminos de rendimiento medido.

| Modelo | Parametros | Contexto | Licencia | Uso previsto |
|---|---|---|---|---|
| Universe-LM v4-750M | 757,5M unicos (~2,23B efectivos en `high`) | 512 | MIT | Investigacion, checkpoint temprano |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor lo describe explicitamente como un checkpoint temprano y no como un asistente utilizable.
- Entrenado con solo ~1,47 millones de tokens, lo que limita severamente la generalizacion.
- El razonamiento estilo R1 tiende a repetirse tras el arranque inicial.
- Solo 4 de 20 ediciones de codigo superan sus tests unitarios, pese a que las llamadas `edit_file` sean sintacticamente validas.
- Contexto de 512 tokens, insuficiente para muchas tareas reales; el autor planea ampliarlo a 1024.
- Riesgo alto de alucinacion por el corpus de entrenamiento tan reducido y especializado.
- El tokenizer debe ser exactamente el publicado; reentrenarlo cambia los ids y rompe el checkpoint.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Licencia MIT permite uso comercial, pero el estado experimental del modelo desaconseja cualquier despliegue en produccion sin validacion exhaustiva.
- La velocidad de decodificacion depende fuertemente del tipo de texto, con caidas de mas del 60% en texto de razonamiento frente a codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoidOSS/Universe-LM-v4-750M
- Repositorio de codigo: https://github.com/TerminalDev-1/universe-LM
- Dataset de referencia citado: Bespoke-Stratos-17k (trazas de DeepSeek-R1)
