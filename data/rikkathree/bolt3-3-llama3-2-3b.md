# rikkathree/bolt3.3-llama3.2-3b

## Resumen

Bolt-3.3 es un retrofit del modelo instruct de Meta `meta-llama/Llama-3.2-3B-Instruct` en el que se sustituye el mecanismo de atencion estandar por atencion lineal de estado acotado (Bolt3Attn). El autor, rikkathree, mantiene el repositorio `Rikka3/bolt_attention` con el codigo y la documentacion del metodo. El objetivo es reducir el coste de memoria del estado activo en contextos largos y acelerar la decodificacion sin degradar de forma significativa la calidad respecto al modelo donante.

La modificacion afecta a 24 capas con atencion Bolt3Attn de coste O(1) puro y 4 capas intermedias "Cold-Armed" dispersas. Los MLP y las proyecciones quedan congelados y el modelo se recupera mediante destilacion de conocimiento de segunda etapa sobre 8,0 millones de tokens. El resultado declarado es una velocidad de decodificacion 1,40 veces mayor a 64k tokens y una reduccion del 83,2 % en RAM de estado activo, con una media de 7 tareas de 61,07 % frente a 61,16 % del donante.

El modelo es relevante para escenarios de inferencia en CPU y contextos largos, ya que incluye un motor nativo AVX-512F/AVX2+FMA con cuantizacion int4 e int8. La licencia heredada es llama3.2, con las restricciones de uso comercial que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Llama-3.2-3B con 24 capas Bolt3Attn (atencion lineal de estado acotado) y 4 capas Cold-Armed dispersas en profundidad media |
| Parametros totales | no disponible (hereda el tamano de Llama-3.2-3B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | evaluado hasta 64k tokens (no se declara maximo oficial) |
| Tipos de cuantizacion | int4 (Q4_0), int8 (Q8_0) en motor CPU nativo; pesos completos en GPU |
| Idiomas soportados | no disponible (heredados de Llama-3.2-3B-Instruct) |
| Licencia | llama3.2 |
| Formato de pesos | checkpoint `.pth` propio (`bolt33_llama32_3b_latest.pth`); requiere el donante `meta-llama/Llama-3.2-3B-Instruct` |
| Tamano del repo | 14,4 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

Bolt-3.3 reemplaza la atencion softmax tradicional por Bolt3Attn, un mecanismo de atencion lineal con estado acotado de complejidad O(1) por paso de decodificacion. De las 28 capas del transformer original, 24 usan Bolt3Attn puro y 4 son capas "Cold-Armed" de atencion dispersa situadas en profundidad media, que actuan como mecanismo de recuperacion de informacion de largo alcance. Los MLP y las proyecciones se mantienen congelados durante el proceso de recuperacion.

El ajuste se realiza mediante destilacion de conocimiento de segunda etapa (Stage-2 KD) sobre 8,0 millones de tokens, con una funcion de perdida de evaporacion (`--evict-loss 0.5`) que penaliza la perdida de informacion en el estado acotado. La model card reporta una perplejidad de validacion retenida de 3,80 frente a 3,74 del donante (factor 1,017), una divergencia KL de 0,0259 y una coincidencia Top-1 del 95,05 %, lo que indica que el retrofit preserva en gran medida la distribucion del modelo original. El checkpoint se sirve mediante el paquete `bolt3` del repositorio, con soporte opcional de paginacion Tier-2 de sub-bloques 4x32.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo donante Llama-3.2-3B-Instruct.
- Resolucion de problemas matematicos de varios pasos (GSM8K 83,0 % en la evaluacion del autor).
- Generacion de codigo (HumanEval 55,49 %, MBPP 44,5 %).
- Seguimiento de instrucciones (IFEval 87,5 %).
- Razonamiento de sentido comun y conocimiento factual (HellaSwag 60,5 %, ARC-Challenge 42,0 %, MMLU 54,5 %).
- Inferencia en CPU con motores nativos AVX-512F y AVX2+FMA en int4 e int8.
- Soporte de contextos largos de hasta 64k tokens con estado activo reducido.
- Capacidades multilingues y de tool calling: no declaradas explicitamente en la informacion disponible; se asumen las del modelo base.

## Casos de uso

- Inferencia en CPU sin GPU: el motor nativo AVX-512F/AVX2+FMA permite servir el modelo en int4 a 18,96 tok/s de decodificacion y 60,25 tok/s de prefill con 6.170 MB de RSS, adecuado para entornos sin acelerador dedicado.
- Procesamiento de documentos largos: la ventana de 64k tokens con estado activo de 1.202 MB permite resumir o extraer informacion de contratos, informes o transcripciones sin el coste de memoria de una atencion completa.
- Asistentes conversacionales multi-turno: el estado acotado evita el crecimiento lineal del KV cache, lo que abarata conversaciones largas en produccion.
- Generacion de codigo asistida: los resultados de HumanEval y MBPP permiten integrarlo en herramientas de autocompletado o revision de parches en pipelines de CI/CD.
- Razonamiento matematico en entornos educativos: con GSM8K en torno al 83 %, sirve para tutoria automatizada de problemas aritmeticos de varios pasos.
- Clasificacion y extraccion de informacion en lote: el throughput de prefill (60,25 tok/s en CPU int4) permite procesar lotes de documentos cortos en servidores sin GPU.
- Despliegue en dispositivos de borde: el bajo consumo de RAM de estado activo (1.202 MB a 64k) facilita ejecucion en equipos con memoria limitada.

## Benchmarks y rendimiento

Resultados declarados por el autor, comparando el donante y Bolt-3.3 sobre muestras de 200 ejemplos (HumanEval n=164):

| Metrica | Donante Llama-3.2-3B-Instruct | Bolt-3.3 (auto4) | Notas |
|---|---:|---:|---|
| MMLU | 56,00 % | 54,50 % | McNemar 0/3, p=0,250 |
| ARC-Challenge | 43,00 % | 42,00 % | 0/2, p=0,500 |
| HellaSwag | 60,00 % | 60,50 % | 1/0, p=1,000 |
| GSM8K (cap=512) | 83,50 % | 83,00 % | 9/10, p=1,000 |
| HumanEval | 56,10 % | 55,49 % | 1/2, p=1,000 |
| MBPP | 43,50 % | 44,50 % | 3/1, p=0,625 |
| IFEval | 86,00 % | 87,50 % | 5/2, p=0,453 |
| Media de 7 tareas | 61,16 % | 61,07 % | -0,09 %, todas p >= 0,250 |
| Velocidad de decodificacion a 64k | 39,6 tok/s | 55,5 tok/s | 1,40x mas rapido |
| RAM de estado activo a 64k | 7.168,0 MB | 1.202,36 MB | -83,2 % |
| Perplejidad de validacion retenida | 3,74 | 3,80 | 1,017x, KL 0,0259, Top1 95,05 % |
| CPU Q4_0 int4, 12 hilos | no disponible | 18,96 tok/s decodificacion | 60,25 tok/s prefill, 6.170 MB RSS, cos 0,9945 |
| CPU Q8_0 int8, 12 hilos | no disponible | 14,74 tok/s decodificacion | 53,83 tok/s prefill, 7.511 MB RSS, cos 0,99999 |

## Requisitos de hardware

- VRAM para GPU: no disponible de forma explicita; el checkpoint completo ocupa 14,4 GB en el repositorio, aunque el modelo base de 3B en fp16 requiere aproximadamente 6-7 GB y en int8 unos 3-4 GB.
- GPU recomendadas: el autor reporta pruebas en RTX PRO 6000; cualquier GPU con al menos 8 GB de VRAM deberia poder alojar el modelo en fp16 o int8.
- GPU de consumo: cabe en tarjetas consumer como RTX 3060 de 12 GB, RTX 4070 o superiores en fp16; en int4 cabria en GPUs de 6-8 GB.
- CPU: motor nativo AVX-512F o AVX2+FMA; el autor reporta 18,96 tok/s en int4 y 14,74 tok/s en int8 con 12 hilos y 6.170-7.511 MB de RSS.
- Despliegue: paquete `bolt3` del repositorio `Rikka3/bolt_attention` con comandos `python -m bolt3 serve` para GPU (con `--tier2` opcional) y CPU (`--cpu --cpu-dtype int4`).
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; el formato `.pth` propio y la atencion Bolt3Attn requieren el runtime del autor.
- Latencia y throughput: 55,5 tok/s de decodificacion a 64k en RTX PRO 6000; 60,25 tok/s de prefill en CPU int4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bolt-3.3 Llama-3.2-3B | ~3B (heredados) | hasta 64k evaluados | llama3.2 | Hugging Face + GitHub del autor | Atencion lineal, motor CPU propio, media 7 tareas 61,07 % |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face oficial | Modelo donante, media 7 tareas 61,16 %, requiere runtime estandar |
| Qwen2.5-3B-Instruct | ~3B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia mas permisiva; sin datos comparativos en la informacion disponible |
| Phi-3.5-mini-instruct | ~3,8B | 128k | MIT | Hugging Face | Alternativa de tamano similar; sin datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- El modelo hereda los sesgos y riesgos de alucinacion de Llama-3.2-3B-Instruct; no se han publicado evaluaciones de sesgo especificas para el retrofit.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta.
- El checkpoint se distribuye en formato `.pth` propio y requiere el runtime `bolt3` y el modelo donante; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- El contexto maximo no se declara formalmente; las pruebas llegan a 64k tokens, por lo que no hay garantia de comportamiento estable mas alla.
- La evaluacion se basa en muestras pequenas (n=200, HumanEval n=164) y con intervalos de confianza amplios; las diferencias frente al donante no son estadisticamente significativas, pero tampoco se demuestra mejora.
- La perplejidad de validacion es ligeramente superior a la del donante (3,80 frente a 3,74), lo que sugiere una pequena perdida de calidad en la distribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- No se declaran capacidades de tool calling, agentes o vision; cualquier uso en esos escenarios depende de las capacidades del modelo base y no esta verificado en el retrofit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rikkathree/bolt3.3-llama3.2-3b
- Repositorio de codigo: https://github.com/Rikka3/bolt_attention (rama `bolt3`)
- Sitio interactivo del proyecto: https://rikka3.github.io/bolt_attention/
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
