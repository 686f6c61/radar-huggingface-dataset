# NolanCC/Llama-3.2-1B-hindsight

## Resumen

Llama-3.2-1B-hindsight es una recopilación de copias comprimidas del modelo base Llama-3.2-1B de Meta, publicada por el usuario NolanCC en Hugging Face. Su rasgo diferencial es que los pesos permanecen comprimidos en memoria RAM mientras el modelo se ejecuta, y cada peso se decodifica únicamente en el momento en que se utiliza. El objetivo es reducir el consumo de memoria hasta unos 438 MiB en pico, muy por debajo de lo que exige el modelo original en 16 bits (2357 MiB) o incluso una cuantización Q4_K_M de llama.cpp (1303 MiB).

El modelo no se carga con `transformers` ni con llama.cpp: requiere un runtime propio incluido en el repositorio, que se compila en el primer uso y funciona solo en CPU sobre Linux. Se ofrecen dos variantes, de 2,30 y 1,96 bits por peso en las capas lineales, con ficheros de 347 MiB y 299 MiB respectivamente. La propuesta es útil únicamente en escenarios donde el modelo debe caber en aproximadamente 450 MiB de RAM y se tolera una velocidad de generación muy reducida (3,6 tok/s frente a 37 tok/s de Q4_K_M en el mismo hardware de prueba).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-1B) |
| Parametros totales | 1B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2,30 bits y 1,96 bits por peso en capas lineales (formato propio `.hsr`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 Community License (pesos); runtime bajo licencia MIT |
| Formato de pesos | `.hsr` (formato propietario del runtime hindsight); no compatible con safetensors, GGUF ni transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-1B, un transformer decoder-only de 1.000 millones de parámetros desarrollado por Meta. Este repositorio no reentrena el modelo: aplica una compresión con pérdida sobre los pesos del modelo base, manteniéndolos almacenados en un formato comprimido en memoria y decodificándolos bajo demanda durante la inferencia. La calibración de la compresión se realizó con el split de entrenamiento de WikiText-2, según indica el autor.

No se dispone de información sobre datos de entrenamiento adicionales, procesos de RLHF o DPO, ni innovaciones de arquitectura más allá del esquema de compresión y decodificación en el runtime. El autor advierte explícitamente de que la compresión introduce pérdida de precisión y que el modelo resultante comete más errores que el original.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Llama-3.2-1B.
- Modelo base, no ajustado para chat ni instrucciones: no está pensado para seguir órdenes de forma fiable.
- No dispone de soporte de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- Capacidades multilingües limitadas al inglés según la metadata del repositorio.
- Ejecución exclusiva en CPU mediante el runtime hindsight incluido.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia en dispositivos con memoria muy restringida: el modelo cabe en unos 438 MiB de RAM en pico con la variante de 2,30 bits, lo que permite ejecutarlo en sistemas embebidos, Raspberry Pi o contenedores con límites de memoria estrictos donde llama.cpp no cabría.
- Experimentación educativa sobre compresión de modelos: el repositorio incluye el runtime y las métricas de perplejidad, lo que lo hace útil para estudiar el compromiso entre bits por peso, perplejidad y velocidad en un caso real.
- Generación de texto offline en entornos sin GPU: al funcionar solo en CPU sobre Linux, puede desplegarse en servidores sin acelerador para tareas de generación de texto no críticas donde la latencia no sea un requisito.
- Pruebas de concepto de decodificación bajo demanda: el mecanismo de descompresión por peso puede servir como referencia para investigar esquemas de compresión en memoria en otros modelos.
- Evaluación comparativa de cuantizaciones: las tablas del autor permiten contrastar el formato `.hsr` frente a Q4_K_M, Q3_K_M e IQ3_XXS de llama.cpp en el mismo hardware, útil para decidir qué formato usar según el presupuesto de memoria.
- Prototipado de aplicaciones de autocompletado o continuación de texto en inglés donde el modelo base sea suficiente y el espacio en disco y RAM sea la restricción principal.

## Benchmarks y rendimiento

El autor publica únicamente métricas de perplejidad sobre WikiText-2 (conjunto de test completo) y una comparativa de velocidad sobre un subconjunto de 11 secuencias en una CPU de 4 núcleos:

| Version | Tamano de fichero | RAM pico | Perplejidad (WikiText-2) | Velocidad |
|---|---|---|---|---|
| Original 16-bit | 2357 MiB | No disponible | 9,75 | No disponible |
| hindsight 2,30-bit | 347 MiB | 438 MiB | 12,68 | 3,6 tok/s |
| hindsight 1,96-bit | 299 MiB | 390 MiB | 14,75 | No disponible |
| Q4_K_M (llama.cpp) | 770 MiB | 1303 MiB | 10,81 | 37 tok/s |
| Q3_K_M (llama.cpp) | 659 MiB | 925 MiB | 11,88 | 38 tok/s |
| IQ3_XXS (llama.cpp) | 536 MiB | 632 MiB | 14,39 | 21 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- RAM pico estimada: 438 MiB para la variante de 2,30 bits y 390 MiB para la de 1,96 bits, según las mediciones del autor.
- No requiere GPU: el runtime es exclusivamente CPU.
- Sistema operativo: Linux, con Python 3 y `g++` con OpenMP para compilar el runtime en el primer uso.
- Cabe en cualquier equipo con aproximadamente 450 MiB de RAM libre, incluidos sistemas embebidos y placas de bajo consumo.
- No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`; el despliegue debe hacerse con el runtime `hindsight` incluido en el repositorio.
- Throughput medido: 3,6 tok/s en una CPU de 4 núcleos con la variante de 2,30 bits, aproximadamente 10 veces más lento que Q4_K_M en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (WikiText-2) | RAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama-3.2-1B original (16-bit) | 1B | No disponible | 9,75 | 2357 MiB (fichero) | Llama 3.2 Community | Hugging Face |
| Llama-3.2-1B Q4_K_M (llama.cpp) | 1B | No disponible | 10,81 | 1303 MiB | Llama 3.2 Community | Hugging Face / llama.cpp |
| Llama-3.2-1B IQ3_XXS (llama.cpp) | 1B | No disponible | 14,39 | 632 MiB | Llama 3.2 Community | Hugging Face / llama.cpp |
| Llama-3.2-1B-hindsight 2,30-bit | 1B | No disponible | 12,68 | 438 MiB | Llama 3.2 Community | Hugging Face (runtime propio) |

La ventaja de hindsight es el menor consumo de RAM; la desventaja es la menor velocidad y la falta de compatibilidad con el ecosistema estándar de inferencia.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no sigue instrucciones de forma fiable y comete más errores que el Llama-3.2-1B original.
- La perplejidad solo se ha medido en WikiText-2, y el texto de calibración fue el split de entrenamiento de ese mismo corpus, por lo que cabe esperar peores resultados en otros tipos de texto.
- Solo funciona en CPU y solo en Linux; requiere compilar el runtime con `g++` y OpenMP.
- No es compatible con `transformers`, llama.cpp, vLLM, Ollama ni TGI, lo que limita su integración en pipelines existentes.
- Velocidad muy reducida (3,6 tok/s en la prueba del autor), aproximadamente 10 veces más lenta que Q4_K_M.
- Solo soporta inglés según la metadata del repositorio.
- La licencia Llama 3.2 Community impone restricciones de uso comercial y obliga a cumplir la política de uso aceptable de Meta; el runtime es MIT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta pipeline de inferencia estándar.
- Riesgo de alucinación inherente a un modelo de 1B parámetros, agravado por la compresión con pérdida.

## Enlaces

- Hugging Face: https://huggingface.co/NolanCC/Llama-3.2-1B-hindsight
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Política de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy
