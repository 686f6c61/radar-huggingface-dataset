# samal92/Qwen3-8B-eagle3-multilingual-redhat-vocab

## Resumen

Qwen3-8B-eagle3-multilingual-redhat-vocab es una cabeza borrador (draft head) EAGLE-3 para decodificación especulativa sobre el modelo objetivo Qwen/Qwen3-8B. No es un modelo generativo autonomo: es un artefacto de investigacion de 1.022 millones de parametros que predice tokens candidatos que el modelo grande verifica en paralelo, acelerando la inferencia. Lo desarrolla el usuario samal92 y se publica bajo licencia Apache 2.0 con la libreria `speculators` del proyecto vLLM.

El artefacto forma parte de un experimento A/B sobre vocabularios borrador multilingues. Esta cabeza (A) usa el vocabulario borrador de RedHatAI/Qwen3-8B-speculator.eagle3 copiado valor por valor, mientras que la cabeza B (samal92/Qwen3-8B-eagle3-multilingual-language-vocab) usa un vocabulario especifico por lengua. Ambas se entrenaron de forma identica sobre los mismos datos, de modo que la unica variable es el mapeo `d2t`/`t2d`. El autor lo describe explicitamente como artefacto de investigacion, no como speculator afinado para produccion.

Su relevancia es doble: documenta con mediciones concretas (ratio de techo y longitud de aceptacion por idioma) como el vocabulario borrador limita la aceleracion en lenguas no latinas, y sirve como referencia reproducible para quien quiera entrenar cabezas EAGLE-3 multilingues con el stack `speculators` + vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 draft head (decodificacion especulativa) sobre Qwen3-8B |
| Parametros totales | 1.022.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de secuencia de entrenamiento; contexto efectivo limitado por el modelo objetivo Qwen3-8B |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; el autor no documenta cuantizaciones) |
| Idiomas soportados | en, zh, ja, ko, hi, ta, th, ar, he, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,0 GB, `custom_code`) |

## Arquitectura y entrenamiento

La cabeza es un modulo EAGLE-3 que opera sobre los estados ocultos del modelo objetivo servidos por vLLM. Predice varios tokens por paso (k=3 en la evaluacion) que Qwen3-8B verifica despues. El vocabulario borrador es de 32.000 entradas y se mapea al vocabulario del objetivo mediante las matrices `d2t` y `t2d`; en esta cabeza A el `d2t` coincide valor por valor con el de RedHatAI/Qwen3-8B-speculator.eagle3.

El entrenamiento uso 2.000 prompts por idioma para en, zh-Hans, ja, ko, hi, ta, th, ar, he y ru: `translated_dolly` `inputs` de Aya para las nueve lenguas no inglesas y primeros turnos de usuario de UltraChat para ingles. Las respuestas se regeneraron con el modelo objetivo con thinking desactivado (temperatura 0,7, top_p 0,8, top_k 20, maximo 2.048 tokens), produciendo 19.938 respuestas. El entrenamiento EAGLE-3 online se hizo con `speculators` 0.10.0a105 sobre un commit de la rama `multilingual-draft-vocab` (aun no fusionado en upstream), 3 epocas, lr 1e-4, longitud de secuencia 4.096, usando una H100 para entrenar y otra para el servidor vLLM. La procedencia completa esta en `train_command.txt`, `vllm_command.txt`, `checkpoint_sha256.txt` y los parches del repo.

## Capacidades

- Prediccion de tokens candidatos para decodificacion especulativa EAGLE-3 sobre Qwen3-8B (metodo `eagle3` en vLLM).
- Aceleracion de inferencia multilingue en diez idiomas de entrenamiento: en, zh, ja, ko, hi, ta, th, ar, he, ru.
- Integracion directa con `vllm serve` mediante `--speculative-config` con `num_speculative_tokens` configurable.
- No genera texto de forma autonoma ni soporta tool calling, agentes o vision por si misma: hereda las capacidades del objetivo Qwen3-8B, que solo se benefician de la aceleracion.
- Sirve como referencia reproducible para experimentos A/B de vocabulario borrador (comparar con la cabeza B).

## Casos de uso

- Servicio de Qwen3-8B con latencia reducida en vLLM: desplegar el objetivo con `--speculative-config '{"model": "samal92/Qwen3-8B-eagle3-multilingual-redhat-vocab", "num_speculative_tokens": 3, "method": "eagle3"}'` para aumentar tokens por paso en cargas multilingues.
- Investigacion sobre vocabularios borrador: usar esta cabeza como brazo A del A/B frente a la cabeza B para medir el impacto del vocabulario en la aceptacion por idioma con `vllm bench draft-coverage`.
- Evaluacion de decodificacion especulativa multilingue: reproducir la tabla de techo y aceptacion del autor sobre FLORES con vLLM 0.34.0 y modo greedy para validar el pipeline antes de entrenar cabezas propias.
- Generacion de codigo y texto en ingles con Qwen3-8B: la cabeza acelera el objetivo en el escenario donde su aceptacion es mayor (techo 0,90 y aceptacion 1,60 con k=3), adecuado para asistentes de codigo de baja latencia.
- Pipelines de traduccion automatica en lenguas indias (hi, ta): aunque el techo de esta cabeza es bajo en ta (0,36), en hi alcanza 0,73 y una aceptacion de 2,56, util para lotes de traduccion hi-ingles con Qwen3-8B.
- Base para entrenar cabezas EAGLE-3 con `speculators`: reutilizar los comandos, parches y datos de procedencia del repo como plantilla para nuevas cabezas sobre otros modelos objetivo.

