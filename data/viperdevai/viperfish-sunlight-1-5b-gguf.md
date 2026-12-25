# viperdevAI/Viperfish-Sunlight-1.5B-GGUF

## Resumen

Viperfish-Sunlight-1.5B-GGUF es la distribucion en formato GGUF de Viperfish Sunlight 1.5B, un ajuste fino orientado a Swift y SwiftUI derivado de Qwen2.5-Coder-1.5B-Instruct. Lo publica el usuario viperdevAI en Hugging Face y esta pensado para ejecutarse en Ollama, llama.cpp, LM Studio y otras aplicaciones compatibles con GGUF en macOS, Windows y Linux. El modelo base tiene 1.543.714.304 parametros (aproximadamente 1,5 mil millones) y el repositorio GGUF ocupa 2,6 GB.

El modelo resuelve un nicho concreto: generar codigo Swift y SwiftUI en equipos con recursos limitados, incluidos portatiles con Apple silicon o GPUs de gama de entrada. Al estar empaquetado en GGUF, se puede desplegar en local sin infraestructura de servidor y con cuantizaciones de 0,99 GB (Q4_K_M) y 1,65 GB (Q8_0). Su relevancia actual radica en que ofrece un modelo especializado en un lenguaje y framework poco cubiertos por los modelos pequenos genericos.

El proceso de produccion de estos ficheros GGUF es relevante para interpretar su calidad: la version publicada originalmente es un build MLX de 4 bits, y los GGUF se obtuvieron expandiendo esos pesos de 4 bits a 16 bits y volviendo a cuantizar. Por tanto, Q8_0 no puede superar al release MLX original y Q4_K_M pierde algo mas de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla mas en la informacion disponible) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (0,99 GB), Q8_0 (1,65 GB); origen en build MLX 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-Coder-1.5B-Instruct, por lo que hereda la arquitectura transformer decoder-only de la familia Qwen2.5-Coder y su proceso de instruccion. Sobre esa base se realizo un ajuste adicional centrado en Swift y SwiftUI. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

El detalle tecnico mas relevante es la cadena de conversion de formatos. El release original es un build MLX cuantizado a 4 bits; los ficheros GGUF se generaron expandiendo esos pesos de 4 bits a 16 bits y volviendolos a cuantizar a Q4_K_M y Q8_0. Esto implica una perdida acumulada de precision frente al modelo original, de modo que Q8_0 es el fichero mas fiel disponible en GGUF, aunque sigue por debajo del release MLX.

## Capacidades

- Generacion de texto y conversacion en ingles (pipeline text-generation, tag conversational).
- Generacion de codigo Swift y SwiftUI, con especialidad declarada en este dominio.
- Codigo general heredado de Qwen2.5-Coder-1.5B-Instruct.
- Soporte de instrucciones (fine-tune de un modelo Instruct).
- Ejecucion local en Ollama, llama.cpp y LM Studio.
- Compatibilidad con endpoints (tag endpoints_compatible).

No consta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de vistas SwiftUI en local: el modelo esta ajustado especificamente a SwiftUI, por lo que es adecuado para producir structs, previews y modificadores en un equipo de desarrollo con Mac, sin enviar codigo a servicios en la nube.
- Autocompletado de codigo Swift en el editor: con 0,99 GB en Q4_K_M, puede mantenerse cargado en memoria junto al IDE y ofrecer sugerencias de bajo coste en portatiles con Apple silicon.
- Asistentes de desarrollo integrados en aplicaciones macOS: el tag swift y la disponibilidad en GGUF permiten incrustar el modelo en apps Swift mediante librerias GGUF, sin dependencia de red.
- Prototipado rapido de interfaces: para generar esqueletos de pantallas y jerarquias de vistas SwiftUI antes de refinar a mano, un modelo de 1,5B es suficiente y rapido en consumo.
- Educacion y aprendizaje de SwiftUI: permite a estudiantes practicar en local y comparar codigo generado frente a documentacion oficial, con la cautela de revisar siempre las APIs propuestas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye dos cuantizaciones con distintos tamanos, lo que sirve para medir en propio hardware el equilibrio entre calidad y consumo de memoria con el benchmark viperfish-bench.

## Benchmarks y rendimiento

Los datos disponibles corresponden al benchmark propio viperfish-bench de 60 tareas SwiftUI, con decodificacion greedy y puntuacion segun si el codigo compila (type-check). No hay resultados publicados de MMLU, GSM8K ni otros benchmarks generales en la informacion disponible.

| Modelo | Tareas superadas | Detalle |
|---|---|---|
| Viperfish Sunlight 1.5B Q4_K_M (Ollama) | 11 de 20 | Subconjunto de 20 de las 60 tareas |
| Viperfish Sunlight 1.5B MLX | 12 de 20 | Mismo subconjunto de 20 tareas |
| Qwen2.5-Coder-1.5B-Instruct (base) | 10 de 20 | Mismo subconjunto de 20 tareas |
| Viperfish Sunlight 1.5B MLX (completo) | 31 de 60 | Run completo de las 60 tareas |
| Qwen2.5-Coder-1.5B-Instruct (base, completo) | 16 de 60 | Run completo de las 60 tareas |

Ademas, en Python el ajuste empeoro respecto al modelo base: HumanEval 56,1% frente a 67,7%, medido sobre el build MLX.

## Requisitos de hardware

- Memoria para inferencia: aproximadamente 1 GB con Q4_K_M y 1,7 GB con Q8_0, mas el coste de la ventana de contexto y la sobrecarga del runtime GGUF.
- Cabe sin problema en GPUs de consumo: cualquier GPU con 4 GB o mas de VRAM, incluidas GTX 1650, RTX 3060 y superiores. Tambien corre en CPU.
- En Apple silicon funciona en Mac con memoria unificada; para el mejor rendimiento en esos equipos el autor recomienda el release MLX, no el GGUF.
- Opciones de despliegue: Ollama (`ollama run hf.co/viperdevAI/Viperfish-Sunlight-1.5B-GGUF:Q4_K_M`), llama.cpp, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SwiftUI (viperfish-bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viperfish-Sunlight-1.5B-GGUF | 1,5B | no disponible | 11/20 en Q4_K_M | Apache-2.0 | GGUF en Hugging Face, Ollama |
| Viperfish-Sunlight-1.5B (MLX) | 1,5B | no disponible | 12/20 en subconjunto, 31/60 completo | Apache-2.0 | MLX en Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | 10/20 en subconjunto, 16/60 completo | Apache-2.0 | Pesos originales en Hugging Face |

El modelo base es la referencia natural; el ajuste mejora sustancialmente en SwiftUI (31/60 frente a 16/60 en el run completo) a costa de degradar Python (HumanEval 56,1% frente a 67,7%). No hay datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El ajuste empeora el rendimiento en Python frente al modelo base (HumanEval 56,1% frente a 67,7%): no es recomendable como modelo generalista de codigo.
- Al ser un modelo de 1,5B, comete errores e inventa APIs; es obligatorio compilar y revisar el codigo generado antes de usarlo en produccion.
- A veces omite la ultima etiqueta de bloque de codigo (code fence) en las respuestas.
- Los GGUF derivan de un build MLX 4-bit expandido a 16 bits y recuantizado, por lo que la calidad maxima es inferior al release MLX; Q4_K_M pierde algo mas que Q8_0.
- Idioma: solo ingles declarado; el soporte de otros idiomas no esta garantizado.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas de contexto largo.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; el credito del modelo base corresponde al equipo de Qwen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B-GGUF
- Modelo original (MLX): https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Benchmark viperfish-bench: https://github.com/viperdevAI/viperfish-bench
