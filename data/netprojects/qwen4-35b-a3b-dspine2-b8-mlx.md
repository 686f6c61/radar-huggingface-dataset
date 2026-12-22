# netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX

## Resumen

DSpine2 para Qwen4-35B-A3B en MLX es un modelo borrador (*drafter*) para decodificacion especulativa sin perdida, empaquetado para Apple Silicon y desarrollado por NetProjects (Paris Michalas) a partir de los pesos de Tencent. No es un modelo generativo autonomo: se ejecuta junto a un modelo objetivo Qwen4-35B-A3B y propone 7 tokens por paso que el objetivo verifica en una sola pasada, con salida greedy identica a la decodificacion estandar.

El repositorio contiene los pesos bf16 originales de Tencent (revision `52c91fb`) en formato safetensors cargable directamente por MLX, con 608.683.518 parametros y un tamano de repo de 1,2 GB. La libreria de ejecucion, `dspine2-mlx`, convierte las proyecciones grandes a 4 bits durante la carga. Segun las mediciones del autor en un MacBook Pro M5 Max de 128 GB, la aceleracion alcanza 2,1x en edicion de codigo, 1,7x en matematicas y 1,5x en generacion de codigo, con ganancias menores (1,3x) en prompts cortos.

Su relevancia actual es practica: ofrece un mecanismo de aceleracion de inferencia para modelos Qwen4 de 35B en Mac sin reentrenamiento ni perdida de calidad, y funciona con cualquier build MLX estandar de `Qwen/Qwen4-35B-A3B` en bf16 o cualquier anchura de bits soportada por oMLX 0.8.7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (drafter DSpine2 sobre arquitectura Qwen3/Qwen4); arquitectura interna detallada no disponible |
| Parametros totales | 608.683.518 (pesos del drafter) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo objetivo; se han probado prompts de hasta 123K tokens) |
| Tipos de cuantizacion | bf16 (pesos publicados); conversion a 4 bits de las proyecciones grandes durante la carga por `dspine2-mlx` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout MLX) |

## Arquitectura y entrenamiento

El modelo es un *drafter* de decodificacion especulativa de Tencent (DSpine2), adaptado a MLX por NetProjects. Propone 7 tokens candidatos por paso; el modelo objetivo Qwen4-35B-A3B los verifica en una unica pasada de forward, de modo que el resultado greedy es identico al de la decodificacion estandar (comprobado en 20 de 20 prompts cortos y 8 de 8 ediciones de codigo). Incluye un modo de copia de filas (`--copy-rows 7`) que propone directamente texto repetido del prompt, util en ediciones de codigo.

Los pesos publicados son los bf16 originales de Tencent sin modificar (revision `52c91fb`). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO; el modelo no es un finetune generativo sino un componente de inferencia. Como innovaciones destacables, el autor reporta una tasa de aceptacion de 1,12x tokens por verificacion frente a DFlash2 (1,55x en tool calls y ~1,2x en prompts de mas de 4K tokens) y fidelidad al codigo de referencia de Tencent en 61 de 62 casos reales.

## Capacidades

- Decodificacion especulativa sin perdida para modelos Qwen4-35B-A3B en Apple Silicon.
- Propuesta de 7 tokens por paso con verificacion en una sola pasada del modelo objetivo.
- Modo de copia de filas del prompt para edicion de codigo.
- Compatible con cualquier build MLX estandar de `Qwen/Qwen4-35B-A3B` en bf16 o cualquier anchura de bits cargable por oMLX 0.8.7.
- Servidor con API compatible con OpenAI en `http://127.0.0.1:8811/v1` (nombre de modelo `qwen4-dspine2`).
- Generacion de texto, codigo, matematicas y tool calling heredadas del modelo objetivo; el drafter no anade capacidades propias.
- No dispone de vision, audio, modo thinking propio ni capacidades multilingues declaradas.

## Casos de uso

- Edicion de codigo asistida en local: con `--copy-rows 7`, el drafter propone texto repetido del prompt y acelera hasta 2,1x (279 tok/s frente a 135 tok/s) en ediciones de 8 ficheros, ideal para refactors en un Mac.
- Generacion de codigo en IDE o CLI: 1,5x de aceleracion (209 tok/s frente a 136 tok/s) al escribir codigo, con salida greedy identica a la decodificacion estandar.
- Razonamiento matematico local: 1,7x (227 tok/s frente a 136 tok/s), adecuado para scripts de resolucion de problemas en maquina personal.
- Procesamiento de prompts largos: 1,5x con prompts de 26K tokens (169 tok/s frente a 113 tok/s) y 1,4x con 12K tokens, util para analisis de documentos extensos en local.
- Tool calling y agentes: el autor reporta 1,55x mas tokens por verificacion que DFlash2 en tool calls, lo que reduce la latencia en bucles de agente multi-paso.
- Servicio local compatible con OpenAI: `dspine2-serve` expone una API en `127.0.0.1:8811/v1`, integrable en clientes existentes que hablen el protocolo OpenAI sin cambios de codigo.
- Evaluacion comparativa de drafters: util para investigadores que quieran medir tasas de aceptacion de DSpine2 frente a DFlash2 en sus propios prompts.

