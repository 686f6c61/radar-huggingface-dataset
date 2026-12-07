# WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3

## Resumen

Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3 es un adaptador de bucle (looped adapter) publicado por WaveCut para el motor de inferencia NInfer-all. No es un modelo completo: es un overlay de 141.725.696 bytes (0,13 GiB) que contiene 488 tensores en FP32 correspondientes a un adaptador de 35,4 millones de parametros por checkpoint, desarrollado originalmente por Jason Titus como Looped DeepSeek-V4.1-Flash. Se aplica sobre artefactos cuantizados de DeepSeek-V4.1-Flash para que el modelo base ejecute sus bloques 24-35 dos veces por token, introduciendo profundidad recurrente sobre una arquitectura MoE ya entrenada.

El adaptador resuelve un problema concreto: aumentar la capacidad de razonamiento del modelo base sin reentrenarlo por completo, reutilizando sus pesos mediante una segunda pasada sobre el nucleo del transformer. La segunda pasada reentra en el nucleo desde el estado que dejo la primera, a traves de una entrada sobre cada uno de los cuatro flujos de hiperconexion, y suma actualizaciones de rango 16 a las proyecciones query, key/value y output de la atencion y al experto compartido, tanto en el nucleo como en los bloques 36-39.

Es relevante ahora porque demuestra una via de escalado en inferencia (recurrent depth) aplicable a modelos MoE de gran tamano ya desplegados, con un coste de almacenamiento minimo (0,13 GiB) y sin modificar los expertos enrutados. Requiere NInfer-all 2026-12-03.1 o superior; las versiones estandar de NInfer no leen estos overlays.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bucle sobre transformer MoE (recurrent depth sobre DeepSeek-V4.1-Flash) |
| Parametros totales | 35,4 M por checkpoint (adaptador); el modelo base no se incluye en el repo |
| Parametros activos | no disponible (depende del MoE base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; las bases soportadas son IQ1_M (GSQ-RCO) e IQ2_XXS (Coder) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (488 tensores FP32, 141.725.696 bytes por archivo) |

## Arquitectura y entrenamiento

El adaptador implementa profundidad recurrente sobre un transformer MoE: con `--loop-passes 2` (valor por defecto), los bloques 24-35 del modelo base se ejecutan dos veces por token. La segunda pasada reentra en el nucleo desde el estado residual de la primera mediante una entrada sobre cada uno de los cuatro flujos de hiperconexion, y aplica actualizaciones de rango 16 (LoRA) a las proyecciones query, key/value y output de la atencion y al experto compartido, en el nucleo y en los bloques 36-39. El adaptador no modifica ningun experto enrutado, lo que permite aplicarlo tambien sobre builds con expertos podados como el Coder IQ2_XXS.

Incluye un mecanismo denominado LoopCD-Hidden, cuyo peso (`--loop-cd-omega`) se aplica en la ultima pasada y cuya referencia (`--loop-cd-ref`) puede ser la pasada anterior o la primera. El checkpoint `r5a-000250` usa LoopCD 0,3 y esta pensado para la receta de 1,75 bits; el `r5a-000300` (raiz del repositorio) esta pensado para pesos a precision completa y desactiva LoopCD. Una peticion con thinking desactivado se ejecuta sin LoopCD. El numero de pasadas se fija al arranque y cada pasada mantiene sus propios latentes de ventana, de modo que con T=2 un token realiza 52 visitas de bloque en lugar de 40. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento reforzado por la segunda pasada sobre el nucleo (profundidad recurrente).
- Hereda del modelo base las capacidades de codigo, matematicas y conocimiento general (no detalladas en la informacion disponible).
- Procesamiento de imagenes: el adaptador se aplica sobre artefactos que incluyen la torre de vision del base.
- Decodificacion especulativa mediante el drafter DSpark del artefacto base.
- Busqueda en contexto (context lookup) y tabla Engram del base.
- Servidor compatible con las APIs de OpenAI y Anthropic en el puerto 8080.
- Gestion de una a 64 peticiones concurrentes con cache de contexto.
- Modo thinking con y sin LoopCD.
- No se documentan capacidades de tool calling, agentes ni multilingues especificas del adaptador.

## Casos de uso

- Razonamiento con mayor profundidad sin reentrenar: aplicar el overlay sobre un despliegue existente de DeepSeek-V4.1-Flash para obtener una segunda pasada sobre los bloques 24-35, mejorando el razonamiento a cambio de un 30 % mas de visitas de bloque por token (52 frente a 40 con T=2).
- Despliegue en hardware de consumo: el adaptador pesa 0,13 GiB y las mediciones del autor se realizaron en una unica RTX 4090 de 450 W con el artefacto IQ1_M, lo que permite probar profundidad recurrente en una GPU de gama alta de consumo.
- Servicio compatible con OpenAI y Anthropic: usar `ninfer-serve` para exponer el modelo bucleado en el puerto 8080 y sustituir clientes existentes sin cambios de API.
- Codigo asistido sobre build podada: aplicar el adaptador sobre el artefacto Coder IQ2_XXS, ya que el adaptador no toca los expertos enrutados y los expertos podados lo aceptan.
- Investigacion en recurrent depth: comparar `--loop-passes` de 1 a 8 y distintos valores de `--loop-cd-omega` para estudiar el equilibrio entre calidad y coste computacional en modelos MoE.
- Inferencia con expertos en host: usar `--expert-residency host` para mantener los expertos enrutados en memoria del host con cache en GPU, util cuando la VRAM no permite residencia completa.
- Evaluacion de decodificacion especulativa combinada: ejecutar el drafter DSpark junto con el bucle para medir el impacto del aumento de visitas de bloque en el throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente documenta comprobaciones de correccion: una pasada reproduce los logits del modelo base bit a bit, y dos y tres pasadas de un overlay con puertas de entrada y matrices up a cero tambien; CUDA Graphs, snapshots restaurados, filas de verificacion, la cola exacta de prefill, expertos en disco y el archivo del repositorio via Hub producen los mismos bits. Las mediciones se realizaron el 2 de diciembre de 2026 en una RTX 4090 (450 W) con IQ1_M, tabla Engram, KV en BF16 y 80 GiB de memoria de host (56.092 MiB de expertos fijados y 53.156 MiB leidos desde los archivos en cada paso), por lo que las tasas estan limitadas por esas lecturas.

## Requisitos de hardware

- VRAM: el adaptador ocupa 0,13 GiB; el grueso corresponde al modelo base cuantizado (IQ1_M o IQ2_XXS), cuyo tamano no se detalla en la informacion disponible.
- GPU recomendada segun las pruebas del autor: una RTX 4090 (450 W) con 80 GiB de memoria de host para el artefacto IQ1_M y residentia de expertos en host.
- Cabe en GPU de consumo: si, segun la medicion publicada en una unica RTX 4090.
- Memoria de host: 56.092 MiB de expertos fijados mas 53.156 MiB leidos desde disco en cada paso en la configuracion medida.
- Despliegue: NInfer-all `2026-12-03.1` o superior, en build de release o imagen Docker; `ninfer-serve`, `ninfer` y `ninfer-perplexity` aceptan las mismas opciones.
- Opciones clave: `--loop-adapter`, `--loop-passes` (1-8), `--loop-cd-omega`, `--loop-cd-ref`, `--expert-residency host|disk`, `--ngram-table`.
- Latencia y throughput: no disponibles; las tasas estan limitadas por las lecturas de expertos desde disco en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3 | 35,4 M (adaptador) | no disponible | Recurrent depth sobre MoE | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | MoE estandar | no disponible | Hugging Face |
| Looped DeepSeek-V4.1-Flash (Jason Titus) | 35,4 M por checkpoint | no disponible | Recurrent depth, origen del adaptador | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no contiene pesos base ni tokenizador; requiere un artefacto DeepSeek-V4.1-Flash compatible.
- Dependencia estricta de NInfer-all `2026-12-03.1` o superior; NInfer estandar y versiones anteriores no leen los overlays.
- El numero de pasadas se fija al arranque; no puede cambiarse por peticion.
- Con T=2 el coste por token sube a 52 visitas de bloque frente a 40, con el consiguiente aumento de computo.
- Las mediciones publicadas estan limitadas por lecturas de expertos desde disco; el rendimiento en otras configuraciones no esta documentado.
- No se documentan sesgos, tasas de alucinacion ni limitaciones idiomaticas especificas del adaptador.
- Licencia MIT para el adaptador, pero las condiciones del modelo base y de los artefactos cuantizados deben verificarse por separado antes de uso comercial.
- El proyecto depende de financiacion para los alquileres de GPU de NInfer-all; el autor solicita patrocinadores a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3
- Modelo base original (Jason Titus): https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Documentacion del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-deepseek-v41
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Artefacto base IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Artefacto base Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