## Benchmarks y rendimiento

Datos del autor. "Techo" es el ratio de `vllm bench draft-coverage` (k=3, 220 pasajes FLORES por idioma; por debajo de 0,5 el vocabulario limita la aceptacion). "Aceptacion" es la longitud de aceptacion medida (1 + aceptados / borradores) con vLLM 0.34.0, k=3, greedy, thinking off, 128 tokens nuevos, prompt "Continue this text:" y los primeros 100 pasajes FLORES por idioma. te, kn, ml y zh-Hant no son lenguas de entrenamiento.

| Idioma | Techo RedHat | Techo A | Techo B | Acept. RedHat | Acept. A | Acept. B |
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

## Requisitos de hardware

- El artefacto pesa 2,0 GB en safetensors; el coste dominante es el modelo objetivo Qwen3-8B (unos 16 GB en BF16, unos 5-6 GB en cuantizacion de 4 bits).
- GPU recomendadas: H100 o A100 para servir el objetivo con margen de contexto; el entrenamiento del autor uso dos H100 (una para entrenar la cabeza, otra para el servidor vLLM que sirve los estados ocultos).
- En GPU de consumo (RTX 4090 de 24 GB) cabe el objetivo Qwen3-8B en BF16 con contexto moderado, o en cuantizacion de 4 bits con contexto amplio; la cabeza anade solo ~2 GB.
- Despliegue: vLLM con `--speculative-config` y metodo `eagle3`; la libreria `speculators` es necesaria para entrenar o manipular la cabeza. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; la ganancia se infiere de la longitud de aceptacion (1,60 en en frente a 2,31 de RedHat, y hasta 2,56 en hi).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Aceptacion en en (k=3) |
|---|---|---|---|---|---|
| samal92/Qwen3-8B-eagle3-multilingual-redhat-vocab (este) | 1,02 B | 4.096 (entrenamiento) | Apache 2.0 | EAGLE-3, vocab RedHat, 10 idiomas | 1,60 |
| samal92/Qwen3-8B-eagle3-multilingual-language-vocab (cabeza B) | 1,02 B | 4.096 (entrenamiento) | Apache 2.0 | EAGLE-3, vocab por lengua, 10 idiomas | 1,59 |
| RedHatAI/Qwen3-8B-speculator.eagle3 | no disponible | no disponible | no disponible | EAGLE-3 sobre Qwen3-8B | 2,31 |

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un speculator afinado para produccion; el autor lo advierte explicitamente.
- En lenguas no inglesas el techo del vocabulario RedHat es muy bajo (0,27-0,47 en th, ar, he, ru, ja, zh, ta), lo que limita la aceptacion real: en th, ar, he y ru la aceptacion ronda 1,04-1,13.
- En ingles rinde peor que el speculator de RedHat (aceptacion 1,60 frente a 2,31), pese a compartir vocabulario, por diferencias de datos y entrenamiento.
- Requiere el commit de la rama `multilingual-draft-vocab` de `speculators` (parche `multilingual-draft-vocab.patch` sobre upstream `31c8befd`); no esta en upstream y puede romper con versiones futuras.
- Depende de la revision exacta del objetivo `b968826d9c46dd6066d109eabc6255188de91218` de Qwen/Qwen3-8B; cambios en el objetivo invalidan la cabeza.
- No soporta tool calling, agentes, vision ni audio por si misma; esas capacidades dependen del objetivo Qwen3-8B.
- Riesgo de alucinacion: la cabeza no genera contenido, pero la decodificacion especulativa no altera la distribucion del objetivo; aun asi, el objetivo Qwen3-8B conserva sus sesgos y alucinaciones habituales.
- Cero descargas y cero likes en el momento de la ficha: no hay validacion comunitaria independiente.
- Construida con asistencia de IA (Claude Code) segun la divulgacion del autor; conviene auditar los parches y la procedencia antes de reutilizarla.

## Enlaces

- Hugging Face: https://huggingface.co/samal92/Qwen3-8B-eagle3-multilingual-redhat-vocab
- Cabeza B del A/B: https://huggingface.co/samal92/Qwen3-8B-eagle3-multilingual-language-vocab
- Speculator de referencia: https://huggingface.co/RedHatAI/Qwen3-8B-speculator.eagle3
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio speculators: https://github.com/vllm-project/speculators
- Issue vLLM #71515 (decodificacion especulativa multilingue): https://github.com/vllm-project/vllm/issues/71515
- RFC vLLM #72243 (`speculators_config.languages`): https://github.com/vllm-project/vllm/issues/72243
- PR vLLM #72257 (`vllm bench draft-coverage`): https://github.com/vllm-project/vllm/pull/72257
- Issue speculators #1482 (vocabularios borrador multilingues): https://github.com/vllm-project/speculators/issues/1482
