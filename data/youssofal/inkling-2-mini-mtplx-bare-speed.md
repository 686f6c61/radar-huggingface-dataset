# Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed

## Resumen

Inkling-2-Mini-MTPLX-Bare-Speed es un pack cuantizado a 4 bits del modelo Inkling-2-Mini de Thinking Machines Lab, publicado por el usuario Youssofal para ejecutarse en Macs con Apple Silicon mediante MTPLX, una librería de inferencia nativa para macOS que implementa decodificación especulativa basada en multi-token prediction (MTP). El modelo base es un Mixture-of-Experts de 26.400 millones de parámetros totales con 3.400 millones activos por token, ventana de contexto de hasta 1.048.576 tokens y capacidad de visión (pipeline image-text-to-text), orientado a programación, agentes y conversación.

El pack ocupa 16,02 GB y reduce los expertos a 4 bits (NVFP4), manteniendo atención, salida y tabla de vocabulario en 4 bits. Frente a los pesos oficiales de Thinking Machines, el pack reporta una divergencia KL media de 0,0297 y un 93,4 % de coincidencia en el token más probable (top-1). Su relevancia actual radica en que permite ejecutar localmente un MoE de 26,4 B con visión en portátiles M3, M4 y M5 de 32 GB o más, con velocidades de decodificación de hasta 128,8 tokens por segundo en un M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con cabeza draft propia para multi-token prediction (MTP); transformer (no se detalla variante) |
| Parametros totales | 26.400 millones (modelo base) |
| Parametros activos | 3.400 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens (dependiente de memoria: 28.672 en 24 GB, 163.840 en 32 GB, 245.760 en 36 GB, 434.176 en 48 GB, 749.568 en 64 GB, 1.048.576 en 96 GB o mas) |
| Tipos de cuantizacion | 4 bits (NVFP4 con Hadamard) en expertos, atencion, salida y tabla de vocabulario; existen packs FP16 para M1/M2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mtplx, MLX) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 26,4 B de parámetros con 3,4 B activos por token, desarrollado por Thinking Machines Lab. Incluye una cabeza draft específica para multi-token prediction (MTP), que MTPLX aprovecha como mecanismo de decodificación especulativa para proponer varios tokens por paso de verificación. El pack cuantiza los expertos a 4 bits con formato NVFP4 y transformada de Hadamard, y también reduce a 4 bits la atención, la proyección de salida y la tabla de vocabulario. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

Como pack derivado, no hay entrenamiento propio: se trata de una cuantización del checkpoint `thinkingmachines/Inkling-2-Mini` (relación `quantized`). La fidelidad declarada frente a los pesos oficiales, medida en 256 posiciones tras un prompt de 4.142 tokens, es de 0,0297 de divergencia KL media y 93,4 % de coincidencia top-1. La sampling por defecto reproduce la de Thinking Machines: temperatura 1,0 sin top-p ni top-k. El resto de detalles arquitectónicos del modelo base (tipo exacto de atención, número de capas, ratio de expertos) no está disponible en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés (el resto de idiomas no está documentado).
- Programación: generación de código nuevo, edición de ficheros largos (se cita un test de reescritura de 300 líneas con cinco cambios) y edición mediante tool calls.
- Tool calling y function calling, con integración directa en agentes de código como Claude Code, Codex, opencode, pi y hermes.
- Razonamiento agéntico y multi-paso, apoyado en el modo thinking del modelo (etiquetas think) y en un contexto extenso.
- Capacidades de visión: el pipeline es image-text-to-text y el pack incluye los pesos de visión.
- Decodificación especulativa nativa mediante la cabeza MTP del modelo.
- Servidor local con APIs compatibles con OpenAI y Anthropic (`mtplx serve` en `127.0.0.1:8000`).

## Casos de uso

- Asistente de programación en local: el pack se conecta a Claude Code, Codex u opencode con un solo comando (`mtplx start claude-code --model ...`) y edita código sin enviar datos a la nube, gracias a sus 3,4 B activos y a la decodificación especulativa MTP.
- Edición de ficheros grandes: con velocidades de 110 tok/s en la reescritura de un fichero de 300 líneas con cinco cambios sobre un M5 Max, es viable refactorizar módulos completos en un portátil.
- Agentes autónomos de múltiples pasos: el soporte de tool calling y una ventana de hasta 1.048.576 tokens permiten mantener el historial completo de una sesión agéntica en memoria (con 96 GB o más de RAM unificada).
- Análisis de documentos e imágenes: al incluir visión y pipeline image-text-to-text, puede transcribir capturas, leer diagramas o extraer datos de figuras dentro de flujos locales.
- Atención al cliente o chat técnico local: conversaciones multi-turno con 45 tok/s en respuestas de chat, ejecutables sin conexión y sin coste por token.
- Prototipado de pipelines de IA sin GPU dedicada: permite validar prompts, herramientas y flujos de agente en un MacBook antes de desplegar en infraestructura de servidor.
- Procesamiento de repositorios completos: con 434.176 tokens de contexto en 48 GB de RAM unificada, se pueden pasar varios ficheros fuente en una sola petición para revisiones de código o búsqueda semántica.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Se han publicado resultados de benchmarks en la información disponible solo como métricas de velocidad y fidelidad del pack:

