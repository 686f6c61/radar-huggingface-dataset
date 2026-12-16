# twenim/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es una cuantización de Qwen4-35B-A3B, un modelo MoE multimodal de 35.000 millones de parámetros con 3.000 millones activos por token, empaquetada por el usuario twenim en el formato gizstack para el motor de inferencia GizStack (construido sobre el runtime open source Gizlang). No es un checkpoint estándar de Hugging Face: los pesos están en un formato propietario (`quant_method: gizstack`) que vLLM, Transformers y llama.cpp no pueden cargar directamente.

El paquete se distribuye en dos ramas: `fp4` (34,15 GB, expertos y capas lineales en FP4 E2M1 con escalas de bloque E4M3) y `fp8` (49,79 GB, capas lineales y head en FP8 E4M3), pensadas respectivamente para GPUs de 8-32 GB y de 48-96 GB. Incluye borradores de decodificación especulativa (DFlash 2 y MTP nativo de Qwen4), soporte multimodal de imagen y vídeo, endpoints compatibles con OpenAI, Anthropic y MCP, y un mecanismo de protección contra fugas de caracteres chinos (`--script-guard`) activado por defecto.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B en hardware de consumo (desde un portátil con 8 GB de VRAM hasta una RTX 5090) con velocidades verificadas de 114,5 a 439,1 tokens por segundo en un solo usuario y hasta 9.170 tokens por segundo con 32 peticiones concurrentes en una RTX 5090, según los benchmarks del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) multimodal vision-language; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | Hasta 262K tokens en H100; 77K verificados con NIAH en caché caliente (251 ms); KV configurable en 16, 8, 4, 2 o nv4 bits |
| Tipos de cuantizacion | FP4 (E2M1 + escalas de bloque E4M3, una escala por fila) en rama `fp4`/`main`; FP8 E4M3 en rama `fp8`; ngrams en Q4_0 |
| Idiomas soportados | Inglés, chino, coreano, japonés y multilingüe (según etiquetas de la model card) |
| Licencia | Apache-2.0 (pesos); `@giz/llm` es binario cerrado gratuito bajo GizStack Inference Free License |
| Formato de pesos | Safetensors en formato gizstack propietario (`quant_method: gizstack`); no compatible con GGUF ni safetensors estándar |
| Tamano del repositorio | 71,1 GB |
| Descarga de la rama fp4 | 34,15 GB (31,8 GiB) |
| Descarga de la rama fp8 | 49,79 GB |
| Borradores especulativos | DFlash 2 (396 MB) y MTP nativo de Qwen4 (503 MB) |
| Requisitos minimos | 32 GB+ de RAM del sistema |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Es un modelo multimodal de tipo image-text-to-text con soporte de visión y vídeo, y está diseñado para tool calling y flujos de agentes.

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo: twenim ha convertido los pesos del modelo base Qwen/Qwen4-35B-A3B al formato gizstack en dos precisiones (FP4 y FP8), manteniendo el borrador especulativo DFlash 2, el MTP nativo de Qwen4, el módulo visual (`visual.safetensors`) y una tabla de n-gramas en Q4_0 compartida entre ramas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Las innovaciones técnicas del paquete incluyen decodificación especulativa con dos borradores alternativos (DFlash 2 por defecto y MTP nativo con `--draft mtp`, además de modo autoregresivo puro con `--drafts 0` y drafting por recall de contexto), gestión automática de VRAM/RAM entre 8 GB y 32 GB+ en CUDA, ROCm/HIP, Metal, CPU y multi-GPU, caché de prefijos compartida en RAM y disco, y liberación instantánea de VRAM mediante suspensión y descarga del modelo.

## Capacidades

- Generación de texto multimodal: entradas de imagen y vídeo multifotograma bajo demanda, con pipeline image-text-to-text.
- Razonamiento y modo thinking, con etiquetas think preservadas por el sistema de protección de scripts.
- Tool calling y function calling, con endpoints compatibles con OpenAI y Anthropic (incluido Claude Code) y servidor MCP.
- Soporte de agentes y razonamiento multi-paso a través de las APIs compatibles y el endpoint `/v1/models` con informe de capacidades.
- Capacidades multilingües en inglés, chino, coreano y japonés, con prevención de fugas de caracteres chinos (`--script-guard`) que preserva kanji, hanja entre paréntesis y código.
- Decodificación especulativa integrada (DFlash 2 y MTP nativo) para acelerar la generación sin pérdida de calidad.
- Observabilidad local mediante `/monitor` en localhost, sin telemetría.
- Conversión de finetunes personalizados de Qwen4 en formato HF o GGUF mediante `giz llm convert`.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en un flujo de trabajo con Claude Code o un cliente compatible con OpenAI gracias a sus endpoints Anthropic/OpenAI y su soporte de tool calling, ejecutándose en una RTX 4090 o 5090 sin enviar código a la nube.
- Atención al cliente multimodal: con contexto de hasta 262K tokens en H100 y 77K verificados en caché caliente, puede gestionar conversaciones multi-turno largas con imágenes adjuntas (capturas, documentos) y mantener el historial completo.
- Agentes autónomos con MCP: el soporte nativo de MCP y de razonamiento multi-paso permite conectar el modelo a herramientas locales (sistemas de ficheros, APIs internas) en un entorno sin telemetría.
- Procesamiento de vídeo y documentos visuales: la entrada de vídeo multifotograma y de imágenes bajo demanda lo hace adecuado para análisis de grabaciones de vigilancia, extracción de información de formularios escaneados o revisión de capturas de interfaz.
- Despliegue en portátiles y equipos de gama media: con la rama FP4 y la configuración para 8 GB de VRAM (`--context 8192 --kv 4 --rows 512 --reserve 0`), puede ejecutarse en un portátil con RTX 4060 a 114,5 tokens por segundo, útil para prototipado y demos offline.
- Servicio de inferencia de alta concurrencia: en una RTX 5090 con 64 slots y KV de 8 bits alcanza 9.170 tokens por segundo a 32 peticiones concurrentes, suficiente para un equipo pequeño o un servicio interno.
- Investigación multilingüe en asiático oriental: el soporte de chino, coreano y japonés con protección de scripts evita mezclas de caracteres en salidas, útil para traducción y generación de contenido en esos idiomas.
- Evaluación comparativa de motores: al incluir borradores especulativos y benchmarks públicos en GizBench, sirve como banco de pruebas para comparar GizStack frente a llama.cpp, vLLM, SGLang, MLX y Basalt.

