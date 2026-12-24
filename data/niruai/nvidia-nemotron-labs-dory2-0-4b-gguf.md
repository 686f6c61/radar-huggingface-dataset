# niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory2.0-4B es un modelo de lenguaje de 4.116.202.816 parametros (aproximadamente 4,1 mil millones) desarrollado por NVIDIA Labs, distribuido en formato GGUF y re-cuantizado por el laboratorio independiente NIRU AI. Su rasgo diferencial es una arquitectura hibrida con bloque recurrente compartido (looped, de tipo latente-recurrente) que combina Gated-DeltaProduct con atencion clasica, permitiendo ejecutar el mismo bloque entre 1 y 4 veces por peticion para intercambiar computo por precision sin anadir parametros nuevos.

El modelo esta orientado a generacion de texto conversacional en ingles, con una ventana de contexto de hasta 256K tokens, lo que lo hace apto para tareas de contexto largo en hardware de gama media. La version publicada en este repositorio es una conversion cuantizada en K-quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) pensada para ejecutarse en `llama.cpp` y herramientas compatibles con GGUF, incluyendo despliegue en CPU y offload parcial a GPU.

Su relevancia actual radica en dos factores: por un lado, demuestra la viabilidad de arquitecturas recurrentes hibridas en la frontera de los 4B parametros; por otro, al estar cuantizado en ficheros de entre 2,69 GB y 4,39 GB, habilita inferencia local en portatiles y dispositivos de borde con memoria limitada. La licencia es OpenMDW-1.1 (identificada como "other" en el Hub) y el modelo base es `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida looped (latente-recurrente): Gated-DeltaProduct + atencion, con bloque recurrente compartido ejecutado 1-4 veces por peticion |
| Parametros totales | 4.116.202.816 (aprox. 4,1B) |
| Parametros activos | No aplica (no es MoE); el bloque compartido se reutiliza en bucle |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants, sin importance matrix); Q3/IQ3/Q2/IQ2/IQ1 anunciados como futuros |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizado desde el GGUF BF16 original de NVIDIA) |

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura hibrida de tipo looped o latente-recurrente: un bloque recurrente compartido que integra Gated-DeltaProduct y mecanismos de atencion se ejecuta entre 1 y 4 veces por peticion. El numero de iteraciones se controla mediante el parametro `dory2.num_loops` (1 para minimo computo, 2 como valor recomendado, 4 para maxima precision). Este diseno permite escalar la capacidad de razonamiento en tiempo de inferencia sin incrementar el numero de parametros del modelo, un enfoque cercano a las tecnicas de computo adaptativo en test-time.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otros ajustes por preferencias; la model card del repositorio cuantizado no los detalla y remite a la model card original de NVIDIA para benchmarks y ajustes de muestreo. La cuantizacion se realizo directamente desde el GGUF BF16 de NVIDIA con `llama-quantize` de un fork de `llama.cpp` con soporte dory2 (revision `c7a20095`), y cada fichero fue sometido a una prueba basica (smoke test) en GPU con `llama-cli` antes de su publicacion.

## Capacidades

- Generacion de texto en ingles con modo conversacional y de chat.
- Razonamiento multi-paso mediante el bucle recurrente configurable (1-4 iteraciones), con instrucciones del tipo "think step by step" en los ejemplos de la model card.
- Procesamiento de contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Ejecucion en CPU y con offload a GPU mediante `llama.cpp` (flag `-ngl`), compatible con `llama-server`, LM Studio y Ollama mediante importacion de GGUF.
- Control fino de calidad/latencia a traves del parametro `dory2.num_loops`.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatiles: con la cuantizacion Q4_K_M (2,69 GB) y 1-2 GB adicionales para la ventana de contexto, el modelo cabe en equipos con 8 GB de RAM y ofrece respuestas de chat en ingles sin conexion.
- Analisis de documentos largos en el borde: la ventana de 256K tokens permite resumir o responder preguntas sobre contratos, informes o registros extensos en dispositivos sin GPU dedicada.
- Prototipado de agentes de razonamiento: el parametro `dory2.num_loops` permite subir a 4 iteraciones en tareas que requieren mayor precision (matematicas, logica) y bajar a 1 cuando prima la latencia.
- Inferencia en servidores de bajo coste: con Q6_K (3,39 GB) y `llama-server` se puede desplegar un endpoint compatible con la API de chat para cargas internas en ingles.
- Educacion y tutoria automatizada: el modelo puede generar explicaciones paso a paso en ingles, aprovechando el modo de razonamiento con bucles adicionales.
- Evaluacion comparativa de arquitecturas hibridas: investigadores pueden medir el impacto del numero de bucles en calidad y throughput usando los mismos pesos cuantizados.
- Integracion en pipelines de CI para pruebas de regresion de modelos GGUF: el reducido tamano de los ficheros facilita descargar y ejecutar smoke tests en runners con CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado remite a la model card original de NVIDIA para los datos de evaluacion.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente el tamano del fichero mas 1-2 GB para la ventana de contexto. Para Q8_0 (4,39 GB) se recomiendan unos 6-7 GB; Q6_K (3,39 GB) unos 5-6 GB; Q5_K_M (3,03 GB) unos 5 GB; Q4_K_M (2,69 GB) unos 4-5 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. El modelo funciona en CPU y admite offload a GPU con `-ngl 99` en builds de `llama.cpp` con soporte dory2.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de consumo con 6-8 GB de VRAM usando Q4_K_M o Q5_K_M, y en GPUs de 8-12 GB con Q6_K o Q8_0, siempre que el build de `llama.cpp` soporte la arquitectura dory2.
- Opciones de despliegue: `llama.cpp` (build con soporte dory2, por ejemplo la rama `nemotron-academia` de `shan18/llama.cpp` fijada a `c7a2009584dce855eb7dece379010e89f1ceb521`), `llama-cli`, `llama-server`, LM Studio y Ollama mediante importacion de GGUF. Se requiere un build con dory2 hasta que se integre el PR #32766 en `llama.cpp`.
- Latencia y throughput: no se proporcionan cifras concretas. El coste computacional escala con el valor de `dory2.num_loops` (1 minimo, 2 recomendado, 4 maximo).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo se situa en la categoria de LLM de ~4B parametros con contexto muy largo (256K) y arquitectura hibrida recurrente, un nicho poco poblado frente a transformers densos de tamano similar.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B (esta ficha) | ~4,1B | 256K | Hibrida looped (Gated-DeltaProduct + atencion) | OpenMDW-1.1 | GGUF cuantizado en Hub |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Es una re-cuantizacion comunitaria: no se realizo entrenamiento adicional ni evaluacion exhaustiva, unicamente un smoke test en GPU con `llama-cli`.
- Requiere un build de `llama.cpp` con soporte dory2 (PR #32766 pendiente de integracion); sin el, la carga del modelo falla.
- Sin el override `dory2.num_loops`, el comportamiento por defecto es de 1 bucle, lo que reduce la calidad respecto al ajuste recomendado de 2.
- El numero de bucles afecta tanto a la calidad como a la velocidad; en produccion conviene fijarlo explicitamente.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al no haber benchmarks publicados en este repositorio, no se puede estimar su fiabilidad relativa.
- Licencia OpenMDW-1.1: conviene revisar los terminos completos antes de uso comercial, ya que el Hub la etiqueta como "other".
- Los cuants sub-Q4 (Q3/IQ3/Q2/IQ2/IQ1) aun no estan disponibles en el repositorio.
- El repositorio tiene 0 descargas y 5 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW-1.1 (referenciada en el modelo base): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Fork de llama.cpp con soporte dory2: rama `nemotron-academia` de `shan18/llama.cpp`, revision `c7a2009584dce855eb7dece379010e89f1ceb521`
- Instagram de NIRU AI: https://www.instagram.com/niruailab
