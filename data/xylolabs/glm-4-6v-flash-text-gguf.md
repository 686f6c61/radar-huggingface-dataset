# Xylolabs/GLM-4.6V-Flash-Text-GGUF

## Resumen

GLM-4.6V-Flash-Text-GGUF es una coleccion de cuantizaciones GGUF en modo solo texto del modelo zai-org/GLM-4.6V-Flash, publicada por Xylolabs y pensada para su uso con llama.cpp. El modelo base es un modelo multimodal de la familia GLM-4.6 de Z.ai; esta version descarta la parte de vision y conserva unicamente la torre de texto, lo que permite ejecutar la inferencia en entornos con llama-cpp sin dependencias de procesamiento de imagen.

Los pesos completos declarados en los metadatos del Hub suman 9.400.279.040 parametros (aproximadamente 9,4 mil millones), lo que situa al modelo en la franja de 9-10B, adecuada para GPU de consumo con cuantizaciones de 4 bits. El repositorio ocupa 91,5 GB e incluye 18 variantes de cuantizacion, desde Q8_0 (9,996 GB) hasta IQ1_S (3,118 GB), con metricas de divergencia KL y coincidencia top-1 frente a la referencia BF16 publicadas por el autor.

Su relevancia practica radica en que ofrece una via sencilla de desplegar un modelo de la familia GLM-4.6 en local o en servidores modestos mediante `llama-cli` o `llama-server`, con soporte de plantilla Jinja (`--jinja`) y de llamadas a herramientas. La model card advierte de una correccion importante de diciembre de 2026 relativa a los tokens de fin de turno tras las llamadas a herramientas, por lo que conviene descargar los archivos actualizados si se van a usar herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia GLM-4 (arquitectura concreta no detallada en la informacion disponible) |
| Parametros totales | 9.400.279.040 |
| Parametros activos | No aplica (modelo denso, no MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (la model card menciona pruebas con `-c 512` y que Q8_0 cabe en 16 GB con 32K de contexto) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-4.6V-Flash, un modelo de la familia GLM-4.6 de Z.ai. Esta publicacion de Xylolabs es una cuantizacion GGUF en modo solo texto: se elimina la capacidad de vision del modelo base y se conserva la torre de texto con 9.400.279.040 parametros. El autor no detalla en la informacion disponible la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion), los datos de entrenamiento, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento.

La contribucion tecnica destacable de esta publicacion es el proceso de cuantizacion. El autor emplea cuantizaciones con imatrix (marcadas como `imat` en algunos archivos, como IQ4_XS-imat) y publica una evaluacion cuantitativa frente a la referencia BF16 usando divergencia KL y coincidencia top-1 sobre WikiText-2 (80 bloques) y un conjunto retenido de 40 bloques, con `-ngl 99 -c 512`. Los resultados permiten elegir el compromiso tamano/calidad de forma informada: Q8_0 alcanza una KL de 0,0007 y un 98,59 % de top-1 en WikiText, mientras que IQ2_M (3,946 GB) obtiene 0,1583 de KL y 81,93 % de top-1, situandose por delante de Q2_K pese a ser mas pequeno. El autor recomienda IQ2_M sobre Q2_K.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y respuestas multi-turno en formato conversacional.
- Soporte de llamadas a herramientas (tool calling) mediante plantilla Jinja; la model card indica que IQ2_M, Q2_K y Q4_K_M producen llamadas correctas, IQ2_XXS solo llamadas simples e IQ1_S ninguna.
- Ejecucion local mediante llama.cpp (`llama-cli` y `llama-server`), con compatibilidad de endpoints declarada (`endpoints_compatible`).
- Capacidad multimodal (vision) eliminada en esta version: es exclusivamente texto.
- Uso con agentes de codigo: la model card incluye un prompt de arranque rapido para integrar el modelo en flujos de agentes.
- No se documentan capacidades de audio, thinking mode explicito ni otras modalidades en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede gestionar dialogos multi-turno en llama.cpp con la plantilla Jinja activada (`--jinja`), adecuado para entornos sin conexion o con requisitos de privacidad.
- Integracion con agentes de programacion: la model card proporciona un prompt para que un agente de codigo descargue y ejecute el modelo con llama.cpp, lo que permite usarlo como backend local de un asistente de codigo.
- Llamadas a herramientas en pipelines automatizados: gracias al soporte de tool calling corregido en diciembre de 2026, puede invocar funciones externas y encadenar pasos en flujos de agentes.
- Despliegue en servidores con GPU de 16 GB: Q8_0 cabe en una GPU de 16 GB con 32K de contexto, lo que permite servir el modelo con llama-server en hardware de gama media.
- Prototipado en estaciones de trabajo con GPU de consumo: las variantes de 4 y 5 bits (Q4_K_M, 6,146 GB; IQ4_NL, 5,465 GB) caben en GPU de 8-12 GB y mantienen una coincidencia top-1 superior al 90 % en las pruebas del autor.
- Evaluacion de cuantizaciones: el repositorio incluye metricas KL y top-1 por variante, util para investigar el impacto de la cuantizacion en modelos de ~9,4B y para comparar esquemas K-quant frente a I-quant.
- Ejecucion en entornos muy restringidos de memoria: las variantes de 2-3 bits (IQ2_M, 3,946 GB; IQ1_M, 3,240 GB) permiten desplegar el modelo en equipos con poca VRAM, asumiendo perdida de calidad (top-1 del 81,93 % en IQ2_M y del 65,25 % en IQ1_M).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | KL WikiText | Top-1 WikiText | KL retenido | Top-1 retenido |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,996 GB | 0,0007 | 98,59 % | 0,0023 | 98,47 % |
| Q6_K | 8,246 GB | 0,0020 | 97,68 % | 0,0125 | 97,11 % |
| Q5_K_M | 6,988 GB | 0,0052 | 96,36 % | 0,0195 | 95,44 % |
| Q4_K_M | 6,146 GB | 0,0154 | 94,22 % | 0,0394 | 93,38 % |
| Q4_K_S | 5,751 GB | 0,0171 | 93,95 % | 0,0407 | 92,65 % |
| IQ4_NL | 5,465 GB | 0,0231 | 93,04 % | 0,0698 | 90,92 % |
| IQ4_XS-imat | 5,262 GB | 0,0197 | 93,53 % | 0,0731 | 92,08 % |
| IQ3_M | 4,721 GB | 0,0532 | 89,38 % | 0,0854 | 87,77 % |
| Q2_K | 4,006 GB | 0,1824 | 80,50 % | 0,2639 | 77,96 % |
| IQ2_M | 3,946 GB | 0,1583 | 81,93 % | 0,2030 | 79,61 % |
| IQ1_M | 3,240 GB | 0,5949 | 65,25 % | 0,8739 | 60,01 % |

