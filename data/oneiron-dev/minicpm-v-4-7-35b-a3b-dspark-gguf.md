# oneiron-dev/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-DSpark-GGUF es un modelo borrador (*drafter*) para decodificacion especulativa, publicado por oneiron-dev, que acelera la generacion de texto del modelo multimodal MiniCPM-V 4.7 35B A3B de OpenBMB cuando se ejecuta en llama.cpp. No es un modelo autonomo: se carga junto al modelo objetivo y predice los siguientes tokens, que MiniCPM verifica en un solo paso y conserva solo los que coinciden con su propia distribucion.

El borrador procede del DSpark propio de OpenBMB, recuantizado por oneiron-dev para reducir el coste de inferencia en llama.cpp. Segun la model card, aporta una mejora de velocidad de 1,60x en el benchmark declarado (234,88 tokens/s en solitario frente a 376,84 tokens/s con el borrador, con un unico usuario, 80 prompts de MT-Bench y decodificacion greedy sobre una RTX 4090), con un coste adicional de unos 1,4 GB de VRAM.

Su relevancia practica es inmediata: permite aumentar el throughput de un modelo MoE multimodal de 35B parametros totales en GPUs de consumo sin cambiar de modelo base, siempre que el build de llama.cpp soporte el tipo de arquitectura `qwen35moe` y el modo `--spec-type draft-dspark`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa (DSpark) para el MoE MiniCPM-V 4.7 35B A3B; tipo de modelo en llama.cpp: `qwen35moe` |
| Parametros totales | 389.223.169 (metadatos del Hub) |
| Parametros activos | No disponible para el borrador; el modelo objetivo es A3B (aprox. 3B activos) |
| Longitud de contexto | No disponible de forma explicita; el archivo principal usa un vocabulario recortado de 98.304 tokens (`d2t98k`) y la card advierte sobre contexto largo en GPUs de 24 GB |
| Tipos de cuantizacion | GGUF; el archivo recomendado es `Q4_K_M_DS2-d2t98k-Q4_0`; el repositorio incluye tambien variantes con el vocabulario completo |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un *drafter* DSpark, un modelo pequeno que se ejecuta en paralelo al modelo objetivo y propone hasta 5 tokens candidatos por paso. MiniCPM-V 4.7 35B A3B verifica esos candidatos en una sola pasada y acepta el prefijo coincidente, lo que reduce el numero de pasos de decodificacion necesarios. El archivo principal utiliza un vocabulario recortado a 98.304 de los 248.144 tokens del modelo objetivo, conservando todos los tokens de control, chat, vision y video; los tokens raros los emite directamente MiniCPM. El repositorio incluye tambien archivos con el vocabulario completo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La unica informacion de proceso es que oneiron-dev recuantizo el DSpark original de OpenBMB para mejorar la velocidad en llama.cpp: en sus pruebas fue unos pocos por ciento mas rapido que el archivo mas rapido de OpenBMB, a cambio de un consumo de memoria ligeramente superior.

## Capacidades

- Decodificacion especulativa: propone hasta 5 tokens por paso (`--spec-draft-n-max 5`) con verificacion en un solo paso por parte del modelo objetivo.
- Generacion de texto acelerada: la mejora medida es de 1,60x en tokens/s en el benchmark declarado (1,58x con muestreo a temperatura 1).
- Compatibilidad con entradas multimodales: funciona junto al proyector `mmproj-model-f16.gguf` para imagen y video, aunque las mediciones publicadas son solo con prompts de texto.
- Soporte de vocabulario recortado: el archivo `d2t98k` cubre 98.304 tokens e incluye todos los tokens especiales de control, chat, vision y video.
- No es un modelo conversacional autonomo: no genera respuestas por si mismo, solo predice tokens para el modelo objetivo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking propias del borrador.

## Casos de uso

