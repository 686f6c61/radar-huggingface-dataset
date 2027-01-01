# trymirai/Muse-Glimmer-1.5-30B-XS-vllm

## Resumen
Muse-Glimmer-1.5-30B-XS-vllm es una cuantizacion XS del modelo de texto Muse-Glimmer-1.5-30B, publicada por trymirai y empaquetada especificamente para servir con vLLM en GPU NVIDIA. Se distribuye como pesos ya empaquetados (packed) que permanecen en ese formato en memoria de GPU, incluidos el modulo de embeddings y la cabeza de salida, junto con un plugin propietario (mirai_trellis) que compila sus kernels al arrancar el servidor. El autor ha ajustado las escalas y normas del modelo cuantizado y ha eliminado el codificador visual del modelo original.

El modelo resuelve el problema de desplegar un LM de la categorada de 30B (2.243.914.896 parametros registrados en los metadatos del Hub) con un consumo de memoria muy reducido: los pesos ocupan 6,5 GB en disco y 6,4 GiB en GPU, lo que permite ventanas de contexto de hasta 262.144 tokens y atender hasta 16 secuencias concurrentes con un solo dispositivo. Es relevante ahora porque el repositorio se publico el 29 de diciembre de 2026 y combina cuantizacion agresiva con integracion nativa en vLLM 0.34.0, incluyendo soporte de razonamiento, tool calling y decodificacion especulativa mediante un modelo auxiliar.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; muchos datos tecnicos (idiomas, datos de entrenamiento, benchmarks publicos) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (solo se indica que es un modelo de texto con encoder de vision omitido) |
| Parametros totales | 2.243.914.896 (pesos registrados en los metadatos del Hub para esta cuantizacion); el modelo base se denomina 30B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun el comando de servicio recomendado con `--max-model-len 262144`) |
| Tipos de cuantizacion | XS, cuantizacion propia de Mirai con pesos empaquetados (packed) y escalas/normas ajustadas; sin detalle del esquema numerico |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con la politica de uso original del modelo base |
| Formato de pesos | safetensors empaquetados + plugin `mirai_trellis-0.2.0` para vLLM |

## Arquitectura y entrenamiento
El modelo base es Muse-Glimmer-1.5-30B de meta-models, del que esta ficha es una version cuantizada (`base_model_relation: quantized`). La model card de la cuantizacion no describe la arquitectura del base (no indica si es un transformer denso, MoE o hibrido), ni el numero de tokens de entrenamiento ni la composicion del dataset. Un dato indirecto relevante es la existencia de un modelo auxiliar, Muse-Glimmer-1.5-30B-assistant, que actua como draft model para decodificacion especulativa, lo que indica que el base soporta ese esquema de aceleracion.

La innovacion tecnica de esta publicacion es la cuantizacion XS: los pesos se almacenan empaquetados en el repositorio (66,1 GB de tamano total del repo, frente a 6,5 GB de pesos declarados) y se mantienen empaquetados en memoria de GPU, incluidas las matrices de embedding y la cabeza de salida. El plugin `mirai_trellis` compila sus propios kernels al iniciar el servidor vLLM, sin necesidad del CUDA toolkit para la instalacion, y el autor indica que tambien compilan para A100, H100, H200, RTX 30, 40 y 50, L40 y RTX PRO 6000, aunque solo se han ejecutado en una B200. No se describe si hubo RLHF o DPO; la model card menciona el ajuste de escalas y normas durante la cuantizacion, y la eliminacion del codificador visual (modelo solo de texto).

## Capacidades
- Generacion de texto conversacional (`pipeline_tag: text-generation`, `conversational`).
- Modo de razonamiento: el comando recomendado incluye `--reasoning-parser muse_glimmer`, lo que implica que el modelo emite etiquetas think.
- Tool calling / function calling: soportado via `--enable-auto-tool-choice --tool-call-parser muse_glimmer`.
- Atencion a contextos largos de hasta 262.144 tokens.
- Decodificacion especulativa mediante el draft model Muse-Glimmer-1.5-30B-assistant con metodo `dflash` y 7 tokens especulativos.
- Servicio con multiples secuencias concurrentes (`--max-num-seqs 16`).
- Capacidades multilingues: no disponible.
- Vision: no soportada en esta publicacion; el encoder de vision se ha omitido expresamente.
- Capacidades de audio: no disponible.

## Casos de uso
- Atencion al cliente automatizada: con 262.144 tokens de contexto y el parser de razonamiento, el modelo puede mantener conversaciones multi-turno con historiales largos y documentacion adjunta en un solo dispositivo de 6,4 GiB de pesos, lo que reduce el coste por instancia frente al modelo base.
- Asistentes de codigo con ejecucion de herramientas: el soporte nativo de tool calling en vLLM (parser `muse_glimmer`) permite integrarlo en agentes que consultan APIs, ejecutan tests o llaman a un sandbox de CI/CD sin capas adicionales.
- Procesamiento de documentos extensos: el contexto de 262.144 tokens encaja con tareas de resumen, extraccion y Q&A sobre contratos, informes o repositorios completos en una sola pasada.
- Agentes de multiple paso: el modo de razonamiento con etiquetas think y el parser dedicado permiten trazar cadenas de razonamiento en tareas de planificacion o resolucion de problemas matematicos.
- Despliegue en un solo dispositivo de gama alta: con 6,4 GiB de pesos y throughput de 1.245 tokens/s con 16 usuarios en una B200 (prompt de 16.600 tokens), es adecuado para servicios internos de generacion de texto con alta concurrencia.
- Evaluacion comparativa de cuantizaciones: el autor reporta una metrica RomaKL de 0.1510 sobre 20 conversaciones, lo que permite usar el modelo como referencia reproducible en estudios de perdida de calidad por cuantizacion.
- Investigacion sobre decodificacion especulativa: el modelo es un banco de pruebas listo para usar con el draft model auxiliar (de 91 a 238 tokens/s con un solo usuario en la tabla publicada).

