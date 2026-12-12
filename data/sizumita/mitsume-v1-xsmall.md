# sizumita/mitsume-v1-xsmall

## Resumen

mitsume-v1-xsmall es un modelo neuronal de conversión kana-kanji (la transformación de lectura fonética japonesa en caracteres kanji durante la escritura) desarrollado por sizumita. Forma parte de la familia mitsume-v1, una colección de tres modelos (xsmall, small y medium) diseñados específicamente para inferencia en CPU y en dispositivo, con latencias del orden de milisegundos. El modelo resuelve el problema clásico de los motores de entrada japoneses (IME): dada una secuencia de kana introducida por el usuario, predecir la frase kanji-kana más probable.

Con 27.574.857 parámetros totales y un peso de 50,9 MB en FP16, mitsume-v1-xsmall es el miembro más pequeño de la familia y está optimizado para ejecutarse localmente en macOS, Linux y Windows mediante el motor propio mitsume-engine, escrito en Rust sobre ggml. Su relevancia radica en que logra un 90,0% de precisión exacta (Acc@1) en el benchmark AJIMEE Bench con solo 10,7 ms de latencia p50 en CPU Apple M4, superando a modelos notablemente más grandes como zenz-v2.5-medium (309,5M parámetros, 88,5%) o sweet-zenz-v1.2-small (90,5M, 89,0%).

La arquitectura no es un transformer generativo al uso, sino un pipeline híbrido de pruning sobre un lattice de diccionarios (Mozc + Sudachi) combinado con un CharLM bidireccional compartido. Está publicado bajo licencia Apache 2.0 y solo soporta japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Self-Conditioned Semi-Markov CRF Pruner (2 capas Transformer, d_model=160, 4 cabezas) + EdgeStack (2 capas, ffn=320) + CharLM bidireccional compartido (6 capas, d_model=512, 8 cabezas, ffn=2048) |
| Parametros totales | 27.574.857 (2,6M neuronales del pruner + 2,2M embeddings hasheados + 22,8M del CharLM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto izquierdo máximo de 120 caracteres y contexto inverso de 32 caracteres en el CharLM |
| Tipos de cuantizacion | Pesos en FP16 con embeddings de palabras hasheados en INT8; existe edición MLX pre-cuantizada a INT8 (34,0 MB) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 (pesos y configuración); el léxico incluido combina Mozc BSD-3-Clause y SudachiDict Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), más lexicon.dict (binario memory-mapped) y english.dat (léxico de inglés tecleado en romaji) |

## Arquitectura y entrenamiento

mitsume-v1-xsmall no es un modelo de lenguaje generativo sino un sistema de conversión estructurado en dos etapas sobre un lattice unificado de diccionarios Mozc y Sudachi. La primera etapa es un pruner basado en un CRF semi-Markov auto-condicionado: un transformer de 2 capas con d_model=160 y 4 cabezas que puntúa los candidatos del lattice, apoyado por un EdgeStack de 2 capas con ffn=320 y embeddings de palabras hasheados de 131.071 entradas × 16 dimensiones en INT8. La segunda etapa es un CharLM bidireccional compartido de 6 capas, d_model=512, 8 cabezas y ffn=2048, que aporta contexto de hasta 120 caracteres hacia la izquierda y 32 en sentido inverso, con fusión en tres niveles.

El modelo incorpora funciones de personalización orientadas al usuario final: preferencias de estilo de escritura en cuatro ejes (numerales, ancho alfanumérico, ancho de símbolos y contadores nativos), historial de las últimas 7 entradas recientes, léxico personalizado del usuario y diccionarios extra .mdict de copia cero. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible.

## Capacidades

