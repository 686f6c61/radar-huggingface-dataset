# WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3

## Resumen

Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3 es un adaptador de bucle (loop adapter) publicado por WaveCut para el modelo base Qwen/Qwen3.8-Flash-Next, derivado del trabajo Looped Qwen3.8-Flash-Next de sliderforthewin (Jason Titus). No es un modelo completo: es una superposicion (overlay) de 0,26 GiB que se acopla en tiempo de arranque a un artefacto cuantizado de Qwen3.8-Flash-Next y hace que las capas centrales 16-31 se ejecuten dos veces por token, reentrando en el nucleo desde el estado que dejo la primera pasada.

El adaptador anade mezcladores de entrada y entre pasadas sobre la pila de hyper-connection de cuatro flujos, y actualizaciones de bajo rango a las proyecciones del nucleo, al router MoE y al experto compartido. Su relevancia es practica: permite probar razonamiento recursivo (recurrent depth) sobre un MoE grande sin reentrenar el modelo base, a cambio de un coste de computo adicional por token.

La pega principal es la portabilidad: el artefacto solo funciona con NInfer-all, el fork de NInfer de iamwavecut (version 2026-12-02.2 o superior), y no con NInfer upstream. El modelo base Qwen3.8-Flash-Next es un MoE de arquitectura hibrida con Gated DeltaNet y atencion dispersa, segun se deduce de las proyecciones que el adaptador modifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bucle sobre transformer MoE hibrido (Gated DeltaNet + atencion dispersa) con recurrent depth en capas 16-31 |
| Parametros totales | 70,2 M en FP32 (solo el adaptador); el modelo base no se incluye |
| Parametros activos | No aplica al adaptador (el base es MoE; numero de activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al adaptador (FP32); los bases soportados usan GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S y UD-IQ3_XXS |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (un unico fichero de 277.118.976 bytes, SHA-256 `c3115093505b87f9638e48329715272d43fbac0e2453a05789385a0e0e495d69`) |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente: las capas 16-31 del modelo base se ejecutan dos veces por token. La segunda pasada reentra en el nucleo desde el estado residual de la primera mediante un mezclador de entrada (rank 128 sobre la pila de hyper-connection de 10.240 valores) y un mezclador entre pasadas antes de cada una de las 16 capas del nucleo (rank 128). Ademas, aplica actualizaciones de bajo rango (rank 16, alpha 32) a las proyecciones `qkv`, `z`, `a`, `b` y de salida del Gated DeltaNet, a las proyecciones query, key, value y output de la atencion dispersa, a los logits del router MoE y a `gate`, `up` y `down` del experto compartido. Las actualizaciones estan condicionadas por pasada (gated) en el nucleo y sin puerta en las capas 32-39.

El artefacto contiene 854 tensores FP32 empaquetados como 860 objetos. Por defecto ejecuta dos pasadas y sin LoopCD. No incluye pesos del modelo base ni tokenizador, y omite los nueve tensores `dflash_bridges` del checkpoint original (una perdida de entrenamiento). Los datos de entrenamiento del adaptador (tokens, dataset, si hubo RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Razonamiento recursivo por profundidad: dos pasadas sobre las capas 16-31 por token, lo que incrementa el computo efectivo sin cambiar el numero de parametros.
- Generacion de texto y razonamiento heredados del modelo base Qwen3.8-Flash-Next (capacidades concretas del base no detalladas en la informacion disponible).
- Soporte MoE: el adaptador modifica el router y el experto compartido, por lo que el enrutamiento por token se ve afectado por las actualizaciones de bajo rango.
- Compatibilidad con decodificacion especulativa del ecosistema NInfer-all: los bases recomendados incluyen drafters MTP compartidos en Q8_0 e incoai's DFlash2, que se conservan con el bucle.
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Experimentacion en razonamiento recursivo: investigadores que quieran medir el efecto de la profundidad recurrente sobre un MoE grande pueden cargar el adaptador con `--loop-adapter` sobre un base Qwen3.8-Flash-Next cuantizado y comparar con y sin bucle, sin reentrenar el modelo.
- Evaluacion de tecnicas de bucle en produccion simulada: el adaptador permite probar latencia y calidad de dos pasadas sobre las capas 16-31 en un entorno NInfer-all antes de comprometerse a un entrenamiento completo.
- Investigacion de mezcladores de estado entre pasadas: los mezcladores de rank 128 sobre la pila de hyper-connection son un punto de intervencion concreto para estudiar como se propaga la informacion entre pasadas.
- Pruebas de cuantizacion extrema: al soportar bases en Q2_0 e IQ2_XS, sirve para evaluar si el bucle compensa la perdida de calidad de cuantizaciones agresivas en un MoE.
- Desarrollo de tooling para NInfer-all: el adaptador es un caso de prueba realista para validar el cargador de overlays, la compatibilidad de versiones y el manejo de ficheros `.ninfer`.
- Reproducibilidad de resultados: el fichero incluye SHA-256, `SHA256SUMS`, `NOTICE` y un informe de conversion, lo que facilita auditar la conversion desde `ckpt_final.safetensors`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones realizadas con el base UD-IQ2_XS, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM del adaptador: 0,26 GiB en disco; en memoria, 70,2 M de parametros FP32 (aproximadamente 0,28 GB) mas el estado de los mezcladores.
- VRAM total: dominada por el modelo base Qwen3.8-Flash-Next cuantizado, cuyo tamano no se detalla en la informacion disponible.
- Tabla n-gram obligatoria: la tabla FP8 recomendada ocupa 48,38 GiB; la alternativa IQ4_NL ocupa 26,92 GiB y no se recomienda salvo falta de disco.
- GPU recomendadas: no disponible. El coste de la segunda pasada sobre 16 capas del nucleo incrementa el computo por token respecto al base sin bucle.
- Cabe en GPU de consumo: no disponible; depende del base cuantizado y de la tabla n-gram.
- Despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), version 2026-12-02.2 o superior, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream y versiones anteriores no leen el overlay. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3 (este) | 70,2 M (adaptador) | No disponible | Bucle sobre capas 16-31, dos pasadas | MIT | Solo NInfer-all |
| Looped Qwen3.8-Flash-Next (sliderforthewin) | No disponible | No disponible | Adaptador original de bucle | No disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | MoE hibrido base | No disponible | Hugging Face |
| Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all | No disponible | No disponible | Base cuantizado Q2_0 con drafters | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia dura de NInfer-all: el artefacto no funciona con NInfer upstream ni con versiones anteriores a 2026-12-02.2. No hay ruta de despliegue alternativa documentada.
- El base Coder IQ1_M con expertos podados rechaza el adaptador: su router puntua 256 expertos por capa, mientras que las actualizaciones del adaptador asumen 512.
- Requiere una tabla n-gram adicional de 48,38 GiB (o 26,92 GiB en la version no recomendada), lo que eleva mucho el espacio en disco frente al propio adaptador.
- El adaptador no incluye pesos del base ni tokenizador: sin un artefacto base compatible no es utilizable.
- La segunda pasada sobre las capas 16-31 duplica el computo de esa parte del nucleo, con impacto en latencia y throughput no cuantificado en la informacion disponible.
- Sesgos, riesgo de alucinacion y limitaciones de idioma: no disponibles; dependen del modelo base y de su ajuste.
- Licencia MIT en el adaptador, pero el uso comercial del conjunto depende tambien de la licencia del modelo base Qwen3.8-Flash-Next, no detallada aqui.
- El artefacto esta orientado a investigacion y experimentacion; no hay evidencia publicada de estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Adaptador original: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Documentacion del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen38-flash-next
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Bases compatibles:
  - https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
  - https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-all
  - https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
  - https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-all
- Tablas n-gram:
  - https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
  - https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
