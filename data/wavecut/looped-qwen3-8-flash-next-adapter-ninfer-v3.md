# WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3

## Resumen

Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3 es un adaptador de bucle (loop adapter) publicado por WaveCut que se acopla en tiempo de ejecución a un artefacto cuantizado de Qwen3.8-Flash-Next. No es un modelo autónomo: es una superposición de 70,2 millones de parámetros FP32 que hace que las capas núcleo 16-31 del modelo base se ejecuten dos veces por token, reentrando en el núcleo desde el estado que dejó la primera pasada mediante mezcladores de entrada y de cruce sobre la pila de hiperconexión de cuatro flujos, y añadiendo actualizaciones de bajo rango a las proyecciones del núcleo, a su router MoE y a su experto compartido.

El adaptador deriva del trabajo de Jason Titus en Looped Qwen3.8-Flash-Next y se distribuye como un fichero `.ninfer` de 277.118.976 bytes (0,26 GiB) para NInfer-all, la rama `master` de iamwavecut/ninfer-all. Requiere NInfer-all `2026-12-02.2` o superior: las versiones estándar de NInfer y las releases anteriores no leen este formato. Su relevancia es doble: por un lado demuestra en la práctica el paradigma de profundidad recurrente (recurrent-depth) aplicado a un MoE moderno; por otro, ofrece un mecanismo de mejora de calidad a coste de cómputo controlado, con un segundo pase que reduce la NLL de referencia.

La licencia es MIT y el repositorio ocupa 0,3 GB. No contiene pesos base ni tokenizador: solo el adaptador, su informe de conversión, un `SHA256SUMS` y un `NOTICE`. Para funcionar necesita un artefacto base compatible (GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S o UD-IQ3_XXS) y la tabla n-gram correspondiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de bucle sobre transformer MoE con capas Gated DeltaNet y atención dispersa (Qwen3.8-Flash-Next) |
| Parámetros totales | 70,2 M FP32 (solo el adaptador); el modelo base no se incluye en el repo |
| Parámetros activos | No disponible (depende del artefacto base Qwen3.8-Flash-Next) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El adaptador se distribuye en FP32; los artefactos base compatibles son GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S y UD-IQ3_XXS |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (fichero único de 277.118.976 bytes; SHA-256 `c3115093505b87f9638e48329715272d43fbac0e2453a05789385a0e0e495d69`) |

## Arquitectura y entrenamiento

El adaptador implementa profundidad recurrente sobre el núcleo de Qwen3.8-Flash-Next. En concreto, las capas 16-31 se ejecutan dos veces por token por defecto (`--loop-passes 2`), de modo que cada token realiza 64 visitas de capa en lugar de 48. La segunda pasada reentra en el núcleo desde el estado que dejó la primera a través de un mezclador de entrada (rango 128 sobre la pila de 10.240 valores) y de un mezclador de cruce antes de cada una de las 16 capas del núcleo (rango 128). Además, se aplican actualizaciones de bajo rango (rango 16, alpha 32) a las proyecciones `qkv`, `z`, `a`, `b` y de salida de Gated DeltaNet, a las proyecciones query, key, value y de salida de la atención dispersa, a los logits del router y a `gate`, `up` y `down` del experto compartido. Estas actualizaciones están condicionadas por pasada dentro del núcleo y sin condicionar en las capas 32-39.

El artefacto contiene 854 tensores FP32 empaquetados como 860 objetos. Por defecto se aplican dos pasadas y LoopCD está desactivado (`--loop-cd-omega auto` resuelve a 0). El número de pasadas se fija al arrancar y admite de 1 a 8; con 1 el modelo se comporta como el base. Cada pasada mantiene sus propias claves, valores y estados de Gated DeltaNet. Los nueve tensores `dflash_bridges` del checkpoint original, que son una pérdida de entrenamiento, se excluyen de la conversión. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con el modelo base Qwen3.8-Flash-Next, mejorados por la segunda pasada sobre el núcleo.
- Ajuste fino de la calidad mediante el número de pasadas (`--loop-passes`, de 1 a 8) y LoopCD-Hidden opcional.
- Soporte de tool calling y function calling heredado del modelo base (el servidor NInfer responde a peticiones OpenAI y Anthropic).
- Soporte de agentes y razonamiento multi-paso a través del servidor compatible con OpenAI y Anthropic en el puerto 8080.
- Procesamiento de imágenes y vídeo heredado del base.
- Decodificación especulativa con MTP compartido en Q8_0 y DFlash2 de incoai, conservados junto al bucle.
- Gestión de una a 64 peticiones concurrentes, todos los formatos de KV, caché de contexto, residencia de expertos en GPU, memoria de host o disco, paralelismo de tensor y etapas de pipeline cortadas fuera del núcleo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en profundidad recurrente: el adaptador permite experimentar con `--loop-passes` de 1 a 8 sobre un MoE real y medir el efecto en perplejidad y NLL sin reentrenar el modelo base; es adecuado porque el coste computacional es incremental y reversible.
- Despliegue de razonamiento de mayor calidad en producción: activar el bucle con `--loop-adapter` sobre UD-IQ2_XS en dos GPU de 48 GB permite servir un modelo con mejor NLL que el base manteniendo el mismo artefacto cuantizado.
- Servicio compatible con OpenAI y Anthropic: el servidor de NInfer expone ambos protocolos en el puerto 8080, lo que facilita integrar el modelo bucleado en aplicaciones existentes sin cambiar el cliente.
- Evaluación de cuantizaciones: al existir cuatro artefactos base con la misma geometría (Q2_0, IQ2_XS, IQ3_S, IQ3_XXS), se puede comparar el impacto del bucle en cada nivel de cuantización con la misma tabla n-gram IQ4_NL.
- Procesamiento multimodal con contexto largo: el bucle convive con imágenes, vídeo, caché de contexto y MTP/DFlash2, por lo que sirve para pipelines que combinan visión y razonamiento multi-paso.
- Inferencia con expertos fuera de la GPU: con `--expert-residency host` los expertos enrutados residen en memoria de host con caché en GPU, lo que permite ejecutar el modelo bucleado en configuraciones con VRAM limitada.
- Reproducibilidad y auditoría: el fichero `.ninfer` incluye `SHA256SUMS` y `NOTICE`, y la conversión es reproducible con el comando documentado a partir del checkpoint `ckpt_final` y del `config.json` del base.

