# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 es un pack cuantizado del modelo abierto Qwen4-35B-A3B de Qwen (Alibaba) preparado por el usuario Youssofal para ejecutarse en Macs con Apple Silicon (chips M1 y M2) mediante el motor MTPLX. El modelo base es un Mixture-of-Experts de 35.000 millones de parámetros totales con 3.000 millones activos por token, una ventana de contexto de 1 millón de tokens y capacidades multimodales (image-text-to-text), orientado a programación, razonamiento y agentes.

El pack ocupa 38,32 GB e incluye visión: los expertos están cuantizados a 4 bits con rotación Hadamard y GPTQ calibrado, manteniendo 19 capas críticas, los expertos compartidos, la atención, los routers y la tabla de salida en 8 bits; la torre de visión está en FP16. Está pensado para Macs con 64 GB de memoria o más, donde consume unos 26 GiB, y se distribuye bajo licencia Apache 2.0.

Su relevancia estriba en hacer viable un MoE de 35B con contexto de un millón de tokens y visión en hardware de consumo Apple, con decodificación especulativa basada en un draft head propio y soporte para flujos de agentes de código como Claude Code, Codex, OpenCode, Pi y Hermes mediante APIs compatibles con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4-35B-A3B) con draft head propio para decodificacion especulativa; torre de vision incorporada |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | Expertos a 4 bits (Hadamard en bloques de 32 + GPTQ) con 19 capas a 8 bits; expertos compartidos, atencion, routers, tabla de palabras y salida a 8 bits; torre de vision en FP16; tabla n-gram a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mtplx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con 35B de parametros totales y 3B activos por token. Incluye una tabla n-gram de 20.000 millones de parametros para secuencias de palabras (almacenada a 4 bits y con 12,80 GB del descargable) y un draft head propio que habilita decodificacion especulativa con multi-token prediction. El pack anade vision mediante una torre de 333 tensores en FP16 tomada del original.

El proceso de cuantizacion de este pack concreto: los expertos se rotan con una transformada de Hadamard en bloques de 32 para dispersar valores atipicos y luego se redondean a una tabla de 4 bits con GPTQ calibrado sobre textos de hasta 64.000 tokens de codigo y prosa. Las 19 capas mas sensibles se mantienen a 8 bits. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento y programacion (el pack esta orientado explicitamente a tareas de coding).
- Capacidades multimodales de imagen y texto: pipeline image-text-to-text con torre de vision en FP16.
- Soporte de tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso; integrable con Claude Code, Codex, OpenCode, Pi y Hermes.
- Contexto de 1 millon de tokens, apto para repositorios grandes y sesiones de agente largas.
- Decodificacion especulativa mediante draft head (multi-token prediction) para acelerar la generacion.
- Compatibilidad con APIs OpenAI y Anthropic mediante `mtplx serve`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion en local sobre repositorios grandes: el contexto de 1M tokens permite cargar ficheros y sesiones extensas, y el soporte de tool calling lo integra en flujos tipo Claude Code o Codex sin salir del Mac.
- Revision de codigo y generacion de parches en pipelines de integracion continua: se expone la API compatible con OpenAI en `127.0.0.1:8000` y se conecta a scripts de CI para revisar diffs o sugerir correcciones.
- Agente autonomo multi-paso en escritorio: con un contexto largo y llamadas a herramientas, puede encadenar pasos de investigacion, ejecucion y correccion en entornos locales.
- Analisis de imagenes y documentos con texto asociado: la torre de vision en FP16 permite preguntas sobre capturas, diagramas o documentos escaneados junto con el texto.
- Atencion al cliente o chat multi-turno: gestiona conversaciones largas con hasta 1 millon de tokens de historial, con temperatura 1.0, top-p 0.95 y top-k 20 por defecto.
- Explicacion y depuracion de codigo heredado: con 144 tokens/s en generacion de codigo corto (MTPLX 3.2.0 en M5 Max) y 1.035 tokens/s leyendo prompts de 30.000 tokens, es adecuado para iterar sobre ficheros extensos.
- Investigacion con privacidad: al ejecutarse localmente en Apple Silicon no requiere enviar prompts a servicios externos, util para datos sensibles.

## Benchmarks y rendimiento

Calidad frente al original en BF16 (textos de 12.000 tokens o mas; KL media mas baja es mejor; top-1 = misma primera palabra):

