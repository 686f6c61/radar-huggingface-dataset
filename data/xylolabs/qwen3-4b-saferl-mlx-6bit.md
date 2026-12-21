# Xylolabs/Qwen3-4B-SafeRL-MLX-6bit

## Resumen

Qwen3-4B-SafeRL-MLX-6bit es una cuantizacion en 6 bits en formato MLX del modelo Qwen3-4B-SafeRL, una variante alineada en seguridad del Qwen3-4B de Alibaba Qwen. La conversion y cuantizacion la realiza Xylolabs mediante OBS/GPTQ sobre los pesos en BF16 del modelo base, y el resultado se distribuye como safetensors compatible con la libreria `mlx` de Apple para ejecucion en hardware Apple Silicon.

El modelo base aplica aprendizaje por refuerzo con una recompensa hibrida que combina maximizacion de seguridad (detector Qwen3Guard-Gen-4B), maximizacion de utilidad (WorldPM-Helpsteer2) y minimizacion de rechazos innecesarios. El objetivo es reducir respuestas daninas sin caer en rechazos sistematicos. La cuantizacion a 6 bits reduce el peso del repositorio a 3,366 GB manteniendo una divergencia KL media de 0,0044 frente a la referencia BF16 en los tres conjuntos evaluados (WikiText-2, chat y prosa reservada), con una tasa de acuerdo top-1 superior al 96,9 %.

Es relevante para desarrolladores que quieran ejecutar un modelo de 4.000 millones de parametros alineado en seguridad en portatiles Mac con memoria unificada limitada, con una perdida de precision muy contenida respecto a la version BF16 y con soporte de los modos de razonamiento hibrido (pensamiento y no pensamiento) del Qwen3 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), con modos de pensamiento y no pensamiento |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base es Qwen3-4B; el recuento del repo esta sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6 bits (afin, group_size=64) en proyecciones de atencion y MLP; 8 bits (afin, group_size=64) en `embed_tokens`/`lm_head`; BF16 en pesos RMSNorm |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), tamano del repo 3,4 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-4B, un transformer decoder-only de la familia Qwen3 con modos de razonamiento hibrido: el modelo puede operar en modo "pensamiento" (generando etiquetas think antes de la respuesta) o en modo directo sin traza de razonamiento. El modelo base Qwen3-4B-SafeRL se obtuvo mediante aprendizaje por refuerzo con una funcion de recompensa hibrida de tres objetivos: penalizacion de contenido inseguro detectado por Qwen3Guard-Gen-4B, recompensa de utilidad evaluada por WorldPM-Helpsteer2 y penalizacion moderada de rechazos innecesarios detectados tambien por Qwen3Guard-Gen-4B.

La capa de cuantizacion anadida por Xylolabs aplica OBS/GPTQ en 6 bits con group_size=64 a las proyecciones `q,k,v,o` de atencion y `gate,up,down` del MLP, mantiene `embed_tokens` y `lm_head` (con pesos atados) en 8 bits con group_size=64, y conserva los pesos de normalizacion RMSNorm en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto conversacional y de proposito general en modo directo y en modo pensamiento.
- Razonamiento multi-paso con traza explicita cuando se activa el modo pensamiento.
- Generacion de codigo y resolucion de problemas matematicos (evaluados en LCB-v6 y AIME25 en la model card del modelo base).
- Alineacion de seguridad reforzada frente a prompts daninos o adversariales, con tasa de seguridad del 98,1 % en WildGuard en modo no pensamiento.
- Reduccion de rechazos innecesarios (tasa de rechazo del 5,3 % en WildGuard en modo no pensamiento, frente al 12,9 % del Qwen3-4B sin alinear).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Asistentes conversacionales en aplicaciones Mac: el modelo se ejecuta con `mlx_lm.generate` o `mlx-lm` y ocupa 3,366 GB en disco, lo que permite integrarlo en aplicaciones de escritorio para macOS con memoria unificada de 8 GB o superior.
- Moderacion y filtrado previo de prompts: la alineacion de seguridad del modelo base (98,1 % de tasa de seguridad en WildGuard) lo hace adecuado como primera capa de defensa en pipelines de atencion al cliente, aunque conviene combinarlo con un clasificador dedicado.
- Generacion de codigo en herramientas de desarrollo locales: el modelo mantiene un 27,7 % de Pass@1 en LCB-v6 en modo no pensamiento (frente al 26,4 % del Qwen3-4B base), por lo que puede usarse como asistente de autocompletado en editores sobre Apple Silicon.
- Prototipado de agentes de razonamiento en local: el modo pensamiento permite obtener trazas de razonamiento para depurar cadenas multi-paso sin enviar datos a la nube, con un Pass@1 de 63,5 % en AIME25 y 47,5 % en LCB-v6.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas KL y de acuerdo top-1 frente a BF16 en tres conjuntos, lo que lo convierte en una referencia practica para estudiar el impacto de cuantizaciones de 4, 6 y 8 bits.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local mediante MLX, los datos de usuario no salen del dispositivo, algo relevante en aplicaciones sanitarias o legales en las que no se permite enviar prompts a APIs externas.
- Investigacion sobre alineacion de seguridad: el modelo permite comparar el comportamiento del Qwen3-4B original frente al SafeRL en tareas de rechazo, utilidad y seguridad con las mismas condiciones de inferencia.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por Xylolabs frente a la referencia PyTorch BF16 (evaluacion en fp16, decodificacion greedy en `mlx-lm`):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Prosa reservada KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,366 | 0,004809 | 96,97 % | 0,004280 | 97,65 % | 0,004101 | 97,15 % | 7/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002046 | 97,74 % | 0,001606 | 98,28 % | 0,002007 | 97,58 % | no disponible |
| Xylolabs MLX 4-bit | 2,318 | 0,064354 | 88,68 % | 0,061976 | 90,41 % | 0,066913 | 88,16 % | 6/7 |