| Prueba | Resultado |
|---|---|
| Reescritura de fichero de 300 líneas con cinco cambios (M5 Max, 128 GB, MTPLX 3.2.0) | 110 tok/s |
| Edición como tool call | 85 tok/s |
| Código nuevo | 61 tok/s |
| Respuesta de chat | 45 tok/s |
| Escritura en M5 Max en frío, MTPLX 3.0.0, prompt de 4.000 tokens | 82 tok/s |
| Escritura con prompt de 16.000 tokens | 62 tok/s |
| Pico de decodificación, 128 tokens sobre prompt cacheado de 4.142 tokens (MTPLX 2.13) | 128,8 tok/s |
| Primer token de un prompt nuevo de 4.142 tokens (media de tres ejecuciones) | 1,69 s (2.466 tok/s de lectura) |
| Ruta de código de M3/M4 forzada en M5 Max, chat ya leído | 106,1 tok/s |
| Divergencia KL media frente a pesos oficiales | 0,0297 |
| Coincidencia top-1 frente a pesos oficiales | 93,4 % |

## Requisitos de hardware

- RAM unificada mínima: 24 GB como ajuste muy justo (contexto máximo de 28.672 tokens); 32 GB recomendado (163.840 tokens); 36 GB o más para uso cómodo.
- Contexto máximo según memoria: 24 GB → 28.672; 32 GB → 163.840; 36 GB → 245.760; 48 GB → 434.176; 64 GB → 749.568; 96 GB o más → 1.048.576 tokens.
- Chips soportados: Apple Silicon M3, M4 y M5 (incluidos M5 Max y M5 Ultra). Para M1 y M2 el autor recomienda los packs FP16 equivalentes.
- No está pensado para GPU NVIDIA: el formato es MLX/mtplx y la cuantización NVFP4 se usa como formato de almacenamiento dentro de ese runtime; no se documenta despliegue en vLLM, TGI o llama.cpp.
- Software: macOS 14 o posterior y MTPLX 2.13 o superior (3.2 recomendado en M1–M4 por una corrección de lectura de prompts en 3.0/3.1). Instalación con `brew install youssofal/mtplx/mtplx` o `pip install mtplx`.
- Despliegue: app MTPLX, `mtplx start <cliente>` para Claude Code, Codex, opencode, pi y hermes, o `mtplx serve` para exponer APIs OpenAI/Anthropic en `127.0.0.1:8000`.
- Latencia y throughput: primer token en 1,69 s para un prompt de 4.142 tokens (lectura a 2.466 tok/s); decodificación entre 45 y 110 tok/s según tarea en un M5 Max con 128 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-MTPLX-Bare-Speed (este pack) | 26,4 B totales / 3,4 B activos | Hasta 1.048.576 tokens (según RAM) | Apache 2.0 | Hugging Face, 16,02 GB | 4 bits NVFP4, visión incluida, solo Apple Silicon |
| thinkingmachines/Inkling-2-Mini (oficial) | 26,4 B totales / 3,4 B activos | Hasta 1.048.576 tokens | Apache 2.0 | Hugging Face | Pesos sin cuantizar; referencia de calidad frente a la que se mide el pack |
| Inkling-2-Mini-MTPLX-Bare-Speed-FP16 | No disponible | No disponible | Apache 2.0 | Hugging Face | Variante FP16 para M1/M2 con 24 GB o más |
| Qwen4-35B-A3B-MTPLX-Bare-Speed | 35 B totales / 3 B activos (según nomenclatura) | No disponible | No disponible | Hugging Face | Alternativa que el propio instalador sugiere antes que Inkling a partir de 36 GB |
| MiMo-V2.6-Qwen-9B-MTPLX-Optimized-Speed | 9 B | No disponible | No disponible | Hugging Face | Alternativa para equipos de 16 o 18 GB |

## Limitaciones y advertencias

- Cuantización agresiva a 4 bits: la divergencia KL de 0,0297 y el 93,4 % de coincidencia top-1 implican que aproximadamente uno de cada quince tokens más probables difiere del modelo oficial; en tareas sensibles conviene validar salidas.
- Solo Apple Silicon: no hay soporte documentado para CUDA, ROCm ni CPU x86; requiere MTPLX y macOS 14 o posterior.
- Requisito de memoria alto para el contexto completo: alcanzar 1.048.576 tokens exige 96 GB o más de RAM unificada; con 24 GB el contexto útil baja a 28.672 tokens.
- Idiomas no documentados: la model card no lista idiomas soportados, por lo que el rendimiento fuera del inglés no está garantizado.
- Riesgo de alucinación: como todo LLM, puede generar código o afirmaciones incorrectas; el uso agéntico con tool calling amplifica el impacto de errores si no hay supervisión.
- Versión de runtime: en M1 a M4 se recomienda MTPLX 3.2 o superior porque las versiones 3.0 y 3.1 podían leer ligeramente mal el prompt.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero el pack no incluye garantías del autor del modelo base ni del cuantizador.
- El rendimiento medido corresponde a un M5 Max de 128 GB; en chips inferiores o con presión térmica las cifras serán menores (la propia model card indica que las pruebas se hicieron con el Mac ya caliente).

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- MTPLX (sitio oficial): https://mtplx.com
- Resultados y metodología de Inkling 2 Mini en MTPLX: https://mtplx.com/models/inkling-2-mini/
- Comparativa de MTPLX: https://mtplx.com/compare/
- Packs alternativos: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed, https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality, https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
