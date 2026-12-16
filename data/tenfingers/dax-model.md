# tenfingers/dax-model

## Resumen

`tenfingers/dax-model` es un repositorio de Hugging Face que agrupa dos adaptaciones GGUF especializadas en la generacion, optimizacion y depuracion de DAX para Power BI y Microsoft Fabric. El autor, `tenfingers`, las publica como modelos "clean-room" bajo licencia Apache-2.0, orientados a ejecucion local sin salida de datos (zero data egress). El artefacto principal es un LoRA de atencion de 77 MiB (`r=32`) pensado para aplicarse sobre `Qwen4-35B-A3B` en formato GGUF, acompanado de un modelo autonomo fusionado y cuantizado en `Q4_K_M` de 2,33 GiB derivado de `Qwen3-4B`.

La propuesta es acotada pero muy especifica: en lugar de un asistente generalista, ambos artefactos ensenan al modelo base a reescribir medidas DAX lentas, a aplicar patrones de Storage Engine (`KEEPFILTERS`, `VAR`), a manejar calendarios fiscales australianos de julio a junio, relaciones de fecha inactivas (`USERELATIONSHIP`), tablas de presupuesto con `TREATAS`, participaciones con `ALLSELECTED` y snapshots semiaditivos, con una restriccion explicita de evitar `IFERROR`/`ISERROR`.

Es relevante ahora porque demuestra un patron de especializacion barata por LoRA sobre modelos abiertos para un dominio tecnico vertical, con evaluaciones ciegas y verificacion contra Microsoft Fabric Tabular en vivo, y porque el LoRA de 77 MiB modifica solo el 0,1% de los pesos del modelo base, lo que reduce drasticamente el coste de distribucion y de inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelos base Qwen4-35B-A3B y Qwen3-4B); LoRA de atencion con rango `r=32` sobre el flagship |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el LoRA flagship ocupa 77 MiB y el starter fusionado 2,33 GiB) |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens en los comandos de ejemplo de `llama-server` (`-c 8192`) |
| Tipos de cuantizacion | GGUF: `Q4_K_M` (starter fusionado), `UD-Q4_K_M` y `UD-IQ4_XS` (flagship con LoRA) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LoRA GGUF de un solo archivo y GGUF fusionado) |

## Arquitectura y entrenamiento

El flagship es un adaptador LoRA de atencion de 77 MiB con rango `r=32` que se aplica en tiempo de inferencia sobre `Qwen4-35B-A3B` en GGUF mediante la opcion `--lora` de `llama.cpp`. El starter es un `Qwen3-4B` fusionado con el adaptador y cuantizado a `Q4_K_M` en un unico archivo de 2,33 GiB. El autor indica que el LoRA de 77 MiB edita aproximadamente el 0,1% de los pesos del modelo base.

El entrenamiento se realizo sobre modelos semanticos sinteticos "clean-room" y recompensas verificables de ejecucion DAX, sin modelos de clientes ni datasets propietarios. El autor menciona un proceso de RL (los nombres de archivo incluyen `_rl` y `_v3_rl`), aunque no detalla el algoritmo, el numero de tokens de entrenamiento ni la composicion exacta del dataset. Las evaluaciones se describen como examenes ciegos sobre conjuntos retenidos, con separacion declarada entre pools de entrenamiento y test, y las pruebas de nivel 3 se ejecutaron en vivo contra Microsoft Fabric Tabular (region AU East).

## Capacidades

- Generacion y autoria de medidas DAX para Power BI y Microsoft Fabric.
- Optimizacion de rendimiento: reescritura de `FILTER(Fact, ...)` y `SUMX(..., IF(...))` hacia patrones de Storage Engine con `KEEPFILTERS` y `VAR` sin romper slicers externos.
- Depuracion y correccion de sintaxis DAX, con una tasa declarada de sintaxis valida del 95% en el starter y del 99-100% en el flagship.
- Manejo de calendarios fiscales australianos julio-junio (`"6/30"`), relaciones de fecha inactivas con `USERELATIONSHIP`, tablas de presupuesto con `TREATAS`, participaciones con `ALLSELECTED` y snapshots semiaditivos.
- Restriccion aprendida: cero violaciones de `IFERROR`/`ISERROR` en los benchmarks de nivel 2 y capacidad de abstenerse cuando una medida ya es optima o cuando la columna solicitada no existe en el modelo.
- Generacion de texto en ingles; no se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Optimizacion de medidas lentas en modelos semanticos de Power BI: el modelo reescribe `FILTER` y `SUMX` con `IF` anidados hacia `KEEPFILTERS` y `VAR`, reduciendo el trabajo del Storage Engine y manteniendo el comportamiento de los slicers externos.
- Autoria de DAX empresarial en Microsoft Fabric: genera medidas para calendarios fiscales julio-junio, relaciones inactivas con `USERELATIONSHIP` y comparativas con `TREATAS` sobre tablas de presupuesto, un patron recurrente en empresas australianas.
- Revision de codigo DAX en pipelines internos: el harness local incluido en `dax_eval/` detecta trampas conocidas, como envolver funciones de time-intelligence con `KEEPFILTERS`, lo que permite usarlo como paso de validacion previo a produccion.
- Asistencia local con cero salida de datos: al ejecutarse con `llama.cpp` en CPU (4,89 tok/s en 2 nucleos para el starter), es adecuado para entornos con requisitos estrictos de confidencialidad donde no se pueden enviar modelos semanticos a servicios en la nube.
- Generacion de medidas para informes financieros semiaditivos: snapshots de saldos o inventarios donde la agregacion no es aditiva en el tiempo.
- Formacion y onboarding de analistas: el starter de 2,33 GiB cabe en portatiles modestos y sirve para ensenar patrones DAX correctos con retroalimentacion inmediata y validacion de sintaxis local.

