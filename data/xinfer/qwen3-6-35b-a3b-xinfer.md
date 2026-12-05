# Xinfer/Qwen3.6-35B-A3B-Xinfer

## Resumen

Qwen3.6-35B-A3B-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo `Qwen/Qwen3.6-35B-A3B`, desarrollado por el usuario Xinfer. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion optimizada para inferencia local en hardware de consumo: convierte los pesos originales de Qwen en un formato empaquetado con cuantizacion mixta (bancos de expertos en Q4/Q5, atencion y GDN en Q8) y decodificacion especulativa MTP integrada.

El modelo base es un transformer con arquitectura Gated-DeltaNet hibrida y Mixture-of-Experts de 256 expertos con 8 activos por token, lo que da un total de 35 mil millones de parametros con aproximadamente 3 mil millones activos por paso. Esta relacion permite ejecutar un modelo de gran capacidad en una unica GPU consumer de 16 GB (RTX 5080, arquitectura Blackwell sm_120) apoyandose en offload de expertos a RAM del sistema y una cache LRU de expertos en GPU.

La relevancia de esta ficha es doble: por un lado documenta un modelo MoE de ultima generacion con contexto nativo de 32K tokens; por otro, describe un runtime propietario (Xinfer, construido sobre `Neroued/ninfer`) que demuestra que es viable servir un MoE de 35B en un equipo de escritorio con 16 GB de VRAM y 32 GB de RAM a velocidades de decodificacion cercanas a 96 tok/s. El artefacto se distribuye bajo licencia Apache-2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated-DeltaNet hibrida + Mixture-of-Experts (transformer MoE) |
| Parametros totales | 35B (35 mil millones) |
| Parametros activos | ~3B por token (8 de 256 expertos) |
| Longitud de contexto | 32 768 tokens (configurado en el preset recomendado) |
| Tipos de cuantizacion | Q4/Q5 en bancos de expertos, Q8 en atencion y GDN, KV cache en fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (shards empaquetados de <4 GB, compresion Zstd DS14) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3.6-35B-A3B` emplea una arquitectura hibrida que combina capas Gated-DeltaNet (una variante de attention lineal con estado recurrente) con capas de Mixture-of-Experts. El bloque MoE contiene 256 expertos por capa con 8 activos por token, lo que reduce el coste computacional por token a aproximadamente 3B parametros activos sobre un total de 35B. Esta configuracion es la que permite que el modelo quepa y funcione en hardware de consumo cuando los expertos se descargan dinamicamente.

El artefacto Xinfer no reentrena el modelo: aplica una receta de conversion (`qwen3_6_35b_a3b`) que cuantiza los bancos de expertos a Q4/Q5 y las capas de atencion y GDN a Q8, empaqueta los pesos en shards de menos de 4 GB con compresion Zstd DS14 (133 de 1517 chunks) e incrusta metadatos de runtime. La innovacion tecnica clave es la integracion de decodificacion especulativa MTP (Multi-Token Prediction) con `--draft-tokens 3`, que acelera la decodificacion generando varios tokens candidatos por paso y verificandolos en paralelo. El runtime incorpora ademas `HostExperts` (offload de expertos a RAM del sistema con cache LRU en GPU de 10,4 GiB), `prefix-reuse` para reutilizar prefijos de prompt y `--no-cuda-graph` para evitar problemas de captura de grafos CUDA en Blackwell.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 32 768 tokens.
- Razonamiento multi-paso y cadena de pensamiento, heredado del modelo base Qwen3.6.
- Generacion de codigo y matematicas, segun las capacidades del modelo upstream.
- Decodificacion especulativa MTP integrada en el runtime (hasta 3 tokens draft por paso).
- Servidor compatible con la API de OpenAI mediante `xinfer-serve.exe` (endpoint chat completions en `127.0.0.1:8080`).
- Soporte de `prefix-reuse` para acelerar conversaciones multi-turno con prefijos compartidos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el artefacto solo incluye los componentes `text` y `mtp`.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 32K de contexto y decodificacion a ~96 tok/s en una RTX 5080, el modelo puede mantener sesiones de refactorizacion sobre archivos completos sin depender de la nube, usando `prefix-reuse` para reutilizar el contexto del repositorio entre turnos.
- Servidor de chat interno compatible con OpenAI: `xinfer-serve.exe` expone un endpoint compatible con la API de OpenAI, lo que permite conectar herramientas existentes (LangChain, LlamaIndex, clientes OpenAI) sin cambios de codigo.
- Prototipado de agentes multi-paso: el contexto de 32K y el modo MTP permiten cadenas de razonamiento con varias llamadas a herramientas en un solo equipo, aunque el tool calling nativo no esta documentado en la informacion disponible.
- Procesamiento de documentos largos: resumenes y extraccion de informacion sobre contratos, informes o articulos de hasta ~24 000 palabras (32K tokens) en local, sin enviar datos sensibles a terceros.
- Desarrollo y pruebas de pipelines de inferencia: el artefacto sirve como banco de pruebas para evaluar el runtime Xinfer frente a llama.cpp, vLLM o TGI en hardware consumer, con metricas reproducibles de throughput y latencia.
- Educacion e investigacion: ejecutar un MoE de 35B en un escritorio permite estudiar el comportamiento de modelos grandes con offload de expertos y decodificacion especulativa sin acceso a clústeres.
- Generacion de codigo en CI/CD: integrado como servicio local en un runner con GPU, puede generar tests o parches sobre diffs acotados, aunque la latencia de prefill conviene medirla antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de runtime medidas en vivo:

| Metrica | Valor |
|---|---|
| Throughput de decodificacion | 96,1 tok/s (MTP=3) |
| Cache de expertos en GPU | 10,4 GiB |
| Asignaciones en RAM del sistema | ~17,3 GiB |
| Tamano total de descarga | 21,97 GB / 20,46 GiB |
| Hardware verificado | RTX 5080 16 GB + 32 GB RAM, Windows 11 x64 |

## Requisitos de hardware

- VRAM estimada: 16 GB en GPU (RTX 5080, sm_120) con cache LRU de expertos de 10,4 GiB; el resto de expertos reside en RAM.
- RAM del sistema: 32 GB minimo (~17,3 GiB de asignaciones para `HostExperts` + `text`).
- Almacenamiento: ~22 GB libres para los seis shards.
- GPU recomendadas: NVIDIA RTX 5080 (Blackwell) es el hardware verificado; no se documenta compatibilidad con A100, H100, RTX 4090 u otras GPU.
- Cabe en GPU consumer: si, en RTX 5080 de 16 GB; en GPU con menos VRAM el offload de expertos seria mas agresivo y el throughput caeria.
- Sistema operativo: Windows 11 x64 (runtime `xinfer.exe`, `xinfer-serve.exe`, `xinfer-swap.exe`).
- Opciones de despliegue: runtime Xinfer (CLI y servidor OpenAI-compatible). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.xinfer` es propietario.
- Latencia y throughput: 96,1 tok/s de decodificacion con MTP=3; no se reporta latencia de prefill ni throughput en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Hardware verificado |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Xinfer | 35B | ~3B | 32K | `.xinfer` v1 | Apache-2.0 | RTX 5080 16 GB + 32 GB RAM |
| Qwen/Qwen3.6-35B-A3B (upstream) | 35B | ~3B | no disponible | safetensors | Apache-2.0 | no disponible |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otras alternativas de la misma categoria no esta disponible en la informacion proporcionada. La unica referencia solida es el modelo upstream, del que este artefacto es una conversion cuantizada; las diferencias se limitan al formato, la cuantizacion y el runtime, no a la capacidad del modelo.

