# vanDaniel/qwen4-35b-a3b-neon-predictors

## Resumen

`vanDaniel/qwen4-35b-a3b-neon-predictors` no es un modelo de lenguaje completo, sino un repositorio de artefactos complementarios para el motor de inferencia `qwen4-neon`, disenado para ejecutar el modelo MoE `Qwen/Qwen4-35B-A3B` en Apple Silicon con 4-6 GiB de memoria unificada mediante streaming de expertos desde NVMe. Lo desarrolla el usuario `vanDaniel` y se publica bajo licencia Apache 2.0.

El repositorio contiene dos predictores de trayectoria de expertos (`.q4pred`, formato `Q4PR0002`) y un modelo auxiliar de NeuralRAG (`Qwen3.5-4B-Q4_1.gguf`, 2,45 GiB) convertido desde `mlx-community/Qwen3.5-4B-4bit`. Los predictores son MLPs de cuello de botella compartido por capa (`2048 -> R -> 256 x 5`, activacion SiLU, pesos cuantizados Q8_0) que predicen las activaciones Top-8 de expertos con un horizonte de 5 capas, permitiendo prefetch asincrono desde NVMe.

Su relevancia radica en que hace viable ejecutar un modelo MoE de 35B parametros en portatiles Apple Silicon con 18 GiB de memoria unificada, con velocidades de decodificacion de 28,9-36,4 tok/s y calidad preservada (WikiText-2 PPL de 4,45 en UD-Q4_K_M). Los pesos base del modelo principal no se duplican aqui: deben descargarse de los repositorios upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictores: MLP de cuello de botella compartido por capa (`2048 -> R -> 256 x 5`, SiLU). Modelo base: MoE (Qwen4-35B-A3B) |
| Parametros totales | No disponible para los predictores (33,22 MiB en Q8_0 para rank 256). Modelo base: 35B (segun nombre) |
| Parametros activos | No disponible (modelo base A3B sugiere ~3B activos, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Predictores: Q8_0 (formato Q4PR0002). Modelo auxiliar: Q4_1 (GGUF). Modelo base: UD-Q4_K_M, GSQ-RCO-IQ3_XXS |
| Idiomas soportados | Ingles, vietnamita, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q4pred` (Q4PR0002), GGUF (Q4_1), `.q4exp` (repack local) |

## Arquitectura y entrenamiento

Los predictores `.q4pred` son MLPs de baja jerarquia con cuello de botella compartido por capa: `2048 -> R -> 256 x 5`, con activacion SiLU y pesos cuantizados en Q8_0. Cubren las 39 transiciones de capa (`L0 -> L1..L5` hasta `L38 -> L39`) y predicen las activaciones Top-8 de expertos con un horizonte de `d = 1..5` capas de antelacion, habilitando prefetch asincrono en zonas SLRU de NVMe. Existen dos variantes: rank 256 (33,22 MiB, recomendada) y rank 128 (16,70 MiB, para presupuestos de memoria ajustados).

El modelo auxiliar `Qwen3.5-4B-Q4_1.gguf` se convirtio desde `mlx-community/Qwen3.5-4B-4bit` aplicando la permutacion de value-head de Gated DeltaNet propia de `qwen4-neon`, para streaming efimero de capas en Metal con 0 B de RAM retenida tras la etapa 1. Los datos de entrenamiento de los predictores se describen como "diversos en ingles, vietnamita y multilingue", pero la model card esta truncada y no detalla numero de tokens, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Prediccion de trayectoria de expertos MoE con horizonte de 5 capas (Top-8 exacto, sin aproximacion de routing).
- Prefetch asincrono de expertos en frio desde NVMe hacia zonas SLRU (Zone 1 / Zone 2).
- Compatibilidad con cuantizaciones `UD-Q4_K_M` e `IQ3_XXS` del modelo base.
- Modelo auxiliar de NeuralRAG de etapa 1 con streaming de capas en Metal y 0 B de RAM retenida.
- Soporte de servidor compatible con OpenAI API (`http://127.0.0.1:7860/v1`) y UI de telemetria.
- Capacidades del modelo base Qwen4-35B-A3B (generacion de texto, codigo, etc.) no detalladas en la informacion disponible.
- Multilingue segun etiquetas (ingles, vietnamita, multilingue).

## Casos de uso

- Ejecucion de Qwen4-35B-A3B en portatiles Apple Silicon con 18 GiB de memoria unificada: el predictor permite mantener solo 4-6 GiB activos en RAM mientras el resto de expertos se transmiten desde NVMe, haciendo viable un MoE de 35B en hardware consumer.
- Servidor local compatible con OpenAI API: el binario expone `http://127.0.0.1:7860/v1` con telemetria, permitiendo integrar el modelo en herramientas que esperan la API de OpenAI sin salir del equipo.
- Chat de codigo de alta calidad en local: con `UD-Q4_K_M` y Top-8 exacto se obtienen 28,9-29,8 tok/s de decodificacion y 6/6 PASS en HumanEval/MBPP, adecuado para asistencia de programacion offline.
- RAG efimero con NeuralRAG de etapa 1: el modelo auxiliar `Qwen3.5-4B-Q4_1.gguf` procesa la etapa 1 con 0 B de RAM retenida tras el streaming de capas, util para pipelines de recuperacion en memoria limitada.
- Inferencia rapida con cuantizacion ligera: `GSQ-RCO-IQ3_XXS` alcanza 32,7-36,4 tok/s (40-50 tok/s en codigo) con 4,0-5,9 GiB activos y 0,46 GiB en reposo, adecuado para prototipado interactivo.
- Despliegue en entornos con NVMe de alta velocidad: el prefetch asincrono con horizonte de 5 capas amortigua la latencia de lectura de disco, escenario tipico de estaciones de trabajo Apple con SSD interno rapido.
- Evaluacion de tecnicas de prediccion de routing MoE: los `.q4pred` sirven como referencia reproducible para investigar prefetch basado en trayectorias de expertos.

## Benchmarks y rendimiento

Medidos en Apple M3 Pro (18 GiB de memoria unificada) con `qwen4_ud_q4km_r256_l5.q4pred` y verificacion Top-8 exacta:

| Cuantizacion | RAM activa (Mach) | RAM en reposo | pp512 (tok/s) | Decodificacion en caliente (tok/s) | WikiText-2 PPL | HumanEval/MBPP | NIAH 3K |
|---|---:|---:|---:|---:|---:|:---:|:---:|
| `UD-Q4_K_M` (Top-8) | ~5,4-5,8 GiB | ~0,5 GiB | 240,5-258,6 | 28,9-29,8 (pico 30,9) | 4,45 | 6/6 PASS | 2/2 PASS |
| `GSQ-RCO-IQ3_XXS` (Top-8) | ~4,0-5,9 GiB | 0,46 GiB | 294,9-328,1 | 32,7-36,4 (codigo 40-50) | 5,35 | 6/6 PASS | 2/2 PASS |

## Requisitos de hardware

- VRAM/RAM activa: ~5,4-5,8 GiB con `UD-Q4_K_M`; ~4,0-5,9 GiB con `GSQ-RCO-IQ3_XXS`; ~0,5 GiB en reposo.
- Memoria unificada total recomendada: 18 GiB (medido en Apple M3 Pro).
- GPU: Apple Silicon con Metal (M3 Pro verificado); no se mencionan GPUs NVIDIA ni AMD.
- No cabe en GPU consumer NVIDIA con el esquema descrito, ya que el motor es especifico de Apple Silicon y Metal.
- Despliegue: motor `qwen4-neon` (compilado con Cargo), servidor OpenAI-compatible y UI de telemetria; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: requiere NVMe con `F_NOCACHE` para el streaming de expertos; pesos base de 14,5-22,0 GiB en disco.
- Throughput: 240,5-328,1 tok/s en prefill (pp512) y 28,9-36,4 tok/s en decodificacion segun cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen4-35b-a3b-neon-predictors` (artefactos) | Predictores de 33,22/16,70 MiB; base 35B MoE | No disponible | 28,9-36,4 tok/s decodificacion en M3 Pro; PPL 4,45-5,35 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen4-35B-A3B` (base) | 35B MoE | No disponible | No disponible en esta ficha | No disponible | Hugging Face upstream |
| `mlx-community/Qwen3.5-4B-4bit` | ~4B | No disponible | No disponible | No disponible | Hugging Face |
| `unsloth/Qwen4-35B-A3B-GGUF` | 35B MoE (GGUF) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa de rendimiento frente a alternativas equivalentes de prediccion de routing MoE.

## Limitaciones y advertencias

- El repositorio no contiene los pesos base de Qwen4-35B-A3B; hay que descargarlos de repositorios upstream y repackear localmente con `qwen4-neon repack`.
- Motor especifico de Apple Silicon y Metal: no es portable a CUDA ni a otros backends sin desarrollo adicional.
- La model card esta truncada en la seccion de datos de entrenamiento; no se detallan tokens, composicion del dataset ni proceso de alineacion.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.
- Los predictores asumen Top-8 exacto; desviaciones en el routing podrian degradar el prefetch.
- Requiere NVMe rapido y `F_NOCACHE`; en discos lentos el streaming de expertos puede convertirse en cuello de botella.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos base upstream deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/vanDaniel/qwen4-35b-a3b-neon-predictors
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo auxiliar de origen: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- GGUF upstream: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
