# qwegnai/Qwen3.8-27B-DFlash2-hq4g32

## Resumen

`qwegnai/Qwen3.8-27B-DFlash2-hq4g32` es un paquete de pesos cuantizado en formato nativo QWP1 (`Tile16_W4A8_G64` RTN) de un modelo borrador (*draft model*) de decodificación especulativa denominado DFlash2, derivado de `incoai/Qwen3.8-27B-DFlash2`. Lo publica el usuario `qwegnai` y está pensado para usarse junto al modelo objetivo `qwegnai/Qwen3.8-27B-QWP_4` dentro del runtime Qwegn, de modo que el borrador proponga tokens que el modelo grande verifica, acelerando la decodificación sin alterar el resultado.

El borrador emplea una arquitectura de difusión por bloques de 5 capas (`DFlash2DraftModel`) con 5120 dimensiones ocultas, 17408 de capa intermedia, GQA con 32 cabezas Q y 8 KV, y un vocabulario de 248.320 tokens. El paquete ocupa 1,27 GiB en disco (`model.qwp`, 81 tensores) y se distribuye bajo licencia Apache-2.0. Su relevancia actual radica en que permite acelerar la inferencia en Apple Silicon (M1–M6, Metal 4) con paridad bit-exacta frente a la decodificación serial del modelo objetivo, algo poco habitual en cuantizaciones de 4 bits.