Benchmarks del modelo base Qwen3-4B-SafeRL publicados en la model card (comparados con Qwen3-4B sin alinear):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| No-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| No-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

## Requisitos de hardware

- Disco: 3,4 GB para los pesos en 6 bits; el modelo cabe holgadamente en cualquier SSD moderno.
- Memoria unificada en Apple Silicon: el modelo requiere aproximadamente 3,4 GB para los pesos mas el espacio de trabajo KV cache; con 8 GB de memoria unificada deberia poder ejecutarse, y con 16 GB o mas hay margen amplio para contextos largos.
- GPUs recomendadas: hardware Apple Silicon (series M1, M2, M3 y M4). El formato MLX no esta pensado para GPUs NVIDIA o AMD; en esas plataformas habria que usar la version en safetensors estandar del modelo base con vLLM, TGI o llama.cpp.
- Compatibilidad con GPU de consumo: si, en cualquier Mac con chip Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (libreria MLX de Apple), `mlx_lm.generate` para CLI y la API de Python de `mlx-lm` para integracion en aplicaciones. No es compatible directamente con vLLM, llama.cpp u Ollama en su formato MLX actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-6bit | 4B (modelo base) | No disponible | 6 bits MLX | Apache 2.0 | Apple Silicon (MLX) | Version cuantizada del SafeRL, 3,366 GB |
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4B (modelo base) | No disponible | 8 bits MLX | Apache 2.0 | Apple Silicon (MLX) | Mayor fidelidad (KL 0,002), 4,274 GB |
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4B (modelo base) | No disponible | 4 bits MLX | Apache 2.0 | Apple Silicon (MLX) | Menor tamano (2,318 GB), KL de 0,064 |
| Qwen/Qwen3-4B-SafeRL | 4B | No disponible | BF16 | Apache 2.0 | Multiplataforma (transformers) | Modelo base sin cuantizar |
| Qwen/Qwen3-4B | 4B | No disponible | BF16 | Apache 2.0 | Multiplataforma | Version sin alineacion de seguridad |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una divergencia KL media de aproximadamente 0,0044 frente a BF16; aunque es baja, no es identica a la referencia y puede afectar a tareas sensibles a la precision.
- El modelo esta disenado para ejecutarse exclusivamente con la libreria MLX; no es directamente portable a vLLM, llama.cpp, Ollama ni a GPUs NVIDIA sin reconvertir los pesos.
- La alineacion de seguridad del modelo base puede producir rechazos en prompts legitimos que rocen temas sensibles; aunque la tasa de rechazo se ha reducido al 5,3 % en WildGuard, persiste el riesgo de falsos positivos.
- Riesgo de alucinacion inherente a los modelos de 4.000 millones de parametros, especialmente en tareas de conocimiento factual y contextos largos.
- No se dispone de informacion sobre los idiomas soportados; el modelo base Qwen3 es predominantemente multilingue, pero no hay datos especificos verificados para esta variante.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del Qwen3-4B base y del proceso de alineacion SafeRL.
- El recuento de parametros del repositorio esta marcado como no verificado en la informacion proporcionada.
- No se han publicado datos de latencia ni throughput para esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Modelo base Qwen3-4B-SafeRL: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Modelo Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Paper referenciado (arxiv:2510.14276): https://arxiv.org/abs/2510.14276
