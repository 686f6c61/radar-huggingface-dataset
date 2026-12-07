# samal92/Qwen3-8B-eagle3-multilingual-language-vocab

## Resumen

Qwen3-8B-eagle3-multilingual-language-vocab es una cabeza borrador (draft head) de decodificación especulativa EAGLE-3 para el modelo objetivo Qwen/Qwen3-8B. No es un modelo generativo autónomo: es un artefacto de investigación que predice tokens candidatos para acelerar la inferencia del modelo base en vLLM mediante decodificación especulativa. Lo desarrolla el usuario samal92 y se publica como parte de un experimento A/B sobre vocabularios de borrador multilingües.

La innovación principal es el vocabulario del borrador: 32.000 entradas construidas a partir de recuentos de tokens por idioma sobre los datos de entrenamiento. El 25% de las posiciones se reparte a partes iguales entre los 10 idiomas de entrenamiento (cada uno recibe primero sus tokens más frecuentes) y el resto se rellena con los recuentos agregados. Esto contrasta con la cabeza A del mismo par, que usa un vocabulario tipo RedHat y que sirve de control experimental.

El modelo pesa 1.022.049.920 parámetros (unos 2 GB en safetensors) y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque aborda un problema conocido de la decodificación especulativa: las cabezas entrenadas con vocabularios sesgados hacia el inglés degradan la aceptación en idiomas no latinos, y este trabajo cuantifica esa pérdida y propone una mitigación concreta con datos medidos por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza borrador EAGLE-3 (speculative decoding) sobre Qwen3-8B; transformer con vocabulario de borrador propio (d2t/t2d) |
| Parametros totales | 1.022.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud de secuencia 4.096) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | en, zh, ja, ko, hi, ta, th, ar, he, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería speculators, custom_code) |

## Arquitectura y entrenamiento

La cabeza es un borrador EAGLE-3 entrenado en línea con la librería speculators, recibiendo los estados ocultos servidos por vLLM desde el modelo objetivo Qwen3-8B (revisión b968826d9c46dd6066d109eabc6255188de91218). El entrenamiento usó 3 épocas, learning rate 1e-4, longitud de secuencia 4.096 y un vocabulario de borrador de 32.000 entradas, con una H100 para el entrenamiento y otra para el servidor vLLM. El commit de speculators empleado está en la rama del autor `multilingual-draft-vocab`, todavía no fusionada en upstream (parche de 4 ficheros aplicable sobre 31c8befd).