## Benchmarks y rendimiento

Mediciones del autor en MacBook Pro M5 Max (128 GB), Qwen4-35B-A3B LayerFit 4-bit como objetivo, drafter a 4 bits, thinking desactivado, oMLX 0.8.7 y mlx 0.32.5, una peticion en modo greedy:

| Tarea | Qwen4 solo | Con DSpine2 | Aceleracion |
|---|---|---|---|
| Edicion de codigo (8 ficheros, con copia de prompt) | 135 tok/s | 279 tok/s | 2,1x |
| Matematicas | 136 tok/s | 227 tok/s | 1,7x |
| Escritura de codigo | 136 tok/s | 209 tok/s | 1,5x |
| Prompt de 26K tokens | 113 tok/s | 169 tok/s | 1,5x |
| Prompt de 12K tokens | 115 tok/s | 165 tok/s | 1,4x |
| Media de 20 prompts cortos | 136 tok/s | 173 tok/s | 1,3x |

Notas del autor: la salida greedy fue identica en 20 de 20 prompts cortos y 8 de 8 ediciones de codigo; en chat abierto y reescrituras cortas el rendimiento queda ligeramente por debajo de la decodificacion estandar (129 y 109 tok/s), y los motores DFlash2 son mas rapidos en prompts cortos de chat. La prueba de aceptacion se hizo con ambos drafters en bf16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Apple Silicon obligatorio: macOS 15 o superior y Python 3.11, 3.12 o 3.13.
- El drafter ocupa 1,2 GB en bf16; con conversion a 4 bits durante la carga, el consumo adicional es menor.
- El modelo objetivo Qwen4-35B-A3B domina el presupuesto de memoria: las mediciones usan un MacBook Pro M5 Max de 128 GB con el build LayerFit 4-bit.
- No hay soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para CUDA; el despliegue es exclusivamente MLX.
- Opciones de despliegue: `dspine2-serve` (servidor con API OpenAI-compatible) y `dspine2-generate` (CLI), ambos instalados via `pip install "dspine2-mlx @ git+https://github.com/internet-projects/dspine2-mlx.git@v0.1.2"`.
- Throughput medido: entre 109 y 279 tok/s segun tarea en M5 Max de 128 GB; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DSpine2 Qwen4-35B-A3B MLX (este) | Drafter especulativo MLX | 608,7 M | no disponible | Hasta 2,1x sobre decodificacion estandar | Apache-2.0 | Hugging Face, MLX |
| DFlash2 (mencionado por el autor) | Drafter especulativo | no disponible | no disponible | 1,12x menos tokens por verificacion que DSpine2; mas rapido en chat corto | no disponible | no disponible |
| DSpine para Qwen3.8-27B MLX (`netprojects/Qwen3.8-27B-DSpine-b16-MLX`) | Drafter especulativo MLX | no disponible | no disponible | no disponible | Apache-2.0 (segun repositorio) | Hugging Face, MLX |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un modelo objetivo Qwen4-35B-A3B y la libreria `dspine2-mlx`; no puede usarse solo para generar texto.
- Exclusivo de Apple Silicon y macOS 15+; no funciona en Linux, Windows ni GPU NVIDIA.
- En chat abierto y reescrituras cortas el rendimiento cae ligeramente por debajo de la decodificacion estandar (129 y 109 tok/s), y DFlash2 es mas rapido en prompts cortos de chat.
- Las mediciones proceden de un unico hardware (M5 Max, 128 GB) y una unica configuracion (oMLX 0.8.7 sin kernels compilados opcionales, mlx 0.32.5); el rendimiento en otros chips no esta documentado.
- La salida greedy es identica, pero no se documenta el comportamiento con muestreo no greedy (temperatura, top-p).
- El proyecto no esta afiliado a Tencent ni a Alibaba/Qwen; los pesos derivan de Tencent y la licencia Apache-2.0 se mantiene.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del drafter; estos dependen del modelo objetivo.
- Descargas muy bajas (296) y un solo like: proyecto reciente (diciembre de 2026) con soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX
- Modelo base (Tencent): https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build LayerFit 4-bit usado en las mediciones: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Libreria dspine2-mlx: https://github.com/internet-projects/dspine2-mlx
- Repositorio Tencent/DSpine (PRs de soporte MLX): https://github.com/Tencent/DSpine/pull/3 y https://github.com/Tencent/DSpine/pull/21
- Trabajo relacionado DSpine para Qwen3.8-27B: https://github.com/internet-projects/dspine-hybrid-mlx y https://huggingface.co/netprojects/Qwen3.8-27B-DSpine-b16-MLX
- Autor: https://netprojects.com
