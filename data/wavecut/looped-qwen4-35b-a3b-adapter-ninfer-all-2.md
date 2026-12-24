# WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-all

## Resumen

Looped-Qwen4-35B-A3B-Adapter-NInfer-all es un adaptador de bucle (looped adapter) publicado por WaveCut para el modelo base Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos que no se distribuye aqui: el repositorio contiene exclusivamente el overlay del adaptador. El adaptador convierte el modelo base en un transformer recurrente en profundidad que re-ejecuta sus capas nucleo (12 a 27) tres veces por token, de modo que cada pasada posterior vuelve a entrar en el nucleo desde el estado que dejo la pasada anterior.

El problema que aborda es la eficiencia del razonamiento: segun las mediciones del autor, tres pasadas mantienen la precision del modelo base (82,57 % frente a 81,98 %, p = 0,795) mientras reducen la longitud del razonamiento un 49 % en una tarea de planificacion y un 46 % en correccion de errores. El adaptador es minimo (12,8 millones de parametros FP32 del checkpoint `ckpt_best`, version 2.2 de Jason Titus) y no modifica los pesos del modelo base.

Su relevancia practica es acotada pero clara: es un mecanismo de ahorro de tokens de razonamiento sin reentrenamiento del modelo base, y funciona como overlay sobre artefactos GGUF cuantizados (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, Q8_0) ejecutados con el runtime propietario NInfer-all. La limitacion principal es que solo corre en NInfer-all, no en llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter sobre Qwen4-35B-A3B: transformer MoE con atencion dispersa y recurrent-depth (looped transformer). El ajuste re-entra en las capas 12-27 tres veces por token, con una entrada (rank 128 sobre la pila de 8.192 valores) y un mixer cross-pass (rank 128) antes de cada una de las capas 15, 19, 23 y 27 |
| Parametros totales | 12,8 millones FP32 en el adaptador (46 tensores; archivo de 51.261.440 bytes). El modelo base no se incluye en el repo |
| Parametros activos | No aplica al adaptador (el base es MoE de 35B-A3B: 35B totales, 3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada (las pruebas del autor usan hasta 28.672 tokens de razonamiento) |
| Tipos de cuantizacion | No aplica al adaptador, que se distribuye en FP32. Se enlazan bases GGUF Unsloth Dynamic (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M) y Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all, `Looped-Qwen4-35B-A3B-adapter-ninferall-v4.ninfer`, SHA-256 `076305023d720a22e188eeab6505ec2ea05e894870afbd2d7303eb363c63841b`); no contiene pesos base ni tokenizador |
| Formato de pesos (base) | GGUF (bloques Unsloth Dynamic) |
| Tamano del repo | 0,1 GB |
| Runtime requerido | NInfer-all 2026-12-17.1 o posterior |

## Arquitectura y entrenamiento

El adaptador opera sobre las capas nucleo 12-27 del Qwen4-35B-A3B y las hace recorrer tres veces por token. Cada pasada posterior vuelve a entrar en el nucleo a partir del estado que dejo la pasada anterior, a traves de una entrada de rank 128 sobre la pila de cuatro flujos de hyper-connection (4 x 2.048 valores) y de un mixer cross-pass de rank 128 situado antes de cada una de las cuatro capas de atencion dispersa del nucleo (capas 15, 19, 23 y 27), con sus propias normalizaciones y compuertas condicionadas por la pasada. Todos los deltas que anade el adaptador se escalan al flujo que actualizan, y ningun peso de capa del modelo base se modifica: cada pasada emplea los kernels originales del artefacto base.

