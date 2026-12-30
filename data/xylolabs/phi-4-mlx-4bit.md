# Xylolabs/phi-4-MLX-4bit

## Resumen

`phi-4-MLX-4bit` es la cuantización a 4 bits en formato MLX del modelo `microsoft/phi-4`, publicada por Xylolabs para su ejecución en Apple Silicon (macOS) mediante la librería `mlx` y `mlx-lm`. El modelo base es un transformer denso de 14.700 millones de parámetros desarrollado por Microsoft Research, y esta variante aplica una cuantización mixta affine 4/6/8 bits con algoritmos de optimización estilo OBS (Optimal Brain Surgeon) y grupos de 64, orientada a reducir el tamaño de pesos de ~29 GB (BF16) a 8,57 GB manteniendo alta fidelidad frente a la referencia.

Su principal aplicación es el despliegue local en equipos Mac con memoria unificada reducida: según la tabla del autor, la cuantización cabe en un MacBook Air o Mac mini de 16 GB con contexto de 8K, y en configuraciones de 24 GB o más con contexto completo de 32K. La relevancia actual reside en que permite ejecutar un modelo de razonamiento y generación de código de tamaño medio-alto íntegramente en hardware de consumo Apple, sin GPU dedicada ni servicios en la nube.

El modelo mantiene la licencia MIT del base y se complementa con una versión de 8 bits (`Xylolabs/phi-4-MLX-8bit`) para escenarios donde se dispone de más memoria y se requiere máxima fidelidad (KL media de 0,00068 frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia phi-3/phi-4 según tag `phi3`), cuantizado en MLX |
| Parametros totales | 14.700 millones (heredados de `microsoft/phi-4`; dato no verificado en el repo cuantizado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K (limitado a 8K en configuraciones de 16 GB de memoria unificada según el autor) |
| Tipos de cuantizacion | 4-bit, 6-bit y 8-bit mixto, affine, grupo de 64; normas/scales/biases en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), cuantización con `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base `microsoft/phi-4` es un transformer de tipo decoder-only desarrollado por Microsoft Research, con arquitectura derivada de la familia Phi-3 (el tag del repo indica `phi3`, pero el checkpoint es `phi-4`). No se trata de un modelo MoE: es denso y activa todos sus parámetros en cada token.

La variante publicada por Xylolabs es una cuantización post-entrenamiento en formato MLX, específica para Apple Silicon. Aplica cuantización affine mixta con precisión variable según la sensibilidad de cada capa (4-bit, 6-bit y 8-bit) y optimización tipo OBS con grupo de 64, manteniendo las normas, escalas y biases en BF16. El autor reporta dos métricas de fidelidad frente a la referencia BF16:

- En WikiText-2: KL media de 0,02209 y coincidencia top-1 del 92,37%.
- En prose retenida: KL media de 0,01110 y coincidencia top-1 del 95,12%.

El tamaño del repo es de 8,6 GB, y el peso en memoria reportado es de 8,57 GB. No se detallan datos de entrenamiento del modelo base ni del proceso de cuantización más allá de lo indicado; la model card no menciona datasets, número de tokens ni técnicas de RLHF/DPO.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`, tag `conversational`).
- Razonamiento de paso múltiple y matemáticas, heredados del modelo base `microsoft/phi-4`.
- Generación de código y soporte de razonamiento técnico, característicos de la familia Phi-4.
- Ejecución nativa en Apple Silicon mediante MLX, con integración directa en `mlx-lm`.
- Compatible con instrucciones para agentes de codificación, según el "Quickstart with agents" de la model card.
- Capacidades multilingües: no documentadas en la información disponible (el campo "Idiomas soportados" aparece como no disponible).
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo thinking en esta variante cuantizada.

## Casos de uso