## Benchmarks y rendimiento

Resultados declarados por el autor, procedentes de examenes ciegos sobre conjuntos retenidos. El nivel 3 se ejecuto en vivo contra Microsoft Fabric Tabular (AU East).

Flagship: LoRA de 77 MiB sobre `Qwen4-35B-A3B`

| Suite | `Qwen4-35B-A3B` sin entrenar | + LoRA (`UD-Q4_K_M`) | + LoRA (`UD-IQ4_XS`, 4 nucleos) |
|---|---:|---:|---:|
| Nivel 1 (100 tareas de optimizacion y autoria BI) | 49/100 (49%) | 92/100 (92%, 100% sintaxis, 30/30 autoria) | 91/100 (87% Pass@1, 99% sintaxis) |
| Nivel 2 (60 medidas DAX empresariales) | 24/60 (40,0%) | 48/60 (80,0%, 100% sintaxis, 0 `IFERROR`) | 48/60 (80,0%, 73,3% Pass@1, 0 `IFERROR`) |
| Nivel 3 Sealed-300 (Fabric en vivo) | 55/300 estricto / 171/300 worlds (`102/300` cutoffs) | 80/300 estricto / 183/300 worlds (`0/300` cutoffs, 3,77x mas rapido) | n/a |

Starter: `Qwen3-4B` fusionado en `Q4_K_M`

| Suite | `Qwen3-4B` sin entrenar | Starter DAX (`Q4_K_M`) |
|---|---:|---:|
| Nivel 1 (100 tareas de optimizacion y autoria BI) | 43/100 (43%) | 71/100 Pass@1 (80/100 con comprobacion de sintaxis local, 95% sintaxis valida) |

Rendimiento en CPU declarado: el flagship con `UD-IQ4_XS` en 4 nucleos alcanza 8,29 tok/s, 23,23 GiB de RAM pico y 18,94 s de latencia media en caliente; el starter en 2 nucleos alcanza 4,89 tok/s, 4,45 GiB de RAM pico y 0 cutoffs.

## Requisitos de hardware

- Flagship con LoRA: el autor reporta 23,23 GiB de RAM pico en CPU con `UD-IQ4_XS`, por lo que se recomienda un equipo con al menos 24-32 GiB de RAM si se ejecuta en CPU. No se publican requisitos de VRAM.
- Starter fusionado: 4,45 GiB de RAM pico en CPU con `Q4_K_M`; cabe en portatiles con 8 GiB de RAM.
- GPU: no se documentan GPU recomendadas ni configuraciones con offload (`-ngl 0` en el ejemplo del starter sugiere ejecucion en CPU). No disponible informacion sobre A100, H100 o RTX 4090.
- Despliegue: `llama.cpp` mediante `llama-server`, con `-c 8192`, `-fa on` para flash attention en el flagship y `--lora` para cargar el adaptador. No se documentan otras opciones como vLLM, Ollama o TGI.
- Throughput y latencia: 8,29 tok/s y 18,94 s de latencia media en caliente (flagship, 4 nucleos, `UD-IQ4_XS`); 4,89 tok/s (starter, 2 nucleos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento DAX declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tenfingers/dax-model` (flagship, LoRA 77 MiB sobre Qwen4-35B-A3B) | No disponible (LoRA de 77 MiB) | 8192 tokens | 92/100 nivel 1; 80/300 estricto en Sealed-300 | Apache-2.0 | GGUF en Hugging Face |
| `tenfingers/dax-model` (starter, Qwen3-4B fusionado `Q4_K_M`) | No disponible (2,33 GiB en `Q4_K_M`) | 8192 tokens | 71/100 Pass@1 en nivel 1 | Apache-2.0 | GGUF en Hugging Face |
| `Qwen4-35B-A3B` sin adaptar | No disponible | No disponible | 49/100 nivel 1; 24/60 nivel 2; 55/300 estricto en nivel 3 | Apache-2.0 (segun el autor) | GGUF en Hugging Face (`unsloth/Qwen4-35B-A3B-GGUF`) |
| `Qwen3-4B` sin adaptar | No disponible | No disponible | 43/100 nivel 1 | Apache-2.0 (segun el autor) | Hugging Face (`Qwen/Qwen3-4B`) |

No se han identificado en la informacion disponible otros modelos especializados en DAX para Power BI con los que comparar directamente.

## Limitaciones y advertencias

- El LoRA flagship edita solo el 0,1% de los pesos de `Qwen4-35B-A3B`; el autor reconoce que los casos limite no vistos del motor SQLBI se estancan en torno al 61% de worlds en vivo (26,7% estricto) en Sealed-300.
- Riesgo de alucinacion en DAX: el propio autor advierte de validar siempre las medidas generadas contra el modelo semantico real antes de desplegarlas en produccion.
- Restriccion tecnica documentada: nunca usar `KEEPFILTERS` alrededor de funciones de time-intelligence; el harness `dax_eval/` detecta esta y otras trampas comunes.
- Cobertura idiomatica limitada al ingles; no se declara soporte de otros idiomas.
- Contexto de ejemplo de 8192 tokens; no se documenta una ventana mayor.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- La licencia Apache-2.0 permite uso comercial, pero hereda las condiciones de los modelos base `Qwen4-35B-A3B` y `Qwen3-4B`; conviene verificar las licencias upstream antes de un despliegue comercial.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenfingers/dax-model
- Modelo base flagship (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base starter: https://huggingface.co/Qwen/Qwen3-4B
- `llama.cpp` (runtime recomendado): https://github.com/ggml-org/llama.cpp
