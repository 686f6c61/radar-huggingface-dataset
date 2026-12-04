# PrincetonPLI/Goedel-Prover-V3-FP8

## Resumen

Goedel-Prover-V3-FP8 es la version cuantizada en FP8 de Goedel-Prover-V3, un agente demostrador de teoremas para Lean 4 desarrollado por PrincetonPLI (Princeton Language and Intelligence). El modelo base es un fine-tuning de Qwen3.8-27B orientado a la demostracion formal de teoremas en Lean 4, con una interfaz de agente que incluye una herramienta `bash` para interactuar con el entorno de compilacion. Esta version FP8 reduce el peso de los pesos a aproximadamente 28 GiB, la mitad que el modelo en bf16, lo que permite servirlo en una sola GPU de 80 GB para desarrollo local de demostraciones.

El modelo resuelve el problema de la automatizacion de matematicas formales a nivel de investigacion: dado un enunciado en Lean 4, el agente itera sobre el entorno de compilacion, ejecuta tacticas y construye una demostracion verificable. La relevancia actual radica en que acerca un agente de demostracion de nivel frontier a hardware asequible (una unica H100), algo que historicamente requeria multiples GPUs.

La arquitectura combina atencion completa con capas Gated DeltaNet (un mecanismo de estado lineal), lo que se refleja en los modulos cuantizados (proyecciones `q/k/v/o_proj` de atencion completa e `in_proj_qkv`, `in_proj_z`, `out_proj` de Gated DeltaNet). El contexto maximo configurado en el ejemplo de servicio es de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y capas Gated DeltaNet (base Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 (~27,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun `--max-model-len` del ejemplo de servicio) |
| Tipos de cuantizacion | FP8 (e4m3) block-wise, data-free, con escala float32 por bloque 128x128; pesos no cuantizados en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 30,4 GB; pesos ~28 GiB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen3.8-27B con una arquitectura hibrida que alterna atencion completa con capas Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente. La cuantizacion FP8 afecta a las proyecciones lineales del modelo de lenguaje (atencion completa y Gated DeltaNet, ademas de las proyecciones MLP `gate/up/down_proj`), con una escala float32 por bloque de pesos de 128x128. Se mantienen en bf16 los embeddings, `lm_head`, las normas, el `conv1d`, `A_log`, `dt_bias`, `in_proj_a`, `in_proj_b` y el codificador de vision, siguiendo el mismo criterio que las publicaciones FP8 de Qwen. Las activaciones se cuantizan dinamicamente por token y grupo de 128 canales en el servidor.

El modelo base fue entrenado como agente de demostracion de teoremas en Lean 4, con una interfaz que expone una herramienta `bash` y requiere devolver el campo `reasoning` en cada turno del asistente. El proceso de cuantizacion es data-free (sin calibracion con datos), lo que simplifica la reproducibilidad. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se enlaza un dataset de entrenamiento publico (Goedel-Prover-V3-train).

## Capacidades

- Demostracion formal de teoremas en Lean 4: genera tacticas y construye pruebas verificables por el compilador.
- Razonamiento multi-paso en un bucle de agente: ejecuta comandos via herramienta `bash`, lee la salida del compilador y corrige.
- Soporte de tool calling nativo (parser `qwen3_coder` en vLLM) con una unica herramienta `bash`.
- Modo de razonamiento con etiquetas think (parser `qwen3` en vLLM).
- Generacion de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens).
- Capacidades de vision heredadas del modelo base (tag `image-text-to-text`, codificador de vision presente).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Desarrollo interactivo de demostraciones en Lean 4: un investigador plantea un enunciado y el agente itera sobre el entorno de compilacion ejecutando tacticas via `bash` hasta cerrar la prueba, aprovechando el bucle agente-herramienta disenado para ello.
- Automatizacion de pruebas en proyectos de matematicas formalizadas: integrado en un pipeline que recibe lemas pendientes (por ejemplo, desde un manifest) y devuelve parches de demostracion verificados por Lean.
- Generacion de benchmarks de dificultad creciente: el modelo puede resolver problemas de competicion y de nivel investigacion, util para construir conjuntos de evaluacion con verificacion formal.
- Asistencia a matematicos en refactorizacion de pruebas: dado un archivo Lean existente, el agente puede proponer simplificaciones y verificar que compilan, usando el contexto largo para manejar archivos grandes.
- Servicio local en una sola GPU: con ~28 GiB de pesos FP8 cabe en una H100 de 80 GB, lo que permite desplegar un asistente de pruebas en un laboratorio o grupo de investigacion sin infraestructura multi-GPU.
- Investigacion en agentes de codigo: al exponer una herramienta `bash` y un modo de razonamiento, sirve como banco de pruebas para estudiar estrategias de busqueda y correccion de errores en entornos verificables.
- Generacion de datos sinteticos de demostraciones: el modelo puede producir trayectorias de prueba que, tras verificacion, alimentan datasets de entrenamiento para modelos mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo bf16 para los resultados, pero no incluye cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada: ~28 GiB solo para pesos FP8; con cache KV para 262.144 tokens y overhead de vLLM se recomienda una GPU de 80 GB.
- GPU recomendadas: H100 80 GB (configuracion probada con vLLM 0.19.0); A100 80 GB como alternativa.
- En GPU de consumo: no cabe en 24 GB (RTX 4090) con contexto largo; requeriria cuantizaciones adicionales no publicadas en este repo.
- Despliegue: vLLM con `--quantization fp8` implicito via `quantization_config`, `--tensor-parallel-size 1`, `--enable-prefix-caching`, `--gdn-prefill-backend triton`, `--enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Goedel-Prover-V3-FP8 | ~27,4 B | 262.144 | Apache 2.0 | Hugging Face |
| Goedel-Prover-V3 (bf16) | ~27,4 B | 262.144 | Apache 2.0 | Hugging Face |
| mini-Lean-agent (baseline) | no disponible | no disponible | no disponible | paper arXiv:2610.17331 |
| Qwen3.8-27B (base) | ~27 B | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Especializado en Lean 4: fuera de la demostracion formal su utilidad como modelo general es limitada frente a su modelo base.
- Riesgo de alucinacion: puede proponer tacticas o lemas inexistentes; el bucle de agente con compilador mitiga pero no elimina este riesgo.
- La cuantizacion FP8 puede introducir degradacion respecto al bf16; la model card no publica una comparacion de resultados entre ambas versiones.
- Requiere un harness de agente con herramienta `bash` y devolver el campo `reasoning` en cada turno; no es un modelo de chat convencional.
- Idiomas soportados no documentados; el uso principal es en ingles/Lean.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.
- Contexto de 262.144 tokens implica un consumo elevado de cache KV; en produccion conviene ajustar `--max-model-len` al caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3-FP8
- Modelo bf16: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Web del proyecto: https://princeton-pli.github.io/Goedel-Prover-V3
- Codigo: https://github.com/princeton-pli/Goedel-Prover-V3
- Dataset de entrenamiento: https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train
- Paper mini-Lean-agent: https://arxiv.org/abs/2610.17331
