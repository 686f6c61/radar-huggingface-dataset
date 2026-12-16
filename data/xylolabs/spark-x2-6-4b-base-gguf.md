# Xylolabs/Spark-X2.6-4B-Base-GGUF

## Resumen
Spark-X2.6-4B-Base-GGUF es el repositorio de cuantizaciones GGUF calibradas con imatrix del modelo base XHToken/Spark-X2.6-4B-Base, publicado por Xylolabs para su uso con llama.cpp. El modelo subyacente tiene 4.112.079.360 parámetros (aproximadamente 4,1 B) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

La relevancia de este repositorio radica en que ofrece una escalera completa de cuantizaciones, desde Q2_K (1,79 GB) hasta Q8_0 (4,38 GB), junto con variantes IQ de baja precisión (IQ1_S a IQ4_NL) pensadas para entornos con memoria limitada. El autor publica además métricas de fidelidad (divergencia KL y acuerdo top-1 frente a la referencia BF16) para cada cuantización, lo que facilita elegir el compromiso entre tamaño y calidad en despliegues reales.

El modelo base es de tipo text-generation y está etiquetado como conversacional, pero la información disponible no detalla su arquitectura interna, longitud de contexto nativa ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K segun la tabla de hardware del autor |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ1_S, IQ2_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_M, IQ3_M, IQ3_S, IQ3_XXS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura del modelo base XHToken/Spark-X2.6-4B-Base (no se indica si es un transformer denso, MoE u otra variante), ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí documenta el repositorio es el proceso de cuantización: las cuantizaciones GGUF están calibradas con imatrix, una técnica que ajusta los factores de cuantización usando estadísticas de activaciones sobre un corpus de calibración, lo que reduce la degradación respecto a cuantizaciones ingenuas. El autor publica además la divergencia KL media y el acuerdo top-1 frente a una referencia GGUF BF16 evaluada en WikiText-2 y en prosa reservada, lo que permite verificar objetivamente la pérdida de calidad de cada nivel de cuantización.

## Capacidades
- Generación de texto en modo conversacional, según las etiquetas del repositorio (conversational, text-generation).
- Ejecución en llama.cpp y compatibilidad con endpoints (etiqueta endpoints_compatible).
- Despliegue en memoria reducida gracias a las variantes IQ de baja precisión (IQ1_S de 1,22 GB hasta IQ2_M de 1,64 GB).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso
- Generación de texto en local con llama.cpp: usar `llama-cli -hf Xylolabs/Spark-X2.6-4B-Base-GGUF:Q4_K_M` permite ejecutar el modelo en portátiles o estaciones de trabajo sin GPU dedicada, con un archivo de 2,60 GB y una fidelidad top-1 del 91,21% en WikiText-2.
- Despliegue en GPUs de consumo: con Q8_0 (4,38 GB) el modelo cabe en una RTX 4090 o 3090 de 24 GB con contexto de 32K, lo que lo hace adecuado para asistentes locales de escritorio.
- Servicios de inferencia con memoria limitada: las variantes IQ1_S (1,22 GB) e IQ2_S (1,55 GB) permiten ejecutar el modelo en dispositivos con menos de 2 GB de VRAM o en contenedores con cuotas de memoria estrictas, aceptando la pérdida de calidad documentada.
- Prototipado de aplicaciones conversacionales: la etiqueta conversational y la compatibilidad con endpoints permiten integrar el modelo en backends compatibles con la API de llama.cpp para pruebas de chatbots.
- Evaluación comparativa de cuantizaciones: las métricas de KL y top-1 publicadas permiten a un equipo de ingeniería elegir el nivel de cuantización óptimo para su presupuesto de memoria sin necesidad de re-evaluar cada archivo.
- Inferencia en Apple Silicon: la tabla de hardware del autor indica que el modelo Q8_0 con contexto de 32K se ejecuta en un Mac Studio M5 Max de 128 GB, lo que lo hace apto para desarrollo en macOS.
- Uso comercial sin fricción legal: la licencia Apache 2.0 permite integrar el modelo en productos propietarios sin obligaciones de copyleft, siempre que se respeten las condiciones de atribución de la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,79 GB | 0,342462 | 73,60% | 0,327963 | 72,89% |
| Q3_K_M | 2,17 GB | 0,086883 | 86,20% | 0,073539 | 86,87% |
| IQ4_XS | 2,38 GB | 0,039405 | 90,56% | 0,031179 | 91,35% |
| Q4_K_S | 2,43 GB | 0,037025 | 90,67% | 0,031269 | 91,32% |
| Q4_K_M | 2,60 GB | 0,032443 | 91,21% | 0,026768 | 92,02% |
| Q5_K_M | 2,98 GB | 0,010625 | 94,84% | 0,007802 | 95,36% |
| Q6_K | 3,38 GB | 0,005166 | 96,63% | 0,002594 | 97,25% |
| Q8_0 | 4,38 GB | 0,001883 | 98,44% | 0,000674 | 98,93% |

Las variantes IQ adicionales (IQ4_NL, IQ1_S, IQ2_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_M, IQ3_M, IQ3_S, IQ3_XXS) aparecen marcadas como "pending" en la model card, sin métricas de fidelidad publicadas.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1,22 GB (IQ1_S) y 4,38 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la caché KV para el contexto, que el autor fija en 32K en su tabla de hardware.
- GPUs recomendadas por el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas ejecutando Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: sí, con Q8_0 en una RTX 4090 o 3090 de 24 GB; con cuantizaciones Q4 o IQ también en GPUs de 8-12 GB.
- Apple Silicon: el autor indica que Q8_0 con contexto de 32K se ejecuta en un Mac Studio M5 Max de 128 GB.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Xylolabs/Spark-X2.6-4B-Base-GGUF:Q4_K_M`); la etiqueta endpoints_compatible sugiere compatibilidad con servidores de endpoints, aunque no se detallan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de benchmarks del modelo base ni de información sobre modelos comparables en la documentación proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo tiene 4,1 B de parámetros y licencia Apache 2.0, lo que lo sitúa en la categoría de modelos pequeños de propósito general, pero no hay datos suficientes para compararlo con alternativas concretas.

## Limitaciones y advertencias
- El modelo base es de tipo "base", no un modelo instruido o alineado; la etiqueta conversational del repositorio no garantiza un comportamiento de chat fiable sin ajuste adicional.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ2_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_M, IQ3_M, IQ3_S, IQ3_XXS) están marcadas como "pending" y el autor las recomienda solo para uso con memoria limitada, con la consiguiente pérdida de calidad.
- La cuantización Q2_K muestra una degradación notable (top-1 del 73,60% en WikiText-2 frente al 98,44% de Q8_0), por lo que no es recomendable para tareas sensibles a la precisión.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto más allá de los 32K indicados en la tabla de hardware.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las obligaciones de atribución y aviso de la licencia.
- El repositorio ocupa 39,0 GB en total debido a la cantidad de archivos GGUF; conviene descargar solo la cuantización necesaria.
- No hay datos de benchmarks estándar que permitan evaluar el rendimiento del modelo en tareas de razonamiento, código o matemáticas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
