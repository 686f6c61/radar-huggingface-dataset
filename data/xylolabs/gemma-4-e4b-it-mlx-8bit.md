# Xylolabs/gemma-4-E4B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-8bit` es una cuantizacion en 8 bits del modelo multimodal `google/gemma-4-E4B-it` de Google, publicada por Xylolabs en formato MLX para su ejecucion en Apple Silicon. El modelo original es un modelo de la familia Gemma 4 con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto como salida; esta variante conserva esa capacidad y la empaqueta en safetensors compatibles con la libreria `mlx-lm`.

La relevancia de esta publicacion radica en que reduce el peso en disco del modelo a 7,930 GB frente a la referencia en BF16, manteniendo una fidelidad alta medida por divergencia KL: 0,007639 en WikiText-2 con un 96,38 % de acuerdo top-1 respecto al modelo de referencia. El modelo base tiene 4B parametros segun su denominacion comercial y la model card indica un contexto operativo de 32K tokens para esta cuantizacion.

Esta pensado para desarrolladores que trabajan en macOS sobre Apple Silicon (unified memory) y necesitan ejecutar un modelo multimodal conversacional de forma local con `mlx-lm`, sin depender de GPUs NVIDIA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: google/gemma-4-E4B-it; familia Gemma 4) |
| Parametros totales | No disponible (la model card no declara el recuento; denominacion comercial "4B") |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX), con variantes del autor en 4-bit y 3-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (segun metadatos del repo; la model card indica "same license as google/gemma-4-E4B-it") |
| Formato de pesos | Safetensors con cuantizacion MLX (libreria `mlx`, 8-bit) |

## Arquitectura y entrenamiento

La model card de esta ficha no documenta la arquitectura interna del modelo base `google/gemma-4-E4B-it`: no se detalla si emplea un transformer denso, un esquema Mixture-of-Experts con parametros activos o una arquitectura hibrida, ni se indica el numero de capas, dimensiones de atencion o tipo de atencion. Tampoco se describe el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (SFT, RLHF o DPO).

La unica informacion tecnica concreta disponible es la cuantizacion aplicada: Xylolabs empaqueta los pesos en precision de 8 bits para el backend MLX de Apple, lo que reduce el repositorio a 8,0 GB (el fichero de pesos 8-bit ocupa 7,930 GB). La model card reporta fidelidad frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 en tres conjuntos: WikiText-2 (KL 0,007639; top-1 96,38 %), Chat (KL 0,004035; top-1 97,72 %) y Held-out (KL 0,007378; top-1 97,13 %). Estos valores miden la degradacion de la cuantizacion respecto al original, no la calidad absoluta del modelo.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: `image-text-to-text`, con tag `conversational`).
- Procesamiento multimodal de entrada de imagenes y texto, heredado del modelo base `google/gemma-4-E4B-it` (pipeline `image-text-to-text`).
- Ejecucion local en Apple Silicon mediante `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`).
- Ventana de contexto de 32K tokens segun la tabla de hardware de la model card.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, thinking mode, audio o razonamiento extendido.
- Cobertura de idiomas: no disponible.

## Casos de uso