- Conversión kana-kanji (kanji a lectura y viceversa) sobre un lattice de diccionarios Mozc + Sudachi.
- Predicción exacta de frase completa (Top-1) con un 90,0% de Acc@1 en AJIMEE Bench y un CER del 1,33%.
- Inferencia ultrarrápida en CPU: 10,7 ms p50 en Apple M4, con pesos de solo 50,9 MB.
- Personalización por estilo de escritura en cuatro ejes configurables (numerales, ancho alfanumérico, ancho de símbolos, contadores nativos).
- Historial de entrada reciente de 7 columnas para adaptar la predicción al contexto de escritura.
- Soporte de léxico personalizado y diccionarios adicionales en formato .mdict sin copia.
- Manejo de palabras inglesas tecleadas en romaji mediante el léxico english.dat.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; es un modelo especializado de una sola tarea.

## Casos de uso

- Motor de entrada japonés en escritorio: integración en un IME local (macOS, Linux, Windows) mediante mitsume-engine para convertir kana en kanji con latencia imperceptible de ~10 ms en CPU, sin necesidad de GPU ni conexión a red.
- Teclados móviles y aplicaciones de mensajería: al pesar 50,9 MB y ejecutarse en CPU, cabe en el binario de una app móvil o de escritorio y permite conversión predictiva mientras el usuario teclea.
- Privacidad en la escritura: al ejecutarse íntegramente en dispositivo, el texto introducido no sale del equipo, lo que lo hace adecuado para entornos sanitarios, legales o corporativos con requisitos de confidencialidad.
- Personalización de estilo por usuario: uso de los cuatro ejes de preferencia y el historial de 7 entradas para adaptar la salida al registro del escritor (por ejemplo, forzar numerales arábigos o contadores nativos).
- Ampliación de vocabulario de dominio: carga de diccionarios .mdict adicionales y léxico personalizado para jerga técnica, nombres propios o terminología de una organización concreta.
- Evaluación y benchmarking de motores IME: reproducción de los resultados de AJIMEE Bench con mitsume-ggml-eval para comparar variantes de la familia o frente a zenz, jinen o kanakanji-edge en el mismo conjunto de 200 ítems.
- Sistemas empotrados y hardware modesto: despliegue en dispositivos con recursos limitados (Raspberry Pi, mini-PC, navegador vía WASM si el motor lo soporta) gracias a su tamaño reducido y a la ausencia de requisitos de GPU.

## Benchmarks y rendimiento

Resultados en AJIMEE Bench (200 ítems, JWTD_v2/v1, coincidencia exacta a nivel de frase Top-1):

| Modelo | Familia | Parámetros | Acc@1 |
|---|---|---:|---:|
| mitsume-v1-medium | mitsume-v1 | 252,5M | 95,5% |
| mitsume-v1-small | mitsume-v1 | 47,7M | 91,0% |
| mitsume-v1-xsmall | mitsume-v1 | 27,6M | 90,0% |
| sweet-zenz-v1.2-small | sweet-zenz | 90,5M | 89,0% |
| zenz-v2.5-medium | zenz | 309,5M | 88,5% |
| zenz-v3.1-small | zenz | 90,5M | 87,0% |
| nagamochi-v1 (stage2) | nagamochi | 99,6M | 86,5% |
| zenz-v3.2-small | zenz | 90,5M | 85,0% |
| zenz-v2.5-small | zenz | 90,5M | 84,5% |
| kanakanji-edge-33m | kanakanji-edge | 33,5M | 80,5% |
| jinen-v2-small | jinen | 109,5M | 80,5% |
| shuntelligence-M5 | shuntelligence | 15,8M | 77,5% |
| jinen-v2-xsmall | jinen | 35,7M | 73,5% |
| sweet-zenz-v1.2-xsmall | sweet-zenz | 22,5M | 72,5% |
| zenz-v3.2-xsmall | zenz | 22,5M | 71,5% |
| zenz-v3.1-xsmall | zenz | 22,5M | 69,5% |

