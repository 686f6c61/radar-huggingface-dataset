# NoemaAI-labs/gemma-4-E2B-QuantReady-GGUF

## Resumen

Gemma 4 E2B QuantReady GGUF es una distribucion cuantizada en formato GGUF del modelo base NoemaAI-labs/gemma-4-E2B-QuantReady, que a su vez deriva de google/gemma-4-E2B. El autor, NoemaAI-labs, aplica una tecnica propia denominada QuantReady (descrita en su informe tecnico como zero-drift format-randomized distillation, ZD-FRD) para preparar el checkpoint de forma que las cuantizaciones posteriores conserven mayor fidelidad respecto al modelo original. El resultado son cuatro ficheros GGUF listos para llama.cpp y Ollama.

El modelo cuenta con 4.628.569.635 parametros totales en safetensors y un repositorio de 15,2 GB que incluye las variantes Q8_0, Q5_K_M, Q4_K_M y Q3_K_M. La propuesta de valor no es una arquitectura nueva, sino una mejora medible en la divergencia KL tras la cuantizacion: segun la model card, la preparacion QuantReady queda mas cerca del original en 30 de 30 exportadores probados, con una divergencia KL 1,47 veces menor en media geometrica.

Es relevante para equipos que despliegan modelos Gemma cuantizados en hardware limitado y necesitan minimizar la perdida de calidad respecto al checkpoint en precision completa. La licencia Apache 2.0 facilita el uso comercial. La model card advierte que los ficheros contienen solo el modelo de lenguaje: los codificadores de vision y audio no se han modificado respecto al original y la evaluacion se limita a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-E2B; transformer, sin confirmar en la informacion) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/gemma-4-E2B; solo se confirma que este repositorio es una cuantizacion GGUF del checkpoint NoemaAI-labs/gemma-4-E2B-QuantReady, que en precision completa calcula la misma funcion que el original. La innovacion tecnica documentada es el metodo QuantReady, que el informe tecnico identifica como zero-drift format-randomized distillation (ZD-FRD). Consiste en preparar el checkpoint antes de cuantizar para que el resultado de la cuantizacion quede sistematicamente mas cerca del modelo original que si se cuantizara directamente el checkpoint sin preparar.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en el modelo original. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. La model card indica que los codificadores de vision y audio permanecen sin cambios respecto al original, pero la evaluacion publicada se limita a uso de texto.

## Capacidades

- Generacion de texto en formato GGUF, ejecutable con llama.cpp y Ollama.
- Cuantizacion con menor divergencia KL respecto al modelo original: 1,57x menor en Q8_0, 1,42x en Q5_K_M, 1,60x en Q4_K_M y 1,92x en Q3_K_M.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el repositorio).
- Conserva los codificadores de vision y audio del modelo original, aunque no se han evaluado en esta release.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en hardware de gama de consumo: la variante Q4_K_M (3,42 GB) permite ejecutar el modelo en GPU con 6-8 GB de VRAM mediante llama.cpp u Ollama, manteniendo una divergencia KL 1,60x menor que cuantizar el original directamente.
- Sustitucion directa en pipelines existentes de llama.cpp: el comando `llama-cli -hf NoemaAI-labs/gemma-4-E2B-QuantReady-GGUF:Q4_K_M` permite probar el modelo sin cambiar la infraestructura de inferencia.
- Evaluacion comparativa de calidad de cuantizacion: el repositorio incluye una herramienta en github.com/noemaai-labs/quantready que reconstruye la release desde el original y verifica los pesos, util para auditar la fidelidad en entornos de investigacion.
- Prototipado rapido con Ollama: `ollama run hf.co/NoemaAI-labs/gemma-4-E2B-QuantReady-GGUF:Q4_K_M` permite levantar un servidor local en minutos para pruebas de concepto.
- Distribucion de modelos en entornos con ancho de banda limitado: las variantes Q3_K_M (3,19 GB) y Q4_K_M (3,42 GB) reducen el tamano de descarga frente a los 4,95 GB de Q8_0, con una penalizacion de fidelidad documentada.
- Bases para fine-tuning o destilacion sobre pesos cuantizados: al partir de un checkpoint con menor drift, los experimentos posteriores heredan una referencia mas proxima al modelo original.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL de cada fichero respecto al modelo original, comparada con la cuantizacion directa del original:

| Fichero | Tamano | Divergencia KL vs. original (mejora) |
|---|---:|---:|
| gemma-4-E2B-QuantReady-Q8_0.gguf | 4,95 GB | 1,57x menor |
| gemma-4-E2B-QuantReady-Q5_K_M.gguf | 3,62 GB | 1,42x menor |
| gemma-4-E2B-QuantReady-Q4_K_M.gguf | 3,42 GB | 1,60x menor |
| gemma-4-E2B-QuantReady-Q3_K_M.gguf | 3,19 GB | 1,92x menor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB para Q8_0, 4,2 GB para Q5_K_M, 4,0 GB para Q4_K_M y 3,7 GB para Q3_K_M, incluyendo overhead de contexto y cache KV (estimacion orientativa a partir del tamano de fichero).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB o superiores para todas las variantes; A100 y H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM para Q3_K_M y Q4_K_M; 8 GB o mas para Q5_K_M y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere soporte en plataformas de endpoints gestionados.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NoemaAI-labs/gemma-4-E2B-QuantReady-GGUF | 4.628.569.635 | no disponible | GGUF (Q3-Q8) | Apache 2.0 | Cuantizacion con drift reducido (1,42x-1,92x menor KL) |
| google/gemma-4-E2B | no disponible | no disponible | safetensors | Apache 2.0 (segun la model card) | Modelo original en precision completa |
| NoemaAI-labs/gemma-4-E2B-QuantReady | 4.628.569.635 | no disponible | safetensors | Apache 2.0 | Checkpoint preparado en precision completa, misma funcion que el original |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card evalua unicamente uso de texto; los codificadores de vision y audio no se han validado en esta release.
- Las cifras de mejora en divergencia KL provienen del autor (NoemaAI) y no de una evaluacion independiente.
- La divergencia KL menor no implica necesariamente mejor rendimiento en tareas concretas; no se publican benchmarks de tareas.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia Apache 2.0 se hereda del modelo original, pero conviene verificar los terminos de uso de google/gemma-4-E2B antes de un despliegue comercial.
- El repositorio tiene 0 likes y 1150 descargas, lo que sugiere una validacion comunitaria limitada.
- El modelo base pertenece a la familia Gemma 4, cuyo lanzamiento es reciente; la informacion sobre contexto e idiomas no esta disponible en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NoemaAI-labs/gemma-4-E2B-QuantReady-GGUF
- Modelo base en precision completa: https://huggingface.co/NoemaAI-labs/gemma-4-E2B-QuantReady
- Modelo original: https://huggingface.co/google/gemma-4-E2B
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.24665150
- Codigo y herramientas de evaluacion: https://github.com/noemaai-labs/quantready
