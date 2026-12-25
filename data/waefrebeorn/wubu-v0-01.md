# WaefreBeorn/WuBu-v0.01

## Resumen

WuBu v0.01 es un modelo base de lenguaje de escala muy reducida (657.284 parámetros) desarrollado por WaefreBeorn y entrenado desde cero en C11 puro, sin dependencias de terceros, sobre una CPU de 4 núcleos. Su propuesta técnica es inusual: una arquitectura de espacio de estados (SSM) definida sobre geometría hiperbólica mediante productos anidados de bolas de Poincaré con transformaciones de Möbius, combinada con un FFN SwiGLU y normalización RMS previa. El objetivo declarado por el autor es explorar si la geometría hiperbólica mejora la eficiencia de representación en modelos pequeños frente a una línea base euclidiana emparejada en número de parámetros.

El modelo emplea un tokenizador byte-level UTF-8 de vocabulario 256 (sin tokens fuera de vocabulario) y se entrenó durante 1.500 pasos (3.072.000 tokens) en 118,06 segundos, lo que da una tasa de 26.019,9 tokens por segundo en 4 núcleos Xeon con AVX2+FMA. Sus datos de entrenamiento son exclusivamente textos de dominio público (TinyShakespeare, la *República* de Platón, *Alicia en el país de las maravillas* y *Frankenstein*) más ficheros públicos de C11 y matemáticas del propio repositorio.