## Benchmarks y rendimiento

Los datos de rendimiento publicados por el autor en GizBench son de velocidad de inferencia, no de calidad de tareas:

| Escenario | Hardware | Rendimiento |
|---|---|---|
| Un solo usuario | RTX 5090 | 439,1 tok/s |
| 32 peticiones concurrentes | RTX 5090 | 9.170 tok/s |
| Portátil 8 GB | RTX 4060 Laptop | 114,5 tok/s |
| NIAH 77K en caché caliente | No especificado | 251 ms |
| Contexto máximo | H100 | 262K tokens |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que la comparativa de velocidad se realizó frente a Basalt, llama.cpp, vLLM, SGLang, Strata y MLX, pero no se incluyen las cifras de esos competidores en la model card.

## Requisitos de hardware

- VRAM estimada: la rama FP4 ocupa 34,15 GB de pesos, por lo que necesita al menos 32 GB de RAM del sistema y se reparte entre VRAM y RAM según la configuración; la rama FP8 ocupa 49,79 GB y está pensada para GPUs de 48-96 GB.
- GPUs recomendadas: RTX 5090 (32 GB) con `--slots 64 --kv 8`; RTX 4090 (24 GB) con `--slots 4 --kv 8`; RTX 4070 Ti SUPER o 5080 (16 GB) con `--slots 32 --kv 4`; RTX 4060 Laptop (8 GB) con `--slots 2 --context 8192 --kv 4 --rows 512 --reserve 0`; RTX PRO 6000, H100, H200 y L40S para la rama FP8; multi-GPU (por ejemplo 2× 16 GB).
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM en la rama FP4 con configuración reducida de contexto y KV.
- Otras plataformas: AMD ROCm/HIP (Strix Halo UMA con `--slots 8 --kv 8`), Apple Silicon Metal (M4 Pro 48 GB con `--slots 4 --kv 8`) y CPU.
- Opciones de despliegue: exclusivamente `giz serve` de GizStack (instalable vía script nativo, PowerShell o `npm install -g @gizai/cli`). No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 114,5 tok/s en RTX 4060 Laptop, 439,1 tok/s en RTX 5090 con un usuario y 9.170 tok/s con 32 peticiones concurrentes; NIAH de 77K resuelto en 251 ms con caché caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 (FP4) | 35B totales / 3B activos | Hasta 262K (H100) | gizstack safetensors | Apache-2.0 (pesos) | Solo GizStack |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Safetensors HF | Apache-2.0 | Transformers, vLLM |
| Qwen4-35B-A3B-Gizlang-NV4 (FP8) | 35B totales / 3B activos | Hasta 262K (H100) | gizstack safetensors | Apache-2.0 (pesos) | Solo GizStack, GPUs 48-96 GB |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de la misma categoría. La comparativa con motores de inferencia (llama.cpp, vLLM, SGLang, MLX, Basalt, Strata) se menciona en GizBench pero sin cifras detalladas en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos no se pueden cargar en vLLM, Transformers ni llama.cpp; el uso queda ligado al motor GizStack y al binario cerrado `@giz/llm`.
- Dependencia de licencia dual: aunque los pesos son Apache-2.0, el binario de inferencia `@giz/llm` es de código cerrado bajo GizStack Inference Free License, lo que puede condicionar el uso comercial en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni tasas de alucinación; como modelo generativo multimodal, es susceptible a errores factuales y a interpretaciones incorrectas de imágenes.
- Sesgos: no hay información sobre sesgos conocidos del modelo base ni de la cuantización.
- Limitaciones de contexto: el contexto máximo de 262K solo se ha verificado en H100; en GPUs de consumo el contexto práctico se reduce (por ejemplo, 8K en un portátil de 8 GB) y depende de la configuración de KV.
- Idiomas: la model card declara inglés, chino, coreano, japonés y multilingüe, pero no se detalla el rendimiento en castellano ni en otras lenguas europeas.
- Cuantización: la rama FP4 introduce pérdida de precisión frente al modelo base; no se han publicado métricas de degradación de calidad.
- Requisitos de memoria: 32 GB+ de RAM del sistema y una descarga de 34,15 GB (FP4) o 49,79 GB (FP8), lo que puede ser prohibitivo en equipos con almacenamiento limitado.
- Fecha de creación: el repositorio figura creado el 7 de diciembre de 2026, dato que conviene verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twenim/Qwen4-35B-A3B-Gizlang-NV4
- Rama FP4: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4/tree/fp4
- Rama FP8: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4/tree/fp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentación de formatos GizStack: https://gizstack.com/docs/platform/llm-formats
- Página de inferencia GizStack: https://gizstack.com/inference
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- GizBench del modelo: https://bench.gizstack.com/models/qwen4-35b-a3b
- Releases de Gizlang: https://github.com/gizai/gizlang/releases/latest
- Paquetes GizStack: https://gizstack.com/packages
- Demo en vídeo: https://youtu.be/SxB13uQ-HUg
