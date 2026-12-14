# scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8

## Resumen

`scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8` es un modelo borrador (draft model) para decodificacion especulativa, pre-cuantizado en formato Q8 y empaquetado en el layout nativo de Apple Silicon Metal 4 NAX (`.miv` v2). Lo publica el usuario scoltzero como componente complementario del modelo objetivo `scoltzero/Qwen4-35B-A3B-MIVFP4e`, y deriva del checkpoint `RadixArk/Qwen4-35B-A3B-Dflash2`, que a su vez se apoya en la familia Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador).

Su proposito no es generar texto de forma autonoma, sino acelerar la inferencia del modelo objetivo mediante decodificacion especulativa DFlash2 dentro del motor `ninfer-metal` (C++20 / Objective-C++ / Metal 4 para Apple M5+). Es relevante ahora porque permite ejecutar un MoE de 35B en un Mac con Apple Silicon M5 Ultra (80 GPU / 256 GiB de memoria unificada) con velocidades medidas de hasta 395,4 tok/s en cargas de codigo y matematicas, y de 458,3 tok/s agregados con concurrencia B=4, reduciendo ademas la huella de memoria al omitir el modulo MTP embebido del modelo objetivo.

El artefacto ocupa 524,08 MiB (549.538.304 bytes) en un unico fichero `model.miv`, con licencia Apache 2.0, y esta pensado exclusivamente para el ecosistema `ninfer-metal` en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador DFlash2 para decodificacion especulativa sobre Qwen4-35B-A3B (MoE); `is_causal: true`, `sliding_window: 2048`, `block_size: 8`, taps en capas `[19, 23, 27, 31, 35]` |
| Parametros totales | No disponible (el identificador del modelo base indica 35B-A3B, pero no se detalla el tamano del borrador) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventana deslizante configurada de 2048 tokens en el borrador) |
| Tipos de cuantizacion | Q8 affine por grupos de 64 (`oq_affine_q8_g64_bf16_v1`), 8,5 bpw, SQNR de 45,188 dB; 45 tensores sensibles en `direct_bf16_v1` sin perdida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.miv` v2 (layout `oq_nax_lane_g64_v2` pre-tiled para Metal 4 NAX), junto con `config.json`, `model_pack.json`, `model.miv.conversion.json` y `REVISION` |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa DFlash2 disenado para emparejarse con el modelo objetivo `Qwen4-35B-A3B-MIVFP4e`. Se han cuantizado a Q8 affine por grupos de 64 las 36 matrices de proyeccion grandes (`fc` y las proyecciones `q/k/v/o_proj` y `gate/up/down_proj` de 5 capas), mientras que los 45 tensores restantes (RMSNorms, `attention_conv.*`, `mlp_conv.*` y proyecciones/codebooks de `candidate_selector.*`) se mantienen en BF16 sin perdida. No se aplica la rotacion SpinQuant R1 (`spinquant_r1_applied: false`) porque el modelo objetivo Qwen4-35B-A3B-MIVFP4e la omite debido a las 4-stream Hyper-Connections (`qwen4_exp_hyper_connections`); de este modo el borrador conserva coordenadas ocultas sin rotar compatibles con el checkpoint objetivo.

El contrato SpecForge de Qwen4 configura el borrador con `is_causal: true`, ventana deslizante de 2048, tamano de bloque 8 y captura de caracteristicas post-PLE `norm` en las capas objetivo `[19, 23, 27, 31, 35]` (segun SpecForge / SGLang PR `#55681`). Al activar `--spec-backend dflash2` en `ninfer-metal`, el motor omite la carga del modulo `1L MTP` embebido en el modelo objetivo y del pool KV compartido de MTP, lo que reduce de forma significativa la huella de memoria unificada (UMA). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO del borrador.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa DFlash2 emparejada con `Qwen4-35B-A3B-MIVFP4e`.
- Generacion de texto autoregresiva asistida por borrador (el modelo objetivo cubre razonamiento, codigo y matematicas; el borrador propone tokens candidatos).
- Soporte de cadenas de pensamiento (etiquetas think) heredadas del modelo objetivo Qwen4, con velocidades medidas de 264,1 tok/s en la fase de razonamiento y 278,3 tok/s en la respuesta.
- Integracion con tool calling y flujos tipo agente (el benchmark W3 reporta 11/11 de exito en Tool-JSON con Claude Code).
- Ejecucion nativa en Apple Silicon bajo Metal 4 NAX mediante el motor `ninfer-metal`.
- Reduccion de la huella UMA al sustituir el modulo MTP embebido del modelo objetivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servidor de inferencia local en Mac M5 Ultra: desplegar `ninfer-metal-serve` con `--spec-backend dflash2` y `--draft-dir` apuntando a este borrador para acelerar un Qwen4-35B-A3B cuantizado a MIVFP4e, obteniendo hasta 395,4 tok/s en cargas de codigo y matematicas.
- Asistentes de programacion con tool calling: el benchmark W3 con Claude Code reporta 180,3 ms de TTFT en seguimientos, 90,9 % de aciertos en cache L3 y 12,3 s de tiempo total con 11/11 en Tool-JSON, lo que lo hace adecuado para agentes de edicion de codigo con multiples llamadas a herramientas.
- Razonamiento con cadena de pensamiento interactivo: la fase de thinking a `temp=0.6` mantiene 264,1 tok/s con una brecha maxima de 18,2 ms, util para chat de razonamiento de baja latencia en local.
- Generacion determinista reproducible: con `temp=0.0` se miden 200,7 tok/s en modo autoregresivo y 488,3 tok/s con especulacion DFlash2-Q8, adecuado para tareas de extraccion estructurada o evaluacion reproducible.
- Servicio multiusuario en estacion de trabajo: con concurrencia B=4 se alcanzan 458,3 tok/s agregados (120,1 tok/s por flujo) con 72,68 GiB de pico UMA, viable para equipos pequenos que comparten un Mac Studio o similar.
- Prototipado de pipelines de agentes multi-paso en local: al omitir el modulo MTP del modelo objetivo, se libera memoria unificada que puede destinarse a mayor contexto KV o a otros procesos en la misma maquina.
- Evaluacion comparativa de decodificacion especulativa: el par MIVFP4e + DFlash2-Q8 sirve como referencia reproducible para medir ganancias de especulacion frente al modo autoregresivo puro.

