# Xylolabs/Hy-MT3-1.8B-MLX-8bit

## Resumen

Hy-MT3-1.8B-MLX-8bit es una cuantizacion a 8 bits del modelo de traduccion tencent/Hy-MT3-1.8B, publicada por Xylolabs en formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer denso de 1.8 B de parametros orientado a traduccion automatica multilingue, con cobertura declarada de mas de 100 idiomas.

La relevancia de esta variante reside en su tamano reducido (1.9 GB en el repositorio) combinado con una perdida de precision muy baja frente al original en BF16: la model card reporta una KL de 0,000859 frente a BF16 en WikiText-2 y una tasa de coincidencia top-1 del 98,225 %, con un chrF++ medio de 41,64 en seis direcciones sobre 1.200 segmentos de WMT24++.

Al estar optimizada para MLX, permite ejecutar traduccion multilingue de forma local en Macs con chip de la serie M, sin GPU dedicada ni acceso a la nube, lo que la convierte en una opcion practica para pipelines de traduccion en local, prototipado y aplicaciones de privacidad alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo `hunyuan_v1_dense`) |
| Parametros totales | 1,8 B (segun la model card; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (variante MLX); existe tambien una variante oficial MLX 4-bit |
| Idiomas soportados | Mas de 100 idiomas, entre ellos zh, en, es, fr, de, it, pt, ru, ar, ja, ko, hi, ca, gl, eu, yue y otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx-lm (requiere version 0.32.2 segun la model card) |
| Tamano del repositorio | 1,9 GB |
| Pipeline | translation |
| Modelo base | tencent/Hy-MT3-1.8B |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 1,8 B de parametros de la familia Hy (tipo `hunyuan_v1_dense`), disenado especificamente para tareas de traduccion multilingue. Esta variante es una conversion del modelo original de Tencent a MLX con cuantizacion de 8 bits, orientada a ejecucion eficiente en Apple Silicon mediante `mlx-lm`.

No se dispone de informacion detallada sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada. La model card de esta cuantizacion se centra en la fidelidad de la conversion: documenta la divergencia frente a BF16 medida como KL y top-1 en WikiText-2, chat y texto reservado, asi como el impacto en calidad de traduccion medida con chrF++.

## Capacidades

- Traduccion automatica multilingue en mas de 100 idiomas, con especial cobertura de chino, ingles, coreano y japones (direcciones evaluadas en WMT24++).
- Traduccion bidireccional: la model card reporta metricas para en-zh, zh-en, en-ko, ko-en, en-ja y ja-en, entre otras.
- Instrucciones de traduccion con formato conversacional: el prompt de ejemplo indica al modelo que solo devuelva la traduccion sin explicaciones adicionales.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Traduccion local en Mac para documentos sensibles: el modelo puede traducir texto entre mas de 100 idiomas sin salir del equipo, gracias a su ejecucion en MLX y a un peso de 1,9 GB, lo que resulta adecuado para entornos con requisitos de privacidad.
- Internacionalizacion de contenido web: integrado en un pipeline de publicacion, puede traducir articulos, fichas de producto o cadenas de interfaz hacia los mas de 100 idiomas soportados, manteniendo el proceso en local.
- Atencion al cliente multilingue en local: util para preprocesar mensajes en distintos idiomas antes de un sistema de clasificacion o enrutado, sin depender de APIs externas de traduccion.
- Traduccion de documentacion tecnica: el modelo puede integrarse en flujos de CI/CD que generen versiones traducidas de README, guias o notas de version a partir de la fuente en ingles o chino.
- Subtitulacion y transcripcion: en combinacion con un ASR, el modelo puede traducir transcripciones a otros idiomas en un flujo local, con la ventaja de ejecutarse en hardware Apple.
- Investigacion y evaluacion de modelos de traduccion: con 1,8 B de parametros y licencia Apache 2.0, sirve como baseline ligero para experimentos reproducibles en entornos de investigacion con recursos limitados.
- Prototipado de aplicaciones de traduccion en notebooks o scripts de escritorio: la instalacion se reduce a `pip install mlx-lm==0.32.2` y una llamada a `mlx_lm.generate`.

## Benchmarks y rendimiento

La model card reporta las siguientes metricas de fidelidad frente a BF16 (KL y top-1 en WikiText-2, chat y texto reservado) y chrF++ medio en seis direcciones sobre 1.200 segmentos de WMT24++:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,90 GB | 0,000859 | 98,225 % | 0,000559 | 98,961 % | 0,000940 | 98,529 % | 41,64 |
| Xylolabs MLX 4-bit | 1,04 GB | 0,070610 | 85,275 % | 0,070797 | 87,020 % | 0,080821 | 85,294 % | 40,91 |

chrF++ por direccion (WMT24++):

| Variante | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 34,25 | 50,27 | 34,14 | 51,73 | 31,86 | 47,58 |
| Xylolabs MLX 4-bit | 33,54 | 50,47 | 33,09 | 51,20 | 30,36 | 46,83 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas disponibles son exclusivamente de traduccion y fidelidad de cuantizacion.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon con MLX; no es una conversion para CUDA ni para llama.cpp.
- Tamano en disco: 1,9 GB de pesos, lo que permite ejecutarlo en Macs con memoria unificada modesta (equipos con 8 GB o mas de RAM).
- Hardware recomendado: chips de la serie M de Apple (M1/M2/M3/M4) con al menos 8 GB de memoria unificada. No aplican recomendaciones de GPU tipo A100, H100 o RTX 4090 al tratarse de un formato MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card); el repositorio se distribuye en formato MLX y no se mencionan otros runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Existe una variante MLX 4-bit de 1,04 GB para entornos con menos memoria, a costa de una calidad de traduccion ligeramente inferior (chrF++ medio de 40,91 frente a 41,64).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Formato / runtime | Notas |
|---|---:|---|---:|---|---|---|
| Xylolabs Hy-MT3-1.8B MLX 8-bit | 1,8 B | 8-bit | 1,90 GB | Apache 2.0 | MLX / `mlx-lm` | chrF++ medio 41,64; KL 0,000859 vs BF16 |
| Xylolabs Hy-MT3-1.8B MLX 4-bit | 1,8 B | 4-bit | 1,04 GB | Apache 2.0 | MLX / `mlx-lm` | chrF++ medio 40,91; menor fidelidad frente a BF16 |
| tencent/Hy-MT3-1.8B (base) | 1,8 B | BF16 | No disponible | Apache 2.0 | safetensors | Modelo original; esta variante es su cuantizacion MLX |

