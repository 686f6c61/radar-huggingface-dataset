# RedHatAI/GLM-5.3-Flash-speculator.dspark

## Resumen

`RedHatAI/GLM-5.3-Flash-speculator.dspark` es un modelo borrador (drafter) para decodificacion especulativa del modelo objetivo `zai-org/GLM-5.3-Flash`, desarrollado por Red Hat AI. No es un modelo de lenguaje autonomo: su funcion es proponer hasta 8 tokens por paso de decodificacion que el modelo verifier valida en paralelo, reduciendo la latencia de generacion sin alterar la distribucion de salida del modelo objetivo.

Tecnicamente implementa el algoritmo DSpark, una extension de DFlash que anade una cabeza de Markov (rango 256) para modelar dependencias entre tokens dentro de cada bloque y una cabeza de confianza que predice la probabilidad de aceptacion por posicion. El borrador es un backbone de 5 capas de estilo Qwen3 que consume seis estados ocultos auxiliares del modelo objetivo (capas 20, 28, 32, 36, 40 y 44) mas su estado oculto final implicito (capa 45).

Su relevancia actual es practica: permite acelerar la inferencia de un modelo de contexto muy largo (1.048.576 tokens configurados) con un borrador de solo 2.539 millones de parametros, publicado con licencia MIT y disenado para integrarse en vLLM mediante el plugin Speculators. El checkpoint es una release preview (epoca 2 de 3) y requiere una build de vLLM con soporte DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DSparkDraftModel` (borrador de 5 capas, backbone estilo Qwen3, con cabeza de Markov y cabeza de confianza) |
| Parametros totales | 2.539.312.001 (2,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens configurados (longitud de secuencia de entrenamiento: 8.192) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16) |
| Modelo base / verifier | `zai-org/GLM-5.3-Flash` (`Glm5NextForConditionalGeneration`) |
| Longitud maxima de borrador | 8 tokens por paso |
| Capas objetivo explicitas | 20, 28, 32, 36, 40, 44 |
| Capa objetivo final implicita | 45 |
| Vocabulario del borrador | 154.880 (mask token ID: 154.856) |
| Cabeza de Markov | vanilla, rango 256 |
| Cabeza de confianza | activada, con caracteristicas de Markov |
| Anclas maximas | 512 |
| Checkpoint publicado | epoca 2, paso global 270.979 |
| Libreria | speculators |
| Tamano del repo | 10,2 GB |

## Arquitectura y entrenamiento

El borrador es una red de 5 capas transformer de estilo Qwen3 que no predice tokens desde cero, sino condicionada a los estados ocultos del modelo objetivo. En cada paso de decodificacion se seleccionan 512 anclas por secuencia y se extraen seis estados ocultos auxiliares de capas intermedias del verifier (20, 28, 32, 36, 40, 44) junto con el estado final implicito de la capa 45. Sobre esa representacion, DSpark anade una cabeza de Markov de rango 256 que captura dependencias intra-bloque entre los 8 tokens propuestos, y una cabeza de confianza que estima la aceptacion por posicion, lo que permite truncar el borrador de forma adaptativa. El muestreo usa `sample_from_anchor=true` y `block_size=8`.

El entrenamiento partio de una inicializacion fresca comun de 5 capas DSpark y uso una version regenerada de `mlabonne/open-perfectblend` con el propio GLM-5.3-Flash a temperatura 1,0 y esfuerzos de razonamiento `low`, `high` y `max`. El JSONL original tenia 1.731.254 filas; tras descartar 7.521 con mascara de perdida vacia quedaron 1.723.733 ejemplos validos, truncados a 8.192 tokens, con particion 99/1 train-validacion. La funcion de perdida combina entropia cruzada (0,1) y distancia de variacion total (0,9); el optimizador es Muon con learning rate 1e-3 y scheduler lineal, con FSDP sobre cuatro rangos. La extraccion de estados ocultos se hizo con vLLM `0.28.1rc1.dev580+g385dce36b` sobre dos trays de NVIDIA GB300 y el entrenamiento con Speculators commit `b9c51bc`. El checkpoint liberado corresponde al paso 270.979, al final de la epoca 2 de una ejecucion completa de tres epocas.

## Capacidades

- Decodificacion especulativa: propone hasta 8 tokens por paso para el modelo objetivo `zai-org/GLM-5.3-Flash`, con verificacion paralela en el verifier.
- Prediccion de aceptacion por posicion mediante cabeza de confianza, lo que permite ajustar dinamicamente la longitud del borrador.
- Modelado de dependencias intra-bloque mediante cabeza de Markov de rango 256.
- Soporte de contexto largo: configuracion de hasta 1.048.576 tokens en el modelo objetivo, aunque el entrenamiento se realizo con secuencias de 8.192 tokens.
- Integracion con vLLM a traves del plugin Speculators y del metodo `dspark` en `--speculative-config`.
- No realiza generacion autonoma de texto, razonamiento, codigo ni vision: hereda esas capacidades del verifier, no del borrador.
- No se documenta soporte de tool calling, agentes, modo thinking ni capacidades multimodales propias.

## Casos de uso

- Servicio de chat de baja latencia sobre GLM-5.3-Flash: el borrador permite reducir el tiempo por token en produccion con vLLM, manteniendo intacta la calidad de salida porque el verifier valida cada token propuesto.
- Inferencia de codigo asistida: en tareas tipo HumanEval el borrador alcanza una longitud de aceptacion de 4,74 tokens, lo que se traduce en una aceleracion apreciable en autocompletado y generacion de codigo.
- Razonamiento matematico de contexto largo: con una longitud de aceptacion de 6,12 en `math_reasoning`, es el escenario donde DSpark rinde mejor; adecuado para pipelines de resolucion de problemas con cadenas de razonamiento extensas.
- RAG sobre documentos extensos: con 3,80 de aceptacion en `rag` y contexto configurado de 1 M de tokens, sirve para consultas sobre corpus grandes donde la latencia de prefill y decode es critica.
- Despliegue en clúster con tensor parallelism: la configuracion validada usa `--tensor-parallel-size 4`, `--kv-cache-dtype fp8` y `--max-model-len 16384`, pensada para nodos con multiples GPU.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: al publicar tasas de aceptacion por posicion, es util como referencia reproducible para comparar DSpark frente a otros metodos (EAGLE, Medusa, n-gram).
- Reduccion de coste por token en APIs internas: al disminuir el numero de pasos de decodificacion del verifier, baja el coste computacional por respuesta en cargas de trabajo con alta concurrencia.

## Benchmarks y rendimiento

Resultados de aceptacion end-to-end con el checkpoint de epoca 2, verifier `zai-org/GLM-5.3-Flash`, temperatura 0, `top_p=1`, 8 tokens de borrador, tensor parallelism 4, contexto de servidor de 16.384 tokens y hasta 200 peticiones por dataset:

| Dataset | Longitud de aceptacion | Tasa de aceptacion | Pos 0 | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Pos 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HumanEval | 4,74 | 46,74% | 85,5% | 70,1% | 57,1% | 46,2% | 37,7% | 31,0% | 25,4% | 20,9% |
| math_reasoning | 6,12 | 63,98% | 92,9% | 85,0% | 76,3% | 67,1% | 58,0% | 50,2% | 43,9% | 38,4% |
| qa | 3,11 | 26,39% | 73,1% | 50,1% | 33,3% | 22,0% | 14,3% | 9,0% | 5,8% | 3,5% |
| question | 3,19 | 27,33% | 73,0% | 49,6% | 33,3% | 22,8% | 15,8% | 10,9% | 7,7% | 5,5% |
| rag | 3,80 | 35,01% | 80,1% | 61,5% | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, etc.) en la informacion disponible, ya que el borrador no genera respuestas evaluables de forma autonoma. Tampoco se documentan cifras de throughput o speedup frente a decodificacion sin especulacion.

## Requisitos de hardware

- VRAM estimada para el borrador: los pesos en bfloat16 ocupan aproximadamente 5,1 GB (2,54 B de parametros); el repo completo pesa 10,2 GB, por lo que conviene presupuestar entre 6 y 12 GB adicionales sobre el verifier segun el formato y el overhead de runtime.
- El requisito dominante es el del modelo objetivo GLM-5.3-Flash, no el del borrador; la configuracion validada usa tensor parallelism 4 y caché KV en fp8.
- GPU recomendadas: la validacion se realizo en trays de NVIDIA GB300; el entrenamiento uso tres trays GB300 (dos para extraccion de estados ocultos y uno para cuatro rangos FSDP). No se documentan pruebas en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo de forma aislada si se sirve junto al verifier; el borrador por si solo si cabria en una RTX 4090 de 24 GB, pero carece de utilidad sin el modelo objetivo.
- Opciones de despliegue: vLLM con soporte DSpark y el plugin Speculators (`0.7.0.dev174`), usando `--speculative-config` con `method: dspark` y `num_speculative_tokens: 8`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; la metrica publicada es la longitud de aceptacion (entre 3,11 y 6,12 tokens segun dataset), que es el factor determinante de la aceleracion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/GLM-5.3-Flash-speculator.dspark | Borrador especulativo DSpark para GLM-5.3-Flash | 2,54 B | 1.048.576 configurados | MIT | Hugging Face, preview |
| RedHatAI/GLM-5.3-Flash-speculator.dflash | Borrador especulativo DFlash (sin cabeza de Markov ni de confianza) | no disponible | no disponible | no disponible | no disponible |
| Borradores EAGLE / EAGLE-2 para modelos de la misma familia | Borrador especulativo con capa de fusion de estados ocultos | no disponible | no disponible | no disponible | no disponible |
| Medusa heads | Cabezas especulativas acopladas al verifier | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos de los modelos comparables no se han publicado en las fuentes consultadas.

## Limitaciones y advertencias

- Release preview: el checkpoint corresponde a la epoca 2 de una ejecucion de tres epocas; su configuracion y comportamiento de servicio estan validados, pero no es un checkpoint final.
- Compatibilidad: requiere una build de vLLM con soporte DSpark (probada con `0.28.1rc1.dev580+g385dce36b`) y Speculators `0.7.0.dev174`; no se garantiza compatibilidad con una release estable sin modificar de vLLM.
- Dependencia total del verifier: no puede usarse sin `zai-org/GLM-5.3-Flash`; cualquier sesgo, alucinacion o limitacion linguistica del modelo objetivo se hereda integramente.
- Contexto de entrenamiento limitado a 8.192 tokens frente a un contexto configurado de 1.048.576: el comportamiento de aceptacion en ventanas muy largas no esta validado mas alla del limite de servidor de 16.384 tokens usado en la evaluacion.
- Tasa de aceptacion baja en tareas de QA y pregunta directa (26,39% y 27,33%), con caida fuerte en posiciones altas (3,5% y 5,5% en pos 7): en esos escenarios la aceleracion real sera modesta.
- Idiomas soportados no disponibles en la model card; el dataset de entrenamiento es `open-perfectblend` regenerado, de composicion no detallada.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero la licencia del modelo objetivo debe verificarse por separado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del borrador.
- El identificador usado en los comandos de despliegue de la model card (`RedHatAI/GLM-5.3-Flash-speculator.dspark-preview`) difiere del ID del repositorio publicado (`RedHatAI/GLM-5.3-Flash-speculator.dspark`); conviene verificar el nombre correcto antes de servir.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/GLM-5.3-Flash-speculator.dspark
- Modelo base / verifier: https://huggingface.co/zai-org/GLM-5.3-Flash
- Libreria Speculators: https://github.com/vllm-project/speculators
- Commit de entrenamiento: https://github.com/vllm-project/speculators/commit/b9c51bcfc134923eae2b6a6f8246ae3500d5c42d
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