Métricas adicionales de mitsume-v1-xsmall: CER del 1,33% y latencia p50 de 10,7 ms en CPU Apple M4. La edición MLX INT8 obtiene un 89,0% de Acc@1 con 34,0 MB. Las notas de la model card indican que los modelos mitsume-v1 se evaluaron con mitsume-ggml-eval en CPU con ajustes por defecto, mientras que zenz, sweet-zenz, nagamochi y kanakanji-edge se evaluaron en FP32 con decodificación greedy sobre los mismos 200 ítems, y shuntelligence-M5 con su motor C++ oficial y léxico limpio.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU. En FP16 ocupa 50,9 MB de memoria; la edición MLX INT8 ocupa 34,0 MB.
- GPU recomendadas: no requiere GPU. La edición MLX está pensada para Apple Silicon (MLX); el resto de variantes corre en CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; el cuello de botella es la CPU y la memoria RAM (unos pocos cientos de MB con el léxico memory-mapped).
- Opciones de despliegue: mitsume-engine (Rust + ggml) con el binario mitsume-ggml-eval para evaluación; edición MLX para Apple Silicon. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 10,7 ms p50 en CPU Apple M4 para mitsume-v1-xsmall; 18,3 ms para small y 33,5 ms para medium en el mismo hardware. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | AJIMEE Acc@1 | Licencia | Enfoque |
|---|---:|---:|---|---|
| mitsume-v1-xsmall | 27,6M | 90,0% | Apache 2.0 | CRF pruner + CharLM, CPU on-device |
| kanakanji-edge-33m | 33,5M | 80,5% | no disponible | Modelo edge de conversión kana-kanji |
| sweet-zenz-v1.2-xsmall | 22,5M | 72,5% | no disponible | Familia zenz, decoder generativo |
| zenz-v3.2-xsmall | 22,5M | 71,5% | no disponible | Familia zenz, decoder generativo |
| jinen-v2-xsmall | 35,7M | 73,5% | no disponible | Modelo de conversión japonés |

Frente a alternativas de tamaño comparable, mitsume-v1-xsmall obtiene entre 6,5 y 18,5 puntos porcentuales más de Acc@1 que kanakanji-edge-33m, sweet-zenz-v1.2-xsmall, zenz-v3.2-xsmall y jinen-v2-xsmall, con un tamaño de pesos menor o similar. La información de licencia de los modelos comparados no está disponible en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en conversión kana-kanji en japonés; no es un modelo de propósito general y no soporta otras tareas de lenguaje.
- Solo soporta el idioma japonés; no se ha validado para otras lenguas ni para texto mixto más allá del léxico inglés en romaji.
- El contexto efectivo está acotado a 120 caracteres hacia la izquierda y 32 en sentido inverso en el CharLM, insuficiente para documentos largos.
- Riesgo de error en nombres propios, neologismos y jerga no cubiertos por el léxico Mozc/Sudachi o por diccionarios de usuario; el CER del 1,33% implica errores residuales a nivel de carácter.
- No se documentan sesgos concretos ni procesos de alineación (RLHF/DPO); al ser un modelo de conversión, el riesgo de alucinación se manifiesta como conversiones incorrectas más que como texto inventado.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el léxico incluido arrastra las condiciones de Mozc (BSD-3-Clause) y SudachiDict (Apache 2.0), que deben respetarse en la redistribución.
- Depende del motor mitsume-engine para su uso práctico; no hay pipeline estándar de transformers ni integración con servidores de inferencia convencionales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es todavía inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sizumita/mitsume-v1-xsmall
- Variante small: https://huggingface.co/sizumita/mitsume-v1-small
- Variante medium: https://huggingface.co/sizumita/mitsume-v1-medium
- Edición MLX INT8: https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx
- Motor de inferencia mitsume-engine: https://github.com/sizumita/mitsume-engine
- Benchmark AJIMEE Bench: https://github.com/azooKey/AJIMEE-Bench
- Diccionario Mozc: https://github.com/google/mozc
- Diccionario Sudachi: https://github.com/WorksApplications/SudachiDict