Otros modelos de traduccion de tamano comparable no se han evaluado en la informacion disponible, por lo que no se incluye comparacion adicional.

## Limitaciones y advertencias

- Las metricas publicadas por Xylolabs provienen de la propia model card y no se han verificado de forma independiente en la informacion disponible.
- El tamano de 1,8 B de parametros esta declarado en la model card; el recuento de parametros no esta verificado por la plataforma.
- La perdida de precision que introduce la cuantizacion a 8 bits es pequena pero no nula: la top-1 frente a BF16 se situa en torno al 98,2-98,9 %, segun la metrica considerada.
- La cobertura de idiomas consiste en una lista extensa declarada, pero el rendimiento evaluado con chrF++ solo se documenta para seis direcciones (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en); para el resto de idiomas no hay evaluacion publicada en la informacion disponible.
- No se documenta la longitud de contexto soportada, lo que limita su uso en segmentos muy largos sin una evaluacion previa.
- La ejecucion esta orientada a MLX y Apple Silicon; no se indica soporte para otros backends en la informacion disponible.
- Riesgo de alucinacion y sesgos: riesgo estándar de los modelos de traduccion neuronales, que puede manifestarse en terminologia especializada, nombres propios o idiomas de bajos recursos; no hay evaluaciones especificas en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los ficheros `LICENSE.txt` y `NOTICE` del repositorio por si incluyen requisitos adicionales de atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit
- Guia del Model Zoo (run guide): https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- BENCHMARKS.md (en el repositorio del modelo): https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit/blob/main/BENCHMARKS.md
