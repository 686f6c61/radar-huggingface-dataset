# noguchis/Inkling-2-Mini-DSpark-sub40k-GGUF

## Resumen

Inkling-2-Mini-DSpark-sub40k-GGUF es un modelo borrador (draft model) para decodificacion especulativa del modelo objetivo thinkingmachines/Inkling-2-Mini, publicado por el usuario noguchis. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica, acelerando la inferencia sin alterar las salidas. Se distribuye como un unico fichero GGUF de 18 MB (el repositorio completo ocupa 0,5 GB) y sustituye directamente al borrador completo dspark-Inkling-2-Mini-Q8_0.gguf de unsloth/Inkling-2-Mini-GGUF.

La innovacion principal es la reduccion del vocabulario del borrador: en lugar de operar sobre las 200.058 filas del vocabulario del modelo objetivo, este draft trabaja con 40.960 filas seleccionadas, lo que reduce la lectura por paso de borrador de 594 MB a 121 MB. Los pesos de markov_w2 se recortan a esas 40.960 filas y la lm head se copia byte a byte (Q8_0) desde el fichero objetivo Inkling-2-Mini-UD-Q4_K_XL.gguf, sin recuantizar ni reentrenar ningun peso. Un mapeo d2t traduce los ids del borrador a los ids del tokenizador objetivo.

El modelo base Inkling-2-Mini cuenta con 422.014.096 parametros totales (segun los safetensors del modelo original). La relevancia de este draft es practica: ofrece mejoras de throughput medibles (entre un 2% y un 11% segun el prompt) sobre el borrador completo en una RTX 4090, manteniendo salidas identicas token a token en modo greedy. Esta pensado para despliegues de llama.cpp con soporte de DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DSpark sobre el modelo base Inkling-2-Mini (arquitectura del base: no disponible) |
| Parametros totales | 422.014.096 (modelo base); parametros del draft: no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo objetivo) |
| Tipos de cuantizacion | Q8_0 para la lm head del draft; el objetivo referenciado es UD-Q4_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El fichero es un borrador DSpark para decodificacion especulativa. No se entrena ningun peso: el autor parte de los ficheros de unsloth/Inkling-2-Mini-GGUF y aplica dos transformaciones. Primero, recorta markov_w2.weight y markov_w2.bias a 40.960 filas (de 102 MB a 21 MB). Segundo, construye una lm head propia copiando las filas correspondientes de la lm head del modelo objetivo Inkling-2-Mini-UD-Q4_K_XL.gguf en formato Q8_0, sin recuantizar. Un tensor d2t mapea cada fila del borrador a su token id en el vocabulario del objetivo.

El borrador completo leia la lm head entera del objetivo (492 MB) en cada paso; este lee 121 MB por paso de borrador. El fichero resultante es 18 MB mayor que el draft completo porque incorpora sus propias filas de lm head, pero el ahorro por paso compensa. La reconstruccion es reproducible byte a byte mediante el script draft_subset.py y el fichero draft_vocab_40k.json del repositorio ngc-shj/inference-deploy. No hay datos publicados sobre el entrenamiento del modelo base Inkling-2-Mini en la informacion disponible.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: propone hasta 3 tokens por paso (--spec-draft-n-max 3) que el modelo objetivo verifica.
- Salidas identicas al borrador completo en modo greedy: verificado en tres prompts de 512 tokens con dos ejecuciones cada uno.
- Cobertura de vocabulario del 96-98% en salidas greedy retenidas; los tokens fuera de las 40.960 filas pueden generarse igualmente, ya que la decision final es del objetivo, pero no pueden proponerse como borrador.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional heredado del modelo base.
- No soporta por si mismo generacion, razonamiento, codigo ni tool calling: esas capacidades dependen del modelo objetivo Inkling-2-Mini.

## Casos de uso

