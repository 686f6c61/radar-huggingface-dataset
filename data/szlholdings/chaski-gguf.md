# SZLHOLDINGS/chaski-GGUF

## Resumen

chaski-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del modelo SZLHOLDINGS/chaski, publicada por SZLHOLDINGS. Se trata de un artefacto de inferencia pensado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm), lo que facilita su despliegue en entornos locales y en hardware de consumo. El modelo cuenta con 772.845.888 parametros en los pesos completos y la cuantizacion Q4_K_M reduce el tamano del repositorio a aproximadamente 0,5 GB.

La relevancia de esta publicacion radica en que ofrece una version ligera y portable de un modelo conversacional (pipeline text-generation) con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas. La model card indica que la cuantizacion se genero en la "estate acceleration campaign 1" sobre un cluster Massed A6000 el 2 de diciembre de 2026, y que no se ha publicado ninguna evaluacion por cuantizacion ("no per-quant eval receipt"), por lo que el autor recomienda validar el artefacto frente al adaptador original antes de cualquier despliegue en produccion.

El modelo se presenta sin afirmaciones de capacidades explicitas ("facts only; no capability claims"), y la informacion disponible sobre arquitectura, datos de entrenamiento y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 8192, pero no se confirma como contexto nativo) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base SZLHOLDINGS/chaski en la documentacion disponible. La model card de este artefacto GGUF no describe si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o un SSM, ni detalla el numero de capas, dimensiones de atencion o mecanismo de atencion empleado.

Tampoco se dispone de datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La unica informacion de procedencia es que la cuantizacion Q4_K_M se produjo el 2 de diciembre de 2026 en un cluster Massed A6000 dentro de la "estate acceleration campaign 1", a partir del adaptador fuente SZLHOLDINGS/chaski. El autor indica explicitamente que no se ha publicado ninguna evaluacion por cuantizacion y que la cuantizacion Q4_K_M sacrifica un pequeno margen de precision a cambio de una reduccion de tamano de aproximadamente 4x respecto a fp16.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag "conversational").
- Compatibilidad con la API OpenAI a traves de llama-server (`/v1`), lo que permite integrarlo con clientes OpenAI-compatibles.
- Ejecucion en llama.cpp y en runtimes compatibles con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Chat conversacional local: el modelo puede ejecutarse en un portatil o estacion de trabajo mediante llama-server o Ollama con el fichero GGUF Q4_K_M de aproximadamente 0,5 GB, sirviendo conversaciones multi-turno a traves de una API OpenAI-compatible en `http://127.0.0.1:8080/v1`.
- Prototipado rapido de aplicaciones de texto: al caber en memoria de forma holgada y arrancar en segundos en llama.cpp, es adecuado para validar prompts, flujos conversacionales y disenos de interfaz antes de escalar a un modelo mayor.
- Integracion en entornos con recursos limitados: el tamano reducido del artefacto permite desplegarlo en dispositivos edge, contenedores pequenos o maquinas sin GPU dedicada, usando cuantizacion Q4_K_M como punto de equilibrio calidad/tamano.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de precision de Q4_K_M frente al adaptador original SZLHOLDINGS/chaski en las propias metricas del equipo, tal y como recomienda el autor.
- Generacion de texto en pipelines de datos: puede emplearse para tareas de generacion o reescritura de texto en lote donde no se requiera maxima precision, aprovechando la licencia Apache 2.0 para uso comercial.
- Base para fine-tuning o destilacion ligera: al estar bajo Apache 2.0 y con pesos GGUF, puede servir como punto de partida para experimentos de adaptacion en entornos de investigacion con presupuesto de computo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe una evaluacion por cuantizacion ("no per-quant eval receipt") y recomienda evaluar el artefacto cuantizado frente al adaptador fuente en las propias metricas antes de hacer cualquier afirmacion de calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para el fichero Q4_K_M, mas overhead de contexto y runtime; con 8192 tokens de contexto el consumo real sera mayor pero sigue siendo muy reducido.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A6000, A100 o H100, aunque estas ultimas estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2-4 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, text-generation-webui, mlc-llm y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia estructural, el modelo tiene 772.845.888 parametros y se distribuye en GGUF Q4_K_M bajo Apache 2.0; cualquier comparacion con alternativas de tamano similar requeriria datos de benchmarks que no se han publicado.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| chaski-GGUF | 772.845.888 | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks publicados ni evaluacion por cuantizacion, no se puede caracterizar la tasa de alucinacion.
- Limitaciones de contexto o idioma: el campo de idiomas no esta informado y no se confirma la longitud de contexto nativa; el ejemplo de llama-server usa 8192 tokens, pero es una configuracion de arranque, no una especificacion del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat de produccion: el autor advierte que Q4_K_M sacrifica un pequeno margen de precision frente a fp16 y que no se ha publicado ninguna evaluacion del artefacto cuantizado; para casos sensibles a la precision recomienda usar el adaptador fuente SZLHOLDINGS/chaski.
- Trazabilidad: la model card menciona un registro de recibos en el dataset SZLHOLDINGS/wave-logs y en el repositorio SZLHOLDINGS/salad-flagship54-v1, pero no se aportan resultados de evaluacion en ellos.
- Informacion incompleta: no hay datos publicados sobre arquitectura, datos de entrenamiento, idiomas ni capacidades avanzadas (tool calling, agentes, vision), lo que limita la evaluacion tecnica del modelo.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/SZLHOLDINGS/chaski-GGUF
- Modelo fuente: https://huggingface.co/SZLHOLDINGS/chaski
- Repositorio fuente: https://github.com/szl-holdings/szl-forge
- Registro de recibos (dataset): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