Pruebas realizadas con `-ngl 99 -c 512` sobre WikiText-2 (80 bloques) y un conjunto retenido de 40 bloques.

## Requisitos de hardware

- Q8_0 (9,996 GB) cabe en una GPU de 16 GB con 32K de contexto, segun la model card.
- Q4_K_M (6,146 GB) y Q5_K_M (6,988 GB) caben en GPU de 8-12 GB con solapamiento parcial de capas (`-ngl 99` implica offload completo si la VRAM lo permite).
- Las variantes de 2-3 bits (IQ2_M 3,946 GB, IQ1_S 3,118 GB) permiten ejecucion en GPU de 4-6 GB o incluso en CPU con offload parcial.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible; el requisito documentado es de 16 GB de VRAM para Q8_0 con 32K de contexto.
- Despliegue mediante llama.cpp: `llama-cli -hf Xylolabs/GLM-4.6V-Flash-Text-GGUF:Q4_K_M --jinja -ngl 99`; tambien compatible con endpoints y `llama-server`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables de la misma franja de parametros (9-10B) ni resultados de benchmarks estandar que permitan una comparacion rigurosa. El autor referencia comparativas completas en su archivo BENCHMARKS.md, pero no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- Version solo texto: la capacidad de vision del modelo base GLM-4.6V-Flash se ha eliminado en esta cuantizacion; no sirve para tareas de imagen.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano u otros idiomas no esta documentado y no se garantiza.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad factual en la informacion disponible.
- Las cuantizaciones de muy baja precision (IQ2_XXS, IQ1_M, IQ1_S) degradan gravemente la calidad: top-1 del 65,25 % en IQ1_M y del 62,56 % en IQ1_S frente a la referencia BF16.
- Tool calling fragil en cuantizaciones extremas: IQ2_XXS solo genera llamadas simples e IQ1_S ninguna.
- Advertencia de version: archivos descargados antes del 27 de diciembre de 2026 carecen del token de fin de turno tras las llamadas a herramientas y pueden inventar resultados o repetir la llamada; hay que redescargar o aplicar `--override-kv tokenizer.ggml.eom_token_id=int:151338`.
- Licencia MIT: permite uso comercial, pero el modelo base pertenece a zai-org/GLM-4.6V-Flash y conviene verificar que se cumplen sus terminos originales.
- Repositorio grande (91,5 GB): la descarga completa incluye las 18 variantes; conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Text-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.6v-flash-text-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de Xylolabs (referenciado en el logo de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark de cuantizaciones (referenciado en la model card): BENCHMARKS.md y accuracy-by-size.csv del propio repositorio