- Aceleracion de servidores llama.cpp en produccion: se lanza llama-server con el objetivo UD-Q4_K_XL y este draft mediante --spec-type draft-dspark, reduciendo el coste de memoria por paso de borrador de 594 MB a 121 MB.
- Despliegue en GPU con memoria limitada: al ocupar el draft solo 18 MB adicionales y leer menos por paso, libera ancho de banda de memoria para el modelo objetivo, lo que resulta util en GPUs de gama consumidora como la RTX 4090.
- Sustitucion directa del borrador completo: es un reemplazo drop-in de dspark-Inkling-2-Mini-Q8_0.gguf, por lo que no requiere cambios en los argumentos de despliegue existentes.
- Escenarios con requisito de reproducibilidad: al mantener salidas identicas token a token en modo greedy, es adecuado para pipelines que exigen determinismo en las respuestas.
- Cargas de trabajo mixtas con prompts matematicos: el mayor incremento medido (152,3 a 168,9 tok/s) se da en prompts de matematicas, por lo que encaja en servicios con ese perfil de trafico.
- Investigacion sobre decodificacion especulativa: el repositorio de reproduccion (draft_subset.py, draft_vocab_40k.json) permite reconstruir el fichero y experimentar con subconjuntos de vocabulario.
- Servicios conversacionales de baja latencia: el modo conversacional del modelo base y la aceleracion del draft lo hacen apto para atencion automatizada siempre que el objetivo se sirva con llama.cpp con DSpark.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 (WSL2, eGPU), objetivo Inkling-2-Mini-UD-Q4_K_XL.gguf, --spec-type draft-dspark --spec-draft-n-max 3, greedy, 6 rondas alternas de servidor, mediana de tok/s:

| Prompt | Draft completo | Este draft |
|---|---|---|
| Explicacion de tabla hash | 152,2 | 158,0 |
| Prompt de velocidad LocalMaxxing | 233,1 | 237,0 |
| Matematicas | 152,3 | 168,9 |
| Primos en Python | 209,8 | 212,6 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El draft ocupa 18 MB; el requisito de VRAM dominante es el del modelo objetivo Inkling-2-Mini en UD-Q4_K_XL.
- GPU probada: RTX 4090 (WSL2, eGPU). Cabe en GPU consumidora junto con el objetivo cuantizado en Q4.
- Despliegue: llama.cpp con soporte de DSpark y la ruta d2t; probado en ngc-shj/llama.cpp rama arch/inkling2 (commit 73c515938).
- Comando de referencia: llama-server -m Inkling-2-Mini-UD-Q4_K_XL.gguf --spec-type draft-dspark -md dspark-sub40k.gguf -ngld 999 --spec-draft-n-max 3.
- Throughput medido: entre 158 y 237 tok/s segun el prompt en la configuracion indicada.
- No es compatible con vLLM, TGI ni Ollama en la informacion disponible; requiere la build especifica de llama.cpp con DSpark.
- Nota: con --arch-option inkling2.moe_sum_any_order=1 las salidas greedy varian entre ejecuciones con cualquiera de los dos drafts; el autor recomienda omitir esa opcion al verificar identidad de salidas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del fichero | Lectura por paso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| noguchis/Inkling-2-Mini-DSpark-sub40k-GGUF | Draft DSpark, vocabulario 40k | 18 MB mayor que el completo | 121 MB | Apache-2.0 | Hugging Face |
| dspark-Inkling-2-Mini-Q8_0.gguf (unsloth) | Draft DSpark completo | Referencia base | 594 MB | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo objetivo | 422 M parametros | no aplica | Apache-2.0 | Hugging Face |

No se dispone de datos sobre otros borradores DSpark comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Inkling-2-Mini no genera nada; todas las capacidades de calidad dependen del objetivo.
- Cobertura de vocabulario parcial: el 2-4% de tokens de las salidas retenidas quedan fuera de las 40.960 filas y no pueden proponerse como borrador, lo que reduce la tasa de aceptacion en esos casos.
- Requiere una build no estandar de llama.cpp con DSpark y la ruta d2t; no funciona con llama.cpp upstream ni con otros runtimes.
- La opcion inkling2.moe_sum_any_order=1 rompe la reproducibilidad de las salidas greedy con ambos drafts.
- Las mediciones de rendimiento provienen de una unica configuracion (RTX 4090, WSL2, eGPU) y pueden no trasladarse a otros entornos.
- No hay informacion publicada sobre sesgos, alucinacion o limitaciones idiomaticas del modelo base en la informacion disponible.
- Licencia Apache-2.0, que permite uso comercial; conviene verificar igualmente las condiciones del modelo base thinkingmachines/Inkling-2-Mini.

## Enlaces

- Hugging Face: https://huggingface.co/noguchis/Inkling-2-Mini-DSpark-sub40k-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del modelo base (unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio de reproduccion: https://github.com/ngc-shj/inference-deploy/tree/docs/inkling-tuning/llama.cpp/dspark-vocab
- Build de llama.cpp con DSpark: https://github.com/ngc-shj/llama.cpp/tree/arch/inkling2