## Limitaciones y advertencias

- Formato propietario: los pesos `.xinfer` solo se cargan con el runtime Xinfer, lo que limita la portabilidad frente a safetensors o GGUF.
- Plataforma: verificado unicamente en Windows 11 x64 con RTX 5080; no hay evidencia de funcionamiento en Linux, macOS ni GPU AMD.
- Rendimiento dependiente del hardware: el throughput de 96 tok/s se midio con MTP=3 y cache de expertos de 10,4 GiB; en GPU con menos VRAM o RAM mas lenta el rendimiento caera de forma significativa.
- Contexto limitado a 32K en el preset recomendado; superarlo requiere reconfigurar `--max-context` con el consiguiente aumento de memoria.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de fidelidad ni de sesgo.
- Idiomas soportados no documentados en la model card; no se puede garantizar calidad multilingue.
- Tool calling y function calling no documentados; conviene validarlos antes de usarlos en produccion.
- Licencia Apache-2.0 permisiva para uso comercial, pero el usuario debe verificar la licencia del modelo upstream y del runtime Xinfer por separado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- El artefacto se creo el 2026-12-05 y se actualizo minutos despues; es un lanzamiento muy reciente sin historial de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xinfer/Qwen3.6-35B-A3B-Xinfer
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Runtime base ninfer: https://github.com/Neroued/ninfer
