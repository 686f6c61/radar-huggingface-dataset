# Xylolabs/Mistral-7B-v0.3-MLX-8bit

## Resumen

Xylolabs/Mistral-7B-v0.3-MLX-8bit es una cuantizacion en 8 bits del modelo base mistralai/Mistral-7B-v0.3, empaquetada en formato MLX y orientada a la ejecucion en Apple silicon mediante la libreria mlx-lm. El modelo original lo desarrolla Mistral AI y esta cuantizacion la publica Xylolabs. Resuelve el problema de ejecutar un transformer de 7.000 millones de parametros con el maximo de fidelidad posible frente al modelo en BF16, pero ocupando menos memoria (el checkpoint pesa 7,7 GB) en equipos con memoria unificada de Apple.

Se trata de una cuantizacion con muy baja divergencia respecto a la referencia BF16: KL de 0,000534 en WikiText-2 y una tasa de coincidencia top-1 del 98,74 %, lo que la convierte en una opcion practica para despliegues locales en Mac con contexto de hasta 32.000 tokens. Su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

La relevancia actual radica en que permite ejecutar Mistral-7B-v0.3 en portatiles y estaciones Mac con 64-128 GB de memoria unificada, sin renunciar a calidad, dentro de un ecosistema (MLX) que Apple mantiene activamente y que compite en rendimiento con llama.cpp o vLLM en entornos sin GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Mistral-7B-v0.3) |
| Parametros totales | no disponible (etiqueta `7B` del modelo base; recuento no verificado segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (segun tabla de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); el mismo autor publica variantes de 6-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 7,7 GB |
| Libreria de inferencia | mlx-lm (MLX) |
| Modelo base | mistralai/Mistral-7B-v0.3 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3: un transformer decoder-only con atencion por ventanas deslizantes (sliding window attention) y rotary embeddings, entrenado por Mistral AI. La version v0.3 amplia el contexto a 32.000 tokens respecto a versiones anteriores. Este repositorio no entrena el modelo, sino que aplica cuantizacion de pesos en 8 bits y los convierte al formato MLX para su ejecucion en Apple silicon mediante `mlx-lm`.

No se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO del modelo base. La model card se limita a documentar el proceso de cuantizacion y su fidelidad respecto a BF16. La evaluacion de calidad reportada mide divergencia KL y coincidencia top-1 en WikiText-2, en el conjunto "Chat" y en un conjunto "Held-out", proporcionando artefactos (CSV y graficas) para comparar variantes de 8, 6, 4 y 3 bits.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento multi-paso, matematica y generacion de codigo, heredados del modelo base Mistral-7B-v0.3.
- Contexto largo de hasta 32.000 tokens, adecuado para documentos extensos, resumenes y conversaciones largas.
- Modelo base (no instruct), por lo que el seguimiento de instrucciones y el rol de chat deben gestionarse con el template y prompt adecuados.
- Ejecucion local en Apple silicon mediante `mlx-lm`, que expone CLI y API Python para generacion.
- Capacidades de tool calling y agentes: no documentadas en la informacion disponible para esta cuantizacion; dependen del modelo base y del prompt.
- No se documentan capacidades de vision, audio ni modo "thinking".

## Casos de uso

- Ejecucion local en Mac para desarrollo y prototipado: con 7,7 GB de checkpoint en 8 bits, el modelo cabe holgadamente en un Mac con 32 GB de memoria unificada, permitiendo iterar sin depender de la nube ni de GPUs NVIDIA.
- Resumen y analisis de documentos largos: el contexto de 32.000 tokens permite procesar articulos, informes o expedientes de decenas de paginas en una sola llamada, con coste de inferencia local.
- Generacion de codigo en entornos aislados: al no requerir conexion externa, puede integrarse en scripts de desarrollo personal en Mac para autocompletado, refactorizacion o generacion de tests sin enviar codigo a terceros.
- Procesamiento batch offline: la CLI de `mlx_lm.generate` permite lanzar lotes de generaciones sobre ficheros de prompts en pipelines de datos, con throughput predecible y coste amortizado.
- Asistente de busqueda y extraccion sobre corpus propios: combinado con un indice vectorial local, sirve para RAG sobre documentacion interna o notas personales, manteniendo la confidencialidad en el dispositivo.
- Evaluacion comparativa de cuantizaciones: util como referencia de 8 bits frente a las variantes de 6, 4 y 3 bits del mismo autor para medir el impacto de la cuantizacion en tareas reales antes de desplegar la variante mas ligera.
- Laboratorio docente e investigacion: permite a estudiantes ejecutar un modelo de 7B cuantizado en hardware Apple comun, para experimentos de prompting o analisis de comportamiento sin infraestructura GPU.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad respecto a BF16 para las cuatro variantes del autor (8, 6, 4 y 3 bits). Se presentan tal cual se reportan:

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,701 | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % | no disponible |
| Xylolabs MLX 6-bit | 6,070 | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % | 6/7 |
| Xylolabs MLX 4-bit | 4,203 | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % | no disponible |
| Xylolabs MLX 3-bit | 3,528 | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % | 7/7 |

No se proporcionan resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible. Las cifras reportadas miden fidelidad respecto a BF16, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM / memoria unificada: el checkpoint de 8 bits pesa 7,7 GB; en inferencia hay que sumar cache KV para el contexto. La model card recomienda equipos Apple silicon con 128, 256 o 512 GB de memoria unificada para contexto de 32K, lo que indica margen amplio para el cache KV y para el sistema operativo.
- GPU recomendadas: Apple silicon (M1/M2/M3/M4 en configuraciones Pro, Max o Ultra). No se documenta soporte para GPUs NVIDIA o AMD en esta cuantizacion MLX.
- Cabe en hardware consumer: si, en Mac con memoria unificada de 16 GB en adelante para contextos cortos; 32 GB o mas para contextos largos (32K).
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python), MLX. No aplica a vLLM, llama.cpp, Ollama ni TGI, salvo que se use el modelo base en otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple silicon y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 7B (recuento no verificado) | 32K | 8-bit MLX | Apache-2.0 | Hugging Face |
| Xylolabs/Mistral-7B-v0.3-MLX-6bit | 7B (recuento no verificado) | 32K | 6-bit MLX | Apache-2.0 | Hugging Face |
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 7B (recuento no verificado) | 32K | 4-bit MLX | Apache-2.0 | Hugging Face |
| Xylolabs/Mistral-7B-v0.3-MLX-3bit | 7B (recuento no verificado) | 32K | 3-bit MLX | Apache-2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 | 7B | 32K | BF16 | Apache-2.0 | Hugging Face |