- Ejecucion local en portatiles y equipos macOS con Apple Silicon: el modelo se carga con `mlx-lm` y 7,930 GB de pesos, lo que permite inferencia en unified memory de 128 GB o superior sin GPU NVIDIA y con privacidad total de los datos.
- Asistente conversacional privado de escritorio: usando `mlx_lm.chat` como base, un desarrollador puede construir una interfaz de chat local con 32K tokens de contexto para documentacion, notas o repositorios sin enviar datos a la nube.
- Descripcion y preguntas sobre imagenes en local: al ser un modelo `image-text-to-text`, puede integrarse en flujos de generacion de alt-text, clasificacion ligera de capturas o revision de documentacion escaneada que no puede salir del equipo.
- Prototipado rapido de pipelines multimodales en macOS: la API de `mlx-lm` permite iterar sobre prompts y salidas antes de llevarlos a produccion en servidores, usando la cuantizacion 8-bit como sustituto fiel del BF16 (top-1 de 96,38 % en WikiText-2).
- Resumen local de documentos largos: el contexto de 32K tokens hace viable resumir articulos, contratos o informes que caben en esa ventana, ejecutando la tarea offline en un Mac.
- Educacion e investigacion sobre cuantizacion: el repositorio incluye datos de fidelidad (KL y top-1) frente a BF16 y compara variantes 8-bit, 4-bit y 3-bit, por lo que sirve como referencia practica para estudiar el compromiso entre memoria y degeneracion de cuantizacion en MLX.
- Evaluacion comparativa de cuantizaciones en el mismo hardware: junto con los repositorios hermanos 4-bit (5,282 GB) y 3-bit (3,715 GB), permite seleccionar el punto de la curva KL/tamano adecuado para una memoria unificada concreta.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a una referencia BF16, no benchmarks estandar de tarea (MMLU, HumanEval, GSM8K). Se reproducen tal cual:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,930 | 0,007639 | 96,38 % | 0,004035 | 97,72 % | 0,007378 | 97,13 % | - |
| Xylolabs MLX 4-bit | 5,282 | 0,041469 | 91,37 % | 0,026450 | 94,22 % | 0,034664 | 93,12 % | 7/7 |
| Xylolabs MLX 3-bit | 3,715 | 0,290100 | 77,42 % | 0,225526 | 83,02 % | 0,255459 | 81,05 % | 7/7 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: la model card recomienda este fichero de 7,930 GB para Apple silicon con 128 GB, 256 GB y 512 GB de memoria unificada, con contexto de 32K.
- Tamano de descarga del repositorio: 8,0 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada (la model card no especifica chips concretos como M2/M3/M4, ni versiones de memoria de 16, 32 o 64 GB).
- Compatibilidad con GPU consumer NVIDIA: no disponible; los pesos son MLX y estan pensados para el backend de Apple, no para CUDA.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`) y la guia de ejecucion del Model Zoo de Xylolabs. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Variantes de menor memoria del mismo autor: MLX 4-bit (5,282 GB) y MLX 3-bit (3,715 GB), para equipos con memoria unificada limitada, a costa de una degradacion notable (KL de 0,041469 y 0,290100 en WikiText-2, respectivamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-MLX-8bit | No disponible (repo de 8,0 GB; base "4B") | 32K | Fidelidad vs BF16: KL 0,007639, top-1 96,38 % en WikiText-2 | Apache 2.0 | Hugging Face, MLX, 327 descargas |
| Xylolabs/gemma-4-E4B-it-MLX-4bit | No disponible (repo de 5,282 GB) | No disponible | KL 0,041469, top-1 91,37 % en WikiText-2; answer check 7/7 | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-E4B-it-MLX-3bit | No disponible (repo de 3,715 GB) | No disponible | KL 0,290100, top-1 77,42 % en WikiText-2; answer check 7/7 | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base BF16) | No disponible | No disponible | Referencia BF16 para las cuantizaciones anteriores | La misma que indica la model card (ver seccion de limitaciones) | Hugging Face |

No se dispone de datos sobre modelos de otros laboratorios comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: frente a BF16, el 8-bit pierde un 3,62 % de acuerdo top-1 en WikiText-2 y el 4-bit eleva la KL a 0,041469; el 3-bit cae a un 77,42 % de top-1 y no es recomendable cuando la fidelidad importa.
- La model card afirma que la licencia es "same license as google/gemma-4-E4B-it", mientras que los metadatos del repositorio de Hugging Face declaran `apache-2.0`. Esa discrepancia debe verificarse en la licencia efectiva del modelo base antes de usarlo en produccion comercial.
- No hay datos publicados de idiomas soportados, ni de sesgos sociales, de genero o culturales.
- No hay datos de tasas de alucinacion del modelo base ni de esta cuantizacion.
- No se documentan capacidades de tool calling, agentes, thinking mode ni otras funcionalidades avanzadas; asumirlas seria una suposicion.
- El contexto de 32K esta indicado en la tabla de hardware de la model card; no se detalla la estrategia de atencion ni el comportamiento en los extremos de esa ventana.
- Los pesos estan en formato MLX, lo que restringe el despliegue a Apple Silicon con `mlx-lm`; para entornos CUDA seria necesario recurrir a otra distribucion del modelo base.
- El repositorio tiene un numero bajo de descargas (327) y cero likes en el momento de la consulta, por lo que el ecosistema de pruebas comunitarias es limitado.
- La model card no detalla cambios concretos respecto al modelo base (solo menciona un fichero `NOTICE`), ni el procedimiento exacto de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Ficheros de benchmark referenciados: `accuracy-by-size.csv` y `BENCHMARKS.md` en el propio repositorio de Hugging Face.