La ficha describe un artefacto de cuantización, no un modelo base entrenado desde cero: todas las capacidades de generación provienen del modelo objetivo `Qwen3.8-27B`, y el borrador solo interviene en el bucle de decodificación especulativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (borrador de difusión por bloques, 5 capas), familia `qwen3` |
| Parámetros totales | no disponible (el paquete contiene 81 tensores; 36 proyecciones `w4a8_g64` y 45 tensores BF16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | borrador para un objetivo de 262.144 tokens (`--lsa-mode auto` aplica LSA en las 16 capas de atención completa del objetivo) |
| Tipos de cuantización | INT4 afín en base estándar `Tile16_W4A8_G64` RTN, group size 64, `clip_search = false`; resto de tensores en BF16 |
| Idiomas soportados | no disponible (heredados del modelo objetivo, no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | QWP1 (`model.qwp` + `manifest.json`); no es `safetensors`, `GGUF` ni `MLX` |

Datos adicionales del paquete: tamaño de `model.qwp` de 1.361.955.339 bytes, SHA-256 `74671fba404949554b3e9a7263e9168a98ad32c8dbc9430f6471a9e2a995a94f`, commit del modelo base `015e795645c74b1a0eeef3b570031fb62e769bc5`, tamaño del repositorio 2,9 GB, 150 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El componente cuantizado es un borrador de difusión por bloques de 5 capas con 5120 de dimensión oculta, 17408 de dimensión intermedia, atención GQA con 32 cabezas de consulta y 8 de clave/valor, y vocabulario de 248.320 tokens. Su función es proponer secuencias de tokens candidatos (ventana de borrador configurable, `--dflash-window 4` en el ejemplo de la model card) que el modelo objetivo `Qwen3.8-27B` valida en una sola pasada, reduciendo el número de pasos autorregresivos necesarios.

La cuantización aplicada es `Tile16_W4A8_G64` RTN: pesos INT4 con escala afín en base estándar, agrupados de 64 en 64, sin búsqueda de recorte (`clip_search = false`), y activaciones en INT8 (W4A8). Se cuantizan 36 proyecciones y se mantienen en BF16 45 tensores (códecs de selectores, kernels de convolución y normalizaciones). La model card no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO: esa información corresponde al modelo base `incoai/Qwen3.8-27B-DFlash2`, no publicada en esta ficha.

La innovación técnica destacable es la paridad bit-exacta declarada frente a la decodificación serial del objetivo (hash `sha=f02cfbdbfe153899`), con cero asignaciones en estado estacionario y cero fallos de PSO tras el congelado, lo que permite usar decodificación especulativa sin comprometer la reproducibilidad de la salida.

## Capacidades

- Generación de texto como borrador de decodificación especulativa para el modelo objetivo `Qwen3.8-27B`.
- Aceleración de la decodificación: incremento medido del 22,7 % en throughput emparejado a 2K de contexto (de 54,82 a 67,28 tok/s) frente al par anterior `HQ4_G32`.
- Paridad bit-exacta con la decodificación serial del objetivo en modo greedy.
- Soporte de contexto largo: borrador para un objetivo de 262.144 tokens, con LSA aplicada en las 16 capas de atención completa del objetivo.
- Ejecución nativa en Apple Silicon (M1–M6) mediante kernels Metal 4; los chips Apple10 (M5 y posteriores) usan kernels INT8 NAX.
- No incluye capacidades propias de visión, audio, tool calling ni razonamiento: esas funciones residen en el modelo objetivo, no en el borrador.

## Casos de uso

- Inferencia local acelerada en Mac: emparejando este paquete con `qwegnai/Qwen3.8-27B-QWP_4` en Qwegn `v0.56.0+` se obtiene un 22,7 % más de throughput a 2K de contexto, útil para asistentes interactivos en equipos Apple Silicon con memoria unificada de 128 GB o superior.
- Generación de código en local con contexto largo: el borrador cubre objetivos de hasta 262.144 tokens, lo que permite mantener repositorios completos en contexto y acelerar la generación sin cambiar la salida del modelo grande.
- Pipelines reproducibles: la paridad bit-exacta con la decodificación serial hace que el par sea adecuado para entornos donde se exige determinismo (evaluaciones, tests de regresión, generación de artefactos firmados).
- Servicio de texto con requisitos de latencia: el ahorro de pasos autorregresivos reduce la latencia percibida en respuestas largas, un escenario típico de atención al cliente o resumen de documentos extensos.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de `Tile16_W4A8_G64` frente a `HQ4_G32` en el mismo hardware (M5 Max, 128 GB, 585 GB/s de DRAM).
- Despliegue en estaciones de trabajo con memoria unificada ajustada: el paquete añade solo 1,27 GiB sobre los 17,47 GiB del objetivo, con un delta de huella de pesos de -0,93 GiB respecto a la configuración anterior.
- Investigación sobre decodificación especulativa: el par permite estudiar el equilibrio entre ventana de borrador (`--dflash-window`), tasa de aceptación y throughput en kernels Metal 4.

## Benchmarks y rendimiento

| Métrica | Par anterior `HQ4_G32` | Par `Tile16_W4A8_G64` RTN (este paquete) | Ganancia |
|---|---|---|---|
| Throughput de decodificación emparejado (2K) | 54,82 tok/s | 67,28 tok/s | +22,7 % |
| Delta de huella de pesos del objetivo | Línea base | -0,93 GiB | Menor huella UMA |
| Paridad greedy frente al objetivo serial | — | Bit-exacta (`sha=f02cfbdbfe153899`) | 0 asignaciones estacionarias, 0 fallos PSO |

Medición realizada en un Apple M5 Max (`Mac17,6`, CPU de 18 núcleos, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, 585 GB/s de DRAM, 950 GB/s de SLC, macOS 26.2 o superior), con A/B intercalado, `ctx2k`, `T=0`, KV en `q4`, `--no-load-vision` y `allocs=0`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 1,27 GiB para el borrador más 17,47 GiB para el modelo objetivo `Qwen3.8-27B-QWP_4` en memoria unificada; el par anterior ocupaba 0,93 GiB más.
- GPU recomendadas: Apple Silicon M1–M6; los chips Apple10 (M5 y posteriores) ejecutan kernels INT8 NAX de Metal 4. No se contemplan GPU NVIDIA o AMD en la documentación.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el objetivo (la medición de referencia usa 128 GB).
- Opciones de despliegue: runtime Qwegn `v0.56.0+` (comando `qwg serve` con `--dflash-draft-pack` y `--dflash-window`); descarga mediante `qwg pull` o la CLI de Hugging Face (`hf download`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato QWP1 no es GGUF ni safetensors.
- Latencia y throughput: 67,28 tok/s de decodificación emparejada a 2K de contexto en M5 Max con 128 GB; el rendimiento variará según chip, memoria y temperatura.
- Sistema operativo: macOS 26.2 o superior recomendado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|---|
| `qwegnai/Qwen3.8-27B-DFlash2-hq4g32` (este) | Borrador de decodificación especulativa | no disponible (81 tensores, 1,27 GiB) | Objetivo de 262.144 tokens | 67,28 tok/s emparejado en M5 Max | Apache-2.0 | QWP1 |
| `qwegnai/Qwen3.8-27B-DFlash2-QWP_4` | Borrador, cuantización `Tile16_W4A8_G64` | no disponible | Objetivo de 262.144 tokens | 67,28 tok/s (par actual) | Apache-2.0 | QWP1 |
| `qwegnai/Qwen3.8-27B-QWP_4` | Modelo objetivo | 27B (según nombre) | 262.144 tokens | Modelo verificado por el borrador | Apache-2.0 | QWP1 |
| `incoai/Qwen3.8-27B-DFlash2` | Borrador sin cuantizar | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de modelos comparables de otros ecosistemas (por ejemplo, borradores en GGUF o MLX) en la información proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo autónomo: sin el objetivo `Qwen3.8-27B-QWP_4` y el runtime Qwegn no produce texto.
- Formato propietario QWP1: no carga en vLLM, llama.cpp, Ollama, TGI ni MLX, lo que limita su portabilidad fuera de Qwegn.
- Dependencia de hardware Apple Silicon y macOS 26.2 o superior; no hay soporte documentado para GPU NVIDIA o AMD.
- Requiere Qwegn `v0.56.0+` con kernels `Tile16_W4A8_G64`; versiones anteriores no son compatibles.
- Los datos de rendimiento provienen de una única medición en M5 Max con 128 GB y pueden variar según chip, memoria y temperatura.
- La cuantización INT4 puede degradar la tasa de aceptación del borrador respecto al modelo sin cuantizar; la model card no publica esa métrica.
- No se declaran idiomas soportados ni sesgos conocidos en la información disponible.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar las condiciones del modelo objetivo y del runtime Qwegn para uso comercial.
- El borrador no tiene sidecar LSA propio; el gráfico de escalado LSA de 64K a 1M corresponde a mediciones históricas del objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-DFlash2-hq4g32
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Modelo objetivo emparejado: https://huggingface.co/qwegnai/Qwen3.8-27B-QWP_4
- Borrador QWP_4: https://huggingface.co/qwegnai/Qwen3.8-27B-DFlash2-QWP_4
- Repositorio Qwegn: https://github.com/qwegnai/qwegn
