# Xylolabs/Ling-3.2-air-GGUF

## Resumen

Ling-3.2-air GGUF es la colección de cuantizaciones GGUF publicada por Xylolabs del modelo multimodal inclusionAI/Ling-3.2-air, un modelo de tipo mezcla de expertos (MoE) con unos 127.500 millones de parámetros totales que acepta texto e imágenes como entrada y genera texto. La cuantización permite ejecutar el modelo en llama.cpp sobre CUDA, Metal o CPU, algo inviable con los pesos originales en equipos de consumo o nodos únicos de gama alta.

El repositorio ofrece múltiples niveles de compresión (desde Q2_K de 45,87 GB hasta Q8_0 de 135,63 GB), ficheros de proyección multimodal (`mmproj`) para el tratamiento de imágenes y una matriz de cuantización (`imatrix`) propia. Incluye además una tabla de fidelidad frente a los pesos originales (divergencia KL y coincidencia top-1) y recomendaciones de despliegue según hardware, lo que facilita elegir el compromiso adecuado entre tamaño y precisión.

Su relevancia actual radica en que hace accesible en local un modelo MoE multimodal de gran tamaño con licencia MIT, con soporte de contexto de 32.768 tokens en los comandos de ejemplo y compatibilidad con endpoints. La ficha se centra en la cuantización de Xylolabs, no en el modelo base original, cuyos detalles de entrenamiento no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal texto-imagen, formato GGUF para llama.cpp |
| Parametros totales | 127.486.405.600 (aproximadamente 127,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo; no se documenta el máximo oficial) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (shards por cuantización) más `mmproj` en Q8_0 y F16 e `imatrix` |
| Modelo base | inclusionAI/Ling-3.2-air |
| Requisito de motor | llama.cpp b11156 o superior |
| Tamaño del repositorio | 678,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es inclusionAI/Ling-3.2-air, de arquitectura MoE multimodal con unas 127,5 mil millones de parámetros totales según los metadatos del Hub. Acepta entradas de imagen y texto y produce texto, lo que se refleja en el pipeline `image-text-to-text` y en los ficheros `mmproj-Ling-3.2-air-Q8_0.gguf` y `mmproj-Ling-3.2-air-F16.gguf` para la torre visual. El número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos y si hubo etapas de RLHF o DPO no están documentados en la información disponible.

La aportación de Xylolabs es la cadena de cuantización: genera los ficheros GGUF con una matriz de cuantización propia (`Ling-3.2-air-2m.imatrix`) y compara cada nivel frente a los pesos originales mediante divergencia KL y coincidencia top-1 en tres conjuntos de textos (WikiText-2, chat y held-out). Además, publica un fork de llama.cpp (rama `omnievie`) que coloca los tokens de imagen igual que el modelo original: según la model card, con ese fork Q5_K_M acierta 55 de 62 preguntas difíciles frente a 46 con llama.cpp b13534. Existe una corrección publicada el 2026-12-24 que reordena las posiciones en todos los ficheros, por lo que descargas anteriores deben repetirse.

## Capacidades

- Generación de texto y conversación multiturno con plantilla Jinja (`--jinja`).
- Comprensión de imágenes combinada con texto (pipeline image-text-to-text), con colocación de tokens de imagen equivalente al modelo original mediante el fork de llama.cpp.
- Soporte multilingüe en inglés y chino.
- Razonamiento y respuesta sobre entradas multimodales, evaluado en la model card con un conjunto de 62 preguntas difíciles.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) para exponer el modelo mediante servidor HTTP.
- Ejecución en llama.cpp con `llama-server`, incluyendo control de slots concurrentes mediante `-np`.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, audio u otros modos especiales.

## Casos de uso

- Asistente local multilingüe inglés-chino: el modelo mantiene conversaciones multiturno con 32.768 tokens de contexto en los comandos de ejemplo, suficiente para sesiones largas de soporte o documentación técnica sin salir del equipo.
- Análisis de documentos con capturas o diagramas: usando el `mmproj` y el fork de llama.cpp, puede responder preguntas sobre imágenes adjuntas junto con texto, útil para revisión de interfaces, gráficos o capturas de error.
- Despliegue en un único nodo de gama alta: con Q6_K (111,43 GB) en una H200 de 141 GB o Q8_0 (135,63 GB) en una B200 de 180 GB, se obtiene una precisión cercana al modelo original (KL de 0,012751 en Q8_0 sobre WikiText-2) para cargas de producción internas.
- Prototipado en estación de trabajo con memoria unificada: en un DGX Spark o Mac Studio de 128 GB, Q5_K_M (97,59 GB) ofrece un equilibrio razonable con KL de 0,018527 y coincidencia top-1 del 95,16 % en WikiText-2.
- Evaluación y benchmarking de cuantizaciones: el repositorio publica `BENCHMARKS.md` con KL y top-1 por fichero, lo que permite reproducir y comparar el impacto de cada nivel de cuantización antes de fijar uno en producción.
- Servicio con varios usuarios concurrentes: `llama-server` admite múltiples slots; la model card indica que `-np 1` sube una petición única de 110 a 166 tokens/s con Q2_K en una H200 y que debe omitirse para varios usuarios.
- Experimentación académica con modelos MoE multimodales: la licencia MIT y los ficheros GGUF permiten estudiar el comportamiento de un MoE de 127,5 mil millones de parámetros en hardware limitado con offload parcial (Q3_K_M, 61,50 GB, con 64 GB de RAM de sistema en una GPU de 24 GB).

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de la cuantización frente a los pesos originales:

| Cuantizacion | Partes | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4 | 135,63 GB | 0,012751 | 95,66 % | 0,017469 | 95,67 % | 0,012547 | 94,80 % |
| Q6_K | 3 | 111,43 GB | 0,015505 | 95,41 % | 0,019368 | 95,59 % | 0,013175 | 95,18 % |
| Q5_K_M | 3 | 97,59 GB | 0,018527 | 95,16 % | 0,020195 | 95,25 % | 0,015009 | 95,08 % |
| Q4_K_M | 3 | 77,56 GB | 0,036715 | 92,94 % | 0,029537 | 94,04 % | 0,022834 | 93,35 % |
| Q4_K_S | 2 | 75,67 GB | 0,044759 | 92,32 % | 0,035471 | 93,14 % | 0,031725 | 92,35 % |
| IQ4_XS | 2 | 71,07 GB | 0,054041 | 91,96 % | 0,041067 | 92,80 % | 0,034232 | 91,77 % |
| Q3_K_M | 2 | 61,50 GB | 0,123658 | 87,37 % | 0,075107 | 89,49 % | 0,073280 | 88,57 % |
| Q2_K | 1 | 45,87 GB | 0,251486 | 82,68 % | 0,127238 | 87,16 % | 0,131463 | 83,94 % |

Datos adicionales de rendimiento: con Q2_K en una H200, `-np 1` eleva el throughput de una petición única de 110 a 166 tokens/s. Con el fork `omnievie` y Q5_K_M, el modelo acierta 55 de 62 preguntas difíciles frente a 46 con llama.cpp b13534.

## Requisitos de hardware

- GPU de 24 GB: Q3_K_M (61,50 GB) con offload parcial y 64 GB de RAM de sistema.
- H100 de 80 GB: IQ4_XS (71,07 GB) en una sola GPU.
- 128 GB de memoria unificada (DGX Spark o Mac Studio): Q5_K_M (97,59 GB).
- NVIDIA H200 de 141 GB: Q6_K (111,43 GB) en una sola GPU.
- 192 GB de RAM o B200 de 180 GB: Q8_0 (135,63 GB) en memoria unificada o una sola GPU.
- Los tamaños suman solo los shards de texto; hay que reservar espacio adicional para la caché KV y los búferes.
- No cabe en GPU de consumo de 16 GB o menos ni en una RTX 4090 de 24 GB sin offload parcial muy agresivo; la combinación documentada para 24 GB es Q3_K_M con 64 GB de RAM de host.
- Motores: llama.cpp (b11156 o superior), `llama-server` con `--jinja -ngl 99 -c 32768`; para imágenes es necesario compilar el fork `omnievie` de Xylolabs. No se documentan vLLM, Ollama ni TGI en la información disponible.
- Throughput documentado: 110 tokens/s sin `-np 1` y 166 tokens/s con `-np 1` para Q2_K en una H200 en una petición única.

## Comparativa con modelos similares

No se han publicado en la información disponible datos sobre modelos comparables de la misma categoría, tamaño o tarea (MoE multimodal cuantizado en GGUF). Se indica "no disponible".

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay cobertura documentada de castellano.
- El modelo acepta imágenes pero no se documentan capacidades de audio, vídeo u otras modalidades.
- La longitud de contexto de 32.768 tokens aparece en los comandos de ejemplo, no como máximo oficial verificado.
- Las cuantizaciones bajas degradan la fidelidad de forma notable: Q2_K baja al 82,68 % de coincidencia top-1 en WikiText-2 y Q3_K_M al 87,37 %, por debajo del 95 % de Q5_K_M o superiores.
- Para entrada de imágenes es imprescindible el fork de llama.cpp de Xylolabs; con la versión estándar se pierde precisión en la colocación de tokens visuales (46 frente a 55 de 62 preguntas difíciles).
- Los ficheros publicados antes del 2026-12-24 tienen el orden de posiciones incorrecto y deben descargarse de nuevo.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de gran tamaño en cuantizaciones bajas, conviene validar salidas en producción.
- Licencia MIT, igual que el modelo original, con un fichero `NOTICE` que identifica el modelo fuente; no se detallan restricciones adicionales.
- El repositorio ocupa 678,8 GB; las descargas deben seleccionar un único nivel de cuantización.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-air-gguf/
- Fork de llama.cpp para imagen: https://github.com/XylolabsInc/llama.cpp
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo de cuantizaciones: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF/blob/main/BENCHMARKS.md
