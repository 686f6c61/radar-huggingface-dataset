# Xylolabs/Kolibri-1.1-MLX-4bit

## Resumen

Kolibri-1.1-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Aleph-Alpha/Kolibri-1.1, realizada por Xylolabs para su ejecución en Apple Silicon. Se trata de un modelo de generación de texto de arquitectura MoE (mixture of experts) con soporte nativo para alemán e inglés, publicado bajo licencia Apache 2.0 y distribuido en safetensors con la librería `mlx`.

El problema que resuelve es permitir ejecutar un modelo MoE de gran tamaño (el repositorio ocupa 43,6 GB en 4 bits) en equipos con memoria unificada de Apple, como Mac Studio con 64 GB o más, manteniendo una ventana de contexto de hasta 256K tokens. Su relevancia actual radica en que ofrece una alternativa de inferencia local en hardware de consumo profesional sin GPU dedicada, con métricas de fidelidad frente a los pesos BF16 originales publicadas por el cuantizador.

La ficha se centra en la versión MLX 4-bit; los datos de arquitectura, entrenamiento y capacidades del modelo base no están detallados en la información disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) según etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (según tabla de memoria de la model card) |
| Tipos de cuantizacion | 4-bit (esta versión); existe versión 8-bit de Xylolabs |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0 (con términos de la model card original) |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx-lm (versión recomendada 0.32.2) |
| Tamano del repositorio | 43,6 GB |
| Modelo base | Aleph-Alpha/Kolibri-1.1 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo base Aleph-Alpha/Kolibri-1.1 emplea una arquitectura MoE, según las etiquetas del repositorio y la model card. No se detallan en la información proporcionada el número de parámetros totales, el número de parámetros activos, el número de expertos, la composición del dataset de entrenamiento, el volumen de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO.

La aportación técnica de esta versión concreta es la conversión a MLX y la cuantización a 4 bits realizada por Xylolabs, con métricas de fidelidad frente a los pesos BF16 originales: divergencia KL de 0,049350 en WikiText-2 (top-1 del 91,22 %), 0,041060 en Chat (top-1 del 92,37 %), 0,047258 en Held-out (top-1 del 90,35 %) y 0,036535 en alemán (top-1 del 91,77 %). La model card no menciona innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en alemán e inglés, según el pipeline y los idiomas declarados.
- Razonamiento y generación de código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a alemán e inglés según las etiquetas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ventana de contexto amplia de hasta 256K tokens, según la tabla de memoria de la model card.

## Casos de uso

- Asistente conversacional local en alemán: el modelo puede gestionar diálogos multi-turno en alemán e inglés ejecutándose en un Mac Studio con 64 GB de memoria unificada, gracias a su ventana de 256K tokens y a la cuantización 4-bit que reduce el peso a 43,6 GB.
- Procesamiento de documentos largos en alemán: con 256K tokens de contexto, es adecuado para resumir o analizar contratos, informes o documentación técnica extensa sin fragmentación, siempre que el equipo disponga de memoria suficiente.
- Prototipado en Apple Silicon sin GPU dedicada: permite a desarrolladores probar un modelo MoE de gran tamaño en hardware Mac mediante `mlx-lm`, sin necesidad de infraestructura con GPU NVIDIA.
- Investigación sobre cuantización: las métricas de divergencia KL y top-1 frente a BF16 publicadas por el cuantizador lo convierten en un caso de estudio para evaluar el impacto de la cuantización 4-bit en modelos MoE.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse localmente en el equipo del usuario, evita el envío de datos a servicios en la nube, lo que resulta útil para textos confidenciales en alemán.
- Integración en pipelines de inferencia con `mlx-lm`: su formato MLX y los comandos documentados (`mlx_lm.generate`, `mlx_lm.chat`) facilitan su incorporación en scripts y flujos de trabajo existentes en macOS.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a los pesos BF16 originales, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.), que no están disponibles.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Aleman KL | Aleman top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 43,61 GB | 0,049350 | 91,22 % | 0,041060 | 92,37 % | 0,047258 | 90,35 % | 0,036535 | 91,77 % |
| Xylolabs MLX 8-bit | 79,85 GB | 0,037269 | 92,941 % | 0,030178 | 94,039 % | 0,034909 | 92,490 % | 0,024459 | 93,471 % |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo 4-bit ocupa 43,6 GB; la model card indica que cabe en un Mac Studio M5 Max con 64 GB de memoria unificada, dejando margen para el contexto (hasta 256K tokens).
- GPU recomendadas: no aplica GPU dedicada; el formato MLX está orientado a Apple Silicon. La model card cita Mac Studio M5 Max (64 GB y 128 GB) y Mac Studio M5 Ultra (96, 256 y 512 GB).
- Cabe en GPU de consumo: no disponible para GPUs NVIDIA o AMD; el formato MLX es específico de Apple Silicon.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 recomendada) con los comandos `mlx_lm.generate` y `mlx_lm.chat`, usando `--trust-remote-code`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Contexto | Licencia | Notas |
|---|---|---:|---:|---|---|
| Xylolabs/Kolibri-1.1-MLX-4bit | 4-bit | 43,61 GB | 256K | Apache 2.0 | Objeto de esta ficha; top-1 del 91,22 % en WikiText-2 |
| Xylolabs/Kolibri-1.1-MLX-8bit | 8-bit | 79,85 GB | 256K | Apache 2.0 | Mayor fidelidad (top-1 del 92,941 % en WikiText-2), requiere más memoria |
| Aleph-Alpha/Kolibri-1.1 | BF16 (original) | no disponible | no disponible | Apache 2.0 | Modelo base; referencia de fidelidad para las cuantizaciones |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a alemán e inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible; aplican los riesgos habituales de los modelos de lenguaje generativos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconversión.
- Requisito de memoria elevado: 43,6 GB en 4 bits exige equipos con al menos 64 GB de memoria unificada para usar la ventana completa de 256K tokens.
- Licencia: Apache 2.0, pero sujeta a los términos de la model card original de Aleph-Alpha/Kolibri-1.1; conviene revisar el archivo NOTICE y la licencia del modelo base antes de uso comercial.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No se documentan capacidades de tool calling, agentes ni visión; no asumirlas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Versión 8-bit: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/kolibri-1.1-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Benchmarks completos: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit/blob/main/BENCHMARKS.md
