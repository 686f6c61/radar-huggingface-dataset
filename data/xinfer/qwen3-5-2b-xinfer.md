# Xinfer/Qwen3.5-2B-Xinfer

## Resumen

Qwen3.5-2B-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo multimodal Qwen/Qwen3.5-2B, publicado por Xinfer. No se trata de un modelo entrenado desde cero, sino de una conversión optimizada del modelo base de Qwen para su ejecución en GPUs de consumo con 8 GB de VRAM, concretamente sobre arquitecturas NVIDIA Blackwell (sm_120). El paquete incluye los pesos de texto, visión y decodificación especulativa MTP (multi-token prediction) en un único fichero de 2,47 GB.

El problema que resuelve es el de permitir ejecutar un modelo multimodal de 2B parámetros con contexto largo (hasta 32.768 tokens) en tarjetas gráficas de gama media-consumo como la RTX 5060, 5060 Ti, 5070 Laptop o 5080. Para ello emplea una receta mixta de cuantización Q4/Q5/Q8 y una caché KV en NVFP4, lo que reduce el uso de VRAM a unos 2,16 GiB con visión activada.

Su relevancia radica en la combinación de tres factores: cuantización agresiva con preservación de calidad, decodificación especulativa MTP integrada (que alcanza 622–652 tok/s de decodificación) y un servidor compatible con la API de OpenAI. Está pensado para desarrolladores que quieran desplegar un modelo image-text-to-text local en hardware modesto sin renunciar a contexto largo ni a tooling de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con cabezal MTP para decodificación especulativa; derivado de Qwen3.5-2B |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 32.768 tokens (`--max-context 32768` recomendado) |
| Tipos de cuantizacion | Receta mixta Q4/Q5/Q8 (`qwen3_5_2b_8gb`); caché KV en NVFP4; estado lineal en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (artefacto empaquetado, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.5-2B, un transformer multimodal de 2B parámetros que procesa entradas image-text-to-text. Xinfer no aporta entrenamiento nuevo: su trabajo consiste en la conversión y empaquetado del modelo base mediante la receta `qwen3_5_2b_8gb`, que aplica cuantización mixta Q4/Q5/Q8 a los pesos y preserva los componentes de texto, visión y MTP en un único artefacto `.xinfer` v1. El estado lineal se mantiene en bf16 y la caché KV se cuantiza a NVFP4, lo que permite sostener hasta 737K–987K tokens de caché KV en el presupuesto de 7 GiB.

La innovación técnica destacable es la integración de decodificación especulativa MTP con 3 tokens de borrador (`--spec mtp --draft-tokens 3`), que acelera la generación hasta 622–652 tok/s en una RTX 5080 bajo un presupuesto de 7.168 MiB. El runtime Xinfer, construido sobre Neroued/ninfer, emplea CUDA Graphs y soporta reutilización de prefijo (`--prefix-reuse`), lo que reduce la latencia en conversaciones multi-turno. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-2B.
- Procesamiento multimodal image-text-to-text: acepta imágenes junto con texto mediante el flag `--vision`.
- Decodificación especulativa MTP con 3 tokens de borrador, que acelera la inferencia.
- Servidor compatible con la API de OpenAI (`xinfer-serve.exe`), lo que facilita la integración con clientes existentes.
- Reutilización de prefijo (`--prefix-reuse`) para conversaciones multi-turno y prompts repetidos.
- Contexto largo de hasta 32.768 tokens con caché KV en NVFP4.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estación de trabajo: un desarrollador con una RTX 5060 Ti puede ejecutar el modelo con `--vision` para describir capturas de pantalla, diagramas o imágenes técnicas sin enviar datos a la nube, gracias a los 2,16 GiB de VRAM que ocupa con visión activada.
- Servidor de inferencia compatible con OpenAI para prototipos: `xinfer-serve.exe` expone un endpoint en `127.0.0.1:8080` que cualquier cliente compatible con la API de OpenAI puede consumir, lo que permite integrar el modelo en aplicaciones existentes sin reescribir el código de cliente.
- Procesamiento de documentos con contexto largo: con 32.768 tokens de contexto y reutilización de prefijo, el modelo puede analizar contratos, informes o transcripciones extensas manteniendo el contexto entre turnos.
- Chat multi-turno con latencia baja: la decodificación especulativa MTP (622–652 tok/s) y la caché KV en NVFP4 hacen viable un asistente conversacional fluido en hardware de consumo.
- Análisis de imágenes en pipelines de automatización: integrado en scripts de PowerShell o en un servicio local, el modelo puede clasificar o describir imágenes entrantes en flujos de trabajo internos.
- Evaluación y experimentación con cuantización mixta: investigadores que quieran medir el impacto de la receta Q4/Q5/Q8 y de la caché NVFP4 frente al modelo base sin cuantizar pueden usar este artefacto como referencia reproducible en Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de inferencia medidas en una RTX 5080:

| Metrica | Valor |
|---|---|
| Presupuesto de VRAM forzado | 7.168 MiB (7,00 GiB) |
| Pesos en GPU (texto + MTP) | 1,96 GiB |
| Pesos en GPU (con visión) | 2,16 GiB |
| Tokens de caché KV NVFP4 | ~737K–987K |
| Velocidad de decodificación | 622–652 tok/s |
| Tamano de descarga (fichero único) | 2,30 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,16 GiB con visión y MTP activados; el runtime se validó bajo un presupuesto forzado de 7.168 MiB en una tarjeta de 8 GB.
- GPU recomendadas: NVIDIA Blackwell sm_120, es decir, RTX 5060, RTX 5060 Ti, RTX 5070 Laptop o RTX 5080. No se garantiza compatibilidad con arquitecturas anteriores (Ampere, Ada) según la información disponible.
- ¿Cabe en GPU de consumo? Sí, en las Blackwell de 8 GB o más listadas.
- RAM del sistema: 8 GB o más.
- Almacenamiento: ~2,5 GB libres.
- Sistema operativo y runtime: Windows 11 x64 con Xinfer (`xinfer.exe`, `xinfer-serve.exe` o `xinfer-swap.exe`). No se menciona soporte para Linux.
- Opciones de despliegue: runtime propietario Xinfer; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 622–652 tok/s de decodificación en RTX 5080 con MTP=3 y CUDA Graphs.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen3.5-2B ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A continuación se comparan únicamente los aspectos estructurales conocidos:

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.5-2B-Xinfer | 2B | 32.768 | `.xinfer` v1 | Apache-2.0 | Xinfer (Windows, Blackwell) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | safetensors (presumible) | Apache-2.0 | ecosistema estándar (transformers, etc.) |
| Alternativas de 2B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia de hardware: requiere GPU NVIDIA Blackwell (sm_120) y Windows 11 x64; no se documenta soporte para Linux ni para arquitecturas anteriores.
- Runtime propietario: el formato `.xinfer` v1 y el ejecutable Xinfer no son estándar; la portabilidad a otros motores de inferencia no está garantizada.
- La cuantización mixta Q4/Q5/Q8 puede degradar la calidad respecto al modelo base sin cuantizar; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos de 2B parámetros, especialmente en tareas de razonamiento complejo o matemáticas.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe adecuado.
- Soporte de tool calling, agentes y modo thinking no confirmado en la información disponible.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.5-2B y del runtime Xinfer para uso comercial en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xinfer/Qwen3.5-2B-Xinfer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del runtime Xinfer: https://github.com/Judge-M/Xinfer
- Runtime base ninfer: https://github.com/Neroued/ninfer
