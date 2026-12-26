# Vintageitself/VintageLite-1.5B-IT-GGUF

## Resumen

VintageLite 1.5B IT GGUF es una cuantizacion experimental derivada de Qwen2.5-1.5B-Instruct mediante el runtime llama.cpp. No se trata de un modelo entrenado desde cero ni ajustado con nuevos parametros: es una compilacion cuantizada a Q4_K_M generada a partir de los pesos FP16 publicados por el equipo Qwen de Alibaba Cloud, con un corpus de calibracion sintetico propio y una importancia matrix.

El objetivo declarado es ofrecer una alternativa de bajo consumo de memoria orientada a CPU para asistencia IT local, documentacion de software y aprendizaje general. El artefacto principal es un unico fichero GGUF de 1.117.327.488 bytes (aproximadamente 1,12 GB) que, segun el autor, puede ejecutarse en un portatil de 8 GB de RAM con contexto reducido.

Su relevancia es limitada pero concreta: ilustra un flujo reproducible de cuantizacion calibrada con imatrix sobre llama.cpp (b13721) y documenta las mediciones en una CPU AMD EPYC, ademas de un proceso de evaluacion manual sobre ocho tareas sinteticas. La ficha original etiqueta el proyecto como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), heredada del modelo base; sin modificaciones arquitectonicas |
| Parametros totales | 1.777.088.000 (según llama.cpp, incluyendo tensores de embedding) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible como dato oficial del autor; el ejemplo de ejecucion usa -c 2048 y la evaluacion 512 tokens |
| Tipos de cuantizacion | Q4_K_M calibrada con imatrix (un unico artefacto publicado) |
| Idiomas soportados | No disponibles (el modelo base Qwen2.5 soporta multilingue, pero el autor no lo especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors FP16 solo en el modelo base upstream) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion por grupos y soporte de contexto largo, entrenado y ajustado por instrucciones por el equipo Qwen de Alibaba Cloud. VintageLite no anade parametros ni lleva a cabo preentrenamiento o fine-tuning; lo unico que cambia es la cuantizacion.

El proceso de cuantizacion se documenta con detalle: partiendo de los pesos FP16 de Qwen/Qwen2.5-1.5B-Instruct-GGUF (revision 91cad51, SHA-256 `fc89e330deb3fd8fa560f1c0f35a1e2b8da96d59e13445559ed190307a6f5649`), se genero un corpus de calibracion sintetico propio de 7 fragmentos de 512 tokens con texto general de IT y contenido educativo, y se construyo una importancia matrix con el runtime llama.cpp b13721 en modo solo CPU. El resultado es un fichero Q4_K_M con SHA-256 `ab6a8463765fa5bf904a7aa5e45e9b9b7abde893d70336ca8210b23ed253c913`.

La reproducibilidad se apoya en los ficheros `calibration.txt`, `imatrix.gguf`, `pipeline.sh` y `evaluate.py` que acompanan al repositorio. La fuente FP16 ocupa 3,56 GB y no se redistribuye en el repositorio de VintageLite.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas heredados del modelo base.
- Redaccion, explicaciones y asistencia para documentacion de software.
- Capacidad de razonamiento ligero y resolucion de tareas formativas sencillas.
- Soporte de chat con formato instruct, disponible a traves de llama.cpp.
- Ejecucion local sin endpoint alojado, compatible con entornos con GPU y CPU.
- Ajuste de contexto y de longitud de generacion mediante parametros de linha de comandos (`-c`, `-n`).
- Modo experimental con calibracion determinista y trazabilidad de checksums.

## Casos de uso

- Asistencia IT local en portatiles: el modelo puede ejecutarse en CPUs con poca memoria (alrededor de 1,74 GiB de RSS pico con contexto de 2048 según el autor) para resolver dudas tecnicas y tareas de redaccion sin enviar datos a la nube.
- Generacion de documentacion de software: util para borradores de README, comentarios y guias a partir de fragmentos de codigo o notas, gracias a su tamano reducido y a la ventana de contexto efectiva que permite llama.cpp.
- Entornos educativos y aprendizaje: el autor lo plantea para explicaciones de conceptos y ejercicios guiados en instalaciones locales sin GPU.
- Evaluacion de pipelines de cuantizacion: como referencia reproducible con `pipeline.sh` e `imatrix.gguf` para estudiar el efecto de la calibracion Q4_K_M con respecto a una cuantizacion sin calibrar.
- Experimentacion con llama.cpp en CPU: banco de pruebas para medir throughput y uso de memoria (el autor reporta 166 tokens/s de prompt y 34 tokens/s de generacion con 6 hilos en AMD EPYC).
- Chatbots de bajo coste en dispositivos con 8 GB de RAM: conversaciones cortas con contexto acotado para prototipos y demos internas.
- Investigacion sobre formatos estructurados y evaluacion de robustez: util para reproducir las limitaciones observadas (JSON valido, traduccion a hindi) en entornos controlados.