Frente a la version BF16 original, esta 8-bit reduce el peso de 14 GB aproximados a 7,7 GB con una coincidencia top-1 del 98,7 % en WikiText-2. Frente a la variante de 4 bits del mismo autor, la 8-bit ofrece mucha mayor fidelidad (93,2 % top-1 en 4-bit) a cambio de casi el doble de memoria. No se han encontrado comparativas contra otros modelos de 7B cuantizados (Llama-3-8B, Qwen2.5-7B, etc.) en la informacion disponible.

## Limitaciones y advertencias

- Modelo base, no instruct: no responde de forma fiable a instrucciones conversacionales sin ingenieria de prompt o ajuste posterior.
- Sesgos y datos de entrenamiento: no se documenta la composicion del dataset del modelo base en la model card, por lo que el riesgo de sesgo es desconocido.
- Alucinacion: como cualquier LLM de 7B, puede inventar hechos, especialmente en tareas factuales o con contexto injectado.
- Idiomas: la lista de idiomas soportados no esta declarada; el rendimiento fuera del ingles puede degradarse.
- La cuantizacion 8-bit introduce una pequena divergencia (KL 0,000534) respecto a BF16, aceptable para la mayoria de tareas pero medible en tareas de codigo o matematicas.
- Restricciones de licencia: Apache-2.0, permiso comercial sin obligaciones de atribucion mas alla de la licencia. Deben conservarse las notas de `NOTICE` mencionadas por el autor.
- Portabilidad: los pesos estan en formato MLX y solo se ejecutan con `mlx-lm` en Apple silicon; no son directamente consumibles por llama.cpp, vLLM o TGI.
- En contextos de 32K la memoria necesaria crece notablemente por el cache KV; la model card solo recomienda equipos con 128+ GB de memoria unificada, lo que sugiere precaucion con equipos de 16-32 GB para contextos largos.
- Recuento de parametros no verificado segun la propia model card; no debe inferirse tamano de pesos ni VRAM exacta a partir de la etiqueta `7B`.
- El numero de descargas (691) y likes (1) es bajo, lo que indica una validacion comunitaria limitada en el momento de redactar esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