Los datos consisten en 2.000 prompts por idioma para en, zh-Hans, ja, ko, hi, ta, th, ar, he y ru: para los nueve idiomas no ingleses se usan los `inputs` de `translated_dolly` de Aya y para el inglés los primeros turnos de usuario de UltraChat. Las respuestas (19.938 en total) se regeneraron con el modelo objetivo con thinking desactivado (temperatura 0.7, top_p 0.8, top_k 20, máximo 2.048 tokens). La innovación técnica es el vocabulario del borrador: el 25% de las 32.000 posiciones se reparte equitativamente entre los 10 idiomas (cada uno aporta primero sus tokens más frecuentes) y el resto se rellena con los recuentos agregados, mediante `build_vocab_mappings_with_language_shares` (speculators#1482). La configuración declara `speculators_config.languages` para que `vllm bench draft-coverage` pueda avisar sobre idiomas fuera de la lista.

## Capacidades

- Decodificación especulativa: genera tokens candidatos que el modelo objetivo Qwen3-8B verifica, acelerando la inferencia sin alterar la distribución de salida del modelo base.
- Cobertura multilingüe del vocabulario de borrador en 10 idiomas: en, zh, ja, ko, hi, ta, th, ar, he, ru.
- Integración con vLLM mediante `--speculative-config` con `method: eagle3` y `num_speculative_tokens: 3`.
- Aviso de cobertura por idioma a través de `vllm bench draft-coverage` gracias a la declaración de idiomas en la configuración.
- No realiza generación de texto autónoma, tool calling, razonamiento multi-paso ni visión: su única función es proponer tokens para el modelo objetivo.
- Capacidad especial: vocabulario de borrador construido con cuotas por idioma, orientado a reducir el sesgo hacia el inglés en la aceptación.

## Casos de uso

- Aceleración de inferencia multilingüe en producción: desplegar Qwen3-8B con esta cabeza en vLLM para servir tráfico en hindi, tamil, tailandés, árabe, hebreo o ruso, donde la aceptación medida sube de forma notable frente a la cabeza de control (por ejemplo, 3,53 en tamil frente a 1,41 de la cabeza A).
- Serving de bajo coste en entornos con GPU limitadas: al aumentar la longitud de aceptación, se reducen las pasadas del modelo objetivo de 8B y, por tanto, el coste por token generado en cargas multilingües.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar el efecto del vocabulario del borrador en la aceptación por idioma, con datos y comandos de entrenamiento publicados.
- Evaluación comparativa A/B: usar las cabezas A y B sobre el mismo modelo objetivo y los mismos prompts para medir el impacto del reparto de vocabulario por idioma.
- Despliegue de asistentes multilingües con thinking desactivado: encaja en pipelines donde el modelo base responde en modo no razonamiento, que es el régimen con el que se entrenó y evaluó.
- Filtrado previo de idiomas no soportados: la declaración de `speculators_config.languages` permite que las herramientas de benchmark avisen cuando el tráfico incluye idiomas fuera de la lista (te, kn, ml, zh-Hant), evitando degradaciones silenciosas.

## Benchmarks y rendimiento

Datos de la model card: "ceiling" es el ratio de cobertura de `vllm bench draft-coverage` (vllm#72257) con k=3 sobre 220 pasajes FLORES por idioma; por debajo de 0,5 el vocabulario limita la aceptación. "accept" es la longitud de aceptación medida (1 + aceptados / borradores) con vLLM 0.34.0, k=3, greedy, thinking desactivado, 128 tokens nuevos y el prompt "Continue this text:" sobre los primeros 100 pasajes FLORES por idioma.

| Idioma | ceiling RedHat | ceiling A | ceiling B | accept RedHat | accept A | accept B |
|---|---|---|---|---|---|---|
| en | 0,90 | 0,90 | 0,83 | 2,31 | 1,60 | 1,59 |
| zh-Hans | 0,34 | 0,34 | 0,83 | 1,15 | 1,22 | 1,47 |
| zh-Hant | 0,33 | 0,33 | 0,70 | 1,13 | 1,16 | 1,26 |
| ja | 0,31 | 0,31 | 0,95 | 1,08 | 1,22 | 1,88 |
| ko | 0,47 | 0,47 | 0,96 | 1,20 | 1,55 | 2,06 |
| hi | 0,73 | 0,73 | 1,00 | 1,37 | 2,56 | 3,30 |
| ta | 0,36 | 0,36 | 1,00 | 1,15 | 1,41 | 3,53 |
| te | 0,41 | 0,41 | 0,43 | 1,17 | 1,12 | 1,14 |
| kn | 0,38 | 0,38 | 0,40 | 1,18 | 1,10 | 1,09 |
| ml | 0,42 | 0,42 | 0,44 | 1,15 | 1,15 | 1,14 |
| th | 0,27 | 0,27 | 0,99 | 1,04 | 1,05 | 2,71 |
| ar | 0,29 | 0,29 | 0,93 | 1,04 | 1,13 | 1,80 |
| he | 0,28 | 0,28 | 0,92 | 1,08 | 1,08 | 1,88 |
| ru | 0,28 | 0,28 | 0,96 | 1,09 | 1,09 | 1,98 |

te, kn, ml y zh-Hant no son idiomas de entrenamiento. El patrón es claro: la cabeza B eleva la cobertura y la aceptación en los 10 idiomas de entrenamiento, pero pierde ligeramente en inglés (0,83 de cobertura y 1,59 de aceptación frente a 2,31 de RedHat) y no mejora en los idiomas no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB para los pesos en safetensors (1.022.049.920 parámetros), más la memoria del modelo objetivo Qwen3-8B, que domina el consumo total.
- GPU recomendadas: el entrenamiento usó dos H100 (una para entrenamiento y otra para el servidor vLLM). Para inferencia, la GPU debe alojar el modelo objetivo de 8B; una A100 40/80 GB, H100 o L40S son opciones holgadas.
- Cabe en GPU de consumo: la cabeza en sí ocupa unos 2 GB, pero el modelo objetivo de 8B condiciona el conjunto; con cuantización del objetivo podría caber en una RTX 4090 de 24 GB, aunque no se documentan cuantizaciones de esta cabeza.
- Opciones de despliegue: vLLM con `--speculative-config '{"model": "samal92/Qwen3-8B-eagle3-multilingual-language-vocab", "num_speculative_tokens": 3, "method": "eagle3"}'`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de latencia o throughput; el beneficio se expresa como longitud de aceptación (hasta 3,53 en tamil y 3,30 en hindi con k=3).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| samal92/Qwen3-8B-eagle3-multilingual-language-vocab (cabeza B) | Cabeza borrador EAGLE-3 | 1.022.049.920 | no disponible | apache-2.0 | Vocabulario con cuotas por idioma; mejor aceptación multilingüe, peor en inglés |
| samal92/Qwen3-8B-eagle3-multilingual-redhat-vocab (cabeza A) | Cabeza borrador EAGLE-3 | no disponible | no disponible | apache-2.0 | Mismo entrenamiento y datos; solo cambia el vocabulario del borrador |
| Cabeza RedHat de referencia | Cabeza borrador EAGLE-3 | no disponible | no disponible | no disponible | Control de la comparación; mejor en inglés (2,31 de aceptación), peor en idiomas no latinos |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación para un A/B sobre vocabularios de borrador, no un especulador ajustado para producción, según la propia model card.
- No es un modelo generativo: no puede usarse de forma autónoma; requiere Qwen/Qwen3-8B en la revisión indicada.
- Sesgo hacia el inglés: la cobertura cae a 0,83 y la aceptación a 1,59 en inglés, por debajo de la cabeza RedHat (0,90 y 2,31), lo que penaliza cargas mayoritariamente inglesas.
- Idiomas no cubiertos: te, kn, ml y zh-Hant no están en el entrenamiento y no muestran mejora (coberturas de 0,40 a 0,44).
- Dependencia de una rama no fusionada de speculators (`multilingual-draft-vocab`) y de vLLM 0.34.0 para reproducir las métricas; la integración upstream puede cambiar.
- Entrenado y evaluado con thinking desactivado; el comportamiento con modo razonamiento no está documentado.
- Riesgo de alucinación: no aplica directamente, ya que la verificación la realiza el modelo objetivo, pero una aceptación baja reduce la aceleración y puede dar una falsa sensación de rendimiento si no se mide por idioma.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene sus propias condiciones que deben respetarse.
- Construido con asistencia de IA (Claude Code) en pipeline de datos, entrenamiento, evaluación y model card, según la divulgación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samal92/Qwen3-8B-eagle3-multilingual-language-vocab
- Cabeza A (control del A/B): https://huggingface.co/samal92/Qwen3-8B-eagle3-multilingual-redhat-vocab
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio speculators: https://github.com/vllm-project/speculators
- Issue speculators#1482 (vocabularios de borrador multilingües): https://github.com/vllm-project/speculators/issues/1482
- Issue vLLM#71515 (decodificación especulativa multilingüe): https://github.com/vllm-project/vllm/issues/71515
- Issue vLLM#72243 (RFC `speculators_config.languages`): https://github.com/vllm-project/vllm/issues/72243
- PR vLLM#72257 (`vllm bench draft-coverage`): https://github.com/vllm-project/vllm/pull/72257
