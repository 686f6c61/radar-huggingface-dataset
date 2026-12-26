# netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF

## Resumen

Repositorio de cuantizaciones GGUF de Qwen4-35B-A3B con el adaptador OpenCode de Harness Hub ya fusionado en los pesos, listo para usar en llama.cpp y en las aplicaciones construidas sobre él. El modelo procede de Qwen/Qwen4-35B-A3B, un modelo MoE (mezcla de expertos) de 35B parámetros totales con 3B activos por token, según la nomenclatura A3B del identificador, y ha sido ajustado mediante un adaptador LoRA para actuar como modelo motriz del agente de programación OpenCode en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`).

El adaptador se mergea en los pesos BF16 en float32 mediante W + (alpha/r)·B·A en las 40 proyecciones de atención que entrena, de modo que los ficheros GGUF resultantes no requieren cargar un adaptador separado. La cuantización se realiza con una importance matrix propia del cuantizador (texto general de calibración, 300 × 512 tokens) y los ficheros `_XL` siguen el layout por tensor de Unsloth para Qwen4.

La relevancia práctica reside en que permite desplegar localmente un agente de código con modelo MoE de 35B en máquinas de 24-64 GB de memoria unificada, con soporte multimodal de imagen a texto (fichero `mmproj` separado) y control del esfuerzo de razonamiento por petición. El repositorio tiene 5.375 descargas y ocupa 342,6 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); número de capas no disponible |
| Parametros totales | 35B (según nomenclatura del identificador; el recuento de parámetros no está verificado) |
| Parametros activos | 3B (según nomenclatura A3B del identificador) |
| Longitud de contexto | 32.768 tokens en el comando de ejemplo del autor; longitud máxima de entrenamiento no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_XL, Q3_K_XL, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más fichero `mmproj` BF16 para visión |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B (revisión `e45bb952`, con pesos MTP actualizados), un MoE de 35B parámetros totales y 3B activos. El adaptador de harness-hub/Qwen4-35B-A3B-opencode-adapted (revisión `2061455f`) entrena 40 proyecciones de atención mediante LoRA y se fusiona en BF16 en float32 como W + (alpha/r)·B·A. El adaptador no modifica la parte de visión: el fichero `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,9 GB) se genera a partir de los pesos de visión originales de Qwen.

La cuantización se ha realizado con el convertidor de llama.cpp (build b12974, con soporte de Qwen4), incluyendo la capa MTP y la tabla de n-gramas del modelo. La importance matrix es propia del cuantizador, con 300 secuencias de 512 tokens de texto general de calibración. Los ficheros `_XL` aplican el layout por tensor de unsloth/Qwen4-35B-A3B-GGUF con llama.cpp estándar. El autor indica que la tabla de n-gramas permanece en el SSD con `--lazy-mode on`, por lo que el consumo real de memoria es inferior al tamaño del fichero. Cada fichero superó una prueba de llama-server antes de subirse: respuesta normal, llamada a herramienta con resultado devuelto y respuestas en esfuerzo `low` y `high`. No se han publicado detalles de los datos de entrenamiento del adaptador ni si se usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en tres niveles de esfuerzo seleccionables por petición: `low`, `high` y `xhigh` mediante `chat_template_kwargs`.
- Programación: adaptado específicamente para el agente OpenCode, con reducción de tokens de salida por intento resuelto y menos llamadas a herramientas según el autor del adaptador.
- Llamadas a herramientas (tool calling): verificado el flujo completo con resultado devuelto en llama-server.
- Razonamiento multi-paso y uso como agente, con soporte de plantilla Jinja (`--jinja`).
- Entrada de imágenes (image-text-to-text) añadiendo el fichero `--mmproj`; verificado con dos imágenes distintas y una pregunta solo de texto.
- Conversacional multi-turno.

## Casos de uso

- Agente de programación local con OpenCode: el adaptador está ajustado para el esfuerzo de razonamiento (`low`, `high`, `xhigh`) que usa OpenCode, de modo que puede lanzarse con `llama-server` y conectarse al agente sin configuración adicional; la reducción de tokens de salida reportada (24-34% en SWE-bench Pro) abarata cada ronda de agente.
- Resolución de incidencias en repositorios reales: con 32K de contexto cabe el árbol del proyecto, diffs y logs de error; el modelo puede editar ficheros y ejecutar comandos a través de tool calling para tareas de tipo SWE-bench.
- Automatización de terminal y línea de comandos: el adaptador reporta 30-45% menos tokens por intento resuelto en Terminal-Bench 2.1, útil para tareas de shell encadenadas con verificación de resultados.
- Asistente de revisión de código con capturas de interfaz: el fichero `mmproj` permite adjuntar capturas de errores de UI o diagramas y pedir cambios sobre el código correspondiente en una misma petición.
- Despliegue en estación de trabajo Mac de 48 GB: con Q4_K_XL (38,8 GB en disco, 25 GB de pico de memoria a 16K de contexto, recomendado por el autor) se ejecuta un agente de 35B sin GPU dedicada, liberando a los desarrolladores de enviar código a APIs externas.
- Servicios de análisis de imagen y texto con presupuesto de memoria bajo: la variante Q2_K_XL ocupa 27,7 GB en disco y 17 GB de pico, suficiente para tareas de clasificación o preguntas sobre imágenes en máquinas de 32 GB.
- Bucle de CI/CD con ejecución en máquina local: al caber en un Mac de 48-64 GB y soportar tool calling, puede usarse en vistas previas de PR para sugerir correcciones antes de fusionar, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los datos de benchmark los reporta Harness Hub sobre el modelo sin cuantizar bajo OpenCode; el cuantizador no ha medido los ficheros GGUF.