| Pack | Descarga | Expertos | KL media | Top-1 | KL en chats de codigo |
|---|---:|---|---:|---:|---:|
| Bare Speed FP16 | 35,72 GB | 4 bits | 0,0379 | 93,4% | 0,0182 |
| Optimized Speed FP16 (este) | 38,32 GB | 4 bits, 19 capas 8 bits | 0,0328 | 93,8% | 0,0158 |
| Optimized Quality FP16 | 52,22 GB | 8 bits | 0,0211 | 95,2% | 0,0094 |

Velocidad medida en un M5 Max ejecutando la ruta de codigo de un M1 Max (26 de diciembre de 2026, una ejecucion cada una):

| Prueba | MTPLX 3.1.0 | MTPLX 3.2.0 |
|---|---:|---:|
| Escritura en chat (tokens/s) | 62 | 90 |
| Codigo corto (tokens/s) | 92 | 144 |
| Lectura de prompt de 30.000 tokens (tokens/s) | 746 | 1.035 |
| Primera palabra tras ese prompt (s) | 40,9 | 29,5 |

En un M5 Ultra alcanzo 271,1 tokens/s con MTPLX 3.0.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: recomendado para Macs con 64 GB o mas; consume unos 26 GiB de RAM.
- GPU/chip: Apple Silicon M1 y M2 (M1 Max, M1 Ultra, M2 Max, M2 Ultra; tambien MacBook Pro y Mac Studio segun etiquetas). Requiere MTPLX 3.0 o posterior y macOS 14 o posterior.
- No cabe en GPU consumer de PC (NVIDIA/AMD): es un formato y motor especificos de MLX/Apple Silicon.
- Despliegue: aplicacion MTPLX, `mtplx start <cliente> --model ...` o `mtplx serve` (APIs OpenAI y Anthropic en `127.0.0.1:8000`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- La tabla n-gram (12,80 GB) permanece en SSD hasta 128 GB de memoria y pasa a RAM a partir de 192 GB.
- Latencia y throughput: ver tabla del apartado anterior; no hay mediciones reales en M1 ni M2.
- Para Macs de 48-95 GB con M3/M4/M5 existe la variante Optimized Speed (no FP16); para 36-47 GB, Bare Speed; para 32 GB se recomienda un modelo menor (Inkling 2 Mini).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B (original, BF16) | 35B totales / 3B activos | 1M tokens | safetensors, sin cuantizar | Apache 2.0 |
| Bare Speed FP16 (mismo autor) | 35B / 3B | 1M tokens | 4 bits en todos los expertos, 35,72 GB | Apache 2.0 |
| Optimized Quality FP16 (mismo autor) | 35B / 3B | 1M tokens | 8 bits, 52,22 GB | Apache 2.0 |
| Optimized Speed FP16 (este) | 35B / 3B | 1M tokens | 4 bits + 19 capas 8 bits, 38,32 GB | Apache 2.0 |

Comparado con el original BF16, este pack reduce el tamano a 38,32 GB con una KL media de 0,0328 y un 93,8% de coincidencia en la primera palabra. Frente a Optimized Quality FP16 pierde aproximadamente un 2% de fidelidad pero ahorra 13,9 GB de descarga, y frente a Bare Speed FP16 gana algo de calidad a cambio de 2,6 GB. No hay modelos comparables de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- No existen mediciones reales de velocidad en M1 ni M2; las cifras publicadas son de un M5 Max emulando la ruta de codigo de M1 Max.
- La cuantizacion introduce divergencia numerica respecto al BF16 (KL media 0,0328; top-1 93,8%), que puede afectar a tareas sensibles.
- El pack esta disenado exclusivamente para Apple Silicon con MTPLX y macOS 14+; no es portable a CUDA ni a otros motores.
- La tabla n-gram ocupa 12,80 GB y permanece en SSD en equipos de hasta 128 GB, lo que puede afectar a la latencia de carga.
- Requiere al menos 64 GB de memoria para funcionar comodamente; en 32 GB el modelo no cabe.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo o seguridad del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El pack es una modificacion de tercero (Youssofal) no oficial de Qwen; la responsabilidad sobre la calidad recae en el autor del pack.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Optimized Quality: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Variante Optimized Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Variante Bare Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Variante Bare Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Modelo alternativo recomendado para 32 GB, Inkling 2 Mini: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed
- Inkling 2 Mini FP16: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16
- Motor MTPLX: https://mtplx.com