## Benchmarks y rendimiento
El autor solo publica una metrica de calidad (RomaKL sobre 20 conversaciones) y medidas de velocidad en una NVIDIA B200. No hay MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

| Metrica | Valor |
|---|---|
| RomaKL (20 conversaciones) | 0.1510 |
| Throughput, 1 usuario, 1 GPU B200 | 94 tokens/s (prompt de 16.600 tokens) |
| Throughput, 16 usuarios, 1 GPU B200 | 1.245 tokens/s (prompt de 16.600 tokens) |

Rendimiento con decodificacion especulativa (8 tareas mixtas: codigo, matematicas, escritura; greedy, tokens de salida por segundo):

| Configuracion | 1 usuario | 4 usuarios | 16 usuarios |
|---|---:|---:|---:|
| Sin draft model | 91 | 357 | 1.211 |
| Con draft model (dflash, 7 tokens) | 238 | 542 | 824 |

## Requisitos de hardware
- VRAM para pesos: 6,4 GiB en GPU (6,5 GB de pesos en disco). vLLM reserva por defecto el 92 % de la GPU para la cache KV; se puede ajustar con `--gpu-memory-utilization`.
- GPU recomendadas: NVIDIA B200 (unica donde el autor ha probado). Los kernels compilan tambien para A100, H100, H200, RTX 30, 40 y 50, L40 y RTX PRO 6000, pero no se han ejecutado alli segun la model card.
- Un solo dispositivo: la publicacion esta limitada a una GPU.
- Draft model opcional: anade 5,5 GB de memoria de GPU si se activa la decodificacion especulativa.
- Encaja en GPU de consumo por tamano de pesos; no hay datos de ejecucion en RTX 4090 ni similares.
- Opciones de despliegue: vLLM 0.34.0 con el plugin `mirai_trellis` (instalacion via `pip install` del wheel del repo). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 94 tokens/s con un usuario y 1.245 tokens/s con 16 usuarios en una B200; con draft model, 238 y 824 tokens/s respectivamente (1 y 16 usuarios).
- Arranque: el primer inicio puede tardar mas de 10 minutos porque vLLM compila kernels extra de sampling, que pueden requerir `nvcc`. Tras cambiar `num_speculative_tokens` hay que usar un `VLLM_CACHE_ROOT` nuevo, o vLLM 0.34.0 reutiliza kernels antiguos y falla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-XS-vllm (esta ficha) | 2.243.914.896 registrados; base 30B | 262.144 | 94/1.245 tokens/s (B200, 1/16 usuarios) | Apache 2.0 + politica de uso | Hub de Hugging Face |
| Muse-Glimmer-1.5-30B (base) | 30B nominales | no disponible en la informacion | no disponible | Apache 2.0 + politica de uso | Hub de Hugging Face |
| Muse-Glimmer-1.5-30B-assistant (draft model) | no disponible; 5,5 GB en GPU | no disponible | 238/824 tokens/s combinado con XS (1/16 usuarios) | no disponible | Hub de Hugging Face |

No hay informacion sobre otros modelos comparables en el material proporcionado.

## Limitaciones y advertencias
- Sesgos: no disponible; el autor no documenta evaluaciones de sesgo o toxicidad.
- Alucinacion: no hay datos cuantitativos; al ser una cuantizacion agresiva (6,5 GB para un modelo base de 30B) es previsible cierta perdida de calidad, aunque el unico indicador publicado es RomaKL 0.1510.
- Modelo solo de texto: el encoder de vision se ha eliminado expresamente; no puede procesar imagenes.
- Idiomas soportados: no disponibles en los metadatos ni en la model card.
- Licencia: Apache 2.0, pero se mantiene la politica de uso original del modelo base (`USAGE_POLICY.md`), que debe revisarse antes de uso comercial.
- Compatibilidad limitada: el modelo solo se sirve con vLLM 0.34.0 y el plugin `mirai_trellis`; esta atado a esa version de vLLM y requirio compilacion de kernels propios.
- Un solo GPU: la model card indica explicitamente "One GPU only"; no hay soporte tensor-parallel documentado.
- Las optimizaciones solo se han ejecutado en NVIDIA B200; el rendimiento en A100, H100, H200, L40, RTX 30/40/50 y RTX PRO 6000 es una extrapolacion del autor no verificada.
- El draft model mejora la latencia con pocos usuarios pero degrada el throughput agregado (824 frente a 1.211 tokens/s con 16 usuarios); debe desactivarse en cargas con mucha concurrencia.
- Punto de friccion operativo: el primer arranque puede superar los 10 minutos y puede necesitar `nvcc`; cambiar `num_speculative_tokens` sin un `VLLM_CACHE_ROOT` nuevo provoca fallos.
- El repositorio tiene 66,1 GB de tamano frente a 6,5 GB de pesos declarados; la diferencia no se explica en la model card.
- Popularidad muy baja en el momento de la consulta (100 descargas, 1 like), lo que limita la evidencia de uso en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-XS-vllm
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Draft model: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Plugin vLLM: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-XS-vllm/resolve/main/mirai_trellis-0.2.0-py3-none-any.whl