## Benchmarks y rendimiento

Resultados medidos en Apple M5 Ultra (80 GPU / 256 GiB), emparejado con `Qwen4-35B-A3B-MIVFP4e`:

| Carga / metrica | Resultado medido (MIVFP4e + DFlash2-Q8) |
|---|---|
| Codigo y matematicas (`W1`) | 395,4 tok/s |
| Cadena de pensamiento `temp=0.6` (`W2`) | 264,1 tok/s en etiquetas think / 278,3 tok/s en respuesta (267,1 tok/s global) · brecha maxima de 18,2 ms |
| Claude Code tool-call + thinking (`W3`) | 180,3 ms TTFT de seguimiento (90,9 % de aciertos en L3) · 12,3 s de tiempo total (11/11 en Tool-JSON) |
| Linea base determinista `temp=0.0` (`W4`) | 200,7 tok/s autoregresivo / 488,3 tok/s especulativo (DFlash2-Q8) |
| Concurrencia recomendada (`B=4`) | 458,3 tok/s agregados (120,1 tok/s por flujo) · 72,68 GiB de pico UMA |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon M5 Ultra o superior con Metal 4 y soporte NAX; los benchmarks se han verificado en una configuracion de 80 GPU y 256 GiB de memoria unificada.
- VRAM/UMA: el borrador ocupa 524,08 MiB en disco; el pico medido del par completo con concurrencia B=4 es de 72,68 GiB de UMA.
- GPU recomendadas: Apple M5 Ultra (verificado). No hay datos para M1, M2, M3 o M4, ni para GPU NVIDIA o AMD, ya que el formato `.miv` v2 es especifico de Metal 4 NAX.
- Cabe en GPU de consumo: no aplica en el sentido habitual; requiere Apple Silicon M5+ con memoria unificada suficiente para el modelo objetivo y el borrador.
- Opciones de despliegue: exclusivamente `ninfer-metal` (C++20 / Objective-C++ / Metal 4), mediante `ninfer-metal-serve` y el script `serve/scripts/start_ninfer_serve.sh`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 180,3 ms de TTFT de seguimiento en tool calling, 395,4 tok/s en codigo y matematicas, 488,3 tok/s especulativos en modo determinista y 458,3 tok/s agregados con B=4.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| `scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8` | Borrador especulativo DFlash2 | No disponible (base 35B-A3B) | Ventana deslizante 2048 en el borrador | Apache 2.0 | `.miv` v2 / `ninfer-metal` | Q8 8,5 bpw, 524,08 MiB, solo Apple M5+ |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Borrador especulativo DFlash2 | No disponible | No disponible | No disponible | No disponible | Checkpoint origen del que deriva esta cuantizacion |
| `scoltzero/Qwen4-35B-A3B-MIVFP4e` | Modelo objetivo MoE | 35B totales / 3B activos (segun nomenclatura) | No disponible | Apache 2.0 (heredada del base Qwen4) | `.miv` v2 / `ninfer-metal` | Modelo emparejado; sin SpinQuant R1 por Hyper-Connections |
| `Qwen/Qwen4-35B-A3B` | Modelo base MoE | 35B totales / 3B activos (segun nomenclatura) | No disponible | Apache 2.0 | Safetensors (no confirmado en la informacion) | Upstream original de la familia |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa de benchmarks.

## Limitaciones y advertencias

- El modelo es un borrador especulativo: no esta pensado para generar texto de forma autonoma y solo tiene sentido emparejado con `Qwen4-35B-A3B-MIVFP4e` bajo `ninfer-metal`.
- Dependencia total de hardware Apple M5+ con Metal 4 NAX; el formato `.miv` v2 no es portable a otras plataformas.
- La omision de SpinQuant R1 es intencionada para coincidir con el modelo objetivo; usar este borrador con un objetivo que si aplique R1 romperia la compatibilidad de coordenadas.
- La cuantizacion Q8 introduce una perdida medida de 45,188 dB de SQNR en las 36 matrices grandes; los 45 tensores sensibles se mantienen en BF16 para mitigar el impacto.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; dependen en ultima instancia del modelo objetivo.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; conviene verificar las condiciones del checkpoint base `RadixArk/Qwen4-35B-A3B-Dflash2` y de `Qwen/Qwen4-35B-A3B`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de los resultados.
- Los benchmarks publicados corresponden a una unica configuracion (M5 Ultra, 80 GPU, 256 GiB) y a cargas concretas; no hay datos de latencia o throughput en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8
- Modelo base (origen del borrador): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo emparejado: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e
- Modelo upstream Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia `ninfer-metal`: https://github.com/scoltzero/ninfer-metal
- Script de cuantizacion: https://github.com/scoltzero/ninfer-metal/tree/main/encoder
- Empaquetador de artefactos: https://github.com/scoltzero/ninfer-metal/tree/main/packer
- Referencia SpecForge / SGLang PR `#55681`: no se proporciona URL directa en la informacion disponible
