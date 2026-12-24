# Xylolabs/Qwen3-8B-tt-model

## Resumen

Qwen3-8B-tt-model es un paquete de despliegue preparado por Xylolabs para ejecutar Qwen/Qwen3-8B sobre un único chip Tenstorrent Blackhole. El repositorio no es un nuevo modelo entrenado, sino un bundle (modelo más launcher) que incluye los pesos en formato BFP8 empaquetado y la configuración necesaria para servirlos como API compatible con OpenAI. Su base es Qwen3-8B, un transformer denso de 8.000 millones de parámetros desarrollado por Qwen (Alibaba), con licencia Apache-2.0.

La relevancia radica en que permite inferencia de un LLM de 8B en aceleradores Tenstorrent (Blackhole, con memoria on-chip Tensix) sin depender de GPU NVIDIA, usando el gestor `tt-model` de Tenstorrent y los kernels de Xylolabs (`tensix-runner` y `tensix-kernels`). El bundle fija las versiones TT-NN 0.83.0 y SFPI 7.96.0 en su `install.sh` para reproducibilidad en x86-64 Linux.

El modelo está distribuido en Hugging Face con 0 descargas y 0 likes en el momento de la consulta, y fue creado el 20 de diciembre de 2026. Es un proyecto comunitario independiente, no afiliado oficialmente a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con cuantización BFP8 empaquetada |
| Parametros totales | 8.000 millones (heredados de Qwen/Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen/Qwen3-8B; consultar model card del modelo base) |
| Tipos de cuantizacion | BFP8 empaquetada (bfp8-packed); no se listan otras cuantizaciones en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | BFP8 empaquetado para Tenstorrent Blackhole; no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de 8.000 millones de parámetros. Este repositorio no documenta detalles adicionales de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO; esa información corresponde a la model card de Qwen/Qwen3-8B, que no se incluye en los datos proporcionados.

La capa específica que añade Xylolabs es de naturaleza de despliegue: los pesos se empaquetan en BFP8 (block floating point de 8 bits) y se acompañan de un launcher que se ejecuta sobre `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`. El servidor expone el modelo mediante API compatible con OpenAI (`/v1/models`) en el puerto 20000 por defecto. La configuración por defecto atiende una generación a la vez (single-stream), lo que debe tenerse en cuenta en planificaciones de concurrencia.

## Capacidades