| Benchmark | Variante | Tokens de salida por intento resuelto | Cambio de precisión (puntos) |
|---|---|---|---|
| SWE-bench Pro | low | −24 a −34% | −2,6 |
| SWE-bench Pro | high | −24 a −34% | −2,6 |
| SWE-bench Pro | xhigh | −24 a −34% | +1,3 |
| Terminal-Bench 2.1 | low | −30 a −45% | −3,0 |
| Terminal-Bench 2.1 | high | −30 a −45% | −1,4 |
| Terminal-Bench 2.1 | xhigh | −30 a −45% | +2,4 |

El autor del adaptador también reporta menos llamadas a herramientas por intento resuelto, sin cifra publicada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- Memoria pico medida por el autor con contexto de 16K: Q2_K 15 GB; Q2_K_XL 17 GB; LayerFit-Q3_K_XL 20 GB; Q4_K_XL 25 GB; Q6_K 30 GB; Q8_0 38 GB.
- Encaje recomendado por el autor: Q2_K en Mac de 24 GB; Q2_K_XL y LayerFit-Q3_K_XL en Mac de 32 GB; Q4_K_XL (recomendado) y Q6_K en Mac de 48 GB; Q8_0 en Mac de 64 GB.
- El fichero de visión añade en torno a 1 GB de memoria si se usa `--mmproj`.
- Con `--lazy-mode on` la tabla de n-gramas permanece en SSD, lo que reduce la memoria necesaria frente al tamaño del fichero.
- No hay datos publicados de VRAM en GPU discretas; el repo incluye comandos para `llama-server` con `-ngl 99`, que descarga todas las capas a GPU, ejecutable en GPUs consumer si su VRAM cubre el pico indicado (por ejemplo, Q2_K_XL en una GPU de 24 GB queda ajustado por la falta de margen).
- Opciones de despliegue: llama.cpp (build b12974 o superior con soporte Qwen4), `llama-server` y Ollama (etiqueta `endpoints_compatible` en metadatos). vLLM y TGI no están soportados por el formato GGUF.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Diferencias |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF | 35B totales / 3B activos | 32K en ejemplo | Apache 2.0 | GGUF | Incorpora adaptador OpenCode fusionado y matriz de importancia propia |
| netprojects/Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF | Empacado original sin adaptador OpenCode; mismo fichero `mmproj` de visión |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estándar sin adaptador; referencia para el layout `_XL` |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar, requieren ~70 GB de memoria |
| harness-hub/Qwen4-35B-A3B-opencode-adapted | 35B / 3B | no disponible | Apache 2.0 | safetensors + adaptador | Modelo base del adaptador, sin cuantizar |

No hay datos comparativos de benchmarks entre estas variantes en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como en cualquier modelo de lenguaje en tareas de código, las ediciones sugeridas requieren verificación con pruebas.
- El adaptador introduce cambios de precisión medidos por Harness Hub de entre −3,0 y +2,4 puntos según nivel de esfuerzo; en `low` empeora respecto al modelo sin adaptador, en `xhigh` mejora.
- Los benchmarks se midieron sobre el modelo sin cuantizar: los ficheros GGUF, en especial Q2_K y Q3, pueden degradar el rendimiento de forma no medida.
- Idiomas soportados no documentados; el adaptador está orientado al agente OpenCode en inglés, por lo que el comportamiento en castellano no está verificado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene conservar los avisos de licencia del modelo base y de Qwen.
- El identificador A3B y el tamaño de 35B no están verificados por el recuento de parámetros de Hugging Face: no debe inferirse VRAM exacta a partir de ellos.
- Requiere una build de llama.cpp con soporte explícito de Qwen4 (b12974 en las pruebas del autor); versiones anteriores pueden fallar al cargar la capa MTP o la tabla de n-gramas.
- La cuantización de 60 GB en Q8_0 y el repo de 342 GB implican requisitos de almacenamiento considerables para un solo modelo.
- El uso de `--lazy-mode on` traslada parte del trabajo a SSD; en discos lentos puede penalizar la latencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Layout por tensor de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Agente OpenCode: https://opencode.ai
- Fichero de visión: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF/blob/main/mmproj-Qwen4-35B-A3B-BF16.gguf
- Fichero recomendado Q4_K_XL: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF/blob/main/Qwen4-35B-A3B-opencode-adapted-Q4_K_XL.gguf
- Paper, blog o demo adicionales: no disponibles.
