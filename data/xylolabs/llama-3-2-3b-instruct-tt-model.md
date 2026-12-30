# Xylolabs/Llama-3.2-3B-Instruct-tt-model

## Resumen

Llama-3.2-3B-Instruct-tt-model es un paquete de despliegue ("tt-model") publicado por Xylolabs que empaqueta los pesos de `meta-llama/Llama-3.2-3B-Instruct` en formato bfp8-packed para ejecutarse sobre aceleradores Tenstorrent Blackhole (chip `P150`) mediante la pila `ttnn` (version 0.83.0), `tensix-runner` y `tensix-kernels`. No es un modelo nuevo ni un fine-tuning independiente: es una distribucion empaquetada del modelo base de Meta con cuantizacion de 8 bits en bloque (bfp8) y un servidor HTTP compatible con la API de OpenAI.

El modelo subyacente es un transformer decoder-only de 3.000 millones de parametros con una ventana de contexto declarada de 4.224 tokens en el servidor (`max_model_len = 4224`). La relevancia de este paquete es que permite servir el modelo sobre hardware no NVIDIA (Tenstorrent Blackhole), gestionado con `tt-model-manager`: un solo comando descarga pesos y artefactos, compila kernels TT-NN y levanta un endpoint compatible con OpenAI.

El proyecto se declara como iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc. La licencia de los pesos es Llama 3.2 Community License, mientras que los scripts del bundle y el servidor son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), empaquetado para TT-NN sobre Blackhole |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.224 tokens en el servidor (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8-packed (8 bits en bloque); el modelo base soporta las cuantizaciones estandar de Llama 3.2 (no detalladas en la informacion disponible) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License (pesos); Apache-2.0 (scripts y servidor del bundle) |
| Formato de pesos | bfp8-packed (`bfp8-packed/`, 3,79 GB); safetensors en el modelo base, no en el paquete TT |
| Tamano de pesos | 3,79 GB en `bfp8-packed/` |
| Hardware objetivo | Blackhole `P150` (1 chip) y `p300` / `p300x2` |
| Pila de ejecucion | `ttnn==0.83.0`, `tensix-runner`, `tensix-kernels`, `tt-model-manager` |
| Servidor | HTTP compatible con OpenAI, `max_num_seqs = 1` |

## Arquitectura y entrenamiento

Arquitectura: transformer decoder-only de la familia Llama 3.2, con 3B parametros densos, capas de atencion con RoPE y GQA (grouped-query attention), y tokenizador de Llama 3. El paquete TT no reentrena ni modifica la arquitectura: convierte los pesos del modelo base a `bfp8-packed` (formato de bloque de punto flotante de 8 bits de Tenstorrent) y genera kernels compilados que se ejecutan sobre la matriz Tensix del chip Blackhole.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF/DPO; esos datos corresponden al modelo base de Meta y no se reproducen en esta distribution. La innovacion tecnica relevante del paquete es la cadena de compilacion (`tensix-runner` + `tensix-kernels` + `ttnn`) que traduce el grafo del modelo a kernels de Tenstorrent, con cache de artefactos (`tt-model-cache`) y un servidor OpenAI-compatible de una sola peticion concurrente (`max_num_seqs = 1`). En el changelog del 2026-12-30 se menciona que las llamadas a herramientas ahora preservan los tipos de los argumentos y que el flujo en streaming mantiene listas y oculta las cadenas de parada.

## Capacidades

- Generacion de texto en modo instruct (`text-generation`, con plantilla de chat instruct de Llama 3.2).
- Razonamiento conversacional y tareas de seguimiento de instrucciones.
- Soporte de tool calling / function calling: el paquete incluye un modo de verificacion (`tt-model check --tools`) y el changelog del 2026-12-30 indica que se preservan los tipos de argumentos en las llamadas.
- Streaming de respuestas compatible con la API de OpenAI.
- Multilenguaje: no disponible (no se detalla la lista de idiomas en la informacion proporcionada).
- Capacidades de vision o audio: no disponibles en este paquete (es un modelo solo de texto).
- Modo de razonamiento extendido ("thinking"): no disponible.

## Casos de uso

- **Prototipado sobre hardware Tenstorrent**: equipos que dispongan de Blackhole `P150` o `p300` pueden levantar el modelo con `tt-model pull` + `tt-model serve` y obtener un endpoint compatible con OpenAI en el puerto 20000, sin pasar por CUDA/VLLM.
- **Evaluacion de viabilidad de silicio Tenstorrent**: el paquete ofrece metricas medidas de TTFT, throughput y consumo de vatios (ver benchmarks) para valorar la eficiencia energetica frente a GPU en un caso de 3B.
- **Generacion de codigo asistida en herramientas ligeras**: Llama 3.2 3B Instruct se usa habitualmente como asistente de codigo en autocompletado y revision en tiempo real; al ser un modelo de 3B, cabe en un solo chip Blackhole con `max_num_seqs = 1`.
- **Agentes sencillos con function calling**: el paquete soporta tool calling conservando tipos de argumentos, lo que permite integrar un agente simple con un servidor MCP o un backend OpenAI-compatible en flujos de un solo cliente.
- **Asistente conversacional de baja concurrencia**: para aplicaciones con un usuario activo (demo, bot interno, asistencia personal), el servidor de una sola peticion simultanea es suficiente y ofrece un TTFT de ~87,6 ms en `P150`.
- **Investigacion en cuantizacion bfp8**: el paquete permite estudiar el impacto de la cuantizacion bfp8-packed sobre calidad (KL divergence y accuracy reportados en el repo de pesos) sin cargar un framework GPU.
- **Despliegue en entornos con restriccion energetica**: con 76,2 W en `P150` y 0,665 J/token, resulta adecuado para laboratorios con presupuestos termicos limitados frente a GPU de ~300 W.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Si se reporta la siguiente tabla de rendimiento medida en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`), con ISL 512, OSL 128 y 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 87,6 | 5.845,9 | 103,03 | 76,2 | 0,665 | 1 chip bfp8-packed (d4096: 91,61) |
| p300 | 512 | 128 | 1 | 61,0 | 8.398,7 | 159,79 | 135,0 | 0,797 | 2 chips bfp8-packed (d4096: 136,20) |
| p300x2 | 512 | 128 | 1 | 50,4 | 10.168,0 | 165,14 | 221,5 | 1,232 | 4 chips bfp8-packed (d4096: 142,95) |

No se proporcionan datos de calidad (MMLU, HumanEval, GSM8K, perplexity o evaluacion de la cuantizacion) en esta model card; se remite al repositorio `Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix` para KL divergence y accuracy de respuesta.

## Requisitos de hardware

- **Hardware obligatorio**: chip Tenstorrent Blackhole `P150` (1 chip), `p300` (2 chips) o `p300x2` (4 chips). No hay soporte declarado para GPU NVIDIA/AMD en este paquete (los tags incluyen `vllm`, pero la ejecucion descrita es sobre `ttnn`).
- **Requisitos de sistema**: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager`, y SFPI 7.96.0 (lo instala `install.sh` en el venv del bundle si es necesario).
- **Almacenamiento**: los pesos `bfp8-packed` ocupan 3,79 GB; los artefactos compilados de kernels TT-NN se cachean en `tt-model-cache` y su tamano no esta especificado.
- **VRAM equivalente**: no aplica (no es CUDA); el modelo cabe integramente en 1 chip `P150`. No se indica si cabe en otros aceleradores de Tenstorrent ni en GPU de consumo.
- **Opciones de despliegue**: `tt-model-manager` (`tt-model pull/serve/check/stop`) que expone un servidor HTTP compatible con OpenAI en el puerto indicado (ejemplo: 20000). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- **Latencia y throughput**: TTFT 87,6 ms y 103,03 tok/s de generacion en `P150`; 61,0 ms y 159,79 tok/s en `p300`; 50,4 ms y 165,14 tok/s en `p300x2` (ISL 512, OSL 128, 1 usuario).
- **Concurrencia**: servidor de peticion unica (`max_num_seqs = 1`), con `max_model_len = 4224`. No apto para alta concurrencia sin modificar la pila.
- **Arranque**: la primera ejecucion compila los kernels TT-NN; el autor reporta 42 segundos en el siguiente arranque con 4 nucleos de un Ryzen 9 9950X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Hardware objetivo |
|---|---:|---:|---|---|---|
| Llama-3.2-3B-Instruct-tt-model (este) | 3B | 4.224 (servidor) | bfp8-packed | Llama 3.2 Community / Apache-2.0 (scripts) | Tenstorrent Blackhole P150/p300 |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128K (modelo base) | FP16/BF16, safetensors | Llama 3.2 Community | GPU NVIDIA/AMD, CPU |
| `Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix` | 3B | no disponible en esta ficha | bfp8-packed | Llama 3.2 Community | Tenstorrent Blackhole |
| Llama 3.2 1B Instruct | 1B | 128K | FP16/BF16 | Llama 3.2 Community | GPU, CPU, movil |
| Qwen2.5-3B-Instruct | 3B | 32K | FP16/BF16, GGUF | Apache-2.0 | GPU, CPU |

Nota: la comparativa se limita a lo verificable en la informacion disponible; no hay resultados de benchmarks del modelo empaquetado para comparar calidad con alternativas.

## Limitaciones y advertencias

- **Concurrencia limitada**: `max_num_seqs = 1` implica que el servidor procesa una peticion cada vez; no es adecuado para produccion con varios usuarios simultaneos.
- **Ventana de contexto reducida en el servidor**: `max_model_len = 4224`, muy inferior a los 128K del modelo base Llama 3.2. Si se necesita contexto largo, este paquete no lo ofrece tal cual.
- **Dependencia de hardware concreto**: requiere Blackhole `P150` (o `p300`/`p300x2`) y TT-KMD >= 2.11; no es portable a GPU sin otro pipeline.
- **Calidad tras cuantizacion bfp8**: la model card no publica MMLU, HumanEval ni GSM8K del paquete; el impacto de bfp8-packed sobre la calidad solo se remite a KL divergence y accuracy de respuesta en el repo de pesos.
- **Riesgo de alucinacion**: al ser un modelo de 3B, la tasa de alucinacion en tareas abiertas y de razonamiento largo es mayor que en modelos de mayor tamano; conviene validacion en produccion.
- **Restricciones de licencia**: pesos bajo Llama 3.2 Community License y Acceptable Use Policy; el uso comercial esta permitido con condiciones (incluida la atribucion "Built with Llama" y restricciones de la AUP). Los scripts del bundle son Apache-2.0.
- **Primer arranque costoso**: la compilacion inicial de kernels TT-NN anade latencia; los 42 s reportados son solo del segundo arranque en un Ryzen 9 9950X.
- **Idiomas**: no se lista el conjunto de idiomas soportados en la informacion disponible; la model card base de Llama 3.2 cubre 8 idiomas oficiales, pero no se confirma aqui.
- **Proyecto comunitario**: iniciativa independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.

## Enlaces

- Hugging Face (paquete TT): https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-tt-model
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-tt-model/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Licencia Llama 3.2 (referenciada como `LLAMA_LICENSE.txt` en el repo del paquete)
- Acceptable Use Policy (referenciada como `USE_POLICY.md` en el repo del paquete)
