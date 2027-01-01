# netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF

## Resumen

Qwen4-35B-A3B-opencode-adapted-GGUF es el conjunto de cuantizaciones GGUF publicadas por netprojects del modelo Qwen4-35B-A3B de Qwen con el adaptador OpenCode de Harness Hub fusionado en los pesos. El resultado es un modelo Mixture-of-Experts de 35B parámetros totales y 3B activos, preparado específicamente para actuar como backend del agente de codificación OpenCode en todos sus niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`), y distribuido en formato directamente consumible por llama.cpp y las aplicaciones construidas sobre él.

La motivación del adaptador es reducir el coste en tokens de las sesiones agénticas: según Harness Hub, sobre el modelo sin cuantizar y bajo OpenCode, el adaptador logra entre un 24 y un 34 % menos de tokens de salida por intento resuelto en SWE-bench Pro (con cambios de precisión de −2,6 / −2,6 / +1,3 puntos en `low` / `high` / `xhigh`) y entre un 30 y un 45 % menos en Terminal-Bench 2.1 (con −3,0 / −1,4 / +2,4 puntos), además de menos llamadas a herramientas por intento resuelto.

El repositorio ofrece ocho archivos de pesos entre 25,2 GB y 60,0 GB, con cuantizaciones de Q2_K a Q8_0, dos variantes "LayerFit" (Q2_K_XL y Q3_K_XL) optimizadas mediante imatrix, y un archivo de proyección multimodal (`mmproj`) de 0,9 GB para entrada de imagen. Con más de 21.900 descargas en menos de diez días desde su creación, es una de las distribuciones GGUF más activas de este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen4) |
| Parametros totales | 35B nominales (56.376.690.560 en metadatos del Hub, incluyendo el archivo mmproj) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32.768 tokens probados en el ejemplo de llama-server; el modelo base admite más (no especificado en la ficha) |
| Tipos de cuantizacion | Q2_K, LayerFit-Q2_K_XL, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj BF16 para visión |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B de Qwen, una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token, publicada con pesos BF16 y pesos MTP (multi-token prediction) actualizados. Sobre esos pesos, netprojects ha aplicado la fusión del adaptador `harness-hub/Qwen4-35B-A3B-opencode-adapted` (revisión `2061455f`) en las 40 proyecciones de atención que entrena, calculada como W + (alpha/r)·B·A en float32 antes de cuantizar. El adaptador no modifica la parte de visión del modelo, por lo que el archivo `mmproj` se reutiliza tal cual del repositorio GGUF original de Qwen4.

El adaptador de Harness Hub ajusta el comportamiento del modelo para operar como agente de codificación dentro de OpenCode en tres niveles de esfuerzo de razonamiento seleccionables por petición (`low`, `high`, `xhigh`). Las cuantizaciones se han construido con llama.cpp b12974, empleando imatrix en las variantes LayerFit, y cada archivo se validó con una prueba de llama-server que incluye respuesta normal, llamada a herramienta con resultado devuelto y respuestas en esfuerzo `low` y `high`. Las variantes LayerFit-Q2_K_XL y LayerFit-Q3_K_XL registran divergencias KL medias frente al BF16 fusionado de 0,154 y 0,094 respectivamente, y Q4_K_M de 0,060, medidas sobre 49 ventanas de 512 tokens en texto de ocho dominios y cinco idiomas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO, más allá de que el adaptador proviene de Harness Hub.

## Capacidades

- Generación de texto, razonamiento y codificación en el marco de un agente de programación (OpenCode).
- Razonamiento configurable por petición mediante `chat_template_kwargs` con `reasoning_effort` en `low`, `high` y `xhigh`.
- Soporte de tool calling / function calling, validado explícitamente en el chequeo de llama-server de cada archivo.
- Ejecución agéntica en múltiples pasos, con reducción de llamadas a herramientas por intento resuelto según las métricas de Harness Hub.
- Capacidad multimodal de imagen a texto mediante `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf`, que añade aproximadamente 1 GB de memoria y se probó con dos imágenes distintas y una pregunta solo de texto.
- Velocidad de decodificación mejorada mediante la tabla de n-gramas del modelo, que con `--lazy-mode on` permanece en SSD y reduce el consumo de memoria.
- Capacidades multilingües: no disponibles (el conjunto de evaluación de KL cubre cinco idiomas, pero la ficha no enumera los idiomas soportados).

## Casos de uso

- Desarrollo asistido con OpenCode: el modelo se conecta como backend de llama-server para el agente OpenCode, con el adaptador ya fusionado y sin necesidad de cargar LoRA por separado; el ajuste está pensado precisamente para este bucle agéntico.
- Automatización de tareas de reparación de código en repositorios medianos: en SWE-bench Pro el adaptador ahorra un 24–34 % de tokens de salida por intento resuelto, lo que reduce el coste por incidencia en pipelines de resolución automática de bugs.
- Trabajo en línea de comandos sobre Terminal-Bench 2.1: la reducción del 30–45 % de tokens en tareas de terminal lo hace adecuado para agentes que ejecutan comandos y editan ficheros en entornos de shell.
- Generación de código con entrada de imagen (captura de interfaz, diagrama o error en pantalla): el archivo mmproj permite adjuntar imágenes al prompt junto con texto, útil para depuración visual de UIs o lectura de trazas renderizadas.
- Asistente de codificación en portátil con memoria unificada (Mac de 24–32 GB): las variantes Q2_K y LayerFit-Q3_K_XL caben en 32 GB de RAM con contexto de 16K, permitiendo un agente local sin nube.
- Respuestas con latencia controlada en producción: la selección de `reasoning_effort` en `low` acorta el razonamiento en peticiones sencillas y `xhigh` lo reserva para depuración compleja, lo que permite ajustar coste frente a precisión por petición.
- Despliegue en entorno privado con llama.cpp: la licencia Apache 2.0 y el formato GGUF facilitan la ejecución on-premise sin dependencias de bibliotecas propietarias.

## Benchmarks y rendimiento

Las métricas publicadas corresponden al modelo sin cuantizar bajo OpenCode, según Harness Hub. Netprojects no ha realizado benchmarks propios sobre los archivos cuantizados.

| Metrica | Resultado | Contexto |
|---|---|---|
| SWE-bench Pro | 24–34 % menos tokens de salida por intento resuelto; precisión −2,6 / −2,6 / +1,3 puntos (`low` / `high` / `xhigh`) | Medido por Harness Hub sobre modelo sin cuantizar |
| Terminal-Bench 2.1 | 30–45 % menos tokens por intento resuelto; precisión −3,0 / −1,4 / +2,4 puntos (`low` / `high` / `xhigh`) | Medido por Harness Hub sobre modelo sin cuantizar |
| Llamadas a herramientas | Menos llamadas por intento resuelto | Medido por Harness Hub; sin cifra detallada |
| GSM8K (test de 50 preguntas) | 48/50 en Q4_K_M | Medido por netprojects con llama.cpp b12974 |
| KL frente a BF16 fusionado (8 dominios, 5 idiomas) | 0,154 en LayerFit-Q2_K_XL; 0,094 en LayerFit-Q3_K_XL; 0,060 en Q4_K_M | Menor es más cercano al original; 49 ventanas de 512 tokens |

## Requisitos de hardware

- Memoria de inferencia medida por netprojects con 16K de contexto y `--lazy-mode on`: 15 GB (Q2_K), 18 GB (LayerFit-Q2_K_XL), 20 GB (LayerFit-Q3_K_XL), 24 GB (Q4_K_M), 25 GB (Q4_K_XL), 26 GB (Q5_K_M), 30 GB (Q6_K), 38 GB (Q8_0). El archivo mmproj añade aproximadamente 1 GB.
- Encaje por máquina según el autor: Q2_K en Mac de 24 GB; LayerFit-Q2_K_XL y LayerFit-Q3_K_XL en Mac de 32 GB; Q4_K_M, Q4_K_XL, Q5_K_M y Q6_K en Mac de 48 GB; Q8_0 en Mac de 64 GB. Q4_K_XL es la variante recomendada.
- En GPU consumer: con 24 GB de VRAM (RTX 4090 o similar) caben Q2_K y, con contexto reducido, Q4_K_M; para Q4_K_XL o superiores se require 48 GB, es decir, configuraciones multi-GPU o GPUs de datacenter (A100 80 GB, H100).
- Opciones de despliegue: llama.cpp (binario o servidor) con `-ngl 99 -c 32768 --jinja --lazy-mode on`; cualquier aplicación construida sobre llama.cpp que cargue GGUF. No se mencionan en la ficha configuraciones de vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. Solo se documenta la velocidad de decodificación mejorada por la tabla de n-gramas que permanece en SSD con `--lazy-mode on`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-opencode-adapted-GGUF | 35B / 3B | 32K probados | 24–34 % menos tokens en SWE-bench Pro, 30–45 % menos en Terminal-Bench 2.1 (modelo sin cuantizar) | Apache 2.0 | GGUF en llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | No disponible | Sin cifras publicadas en la ficha | Apache 2.0 | BF16 en Hugging Face |
| harness-hub/Qwen4-35B-A3B-opencode-adapted | 35B / 3B | No disponible | Referencia de las métricas anteriores | Apache 2.0 | BF16 con adaptador fusionado |
| netprojects/Qwen4-35B-A3B-GGUF | 35B / 3B | 32K probados | Sin adaptador OpenCode; utilizable con el archivo mmproj común | Apache 2.0 | GGUF en llama.cpp |

Otras alternativas abiertas de tamaño similar (por ejemplo, modelos MoE de 30–40B de otros fabricantes) no se incluyen en la información disponible.

## Limitaciones y advertencias

- Los benchmarks reportados son cifras de Harness Hub medidas sobre el modelo sin cuantizar; netprojects no ha verificado esas métricas sobre los archivos GGUF, por lo que pueden diferir tras cuantizar.
- El test de matemáticas es de solo 50 preguntas en GSM8K; una diferencia de una o dos respuestas no es estadísticamente significativa, según el propio autor.
- La cuantización a Q2_K y LayerFit-Q2_K_XL introduce divergencia KL apreciable (0,154 en Q2_K_XL frente a 0,060 en Q4_K_M): para tareas de código largas, conviene preferir Q4_K_M o Q4_K_XL cuando la memoria lo permita.
- El modelo depende de un build de llama.cpp con soporte para Qwen4 (b12974 en las pruebas) y de la opción `--lazy-mode on` para que la tabla de n-gramas no consuma RAM; sin ella la memoria necesaria puede superar la indicada.
- El adaptador no modifica la parte de visión: las capacidades de imagen corresponden al modelo base y al archivo `mmproj` original, que solo se probó con un test simple de dos imágenes.
- Sesgos conocidos: no disponibles (no se documentan en la información proporcionada).
- Riesgo de alucinación en tareas de código: no se proporcionan evaluaciones específicas más allá de las pérdidas de precisión de 1 a 3 puntos reportadas por Harness Hub en los distintos niveles de esfuerzo.
- Idiomas soportados: no disponibles; la evaluación KL usa cinco idiomas pero la ficha no los enumera, lo que limita la recomendación para despliegues multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4 y del adaptador de Harness Hub por si añaden condiciones.
- El tamaño del repositorio es de 405,8 GB por la acumulación de todas las cuantizaciones; descargar solo el archivo deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Rama de archivos antiguos: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF/tree/older-files
- Adaptador de Harness Hub: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF de Qwen4 sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Agente OpenCode: https://opencode.ai
- Archivo de visión: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF/blob/main/mmproj-Qwen4-35B-A3B-BF16.gguf
