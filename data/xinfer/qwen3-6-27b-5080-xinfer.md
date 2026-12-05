# Xinfer/Qwen3.6-27B-5080-Xinfer

## Resumen

Qwen3.6-27B-5080-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo multimodal Qwen/Qwen3.6-27B, publicado por el autor Xinfer. No se trata de un modelo entrenado desde cero, sino de una conversión optimizada del modelo base de Qwen para ejecutarse íntegramente dentro de una única GPU de consumo de 16 GB, en concreto una NVIDIA RTX 5080 con arquitectura Blackwell (sm_120). El paquete incluye los pesos de texto, visión y decodificación especulativa MTP (multi-token prediction).

La receta de cuantización mixta Q3/Q4/Q5/Q8, denominada `qwen3_6_27b_5080`, reduce el peso total descargable a 14,24 GB (13,26 GiB) repartidos en cuatro shards de menos de 4 GB. El artefacto incorpora metadatos de configuración recomendada, como caché KV en NVFP4 de hasta aproximadamente 100K tokens, decodificación especulativa con MTP de 3 tokens borrador y reutilización de prefijo, lo que permite un contexto operativo de 65.536 tokens con un margen de memoria de 256 MiB.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo denso de 27.000 millones de parámetros con capacidades multimodales en hardware de consumo, algo que tradicionalmente requería GPUs de datacenter. El formato propietario `.xinfer` y el runtime Xinfer, sin embargo, limitan su portabilidad frente a formatos estándar como GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión) con MTP, según el modelo base Qwen3.6-27B; detalles de capas y atención no disponibles |
| Parametros totales | 27.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens recomendados (`--max-context 65536`); caché KV NVFP4 de hasta ~100K tokens |
| Tipos de cuantizacion | Mixta Q3/Q4/Q5/Q8 (receta `qwen3_6_27b_5080`); caché KV en NVFP4; estado lineal en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xinfer` v1 (formato nativo propietario, empaquetado en 4 shards de menos de 4 GB) |

## Arquitectura y entrenamiento

El artefacto deriva del modelo base Qwen/Qwen3.6-27B, un transformer denso de 27.000 millones de parámetros con capacidades multimodales (pipeline image-text-to-text). La conversión no implica reentrenamiento: se trata de un proceso de cuantización y empaquetado realizado con `xinfer-pack.exe`, que genera shards en formato `.xinfer` v1 con splits emparejados para kernels CUDA K128.

La receta de cuantización combina precisiones Q3, Q4, Q5 y Q8 según la sensibilidad de cada capa, e incluye los componentes de texto, visión y MTP. El componente MTP permite decodificación especulativa con 3 tokens borrador (`--spec mtp --draft-tokens 3`), acelerando la generación al proponer varios tokens por paso y validarlos en paralelo. El runtime Xinfer, construido sobre Neroued/ninfer, implementa CUDA Graphs, reutilización de prefijo (`--prefix-reuse`) y alojamiento de embeddings en memoria host fijada (`--embedding-host`, ~797 MiB) para liberar VRAM. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.6-27B.
- Procesamiento multimodal image-text-to-text: acepta imágenes junto con texto mediante el flag `--vision`.
- Decodificación especulativa MTP con 3 tokens borrador para acelerar la inferencia.
- Reutilización de prefijo para conversaciones y prompts con contexto compartido.
- Servidor compatible con la API de OpenAI (`xinfer-serve.exe`), lo que facilita la integración con clientes existentes.
- Soporte de contexto largo de hasta 65.536 tokens recomendados, con caché KV NVFP4.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada (probablemente heredadas del modelo base, pero sin confirmar).

## Casos de uso

- Asistente local multimodal en estación de trabajo: ejecutar un modelo de 27B con entrada de imágenes en una única RTX 5080, útil para análisis de capturas, diagramas o documentos escaneados sin depender de la nube.
- Servidor de inferencia compatible con OpenAI en entorno local: desplegar `xinfer-serve.exe` en el puerto 8080 y conectar herramientas que ya usan la API de OpenAI, aprovechando el contexto de 65K tokens.
- Procesamiento de documentos largos con imágenes intercaladas: la ventana de 65.536 tokens y la caché KV NVFP4 permiten analizar informes extensos con figuras en una sola pasada.
- Desarrollo y pruebas de pipelines multimodales en hardware de consumo: validar flujos image-text-to-text antes de escalar a GPUs de datacenter, con un coste de hardware mucho menor.
- Chat multi-turno con reutilización de prefijo: en asistentes con system prompt largo o contexto compartido, `--prefix-reuse` reduce el coste de prefill en cada turno.
- Generación acelerada por decodificación especulativa: escenarios interactivos donde la latencia importa, usando MTP con 3 tokens borrador para aumentar el throughput de tokens por segundo.
- Despliegue en Windows 11: el runtime está orientado a Windows 11 x64, adecuado para entornos de escritorio y estaciones de trabajo con GPU Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: 16 GB (RTX 5080, arquitectura Blackwell sm_120); el paquete está diseñado para caber con margen de 256 MiB (`--memory-headroom 256MiB`).
- RAM del sistema: 16 GB o más; ~797 MiB de embeddings fijados en host cuando se usa `--embedding-host`.
- Almacenamiento: ~14,3 GB libres para los cuatro shards.
- GPU recomendada: NVIDIA RTX 5080 (16 GB). No se garantiza compatibilidad con otras GPU; el formato está orientado a sm_120.
- GPU de consumo: sí, en RTX 5080. No hay información sobre compatibilidad con RTX 4090, 4080 u otras.
- Sistemas operativos: Windows 11 x64. No se menciona soporte Linux.
- Despliegue: runtime Xinfer (`xinfer.exe`, `xinfer-serve.exe`, `xinfer-swap.exe`) o Xinfer Desktop con instalación en un clic. No compatible con vLLM, llama.cpp, Ollama ni TGI, al usar formato propietario `.xinfer`.
- Latencia y throughput: no disponibles; se menciona aceleración mediante CUDA Graphs y MTP, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.6-27B-5080-Xinfer | 27B (denso) | 65.536 tokens | `.xinfer` v1 | Apache 2.0 | RTX 5080 16 GB |
| Qwen/Qwen3.6-27B (base) | 27B (denso) | No disponible | safetensors (presumible) | Apache 2.0 | GPU de datacenter / alta VRAM |
| Alternativas cuantizadas GGUF de modelos ~27B | ~27B | Variable | GGUF | Según modelo base | CPU + GPU mixto |

No se dispone de datos de rendimiento comparativo ni de otras alternativas verificadas en la información proporcionada. La comparación con el modelo base es directa en parámetros y licencia, pero difiere radicalmente en formato, runtime y hardware objetivo.

## Limitaciones y advertencias

- Formato propietario `.xinfer`: no es portable a runtimes estándar como llama.cpp, vLLM, Ollama o TGI, lo que ata el uso al ecosistema Xinfer.
- Dependencia de hardware específico: orientado a RTX 5080 (Blackwell sm_120); la compatibilidad con otras GPU no está documentada.
- Solo Windows 11 x64: no se menciona soporte para Linux ni macOS.
- La cuantización mixta Q3/Q4/Q5/Q8 puede degradar la calidad respecto al modelo base en tareas sensibles, especialmente en las capas cuantizadas a Q3.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fidelidad tras la cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el artefacto cuantizado; el soporte y mantenimiento dependen de un único publicador.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La model card no documenta el proceso de cuantización capa por capa ni métricas de degradación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xinfer/Qwen3.6-27B-5080-Xinfer
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Proyecto ninfer (base del runtime): https://github.com/Neroued/ninfer