- Despliegue local en MacBook Air o Mac mini de 16 GB: el modelo cabe con contexto de 8K, permite chats y generación de texto sin conexión en hardware de consumo Apple.
- Asistentes de programación locales: el tag `conversational` y la procedencia Phi-4 lo hacen apto para autocompletado y explicación de código dentro de editores en macOS, usando `mlx-lm` para la inferencia y la totalidad de la ventana de contexto según memoria.
- Prototipado de pipelines de texto con Apple Silicon: al integrarse en `mlx-lm`, se puede usar en scripts de Python para resumir, clasificar o redactar contenido, con un coste de memoria de 8,57 GB y sin dependencias de GPU dedicadas.
- Razonamiento matemático en notebooks MacBook Pro de 24 GB o más: con contexto completo de 32K, permite resolver problemas de varios pasos y mantener conversaciones largas manteniendo una fidelidad top-1 superior al 92% frente a BF16.
- Evaluación y comparación de cuantizaciones: la model card proporciona métricas de KL y top-1 frente a BF16, lo que permite a investigadores reproducir comparativas entre 4 bits y 8 bits para justificar elecciones de despliegue en producción local.
- Agentes de codificación locales: la model card incluye instrucciones para que un agente ejecute el modelo en `mlx-lm`, lo que facilita integrarlo en flujos de generación asistida en máquinas Apple sin acceso a la nube.
- Generación de contenido en entornos con requisitos de privacidad: al ser ejecutable localmente y con licencia MIT, es adecuado para procesar documentación sensible en equipos Mac sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización frente al modelo BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,57 GB | 0,02209 | 92,37% | 0,01110 | 95,12% |
| Xylolabs MLX 8-bit | 15,58 GB | 0,00068 | 97,91% | 0,00049 | 98,37% |

## Requisitos de hardware

- Memoria unificada mínima estimada para inferencia: 8,57 GB de pesos, por lo que un Mac con 16 GB puede cargar el modelo con contexto de 8K según la tabla del autor.
- Hardware compatible: exclusivamente Apple Silicon (la librería `mlx` está diseñada para chips Apple M). No se documenta soporte para GPUs NVIDIA, AMD ni CUDA.
- Configuraciones recomendadas por el autor:
  - MacBook Air / Mac mini con 16 GB: contexto de 8K.
  - MacBook Pro / Mac mini con 24, 36, 48 o 64 GB: contexto de 32K.
  - Mac Studio con 64, 128 o 256 GB: contexto de 32K.
- Opciones de despliegue: `mlx-lm` (instalación con `pip install -U mlx-lm` y ejecución con `mlx_lm.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Plataforma / formato | Rendimiento reportado |
|---|---|---|---|---|---|---|
| `Xylolabs/phi-4-MLX-4bit` | 14.700 M (base) | 8K–32K según memoria | 8,57 GB | MIT | Apple Silicon / MLX safetensors | KL WikiText-2 0,02209; top-1 92,37% |
| `Xylolabs/phi-4-MLX-8bit` | 14.700 M (base) | 32K | 15,58 GB | MIT | Apple Silicon / MLX safetensors | KL WikiText-2 0,00068; top-1 97,91% |
| `microsoft/phi-4` (BF16) | 14.700 M | 16K (referencia) | ~29 GB aprox. | MIT | Multiplataforma / safetensors | Referencia de fidelidad (KL = 0) |
| Otras cuantizaciones 4-bit (GGUF) de phi-4 | 14.700 M | según implementación | no disponible en la información | MIT | CPU/GPU con llama.cpp | no disponible |

No se dispone de datos comparativos publicados frente a otras cuantizaciones de terceros (por ejemplo, variantes GGUF o GPTQ) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de fidelidad medible: reducción de la coincidencia top-1 al 92,37% en WikiText-2 frente a la referencia BF16, lo que puede degradar tareas sensibles a la precisión (matemáticas complejas, generación de código largo).
- El modelo solo es ejecutable en Apple Silicon mediante MLX; no es portable directamente a entornos CUDA ni a frameworks como vLLM o TGI sin reconversión.
- Con 16 GB de memoria unificada, el contexto útil queda limitado a 8K según el autor, lo que restringe casos de uso con documentos largos.
- No se documentan los idiomas soportados; la variante cuantizada no reporta evaluación multilingüe, por lo que no hay garantías de calidad fuera del inglés.
- Riesgo de alucinación inherente al modelo base: la model card no incluye advertencias específicas, pero al no haber benchmarks de evaluación deqa/veracidad publicados, debe validarse en aplicaciones críticas.
- La licencia MIT permite uso comercial siempre que se conserve el aviso de copyright correspondiente; no obstante, el modelo base `microsoft/phi-4` debe verificarse para confirmar que no existen restricciones adicionales de Microsoft (no documentadas en esta model card).
- Los parámetros totales figuran como "no verificado" en el repo cuantizado; se infiere el tamaño de 14.700 M a partir del modelo base `microsoft/phi-4`, no de los pesos del repo.
- El número de descargas (354) y la ausencia de likes indican un uso muy limitado y poca validación comunitaria de la variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Versión 8-bit del mismo autor: https://huggingface.co/Xylolabs/phi-4-MLX-8bit
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mlx-4bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio asociado del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