## Benchmarks y rendimiento

Mediciones realizadas en dos NVIDIA A40 (300 W) con UD-IQ2_XS y tabla n-gram IQ4_NL el 2 de diciembre de 2026.

| Prueba | Resultado |
|---|---|
| Fidelidad frente a referencia FP64 (capas 2-5, con capas 19, 20 y 32 del adaptador; 501 tokens WikiText) | NInfer dentro del 0,03 % de una transcripción FP64 independiente del forward bucleado, a 1, 2 y 3 pasadas, con y sin LoopCD |
| Reducción de NLL en la segunda pasada | 0,015802 frente a 0,016950 de la referencia |
| Perplejidad WikiText (primeros 40 KB de `00.txt`, 9.450 tokens, KV INT8) | Media NLL del modelo base: 0,6 (dato truncado en la información disponible) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en solitario; depende del artefacto base. UD-IQ2_XS cabe en dos GPU de 48 GB con `--devices 0,1 --tensor-parallel`.
- GPU recomendadas: dos NVIDIA A40 de 300 W son la configuración medida; también válidas dos GPU de 48 GB en general.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: NInfer-all `2026-12-02.2` o superior (release build o imagen Docker); `ninfer-serve`, `ninfer` y `ninfer-perplexity` aceptan las mismas opciones. Servidor compatible con OpenAI y Anthropic en el puerto 8080.
- Residencia de expertos: `--expert-residency host` mantiene los expertos enrutados en memoria de host con caché en GPU; también admite expertos en GPU o en disco con cuota de CPU.
- Latencia y throughput: no disponibles en la información proporcionada; el bucle duplica las visitas de capa del núcleo (64 en lugar de 48 por token con dos pasadas), lo que implica un coste computacional adicional no cuantificado en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3 | 70,2 M (adaptador) | No disponible | Bucle recurrente sobre Qwen3.8-Flash-Next | MIT | Hugging Face, requiere NInfer-all ≥ 2026-12-02.2 |
| Looped Qwen3.8-Flash-Next (sliderforthewin) | No disponible | No disponible | Adaptador de bucle original, checkpoint `ckpt_final` | No disponible | Hugging Face |
| Qwen3.8-Flash-Next (Qwen) | No disponible | No disponible | Modelo base MoE con Gated DeltaNet y atención dispersa | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona de forma autónoma: requiere un artefacto base compatible y la tabla n-gram IQ4_NL.
- Solo es compatible con NInfer-all `2026-12-02.2` o superior; NInfer estándar y releases anteriores no leen el fichero `.ninfer`.
- El build Coder IQ1_M con expertos podados rechaza el adaptador: su router puntúa 256 expertos por capa, mientras que las actualizaciones del adaptador asumen 512.
- El número de pasadas se fija al arrancar y no puede cambiarse en caliente; cada pasada adicional incrementa las visitas de capa y, por tanto, el coste.
- Por defecto LoopCD está desactivado (`auto` resuelve a 0); su activación es experimental.
- El repositorio no incluye pesos base ni tokenizador, por lo que no puede usarse sin descargar el artefacto base por separado.
- No se documentan sesgos conocidos, riesgo de alucinación, limitaciones de idioma ni restricciones adicionales de uso comercial más allá de la licencia MIT.
- Los benchmarks publicados se limitan a perplejidad y fidelidad numérica; no hay evaluación de tareas downstream.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3
- Modelo base del adaptador (sliderforthewin): https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Documentación del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen38-flash-next
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Artefacto GSQ-RCO Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3
- Artefacto UD-IQ2_XS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3
- Artefacto GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3
- Artefacto UD-IQ3_XXS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3
- Tabla n-gram IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