- Generación de texto en modo chat mediante API OpenAI-compatible.
- Ejecución completa en un único chip Tenstorrent Blackhole, sin GPU dedicada.
- Gestión reproducible de pesos mediante `tt-model pull`/`tt-model serve`, con caché y catálogo del gestor de Tenstorrent.
- Soporte de la comprobación integrada `tt-model check` con y sin herramientas (`--no-tools`), lo que indica que el servidor contempla una ruta de tool calling aunque no se detallan los esquemas.
- Multilingüismo: no disponible (no se declara en la información proporcionada; depende del modelo base Qwen3-8B).
- Modo thinking y razonamiento extendido: no documentado en este repositorio; heredado del modelo base si este lo soporta.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent: equipos que dispongan de un chip Blackhole (P150, QuietBox2) pueden servir un LLM de 8B con `tt-model serve` sin depender de CUDA, útil en entornos con requisitos de soberanía o suministro que descarten GPUs NVIDIA.
- Pruebas de integración con SDK OpenAI: al exponer `/v1/models` y el endpoint de chat, cualquier cliente compatible (por ejemplo, librerías OpenAI, LangChain) puede apuntar a `http://localhost:20000` para validar flujos de aplicaciones sin modificar código.
- Sustitución de backend en pipelines existentes: los firmwares o servicios que ya consumen una API de chat compatible pueden conmutar el backend a este servidor en la misma red, permitiendo comparar latencias frente a soluciones GPU.
- Evaluación de cuantización BFP8: investigadores que midan degradación de calidad frente a los pesos originales de Qwen3-8B en FP16/BF16 pueden usar la comprobación `tt-model check` con prompts conocidos (por ejemplo, aritmética como "What is 17 * 24?") para contrastar salida y coherencia.
- Despliegue edge o en rack de baja potencia: un único chip Blackhole reduce el consumo y el espacio frente a una configuración de GPU equivalente para tareas de asistencia textual o generación de código en entornos de desarrollo.
- Plataforma base para derivados: el bundle fija versiones de TT-NN, SFPI y de los kernels, lo que facilita construir imágenes reproducibles para despliegues internos y auditorías de cadena de suministro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo referencia una comprobación cualitativa (`tt-model check --no-tools "What is 17 * 24?"`), sin valores numéricos de precisión, latencia ni throughput.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole (tags `blackhole`, `p150`, `quietbox2`).
- CPU y sistema: x86-64 Linux; el `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- VRAM: no disponible; no se especifican requisitos de memoria (la memoria del modelo reside en el chip Blackhole).
- GPU recomendadas: no aplica; el proyecto está dirigido a Tenstorrent, no a GPU NVIDIA o AMD.
- Consumidor: no cabe en GPU de consumidor estándar porque no se ejecuta sobre GPU; requiere hardware Tenstorrent específico.
- Despliegue: `tt-model pull` y `tt-model serve` (puerto 20000 por defecto). No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Concurrencia y latencia: la configuración por defecto procesa una generación a la vez; latencia y throughput no están cuantificados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-tt-model | 8B (base Qwen3-8B) | no disponible | Tenstorrent Blackhole (BFP8) | Apache-2.0 | Hugging Face (bundle) |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | GPU (FP16/BF16) y otras cuantizaciones | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-8B-Tenstorrent-Tensix | 8B (base Qwen3-8B) | no disponible | Tenstorrent Tensix (pesos bfp8-packed) | Apache-2.0 | Hugging Face |
| Modelos GGUF de Qwen3-8B | 8B | no disponible | CPU/GPU (llama.cpp) | según repositorio derivado | Hugging Face / Ollama |

No se dispone de datos de rendimiento comparado en la información proporcionada; la diferencia observable es operativa (hardware destino y formato de pesos), no de benchmarks.

## Limitaciones y advertencias

- No es un modelo entrenado nuevo: cualquier sesgo o alucinación propia de Qwen3-8B se hereda sin corrección; no se documentan ajustes de alineación adicionales en este repositorio.
- Riesgo de alucinación estándar de modelos de 8B sin búsqueda web ni verificación externa; no hay evidencia en la información de mecanismos de grounding.
- Compatibilidad restringida: solo funciona en x86-64 Linux con un chip Tenstorrent Blackhole y con las versiones fijadas de TT-NN 0.83.0 y SFPI 7.96.0; actualizar el stack puede romper la ejecución.
- Concurrencia limitada: la configuración por defecto atiende una generación a la vez; en producción puede ser necesario batching o despliegue multi-chip, no documentado.
- Idiomas soportados no declarados en este repositorio: conviene verificar la cobertura real desde la model card de Qwen3-8B antes de usarlo en productos multilingües.
- Licencia: Apache-2.0 en código del bundle y pesos, por lo que permite uso comercial, pero los términos de marcas y de componentes de Tenstorrent (Tensix, Blackhole, Wormhole) aplican por separado.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; creación reciente (20 de diciembre de 2026) y madurez desconocida, por lo que conviene validar antes de producción.
- Proyecto comunitario independiente: no está afiliado ni respaldado oficialmente por Tenstorrent Inc., según declara el propio README.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Pesos bfp8-packed de referencia: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/tree/4eca84ad295dd9110861d335910935da0b76580b/bfp8-packed
- Gestor `tt-model`: https://github.com/tenstorrent/tt-model-manager
- Runner de kernels: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de herramientas (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