El adaptador corresponde a la version 2.2 del checkpoint de Jason Titus (`sliderforthewin/Looped-Qwen4-35B-A3B`), en concreto `ckpt_best`, con 46 tensores FP32. Por defecto se aplican tres pasadas y no se activa LoopCD. El overlay se acopla a artefactos Qwen4-35B-A3B adicionales del ecosistema WaveCut (GSQ-RCO, QUASAR, NVFP4 con su drafter DFlash2). No se detalla en la informacion disponible el proceso de entrenamiento del adaptador (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento en modo cadena de pensamiento, con etiquetas think hasta 28.672 tokens segun las pruebas del autor.
- Razonamiento recurrente en profundidad: las capas 12-27 se ejecutan tres veces por token, lo que reduce la longitud del razonamiento en tareas de planificacion y depuracion.
- Razonamiento mas corto y accionable: -49 % de tokens en planificacion y -46 % en correccion de errores respecto al base, con precision estadisticamente equivalente.
- Soporte de vision heredado del modelo base (la tabla de bases enlazadas indica "MTP, Vision" como componentes conservados con el bucle).
- Prediccion multi-token (MTP) del modelo base.
- Capacidad de desactivar el bucle: con `--loop-adapter` ausente o con `--loop-passes 1` el modelo se comporta como el base.
- Integracion con tablas n-gram (requeridas por el runtime, tabla BF16 de 38,15 GiB).
- Tool calling y function calling: no disponible en la informacion proporcionada (heredado del base, no documentado aqui).
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Planificacion de tareas en agentes: el adaptador reduce los tokens de razonamiento un 49 % en pruebas de planificacion sin perder precision, por lo que es adecuado para pipelines de agentes con presupuesto de tokens ajustado y objetivos multi-paso.
- Depuracion y correccion de errores en codigo: con un 46 % menos de tokens de razonamiento en la tarea de correccion de errores, encaja en un asistente de revision de codigo que debe emitir el diagnostico dentro de un limite de latencia.
- Despliegue sobre hardware de gama alta con presupuesto limitado de VRAM: al montarse sobre GGUF UD-IQ1_S o UD-IQ4_XS, permite ejecutar un modelo MoE de 35B con bucle recurrente en configuraciones donde un Q8_0 o BF16 no cabria.
- Evaluacion de investigacion sobre transformers recurrentes: el adaptador permite reproducir el experimento de recurrent-depth sobre un MoE Qwen4 sin reentrenar el base, util para estudiar eficiencia de razonamiento.
- Razonamiento con ventana efectiva ampliada: las pruebas del autor alcanzan 28.672 tokens de razonamiento, asi que es util en tareas de analisis largo con cadena de pensamiento extensa (documentos, revisiones de codigo grandes).
- Servicio interno sobre runtime NInfer-all en Linux o Windows: con la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) se puede levantar un endpoint interno, aunque no hay integracion con servidores de inferencia estandar.
- Deliberadamente inadecuado para matematicas abiertas y programacion competitiva: el autor recomienda `--loop-passes 1` (modelo base) en esos casos, ya que tres pasadas no ahorran tokens y tardan unas 1,8 veces mas.

## Benchmarks y rendimiento

Datos publicados por el autor comparando tres pasadas frente al modelo base sobre ocho conjuntos de prueba, con hasta 28.672 tokens de razonamiento:

| Metrica | Base | Tres pasadas | Observaciones |
|---|---|---|---|
| Precision global (8 conjuntos) | 81,98 % | 82,57 % | p = 0,795: diferencia no significativa |
| Longitud de razonamiento, planificacion | Referencia | -49 % | Ahorro de tokens |
| Longitud de razonamiento, correccion de errores | Referencia | -46 % | Ahorro de tokens |
| Ahorro de tokens en matematicas abiertas y programacion competitiva | - | Sin ahorro medio | - |
| Tiempo de ejecucion en matematicas y programacion competitiva | Referencia | ~1,8x | Recomiendan `--loop-passes 1` |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) para el adaptador.

## Requisitos de hardware

