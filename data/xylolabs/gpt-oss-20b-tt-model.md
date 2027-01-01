# Xylolabs/gpt-oss-20b-tt-model

## Resumen

Xylolabs/gpt-oss-20b-tt-model es un paquete de despliegue y cuantización del modelo openai/gpt-oss-20b preparado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Blackhole (chips P150 y P300, incluido el TT-QuietBox 2). No es un modelo entrenado desde cero: es una relación `quantized` del gpt-oss-20b original, con pesos en formato bfp4/bfp8 empaquetado y un bundle de scripts, kernels y servidor HTTP compatible con OpenAI que corre sobre `ttnn==0.83.0`.

El modelo base gpt-oss-20b es un transformer de mezcla de expertos (MoE) de OpenAI orientado a generación de texto, razonamiento y uso de herramientas. El paquete de Xylolabs resuelve el problema de llevar ese modelo a hardware no-GPU (ASIC Tensix de Tenstorrent) con un flujo reproducible mediante `tt-model-manager`: descarga, compilación de kernels, servido y comprobación de tool calling en pocos comandos.

Es relevante ahora porque ofrece una alternativa de inferencia local sobre hardware de bajo consumo (125 W TDP por chip en el QuietBox 2) con rendimientos medidos de 123-156 tokens/s en decodificación y una ventana de contexto por defecto de 4.352 tokens en configuración bfp4-packed de un solo chip, además de soporte de tool calling verificado (`tt-model check --tools`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base openai/gpt-oss-20b); empaquetado y kernels Tensix para Tenstorrent Blackhole |
| Parametros totales | 20B (según el nombre del modelo base; no se detalla desglose en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.352 tokens en configuración por defecto (bfp4-packed, p150) |
| Tipos de cuantizacion | bfp4-packed (por defecto en p150) y bfp8-packed (disponible en p300 TP2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (bundle scripts/servidor y pesos heredados del modelo base) |
| Formato de pesos | Pesos cargados desde Xylolabs/gpt-oss-20b-Tenstorrent-Tensix (commit `6d2411575a78`), empaquetado bfp4/bfp8 para Tensix; no se especifica safetensors/GGUF en la información disponible |

## Arquitectura y entrenamiento

El modelo base es `openai/gpt-oss-20b`, un transformer de mezcla de expertos de 20B parámetros. La model card de este paquete no describe la arquitectura interna ni los datos de entrenamiento del modelo base; toda la información técnica disponible corresponde al empaquetado para Tenstorrent.

El paquete de Xylolabs ejecuta el modelo sobre Blackhole `P150` (1 chip) o `P300` (2 chips en tensor parallel TP2) mediante `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`, sobre `ttnn==0.83.0` y con un servidor HTTP compatible con OpenAI. El primer arranque reempaqueta los expertos y compila los kernels TT-NN; el siguiente arranque tardó 48 segundos en 4 núcleos de un Ryzen 9 9950X. Los benchmarks publicados usan decodificación trazada simple (sin MTP, es decir, sin multi-token prediction) y batch 1.

## Capacidades

- Generación de texto y conversación en un servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`; el changelog del 30-12-2026 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Razonamiento del modelo base gpt-oss-20b (no se detallan modos de thinking en esta card).
- Streaming de respuestas: la última actualización corrige que el streaming devuelva listas y oculte las cadenas de parada.
- Multilingüe: no disponible; la card no declara idiomas soportados.
- Decodificación voraz (greedy) en dispositivo; los parámetros de muestreo adicionales caen a greedy.
- Ejecución en un chip (P150) o en dos chips en TP2 (P300).

## Casos de uso

- Asistente de código local para un desarrollador individual: el modelo base está orientado a generación de código y razonamiento; con 4.352 tokens de contexto y 123-156 tokens/s en decodificación permite completar funciones y explicar fragmentos sin salir a la nube.
- Generación aumentada por recuperación (RAG) en intranet: RAG con documentos cortos (fragmentos de hasta ~3-4k tokens) puede servirse con un único chip P150 a 59,5 W medidos, resultando adecuado para un servicio departamental con pocos usuarios concurrentes.
- Agentes de automatización con herramientas: el soporte de tool calling verificado (`tt-model check --tools`) permite que un agente invoque APIs locales, ejecute comandos o consulte bases de datos en flujos de varios pasos.
- Prototipado de aplicaciones sobre la API compatible con OpenAI: permite conectar clientes existentes (LiteLLM, LangChain, OpenAI SDK) cambiando la URL al puerto 20000 (`tt-model serve ... --port 20000`), sin reescribir el código de la aplicación.
- Evaluación de hardware Tenstorrent en laboratorio: útil para equipos que comparan rendimiento p150 (1 chip) frente a p300 TP2 (2 chips) en tareas de generación real, usando las métricas TTFT, pp y tg publicadas como línea base.
- Documentación técnica y resúmenes de logs: el modelo de 20B MoE ofrece calidad suficiente para resumir registros operativos en máquinas aisladas (planta, borde) donde no hay GPU ni conexión externa.
- Despliegue en entornos con límite de potencia: el TT-QuietBox 2 con 125 W TDP por chip es apto para equipos de escritorio compactos o ubicaciones con restricciones térmicas donde una GPU de gran formato no encaja.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (Blackhole p300c, TT-QuietBox 2, 125 W TDP/chip, batch 1, decodificación trazada simple con MTP off, ttnn 0.83.0, muestreo de hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 709,4 | 721,8 | 123,38 | 59,5 | 0,470 | 1 chip, bfp4-packed; tg512: 126,55; d4096: 118,86 |
| p300 | 512 | 128 | 1 | 445,4 | 1.149,7 | 151,60 | 110,2 | 0,705 | 2 chips TP2, bfp4-packed; tg512: 156,27; d4096: 144,76 |
| p300 | 512 | 128 | 1 | 480,5 | 1.065,6 | 125,66 | 105,1 | 0,860 | 2 chips TP2, bfp8-packed; d4096: 115,11 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Blackhole P150 (un chip) o P300 (dos chips en TP2, incluido el TT-QuietBox 2). No es un formato para GPU NVIDIA o AMD.
- Entorno: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager` y, si hace falta, SFPI 7.96.0 aprovisionado por `install.sh` en el venv del bundle.
- Memoria: la card no detalla huella de memoria por chip; el empaquetado bfp4-packed reduce el espacio frente a bfp8-packed (este último disponible solo en p300 TP2 en los datos publicados).
- GPU recomendadas: no aplica; el modelo está empaquetado para ASIC Tensix de Tenstorrent y no se distribuye en formatos para GPUs de consumo (no disponible).
- Cabe en GPU de consumo: no disponible (el paquete no está orientado a GPUs).
- Opciones de despliegue: `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop`; servidor HTTP compatible con OpenAI en el puerto configurado (ejemplo: 20000). También se referencia vLLM como etiqueta del repositorio, pero la card describe uso exclusivo con `tt-model-manager` y `ttnn`.
- Latencia y rendimiento: TTFT de 445-709 ms y decodificación de 123-156 tokens/s en batch 1; primer arranque con reempaquetado y compilación, arranques posteriores en torno a 48 s en un Ryzen 9 9950X (4 núcleos).
- Concurrencia: `max_num_seqs: 1`; las peticiones concurrentes se encolan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Destino de ejecución |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-tt-model (bundle bfp4/bfp8) | 20B MoE (base gpt-oss-20b) | 4.352 tokens (config. por defecto) | 123,38 tok/s p150; 151,60 tok/s p300 TP2 (ISL 512, OSL 128, batch 1) | Apache-2.0 | Tenstorrent Blackhole P150/P300 |
| openai/gpt-oss-20b (modelo base) | 20B MoE | no disponible en la información proporcionada | no disponible | Apache-2.0 | GPU/servidor convencional (formatos estándar) |
| Xylolabs/gpt-oss-20b-Tenstorrent-Tensix (pesos) | 20B MoE | no disponible | no disponible | Apache-2.0 | Tenstorrent (cargado por este bundle) |

No hay más modelos comparables en la información disponible. La comparación relevante es entre el paquete de despliegue de Xylolabs y el modelo base de OpenAI: mismo modelo, distinto destino de ejecución y distinto formato de pesos; el bundle añade servidor compatible con OpenAI y kernels Tensix, pero restringe la ventana de contexto a 4.352 tokens en la configuración por defecto.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; hay que remitirse a la card del modelo base `openai/gpt-oss-20b`.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se publican evaluaciones de fiabilidad ni de tasas de alucinación para este empaquetado.
- Contexto limitado: 4.352 tokens por defecto en bfp4-packed; hay que revisar la longitud real antes de usar casos que excedan ese límite (p. ej. RAG con documentos largos).
- Idioma: la card no declara idiomas soportados; el rendimiento en castellano no está verificado.
- Concurrencia: `max_num_seqs: 1`; las peticiones concurrentes se encolan, por lo que no es apto para servicios de alta concurrencia sin escalado horizontal.
- Muestreo: decodificación greedy en dispositivo; los parámetros de muestreo adicionales (temperatura, top-p) caen a greedy, lo que reduce el control sobre la diversidad de las respuestas.
- Requisitos de plataforma: solo Linux x86_64 con Blackhole P150/P300 y TT-KMD >= 2.11; no hay soporte documentado para GPU consumer ni para otros aceleradores.
- Primer arranque lento: el reempaquetado de expertos y la compilación de kernels TT-NN añaden latencia inicial (48 s en arranques posteriores en el hardware de referencia).
- Licencia: el bundle y los pesos heredan Apache-2.0; conviene revisar la licencia del modelo base antes de redistribuir derivados.
- Proyecto comunitario independiente: la card declara que no está afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Dependencias fijadas a commits concretos (`tensix-runner`, `tensix-kernels`, `ttnn==0.83.0`, pesos en `6d2411575a78`): las actualizaciones del upstream no se aplican automáticamente.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Xylolabs/gpt-oss-20b-tt-model
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-tt-model/
- Repositorio tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio del proyecto tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