Su relevancia no reside en la capacidad práctica, que es mínima, sino en su valor como experimento reproducible de entrenamiento en CPU con estado recurrente O(1) de 2,0 KB y una velocidad de inferencia declarada de 3.378 tokens por segundo en un solo núcleo. El autor lo presenta como el punto de partida de una hoja de ruta de escalado hacia modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM de Möbius con producto anidado de bolas de Poincaré (16 x B_{c_l}^8 por capa), 4 capas, FFN SwiGLU y Pre-RMSNorm |
| Parametros totales | 657.284 (~0,66M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el binario nativo usa formato propio `wubu`; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `wubu_v0.01.wubu`, formato binario atómico propietario `WUBU0001` con checksum FNV-1a de 64 bits y estado completo de AdamW (`m`, `v`) |
| Vocabulario | 256 (byte-level UTF-8, sin OOV) |
| Curvaturas aprendidas | c_l = [0,0588; 0,0586; 0,0586; 0,1054], con max c·||h||² = 0,99962 < 1,0 |
| Tamano del repositorio | 0,0 GB (sin pesos publicados en el repo de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es un SSM recurrente de 4 capas en el que cada capa opera en un espacio hiperbólico modelado como un producto anidado de 16 bolas de Poincaré de dimensión 8, con transformaciones de Möbius y parámetros de curvatura aprendidos por capa. Las curvaturas finales convergen a valores cercanos a 0,0586–0,0588 en las tres primeras capas y 0,1054 en la cuarta, manteniéndose siempre dentro del dominio de validez de la bola (el producto c·||h||² máximo observado es 0,99962, justo por debajo del límite de 1,0 que haría divergir las transformaciones). El bloque se completa con un FFN SwiGLU y Pre-RMSNorm.

El entrenamiento se realizó desde cero en C11 (`-std=c11 -O3 -march=native -Wall -Wextra -Werror`), con lo que se evita cualquier dependencia de terceros, y usa un sistema de gestión de estado y tiling denominado "Plato's Key" (WuBuRegister, WuBuTiling, WuBuSpace, WuBuHive) junto a la librería WuBuMath. El modelo es reanudable a nivel de cluster: el checkpoint incluye los momentos de AdamW para prolongar el preentrenamiento sin pérdida de estado. El corpus total es de 3.084.774 bytes con partición estratificada 95/5 y exclusivamente dominio público. No se documenta RLHF, DPO ni instrucción supervisada: es un modelo base puro de preentrenamiento.

## Capacidades

- Modelado de lenguaje y generación de texto a nivel de byte, sin tokenizador subpalabra.
- Continuación de texto breve y de baja fidelidad semántica dado el tamaño del modelo (0,66M de parámetros).
- Inferencia recurrente con estado O(1) de 2,0 KB, lo que permite despliegue en dispositivos con memoria mínima.
- Adaptación en línea durante inferencia mediante el modo interactivo `--live --adapt-steps` (ajuste de parámetros con el propio stream de entrada).
- Reanudación de preentrenamiento desde checkpoint con estado de optimizador completo (`--resume`, `--save-opt`).
- Consumo de streams de datos Parquet mediante `--stream-stdin` con búfer circular configurable (`--ring-kb`).
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles; el modelo está entrenado únicamente en inglés.
- Modo de razonamiento con etiquetas think: no documentado.
- Vision y audio: no disponibles.

## Casos de uso

- Evaluación académica de geometría hiperbólica en SSM: el modelo sirve para reproducir el experimento de emparejamiento a igualdad exacta de parámetros (657.284) frente a una línea base euclidiana y verificar la ganancia declarada de 0,0155–0,0611 BPC en cuatro de las cinco particiones evaluadas.
- Entrenamiento en CPU sin GPU: el pipeline completo (compilación, preentrenamiento de 1.500 pasos en 118,06 s y evaluación) se ejecuta en 4 núcleos Xeon con AVX2+FMA, lo que permite experimentar en entornos sin acelerador.
- Investigación sobre eficiencia de estado recurrente: el estado O(1) de 2,0 KB y las 3.378 tok/s en un solo núcleo lo hacen apto para comparar técnicas SSM frente a atención en modelos de juguete.
- Prototipado de formatos de checkpoint: el formato `WUBU0001` con checksum FNV-1a y estado de AdamW embebido puede usarse como referencia para diseñar checkpoints reanudables en sistemas de entrenamiento propios.
- Reanudación y escalado de preentrenamiento en cluster: las utilidades de streaming Parquet (por ejemplo, con `HuggingFaceFW/fineweb-edu`) permiten continuar el entrenamiento del checkpoint hacia iteraciones superiores sin descargar los datos a disco.
- Demostración de adaptación en línea: el REPL con `--lives --adapt-steps 3` ilustra cómo un modelo diminuto puede adaptarse a la distribución del usuario durante la generación, útil para docencia de técnicas de adaptación online.
- Exploración de tokenización byte-level sin OOV: como modelo byte-level con vocabulario 256, resulta adecuado para estudiar el comportamiento de SSM sobre secuencias de bytes y su coste en longitud efectiva de contexto.

## Benchmarks y rendimiento

Parte de exactamente 657.284 parámetros. Métrica en bits por carácter (BPC), menor es mejor. Todas las particiones son de validación.

| Partición | WuBu v0.01 (BPC / PPL) | Línea base euclidiana emparejada (BPC / PPL) | Diferencia |
|---|---:|---:|---:|
| Global (32.768 tokens) | 2,1688 / 4,50 | 2,2053 / 4,61 | −0,0365 BPC |
| Shakespeare (16.384 tokens) | 2,3236 / 5,01 | 2,3601 / 5,13 | −0,0365 BPC |
| *República* de Platón (16.384 tokens) | 1,8167 / 3,52 | 1,8499 / 3,60 | −0,0332 BPC |
| Literatura clásica (16.384 tokens) | 1,9765 / 3,94 | 1,9920 / 3,98 | −0,0155 BPC |
| C11 y WuBu Math (9.728 tokens) | 4,1344 / 17,56 | 4,1955 / 18,32 | −0,0611 BPC |

La nota del autor indica que la partición de "C11 y WuBu Math" tiene 9.728 tokens, mientras que la fila de "Literatura clásica" figura con 16.384; la suma declarada de 32.768 tokens para la partición global no cuadra con las demás cifras tal como aparecen en la model card.

Métricas de sistema declaradas: 3.378 tok/s en inferencia mononúcleo; 26.019,9 tok/s durante el entrenamiento en 4 núcleos Xeon AVX2+FMA. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: cientos de kilobytes a ~1,3 MB en valores aproximados de parámetros en precisión de 32 bits, más 2,0 KB de estado recurrente O(1). No requiere GPU: el binario de referencia corre en CPU.
- GPU recomendadas: no disponibles; no se documenta soporte de CUDA ni ROCm. El despliegue de referencia es CPU (AVX2+FMA).
- Cabida en GPU de consumo: sí, en cualquier GPU existente, incluso integradas, dado el tamaño irreducible del modelo; el cuello de botella es el formato de ejecución, no la memoria.
- Opciones de despliegue: binario C nativo `wubu_v001_fast` del repositorio WuBuPreTrain (compilación con `make v001-fast`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3.378 tok/s declarados en un solo núcleo; preentrenamiento de 1.500 pasos (3,07M de tokens) en 118,06 s con 4 núcleos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de los modelos citados por el autor, por lo que la comparación se limita a parámetros y disponibilidad.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| WuBu v0.01 | 657.284 (~0,66M) | no disponible | MIT | Repo HF sin pesos publicados (0,0 GB); código en GitHub | 2,1688 BPC en validación interna |
| Qwen2.5-0.5B | ~500M | no disponible en la información proporcionada | no disponible en la información | Hugging Face | no disponible |
| Qwen3-0.6B | ~600M | no disponible en la información proporcionada | no disponible en la información | Hugging Face | no disponible |
| Gemma 3n E4B | no disponible en la información proporcionada | no disponible | no disponible en la información | Hugging Face | no disponible |

Las comparaciones frente a Qwen y Gemma mencionadas en la model card son objetivos futuros de la hoja de ruta del autor, no resultados medidos.

## Limitaciones y advertencias

- Escala mínima: con 657.284 parámetros y 3,07M de tokens de entrenamiento, el modelo no produce texto coherente más allá de continuaciones muy breves de estilo de entrenamiento; no es apto para tareas de producción en NLU, código o razonamiento.
- Corpus de entrenamiento sesgado y reducido: solo dominio público en inglés (Shakespeare, Platón, *Alicia*, *Frankenstein*) más ficheros propios de C11 y matemáticas; el rendimiento fuera de esos registros se degrada, como evidencia el BPC 4,13 en la partición técnica frente a 1,82 en la de Platón.
- Riesgo de alucinación: alto en cualquier uso generativo; no hay ajuste por instrucciones ni datos de diálogo que atenúen la generación de contenido plausible pero incorrecto.
- Idioma: únicamente inglés; el tokenizador byte-level soporta cualquier codificación UTF-8 sin OOV, pero el modelo no ha visto datos en otros idiomas.
- Longitud de contexto: no documentada; el estado recurrente O(1) no equivale a una ventana de atención extensa y no hay medición de degradación por longitud.
- Los pesos no están publicados en el repositorio de Hugging Face (tamaño de 0,0 GB); para usarlo hay que compilarlo desde el código fuente de GitHub o localizar el binario por otra vía.
- Formato propietario `wubu`: no es interoperable con los ecosistemas de safetensors, GGUF o transformers, lo que impide usar herramientas estándar de cuantización, evaluación o serving.
- La model card incluye afirmaciones de rendimiento frente a modelos de cientos de millones de parámetros que son objetivos de la hoja de ruta y no comparaciones ejecutadas; deben interpretarse como no verificadas.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero el modelo no tiene capacidad útil para ello.

## Enlaces

- Hugging Face: https://huggingface.co/WaefreBeorn/WuBu-v0.01
- Repositorio de entrenamiento: https://github.com/waefrebeorn/WuBuPreTrain
- Especificación v0.01: https://github.com/waefrebeorn/WuBuPreTrain/blob/main/WUBU_V001_SPEC.md
- Evaluación comparativa (wubuwizard): https://github.com/waefrebeorn/wubuwizard
