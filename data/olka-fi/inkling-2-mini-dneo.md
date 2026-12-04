# olka-fi/Inkling-2-Mini-DNeo

## Resumen

Inkling-2-Mini-DNeo es un drafter especulativo paralelo de tipo DNeo desarrollado por olka-fi para acelerar la inferencia de thinkingmachines/Inkling-2-Mini, un modelo objetivo de arquitectura MoE con bucles. No es un modelo generativo autonomo: su funcion es proponer bloques de 16 tokens en un unico forward pass para que el modelo objetivo los verifique, reduciendo el numero de pasos de decodificacion necesarios. Se distribuye en formato speculators y esta entrenado desde cero sobre 150.000 rollouts del modelo objetivo.

El checkpoint contiene 580.566.567 parametros (aproximadamente 0,58 mil millones) y ocupa 1,2 GB en el repositorio. Internamente usa cinco capas decoder densas de estilo Qwen3 con convoluciones DFlash-2, mas un encoder MoFA compartido que consume las activaciones de atencion normalizadas del modelo objetivo en siete visitas de capa. Comparte el embedding y la LM head con el objetivo (vocabulario de 200.058 tokens).

Su relevancia es practica: alcanza una longitud media de aceptacion de 3,72 tokens frente a los 3,42 del drafter DSpark integrado en Inkling, lo que implica una mayor tasa de acierto por paso de verificacion. Sin embargo, el throughput extremo a extremo resulta inferior al de DSpark en los conjuntos evaluados, por lo que su interes es mas experimental (comparar estrategias de drafting) que de produccion inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DNeo paralelo: 5 capas decoder densas Qwen3-style con convoluciones DFlash-2 y encoder MoFA compartido |
| Parametros totales | 580.566.567 |
| Parametros activos | no aplica (modelo denso; el MoE esta en el modelo objetivo) |
| Longitud de contexto | no disponible (drafta bloques de 16 tokens; entrenado con secuencias de 8.192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato speculators, con custom_code |
| Hidden size | 2.304 |
| FFN intermedio | 9.216 |
| Cabezas de atencion | 24 cabezas / 8 KV heads |
| Vocabulario | 200.058 (compartido con el objetivo) |
| Tokens draftados por paso | 16 (configurado con 15 tokens especulativos en el ejemplo de servicio) |
| Modelo objetivo | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El drafter se compone de cinco capas decoder densas de estilo Qwen3 (hidden 2.304, FFN 9.216, 24 cabezas con 8 KV heads) equipadas con convoluciones DFlash-2. Un encoder MoFA compartido procesa las entradas de atencion ya normalizadas del modelo objetivo en las visitas de capa [0, 23, 28, 33, 37, 42, 47]; dado que Inkling itera tres veces sobre las capas 6-17, el objetivo completa 48 visitas en total. La atencion del drafter es prefix-only: cada posicion draftada ve el contexto y el slot ancla de su propio bloque. La cabeza causal es una cabeza plegada condicionada en el token anterior, y el embedding y la LM head se heredan del objetivo.

El entrenamiento parte de cero sobre 150.000 rollouts de Inkling 2 Mini, con prompts extraidos del dataset nvidia/Llama-Nemotron-Post-Training-Dataset (25% de conversacion) y respuestas de razonamiento limitadas a 4.096 tokens. La funcion de perdida es entropia cruzada con pesos de posicion D-PACE, optimizador Muon a 6e-4 con schedule coseno, longitud de secuencia de 8.192 tokens y ejecucion en 2x RTX PRO 6000 con paralelismo de datos y acumulacion de gradiente 2. Los estados ocultos se extraen bajo demanda desde un servidor vLLM. El checkpoint publicado corresponde a la epoca 2, paso local 2.108 (paso de optimizador 11.591). Se entreno y se sirve sin memoria de rechazo.

## Capacidades

- Generacion especulativa de borradores: propone bloques de 16 tokens en un solo forward pass para verificacion por el modelo objetivo.
- Decodificacion especulativa paralela compatible con el metodo `dneo` de vLLM (requiere el PR vllm-project/vllm#70113 y cambios especificos de Inkling).
- Consumo de activaciones del objetivo: acepta features prenormalizadas mediante `feature_source: prenormalized`.
- Aceleracion de tareas de razonamiento, matematicas y codigo, con aceptacion media superior al drafter integrado en GSM8K, MATH-500, HumanEval y MBPP.
- No soporta tool calling, agentes, vision ni audio por si mismo: hereda las capacidades del modelo objetivo que acelera.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia en produccion sobre Inkling-2-Mini: desplegar el drafter junto al objetivo en vLLM con `--speculative-config` para reducir pasos de decodificacion en cargas de generacion de codigo, donde la aceptacion media llega a 3,94 en HumanEval y 4,50 en MBPP.
- Servicio de matematicas y razonamiento: usar el drafter en pipelines de resolucion de problemas (GSM8K, MATH-500) donde la aceptacion de 4,11 y 3,83 respectivamente supera al DSpark integrado.
- Investigacion en decodificacion especulativa: comparar estrategias de drafting (paralelo DNeo frente a DSpark) midiendo longitud de aceptacion y throughput bajo el mismo objetivo.
- Evaluacion de tecnicas de entrenamiento de drafters: el repositorio incluye scripts de evaluacion, prompts y resultados crudos en `eval/`, utiles para reproducir experimentos.
- Experimentacion con extraccion de features desde vLLM: el flujo de `VLLM_INKLING2_AUX_SOURCE=attention_input` sirve como referencia para integrar drafters que consumen activaciones internas.
- Entornos con GPUs Blackwell de gama profesional: el entrenamiento y las pruebas se hicieron en RTX PRO 6000 y GB10, por lo que es adecuado para laboratorios con ese hardware.

## Benchmarks y rendimiento

Longitud media de aceptacion (T=0, 40 prompts por conjunto, hasta 1.024 tokens, 8 peticiones concurrentes, 1x NVIDIA GB10):

| Modelo | GSM8K | MATH-500 | HumanEval | MBPP | GPQA | MT-Bench | Media |
|---|---|---|---|---|---|---|---|
| Inkling-2-Mini-DNeo (15 drafts) | 4,11 | 3,83 | 3,94 | 4,50 | 2,97 | 2,96 | 3,72 |
| DSpark integrado (7 drafts) | 3,75 | 3,39 | 3,47 | 3,82 | 3,33 | 2,73 | 3,42 |

Tokens de salida por segundo con 8 peticiones concurrentes:

| Modelo | GSM8K | MATH-500 | HumanEval | MBPP | GPQA | MT-Bench |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-DNeo | 170 | 180 | 175 | 191 | 138 | 126 |
| DSpark integrado | 179 | 191 | 175 | 193 | 193 | 141 |

La variacion entre ejecuciones de la longitud de aceptacion es de aproximadamente ±0,1. GPQA es el unico conjunto donde este drafter acepta menos que DSpark. No se han publicado resultados de benchmarks de calidad del modelo objetivo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1,2 GB en safetensors; en inferencia hay que sumar la memoria del modelo objetivo Inkling-2-Mini, que no se detalla en la informacion disponible.
- GPU recomendadas: las pruebas se ejecutaron en 1x NVIDIA GB10 para servicio y 2x RTX PRO 6000 para entrenamiento.
- Cabe en GPU consumer: no confirmado; el drafter por si solo es pequeno, pero depende del objetivo MoE.
- Despliegue: exclusivamente mediante vLLM con el metodo `dneo` y los cambios especificos de Inkling; no hay soporte documentado para llama.cpp, Ollama ni TGI.
- Throughput medido: entre 126 y 191 tokens/s de salida segun conjunto, con 8 peticiones concurrentes en una GB10.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Modelo | Parametros | Drafts por paso | Aceptacion media | Throughput (rango) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-DNeo | 580,6 M | 16 | 3,72 | 126-191 tok/s | Apache 2.0 | Hugging Face (31 descargas) |
| DSpark integrado (mtp.safetensors) | no disponible | 7 | 3,42 | 141-193 tok/s | la del objetivo | Integrado en Inkling-2-Mini |
| Otros drafters especulativos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona acoplado a thinkingmachines/Inkling-2-Mini y a una version parcheada de vLLM; sin ese entorno no genera texto util.
- El throughput extremo a extremo es inferior al del DSpark integrado en todos los conjuntos medidos, pese a la mayor aceptacion; en GPQA la diferencia es notable (138 frente a 193 tok/s).
- La aceptacion en GPQA (2,97) y MT-Bench (2,96) es la mas baja del conjunto evaluado y queda por debajo de DSpark en GPQA.
- Entrenado y servido sin memoria de rechazo, lo que puede afectar a la robustez en distribuciones distintas a las de entrenamiento.
- Los resultados provienen de 40 prompts por conjunto y una sola maquina GB10; la variacion entre ejecuciones (~±0,1) limita la significacion de diferencias pequenas.
- Idiomas soportados no documentados; los prompts de entrenamiento son mayoritariamente en ingles (dataset de NVIDIA).
- Riesgo de alucinacion: no aplica de forma directa, ya que el objetivo verifica cada token; el riesgo recae en el modelo base.
- Licencia Apache 2.0 permite uso comercial del drafter, pero el uso del objetivo Inkling-2-Mini depende de su propia licencia.
- Dependencia de custom_code y de un PR no fusionado de vLLM: la integracion puede romperse con actualizaciones del framework.

## Enlaces

- Hugging Face: https://huggingface.co/olka-fi/Inkling-2-Mini-DNeo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper DNeo: https://arxiv.org/abs/2611.21925
- Repositorio speculators: https://github.com/vllm-project/speculators
- PR de vLLM con el metodo dneo: https://github.com/vllm-project/vllm/pull/70113
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Llama-Nemotron-Post-Training-Dataset
