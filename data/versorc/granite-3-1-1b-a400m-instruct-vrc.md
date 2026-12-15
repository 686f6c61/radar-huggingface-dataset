# VersorC/granite-3.1-1b-a400m-instruct-VRC

## Resumen

VersorC/granite-3.1-1b-a400m-instruct-VRC es una cuantizacion del modelo instructivo MoE de IBM `granite-3.1-1b-a400m-instruct`, empaquetada en el contenedor propietario `.vrc v6` (codec `Clifford4-Sym-DP4A`) para el motor de inferencia `versorc-moe`, escrito en Rust y basado en Vulkan 1.3. El modelo conserva la arquitectura original de Granite 3.1 MoE: 1.3B parametros totales con 400M activos, 32 expertos enrutados con top-8, 24 capas, `d_model=1024`, 16 cabezas de atencion (8 KV) y `head_dim=64`.

El contenedor ocupa 777 MB (4.25 bits por peso) e incluye el tokenizador BPE, la plantilla de chat y verificaciones de integridad CRC32, sin necesidad de compilar a GGUF. El objetivo declarado por el autor es disponer de un MoE sub-1 GB para portatiles de gama media, pruebas de humo en CI y asistencia de codigo local instantanea.

Su relevancia es acotada: no es un modelo nuevo ni un fine-tuning, sino una redistribucion cuantizada de pesos Apache-2.0 con un formato y un runtime no estandar. El interes practico depende de adoptar `versorc-moe` como motor, ya que el formato `.vrc` no es compatible con llama.cpp, vLLM, TGI ni Ollama (aunque el motor expone una API HTTP compatible con Ollama, OpenAI y Anthropic).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), 24 capas, `d_model=1024`, 16 cabezas (8 KV), `head_dim=64`, 32 expertos enrutados, top-8 |
| Parametros totales | 1.3B |
| Parametros activos | 400M |
| Longitud de contexto | 4096 tokens (configuracion de benchmark con `--ctx-size 4096`; el modelo base Granite 3.1 admite hasta 128K, no verificado en este contenedor) |
| Tipos de cuantizacion | Codec propietario Clifford4-Sym-DP4A a 4.25 bits por peso; KV-cache Q8 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `.vrc v6` (contenedor propietario, paginas alineadas a 4096 B, tokenizador BPE y plantilla de chat embebidos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Granite 3.1 MoE de IBM: un transformer decoder-only con capas de mezcla de expertos dispersas. Cada token activa 8 de los 32 expertos, de modo que solo se computan 400M de los 1.3B parametros por paso, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano total. La atencion usa 16 cabezas de consulta y 8 de clave/valor (GQA), con dimension de cabeza 64.

El autor no ha realizado ningun ajuste fino ni poda: la model card afirma explicitamente que no se han eliminado capas, expertos ni cabezas de atencion. La unica transformacion es la cuantizacion a 4.25 bits mediante el codec Clifford4-Sym-DP4A, que combina una transformada de Walsh-Hadamard diadica ("Dyadic Walsh-Hadamard Versor") con instrucciones DP4A de Vulkan para acelerar el producto punto de enteros de 8 bits. Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detallan en la informacion proporcionada y corresponden al modelo base de IBM, no a esta redistribucion.

## Capacidades

- Generacion de texto en modo instructivo, heredada de `granite-3.1-1b-a400m-instruct`.
- Razonamiento y respuesta a instrucciones conversacionales de un solo turno y multi-turno.
- Generacion y asistencia de codigo, orientada por el autor a "asistencia de codigo local instantanea".
- Plantilla de chat embebida en el contenedor, lo que permite usar el formato instructivo sin configuracion externa.
- Servidor HTTP con API compatible con OpenAI, Anthropic y Ollama mediante `--serve --port 11434`.
- Interfaz de terminal (TUI) integrada en el motor `versorc-moe`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes, vision, audio y modo de razonamiento extendido: no disponibles o no documentadas en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en portatil sin GPU dedicada potente: con 777 MB de pesos y cuantizacion a 4.25 bpw, el modelo cabe holgadamente en cualquier iGPU con soporte Vulkan 1.3 y permite autocompletado y explicacion de fragmentos de codigo en local sin conexion.
- Pruebas de humo en CI/CD: el contenedor se descarga con reanudacion HTTP y arranca con un solo comando (`versorc-moe run hf:...`), lo que lo hace adecuado para validar pipelines de inferencia en runners sin GPU o con GPU de gama baja.
- Servidor local compatible con OpenAI: `--serve --port 11434` expone una API que imita OpenAI, Anthropic u Ollama, de modo que herramientas existentes (clientes de chat, frameworks de agentes) pueden apuntar a `localhost` sin cambiar el codigo.
- Prototipado de aplicaciones MoE: al ser un MoE real con 32 expertos y top-8 en un contenedor de menos de 1 GB, sirve para experimentar con enrutamiento de expertos y medir latencias en hardware consumer antes de escalar a modelos mayores.
- Clasificacion y resumen de texto en el borde: para tareas de extraccion de entidades, resumen o etiquetado en entornos con 16 GB de RAM o menos, el modelo ofrece calidad de instructivo pequeno con huella de memoria minima.
- Evaluacion de motores Vulkan alternativos: util para comparar `versorc-moe` frente a llama.cpp u Ollama en el mismo modelo base, ya que el autor publica cifras de throughput en una RTX 4050 Laptop de 6 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo proporciona metricas de rendimiento del motor en hardware concreto:

| Metrica | Valor medido |
|---|---|
| Throughput de prefill | 1491.0 tok/s |
| Throughput de decode | 235.0-325.3 tok/s |
| Residencia fisica | 100% en VRAM, single-submit (RTX 4050 Laptop 6 GB) |
| Telemetria | `majflt=0`, 4.51 tok/J, KV-cache Q8 con `ctx=4096` |
| Entorno de medida | NVIDIA GeForce RTX 4050 Laptop 6 GB GDDR6 + AMD Radeon 680M iGPU + 16 GB DDR5, Ubuntu Linux, Vulkan 1.3 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.8 GB para los pesos en formato `.vrc` (777 MB) mas la KV-cache Q8 a 4096 tokens; el autor reporta residencia completa en una GPU de 6 GB.
- GPU recomendadas: cualquier GPU con Vulkan 1.3; el autor valida en NVIDIA GeForce RTX 4050 Laptop 6 GB y en la iGPU AMD Radeon 680M.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada o integrada moderna con Vulkan 1.3; el limite practico es el soporte de Vulkan, no la VRAM.
- Opciones de despliegue: exclusivamente `versorc-moe` (CLI, TUI o servidor HTTP compatible con OpenAI/Anthropic/Ollama). No es compatible con llama.cpp, vLLM, TGI ni Ollama nativo, ya que el formato `.vrc` es propietario.
- Latencia y throughput estimados: 1491 tok/s de prefill y 235-325 tok/s de decode en RTX 4050 Laptop 6 GB con KV-cache Q8 y contexto de 4096, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| VersorC/granite-3.1-1b-a400m-instruct-VRC | 1.3B totales / 400M activos | 4096 en benchmark | Apache-2.0 | `.vrc v6` / `versorc-moe` | Cuantizacion 4.25 bpw, 777 MB, runtime propietario Vulkan |
| ibm-granite/granite-3.1-1b-a400m-instruct | 1.3B totales / 400M activos | Hasta 128K segun el modelo base | Apache-2.0 | safetensors / transformers, llama.cpp | Modelo original sin cuantizar; ecosistema estandar |
| Qwen2.5-1.5B-Instruct | 1.5B densos | 32K | Apache-2.0 | safetensors, GGUF | Denso, sin MoE; ampliamente soportado por llama.cpp y vLLM |
| SmolLM2-1.7B-Instruct | 1.7B densos | 8K | Apache-2.0 | safetensors, GGUF | Denso, orientado a dispositivos de borde |

La ventaja del contenedor VRC es el tamano (777 MB) y el throughput en Vulkan; la desventaja es la dependencia de un runtime propietario y la ausencia de benchmarks de calidad publicados. Frente al modelo base sin cuantizar, pierde precision por la cuantizacion a 4.25 bpw y no aprovecha el contexto extendido del original si el runtime lo limita a 4096.

## Limitaciones y advertencias

- El formato `.vrc v6` es propietario y solo lo lee `versorc-moe`; no hay soporte en llama.cpp, vLLM, TGI, Ollama ni transformers.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta; el impacto de la cuantizacion a 4.25 bpw sobre la precision del modelo base no esta medido en la informacion disponible.
- La longitud de contexto verificada en los benchmarks es de 4096 tokens; no hay confirmacion de que el runtime soporte los 128K del modelo base.
- Los idiomas soportados no estan documentados en la ficha; el modelo base Granite 3.1 esta orientado principalmente a ingles.
- Riesgo de alucinacion propio de un modelo instructivo de 400M parametros activos: adecuado para tareas acotadas, no para razonamiento complejo ni datos factibles sin verificacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base de IBM.
- Licencia Apache-2.0: permite uso comercial, pero la atribucion al modelo base `ibm-granite/granite-3.1-1b-a400m-instruct` debe mantenerse.
- El proyecto `versorc-moe` es de un autor individual (VersorC) con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte a largo plazo no verificables.
- Las cifras de rendimiento proceden de un unico entorno (RTX 4050 Laptop 6 GB, Ubuntu, Vulkan 1.3) y no han sido replicadas por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/VersorC/granite-3.1-1b-a400m-instruct-VRC
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-1b-a400m-instruct
- Motor de inferencia: https://github.com/versorc/versorc-moe
- Nucleo matematico: https://github.com/versorc/versorc-math
