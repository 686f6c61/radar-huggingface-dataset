# selfnify/linxrn-v2-gguf

## Resumen

linxrn v2 es un asistente conversacional especializado en ayuda sobre Linux, desarrollado por Selfnify. Cubre comandos de shell, depuración de problemas, configuración del sistema y redacción de scripts, y se distribuye como un GGUF de 8 bits de aproximadamente 1,6 GB listo para ejecutarse con Ollama.

El modelo es un ajuste fino (fine-tuning) de Qwen2.5-Coder-1.5B-Instruct, por lo que hereda su arquitectura y su licencia Apache 2.0. Los pesos suman 1 543 714 304 parámetros, lo que lo sitúa en la categoría de modelos pequeños orientados a ejecución local en hardware modesto.

Su relevancia es acotada pero clara: es un ejemplo de especialización vertical sobre una base pequeña, con un benchmark propio que compara v1 frente a v2 en cinco categorías de preguntas Linux. El autor advierte explícitamente de que el modelo puede producir comandos erróneos, por lo que su uso en producción exige validación humana o supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1 543 714 304 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF de 8 bits (unica version publicada) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

linxrn v2 se construye por fine-tuning sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

El conjunto de datos de ajuste combina cinco fuentes: `stack-exchange-preferences` (contenido de Ask Ubuntu y Unix & Linux, CC BY-SA 4.0), `bash-instruct-55k` (Apache 2.0), `command-linux-bash-balanced-sft` (sin licencia declarada), `linux-man-pages-tldr-summarized` (sin licencia declarada) y pequeños conjuntos escritos a mano para identidad, saludos y peticiones fuera de tema. La mezcla de dos datasets sin licencia explícita es un punto a revisar antes de un uso comercial.

## Capacidades

- Generación de texto conversacional orientado a administración de sistemas Linux.
- Sugerencia y explicación de comandos de shell (Bash).
- Redacción de scripts de Bash.
- Ayuda en depuración de errores y configuración del sistema.
- Ajuste de instrucciones en formato instruct (soporte de turnos de conversación).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, modo thinking, visión ni audio.

## Casos de uso

- Consulta interactiva de comandos en terminal: un desarrollador pregunta por la sintaxis o las opciones de una utilidad y el modelo responde con el comando correspondiente, útil para usuarios intermedios que necesitan recordatorios rápidos sin salir de la sesión local.
- Asistencia en depuración de errores de configuración: ante un mensaje de error de systemd, apt o red, el modelo puede proponer hipótesis y comandos de diagnóstico, con la advertencia de que las respuestas tienden a ser breves y superficiales en problemas reales.
- Generación de scripts de mantenimiento: redacción de scripts Bash para tareas repetitivas (copias de seguridad, limpieza de logs, monitorización básica), aprovechando el ajuste sobre datos de instrucción de Bash.
- Soporte educativo para aprender Linux: explicación de comandos y conceptos extraídos de man pages y de preguntas de Ask Ubuntu, adecuado para entornos de formación donde no se quiere depender de un servicio en la nube.
- Ejecución local sin conexión: al ser un GGUF de 1,6 GB, puede desplegarse en portátiles y estaciones de trabajo aisladas mediante Ollama, lo que encaja en entornos con requisitos de privacidad o sin acceso a internet.
- Primer nivel de triaje en un chatbot de soporte Linux: como filtro inicial que resuelve dudas sencillas y deriva las complejas a un modelo mayor, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

El autor publica una evaluación propia de 30 preguntas muestreadas de datos no usados en entrenamiento, puntuadas de 0 a 10 por otro modelo local. Los resultados comparan v1 frente a v2:

| Categoria | v1 | v2 |
|---|---|---|
| Ask Ubuntu | 1.8 | 5.5 |
| Unix | 1.0 | 3.8 |
| Bash | 3.8 | 8.0 |
| Commands | 4.5 | 5.2 |
| General | 6.0 | 7.2 |
| Overall | 3.4 | 5.9 |

El propio autor advierte de que la muestra es pequeña, el juez es automático y v2 entrenó sobre el mismo tipo de fuentes que las preguntas evaluadas, lo que sesga la comparación a su favor. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para el GGUF de 8 bits, más el margen de la ventana de contexto y el estado de la clave-valor.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650 (4 GB), RTX 3050, RTX 3060 y superiores. También en Apple Silicon y en CPU con memoria RAM suficiente.
- Opciones de despliegue: Ollama (el autor incluye un `Modelfile` y los comandos `ollama create` / `ollama run`), y cualquier runtime compatible con GGUF como llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo (1,5B en 8 bits) se espera inferencia en tiempo real en GPU de consumo, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| linxrn v2 | 1,54 B | No disponible | Asistente Linux (fine-tune) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | No disponible en la ficha | Modelo base de codigo general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en Linux de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con su propio modelo base: linxrn v2 no añade parámetros ni cambia la licencia, solo especializa el comportamiento hacia preguntas de Linux a costa de un dominio más estrecho.

## Limitaciones y advertencias

- El autor indica que las respuestas son a menudo cortas y superficiales en problemas reales de depuración.
- Riesgo de alucinación relevante en un dominio donde un comando erróneo tiene consecuencias: el propio autor pide leer cada comando antes de ejecutarlo, especialmente con `sudo`, `rm`, `dd` o `mkfs`.
- No se documenta la longitud de contexto; en un modelo base de esta familia es limitada, lo que restringe conversaciones largas o documentos extensos.
- Solo soporta inglés.
- El benchmark publicado es pequeño (30 preguntas), con juez automático y sesgo favorable a v2; no debe tomarse como evidencia sólida de calidad.
- Dos de los datasets de entrenamiento (`command-linux-bash-balanced-sft` y `linux-man-pages-tldr-summarized`) no tienen licencia declarada, lo que introduce incertidumbre sobre el uso comercial pese a la licencia Apache 2.0 del repositorio.
- No hay datos de pipeline, descargas ni likes; el modelo es reciente (creado el 26 de diciembre de 2026) y no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/selfnify/linxrn-v2-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset stack-exchange-preferences: https://huggingface.co/datasets/HuggingFaceH4/stack-exchange-preferences
- Dataset bash-instruct-55k: https://huggingface.co/datasets/F-A-I-L/bash-instruct-55k
- Dataset command-linux-bash-balanced-sft: https://huggingface.co/datasets/Jawajawa/command-linux-bash-balanced-sft
- Dataset linux-man-pages-tldr-summarized: https://huggingface.co/datasets/tmskss/linux-man-pages-tldr-summarized
