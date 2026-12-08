# Xylolabs/Hy-MT3-1.8B-MLX-4bit

## Resumen

Hy-MT3-1.8B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo de traduccion tencent/Hy-MT3-1.8B, publicada por Xylolabs. Se trata de un modelo denso de traduccion automatica de 1.791 millones de parametros que cubre 102 idiomas y esta pensado para ejecutarse localmente en hardware Apple Silicon mediante la libreria mlx-lm. El repositorio ocupa aproximadamente 1 GB y los pesos estan en safetensors cuantizados.

El modelo base lo desarrolla Tencent y emplea la arquitectura `hunyuan_v1_dense`. La relevancia de esta version concreta reside en que reduce el peso a 1,04 GB con una perdida de calidad medida y acotada (KL de 0,0706 frente a BF16 en WikiText-2 y chrF++ de 40,91 en la media de seis direcciones sobre 1.200 segmentos de WMT24++), lo que permite desplegar traduccion multilingue de alta cobertura en equipos de consumo con memoria unificada.

La ficha se centra en la variante MLX 4-bit, si bien la model card referencia tambien una variante MLX 8-bit (1,90 GB) con mayor fidelidad respecto al modelo original. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (esta variante) y 8-bit (variante hermana) |
| Idiomas soportados | 102 idiomas (zh, en, es, fr, de, ja, ko, ar, hi, ru, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado 4-bit) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `hunyuan_v1_dense`, un transformer denso de 1,8 mil millones de parametros orientado especificamente a traduccion automatica multilingue. La model card de esta variante no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base de Tencent, no incluida en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion a 4 bits para MLX llevado a cabo por Xylolabs, con evaluacion explicita de la degradacion respecto a BF16 mediante divergencia KL en WikiText-2, texto de chat y texto reservado, ademas de chrF++ sobre WMT24++. La model card documenta una revision de pesos el 2026-12-02 que mejoro el KL en WikiText-2 de 0,1730 a 0,0706 y el chrF++ de 40,83 a 40,91.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con especial cobertura de pares que incluyen chino, ingles, japones, coreano y lenguas europeas.
- Traduccion bidireccional: la model card muestra resultados en ambas direcciones (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en).
- Instrucciones de traduccion mediante prompt en lenguaje natural, con control del formato de salida (por ejemplo, "output only the translated result").
- Ejecucion local en Apple Silicon mediante mlx-lm, sin dependencia de servicios en la nube.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir manuales y READMEs entre los 102 idiomas soportados ejecutandose en un Mac con memoria unificada, sin enviar contenido a terceros.
- Localizacion de productos de software: integrado en un pipeline de CI/CD mediante `mlx_lm.generate`, permite generar cadenas traducidas para ficheros de recursos en multiples idiomas de forma reproducible.
- Traduccion de soporte al cliente: para procesar correos o tickets en idiomas minoritarios (tamil, kannada, cebuano, etc.) que los modelos generalistas suelen cubrir peor, con contexto de 256K para hilos largos.
- Procesamiento de subtitulos y transcripciones: la ventana de 256K permite traducir documentos o transcripciones extensas en una sola pasada sin truncar.
- Investigacion en traduccion automatica: la publicacion incluye metricas KL y chrF++ por direccion, lo que la hace util como punto de comparacion reproducible para estudiar el impacto de la cuantizacion 4-bit en tareas de traduccion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, encaja en escenarios de traduccion de documentos sensibles (legal, sanidad) donde no se permite el envio a APIs externas.
- Traduccion multilingue de contenidos web: cobertura amplia de idiomas de bajos recursos (yoruba, sindhi, pashto, etc.) para moderacion o indexacion de contenido.

## Benchmarks y rendimiento

Datos publicados en la model card (KL frente a BF16 y chrF++ sobre WMT24++):

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL chat | top-1 | KL held-out | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 1,04 GB | 0,070610 | 85,275% | 0,070797 | 87,020% | 0,080821 | 85,294% | 40,91 |
| MLX 8-bit | 1,90 GB | 0,000859 | 98,225% | 0,000559 | 98,961% | 0,000940 | 98,529% | 41,64 |

chrF++ por direccion:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 33,54 | 50,47 | 33,09 | 51,20 | 30,36 | 46,83 |
| MLX 8-bit | 34,25 | 50,27 | 34,14 | 51,73 | 31,86 | 47,58 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, dado que el modelo esta especializado en traduccion.

## Requisitos de hardware

- VRAM / memoria unificada: aproximadamente 1,04 GB de pesos en 4-bit; con overhead de inferencia y cache KV para contexto largo, se recomienda al menos 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon. La model card detalla configuraciones de Mac Studio M5 Max y M5 Ultra con 36, 48, 64, 96, 128, 256 y 512 GB de memoria unificada.
- GPU consumer: no aplica directamente, ya que MLX esta disenado para Apple Silicon; no se documenta soporte CUDA en esta variante.
- Despliegue: `mlx-lm==0.32.2` mediante el comando `mlx_lm.generate`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-MLX-4bit | 1,8B | 256K | MLX 4-bit | Apache 2.0 | Esta ficha; chrF++ 40,91 |
| Xylolabs/Hy-MT3-1.8B-MLX-8bit | 1,8B | 256K | MLX 8-bit | Apache 2.0 | Mayor fidelidad, chrF++ 41,64, 1,90 GB |
| tencent/Hy-MT3-1.8B | 1,8B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar |

No se dispone en la informacion proporcionada de datos de otros modelos de traduccion comparables (por ejemplo, NLLB o M2M-100) para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una degradacion medible: el KL respecto a BF16 es de 0,0706 en WikiText-2 frente a 0,000859 en 8-bit, y el top-1 baja a 85,275% frente a 98,225%. Para produccion con requisitos estrictos de fidelidad conviene evaluar la variante 8-bit.
- El modelo esta especializado en traduccion; no se documentan capacidades de razonamiento general, codigo o matematicas, por lo que no debe emplearse como modelo de proposito general.
- Riesgo de alucinacion y de omision o adicion de contenido en textos largos, comun en modelos de traduccion de este tamano; se recomienda validacion automatica (por ejemplo, comparacion de longitud y back-translation) en produccion.
- La cobertura de 102 idiomas es declarada por el autor, pero el rendimiento por idioma puede variar considerablemente; los benchmarks publicados solo cubren seis direcciones (zh, ko, ja frente a en).
- No se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado sobre corpus multilingues, puede reflejar sesgos de genero, culturales o dialectales presentes en los datos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE.txt` y `NOTICE` del repositorio por si incluyen atribuciones adicionales.
- La variante esta atada al ecosistema MLX (Apple Silicon); no es portable directamente a CUDA sin reconversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