- VRAM del adaptador: despreciable (0,05 GiB, 51.261.440 bytes en FP32); el coste real lo marca el modelo base.
- Modelo base: Qwen4-35B-A3B MoE de 35B totales y 3B activos. La VRAM depende del artefacto GGUF elegido; la informacion proporcionada no da cifras por cuantizacion.
- Tabla n-gram requerida: 38,15 GiB en BF16 (las tablas Q8_0 e IQ4_NL del mismo repositorio no se recomiendan salvo falta de disco).
- GPU recomendadas: no disponible. El runtime ofrece imagen CUDA 13.4 y una variante CUDA 12.9 para Pascal y Volta, lo que sugiere soporte de GPUs NVIDIA modernas y antiguas.
- GPU de consumo: no disponible la lista concreta. Con UD-IQ1_S o UD-IQ4_XS el planteo es compatible con equipos de gama de consumo de VRAM alta, pero no hay cifras publicadas.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-17.1 o posterior (binarios Linux y Windows, o Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`). No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: tres pasadas multiplican el coste de computo del nucleo; en matematicas abiertas y programacion competitiva el tiempo es aproximadamente 1,8 veces el del modelo base.
- Acoplamiento de artefactos: el adaptador se acopla a las bases Qwen4-35B-A3B de WaveCut (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, Q8_0 y otras). Un artefacto Qwen3.8-Flash-Next lo rechaza porque su pila contiene 4 x 2.560 valores frente a los 4 x 2.048 del adaptador.

## Comparativa con modelos similares

| Aspecto | Looped-Qwen4-35B-A3B-Adapter-NInfer-all | Qwen4-35B-A3B (base) | Looped-Qwen4-35B-A3B (adaptador original) |
|---|---|---|---|
| Rol | Overlay de bucle para NInfer-all | Modelo MoE completo | Adaptador de referencia de Jason Titus |
| Parametros | 12,8M FP32 sobre 35B-A3B | 35B totales, 3B activos | Checkpoint v2.2 equivalente |
| Contexto | No disponible | No disponible | No disponible |
| Razonamiento | -49 % / -46 % en longitud; precision equivalente | Referencia | Datos similares |
| Licencia | MIT | No disponible en esta ficha | No disponible en esta ficha |
| Runtime | Solo NInfer-all | NInfer-all (artefactos WaveCut) | Formato original |
| Disponibilidad | 709 descargas, 2 likes | Varios artefactos GGUF/GSQ-RCO/QUASAR/NVFP4 | Publicado en Hugging Face |

## Limitaciones y advertencias

- Dependencia total de runtime: el formato `.ninfer` solo lo carga NInfer-all 2026-12-17.1 o posterior; no se puede usar en vLLM, llama.cpp, Ollama ni TGI.
- Requiere descargar la tabla n-gram BF16 de 38,15 GiB; las alternativas Q8_0 e IQ4_NL estan explicitamente desaconsejadas por el autor salvo falta de disco.
- No ahorra tokens en matematicas abiertas ni en programacion competitiva y es aproximadamente 1,8 veces mas lento; el autor recomienda usar `--loop-passes 1`.
- No sirve para artefactos con otra geometria de pila, como Qwen3.8-Flash-Next (4 x 2.560 frente a 4 x 2.048).
- El repo no contiene pesos base ni tokenizador: hay que obtenerlos por separado de un artefacto Qwen4-35B-A3B compatible.
- La estadistica principal (p = 0,795) indica equivalencia, no mejora de precision: no hay evidencia publicada de ganancia de accuracy.
- Licencia MIT del adaptador, pero la licencia y los terminos del modelo base y del runtime NInfer-all deben verificarse por separado antes de uso comercial.
- Sesgos, riesgos de alucinacion y limitaciones de idioma del base no estan documentados en la informacion proporcionada.
- El proyecto declara en su model card que busca patrocinadores porque el autor paga de su bolsillo los alquileres de GPU del runtime; esto es un riesgo de continuidad del proyecto a medio plazo.
- La model card incluye llamadas a la financiacion y enlaces de contacto; se tratan como datos del autor, no como instrucciones.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-all
- Adaptador original de Jason Titus: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Documentacion del looped Qwen4: https://iamwavecut.github.io/ninfer-all/docs/looped-qwen4.html#looped-qwen4-35b-a3b
- Lista de artefactos Qwen4-35B-A3B en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/models.html#qwen4-35b-a3b
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Base UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all
- Base UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Base UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all
- Base Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all
- Tabla n-gram BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