- Aceleracion de inferencia en local con una sola GPU: cargar el borrador junto a MiniCPM-V 4.7 35B A3B en llama.cpp para aumentar el throughput de un unico usuario, escenario en el que la decodificacion especulativa reporta la mejora de 1,60x.
- Generacion de matematicas y extraccion de datos: la card indica que estas tareas corrieron mas del doble de rapido con el borrador, por lo que es adecuado para pipelines de extraccion estructurada y resolucion de problemas numericos.
- Asistentes de texto de baja latencia en escritorio: con un modelo objetivo cuantizado a IQ4_XS y el borrador en Q4_K_M, el conjunto cabe en una GPU de 24 GB para uso de texto, reduciendo el tiempo hasta el primer token completo en tareas de respuesta corta.
- Servicio de chat multimodal con imagen: combinando el borrador con el proyector `mmproj-model-f16.gguf`, se mantiene la aceleracion en la parte de texto mientras se procesan imagenes o video, aunque no hay mediciones publicadas de latencia en ese modo.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir el impacto de DSpark frente a otros drafters o frente a decodificacion sin borrador en un mismo hardware.
- Prototipado de aplicaciones sobre llama.cpp: permite integrar el modelo objetivo en un servidor `llama-server` con `--spec-type draft-dspark` sin modificar el codigo de la aplicacion, solo cambiando los argumentos de lanzamiento.

## Benchmarks y rendimiento

| Metrica | MiniCPM solo | Con DSpark | Mejora |
|---|---|---|---|
| Tokens/s (ponderado, RTX 4090, 1 usuario, 80 prompts MT-Bench, greedy) | 234,88 | 376,84 | 1,60x |
| Tokens/s con muestreo a temperatura 1 | No disponible | No disponible | 1,58x |

Condiciones del benchmark declarado: RTX 4090, un unico usuario, 80 prompts de MT-Bench, decodificacion greedy, solo prompts de texto. La mejora varia segun el tipo de salida: matematicas y extraccion superaron el doble de velocidad, mientras que escritura libre y roleplay ganaron menos de un quinto. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM adicional para el borrador: aproximadamente 1,4 GB sobre lo que ocupa MiniCPM-V 4.7 35B A3B.
- GPU recomendada en las mediciones: RTX 4090 (24 GB). En una tarjeta de 24 GB el espacio se vuelve ajustado si se anaden el proyector de imagen y un contexto largo.
- Cabe en GPU de consumo de 24 GB para uso de texto con el modelo objetivo en IQ4_XS y el borrador en Q4_K_M; para imagen o video hay que sumar el proyector `mmproj-model-f16.gguf`.
- Despliegue: llama.cpp (`llama-server`) con soporte de `qwen35moe` y `--spec-type draft-dspark`. No se documentan opciones para vLLM, TGI u Ollama.
- Throughput estimado: 376,84 tokens/s ponderados en el benchmark declarado; latencia no disponible.
- Nota de escalado: la card advierte de que el borrador suele beneficiar a un unico usuario; para servir a varios usuarios puede ser mas rapido usar decodificacion por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| oneiron-dev/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF | Drafter DSpark recuantizado | 389 M | No disponible | 1,60x sobre MiniCPM solo (RTX 4090) | Apache-2.0 |
| openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf | Drafter DSpark original de OpenBMB | No disponible | No disponible | Unos pocos por ciento mas lento que el de oneiron-dev, segun la card | No disponible |
| openbmb/MiniCPM-V-4.7-35B-A3B | Modelo objetivo MoE multimodal | 35B totales, 3B activos | No disponible | 234,88 tokens/s sin borrador en el mismo test | No disponible |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con MiniCPM-V 4.7 35B A3B; no es compatible con otros modelos.
- Requiere un build de llama.cpp con soporte de `qwen35moe` y `--spec-type draft-dspark`; sin esas funciones no se puede cargar.
- La verificacion de varios tokens a la vez puede alterar empates cercanos entre tokens, de modo que el texto generado puede diferir del que produce MiniCPM en solitario incluso con decodificacion greedy. Si se necesita exactamente la salida original, hay que prescindir del borrador.
- Consumo extra de unos 1,4 GB de VRAM; en GPUs de 24 GB con proyector de imagen y contexto largo el margen es escaso.
- Las mediciones solo cubren prompts de texto; no hay datos de latencia o throughput con imagen o video.
- La ganancia es muy dependiente del tipo de tarea: menos de un quinto en escritura libre y roleplay frente a mas del doble en matematicas y extraccion.
- Para multiples usuarios concurrentes puede ser mas eficiente la decodificacion por lotes que la especulativa.
- El archivo principal usa un vocabulario recortado de 98.304 tokens; los tokens raros los genera el modelo objetivo, lo que puede afectar a dominios con vocabulario muy especifico.
- Licencia Apache-2.0: permite uso comercial, pero el modelo objetivo y el proyector tienen sus propias condiciones que deben revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Drafter original de OpenBMB: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B-DSpark-gguf
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/MiniCPM-V-4.7-35B-A3B-DSpark-GGUF/resolve/main/oneiron-release.json