## Benchmarks y rendimiento

El autor solo publica una evaluacion cualitativa sobre 8 tareas sinteticas, con contexto de 512 tokens, decodificacion greedy, 6 hilos de CPU y 64 tokens generados, revisadas manualmente frente a los criterios de cada tarea:

| Modelo | Aciertos (criterio revisado) | Fronteras de resultado |
|---|---:|---|
| Q4_K_M sin calibrar (baseline) | 5/8 | Error aritmetico; traduccion al hindi incorrecta; Markdown alrededor del JSON solicitado |
| VintageLite Q4_K_M calibrada | 6/8 | Traduccion al hindi incorrecta; Markdown alrededor del JSON solicitado |

El propio autor advierte que el acierto adicional no constituye evidencia de mejora generalizada y que los fallos en hindi y en salida JSON son limitaciones explicitas. No se han publicado resultados de benchmarks sobre MMLU, HumanEval, GSM8K u otros datasets estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio tiene 1,1 GB; el autor registra un pico de RSS de aproximadamente 1,74 GiB con contexto de 2048 en un proceso de humo.
- GPU recomendadas: no se especifican; el proyecto se presenta como CPU-friendly y el ejemplo usa `-ngl 0` (sin offload a GPU).
- Consumer GPU: no requiere GPU dedicada; el autor sugiere que puede caber en un portatil de 8 GB de RAM, condicionado al uso del sistema operativo y a la longitud de contexto.
- Opciones de despliegue: llama.cpp (runtime b13721, releases oficiales); no se documenta vLLM, TGI ni Ollama.
- Rendimiento observado: en un AMD EPYC en la nube con 6 hilos, aproximadamente 166 tokens/s de prompt (test de 128 tokens) y 34 tokens/s de generacion (test de 32 tokens), promedio de dos repeticiones; 1,74 GiB de RSS pico con contexto 2048.
- Latencia: no disponible como dato publicado; solo se ofrece el throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---:|---:|---|---|---|---|
| VintageLite 1.5B IT GGUF | 1,777 M | No especificado (ejemplo con 2048) | GGUF Q4_K_M | Apache 2.0 | 6/8 en evaluacion manual de 8 tareas | Hugging Face |
| Qwen2.5-1.5B-Instruct (FP16) | 1,5 B | 32.768 tokens según ficha upstream | Safetensors/FP16 | Apache 2.0 | Referencia upstream; no se replica en este repo | Hugging Face |
| Qwen2.5-1.5B-Instruct-GGUF (upstream) | 1,5 B | 32.768 tokens según ficha upstream | GGUF | Apache 2.0 | Base para la comparativa del autor | Hugging Face |

La comparativa estricta con otros modelos de 1,5 B cuantizados en Q4_K_M (por ejemplo Llama 3.2 1B o Gemma 2 2B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: el autor advierte explicitamente de riesgo de invencion de contenido, errores aritmeticos y consejos poco fiables.
- Traduccion: fallo reproducible en traduccion al hindi en la evaluacion.
- Salida estructurada: tendencia a envolver el JSON solicitado en bloques Markdown, lo que rompe parsers estrictos.
- Contexto efectivo: la evaluacion se realiza con 512 tokens y los ejemplos con 2048; no hay datos oficiales de ventana maxima efectiva.
- Idiomas: la model card no enumera idiomas soportados; el fallo en hindi sugiere cobertura debil fuera de ingles.
- Licencia: Apache 2.0, sin restricciones de uso comercial indicadas; requiere mantener avisos de copyright y NOTICE.
- Seguridad: el modelo no esta sometido a pruebas de seguridad independientes; no debe usarse para decisiones sensibles, seguridad ni sobre sistemas en produccion.
- Trazabilidad de cuantizacion: la calibracion se apoya en texto sintetico propio, lo que limita la representatividad y la comparabilidad con cuantizaciones upstream.
- Proyecto experimental: puede contener errores de empaquetado o incoherencias con respecto al modelo base; no hay afiliacion ni aval de Qwen.
- OS y recursos: el autor advierte que el rendimiento en dispositivos de 8 GB depende del sistema operativo y del contexto elegido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vintageitself/VintageLite-1.5B-IT-GGUF
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base GGUF upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Releases de llama.cpp (runtime b13721): https://github.com/ggml-org/llama.cpp/releases
