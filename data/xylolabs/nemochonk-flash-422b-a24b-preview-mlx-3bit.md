# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-MLX-3bit es una cuantizacion de 3 bits en formato MLX de Mistral 5 Flash Preview, un modelo de mezcla de expertos (MoE) desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. El modelo original cuenta con 422,1B parametros totales y 24,1B parametros activos por token, con una ventana de contexto de 1M tokens y capacidad multimodal de entrada (texto e imagen) con salida de texto.

Esta variante concreta, publicada por Xylolabs, reduce el peso del modelo a 198,48 GB (3,76 bits por peso) para que quepa en memoria unificada de Apple Silicon de hasta 256 GB. Los expertos enrutados del MoE usan cuantizacion afin de 3 bits con `group_size=64`, las proyecciones de texto no enrutadas usan 8 bits, y los pesos de vision se mantienen en BF16. Es relevante porque permite ejecutar un modelo de frontera de 422B en hardware de consumo de gama alta (Mac Studio con M-series Ultra), algo imposible con los pesos originales.

El modelo esta orientado a cargas agenticas y de programacion, con soporte de multiples niveles de esfuerzo de razonamiento (low, high, max) y una licencia propia de pesos abiertos de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral_large5) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3-bit afin (group_size=64) en expertos enrutados; 8-bit afin (group_size=64) en proyecciones de texto no enrutadas; BF16 en pesos de vision |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), tokenizer tekken.json |
| Tamano del repo | 198,5 GB (198,48 GB de pesos) |
| Bits por peso (bpw) | 3,76 |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High (por defecto) / Max |
| Hardware de referencia (modelo original) | 8xH100, 4xH200, 2xB200 o 2xB300 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B parametros totales y 24,1B activos por token, lo que reduce el coste computacional por token frente a modelos densos de tamano comparable. Fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion destacable de esta variante es el esquema de cuantizacion mixta: los expertos enrutados (la mayor parte del peso) se comprimen a 3 bits con calibracion afin y `group_size=64`, mientras que las proyecciones de texto no enrutadas se mantienen en 8 bits para preservar calidad, y los pesos de vision quedan en BF16. El resultado son 3,76 bits por peso y un total de 198,48 GB. La model card reporta una divergencia KL media de 0,05525 frente a la referencia nativa MXFP4 + BF16, con un 92,46% de coincidencia top-1 y 7/7 en verificacion de respuestas. El repositorio incluye un cargador Metal independiente (`mlx_mistral_large5.py`) porque el soporte upstream de `mlx-lm` para `mistral_large5` aun esta pendiente.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables por peticion (low, high, max).
- Programacion y tareas de codigo, con especial enfasis declarado en cargas agenticas y de coding.
- Uso de herramientas (tool calling) y tareas de horizonte largo con multiples pasos.
- Entrada multimodal: texto e imagen, con salida de texto.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues: no disponible (los idiomas no estan documentados en la informacion proporcionada).
- Modo de razonamiento configurable que permite intercambiar latencia por precision.

## Casos de uso

- Copilotos de programacion en produccion: el modelo soporta tool calling y tareas multi-paso, por lo que puede integrarse en pipelines de CI/CD para revision de codigo, generacion de parches y resolucion de incidencias con contexto de repositorio completo gracias a la ventana de 1M tokens.
- Agentes autonomos de horizonte largo: con esfuerzo de razonamiento max y 1M tokens de contexto, puede mantener sesiones agenticas extensas con multiples llamadas a herramientas y descomposicion explicita de tareas.
- Analisis de documentos extensos: informes, contratos o bases de codigo que superan la ventana de modelos de 128k-200k tokens, procesados en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y entrada de imagenes (capturas, documentos escaneados) para resolver consultas que requieren contexto visual.
- Procesamiento de documentos con imagenes: extraccion y razonamiento sobre capturas de pantalla, diagramas o formularios, aprovechando que los pesos de vision se mantienen en BF16.
- Ejecucion local en Apple Silicon: despliegue en Mac Studio con memoria unificada de 256 GB para prototipado, investigacion o entornos con requisitos de privacidad donde no se puede usar la nube.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de la cuantizacion 3-bit frente al modelo original en tareas de chat y texto.

## Benchmarks y rendimiento

La model card de esta variante reporta metricas de calidad de cuantizacion frente a la referencia nativa MXFP4 + BF16 (WikiText-2, Mistral v15 chat y texto reservado, 160x512 tokens):

| Variante | Tamano | bpw | KL media | Wiki KL | Chat KL | Held KL | Top-1 | Verificacion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 198,48 GB | 3,76 | 0,05525 | 0,07828 | 0,02303 | 0,06443 | 92,46% | 7/7 |

La model card del modelo base incluye una tabla del Artificial Analysis Intelligence Index v5.0.2 que compara Mistral 5 Flash Preview (Max) con DeepSeek V4.1 Flash 1214 (Max), GLM-5.3 y Amazon Ergo, pero los valores numericos de esa tabla no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 198,48 GB de pesos en esta cuantizacion de 3 bits; se necesita memoria unificada de al menos 256 GB en Apple Silicon para cargar el modelo con margen para KV cache y overhead.
- GPU recomendadas para el modelo original: 8xH100, 4xH200, 2xB200 o 2xB300 segun la model card.
- Esta variante esta disenada para Apple Silicon con Metal (MLX); no cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en configuraciones de 48-80 GB.
- Opciones de despliegue: el repositorio incluye un cargador Metal independiente (`mlx_mistral_large5.py`) y requiere `mlx`, `mistral-common` y `huggingface-hub`; el soporte upstream de `mlx-lm` para `mistral_large5` esta pendiente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Preview (original) | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| DeepSeek V4.1 Flash 1214 (Max) | 552B | 8B prefill / 16B decode | no disponible | no disponible | no disponible |
| GLM-5.3 | 744B | 40B | no disponible | no disponible | no disponible |
| Amazon Ergo | 1,1T | 55B | no disponible | no disponible | no disponible |

Los tres modelos comparables aparecen en la tabla de benchmarks de la model card del modelo base; sus datos de contexto, licencia y disponibilidad no estan en la informacion proporcionada. La ventaja diferencial de esta variante MLX-3bit frente al original es el tamano (198,48 GB frente a los pesos nativos) y la posibilidad de ejecucion local en Apple Silicon.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de calidad medible: KL media de 0,05525 y 92,46% de coincidencia top-1 frente a la referencia; para tareas sensibles a precision conviene validar con el modelo original.
- El soporte upstream de `mlx-lm` para `mistral_large5` esta pendiente, por lo que el despliegue depende del cargador incluido en el repositorio.
- La licencia `mistral-5-ecosystem-open-weight-license` es una licencia propia con condiciones especificas; es necesario revisar `LICENSE.md` antes de uso comercial.
- El modelo no esta disenado para diagnostico medico, asesoria legal ni decisiones de alto riesgo sin revision humana, segun la model card.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de alucinacion: no se reportan datos especificos en la informacion proporcionada; como modelo generativo de gran escala, es aplicable la advertencia general.
- El recuento de parametros no esta verificado por Hugging Face; no se deben inferir tamano de pesos ni VRAM a partir de el.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio del modelo)
