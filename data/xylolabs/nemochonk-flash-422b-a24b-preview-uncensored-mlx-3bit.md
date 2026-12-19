# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit es una cuantizacion en formato MLX de 3 bits del modelo Mistral 5 Flash Preview (familia NemoChonk), publicado por Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) con 422,1B parametros totales y 24,1B parametros activos, con una ventana de contexto de 1M de tokens y capacidad multimodal de entrada (texto e imagen) con salida solo de texto. El modelo base fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition.

Esta variante concreta aplica cuantizacion calibrada de 3 bits a los expertos enrutados y 8 bits a las proyecciones de texto no enrutadas, manteniendo los pesos de vision en BF16, lo que reduce el peso del repositorio a 198,5 GB y permite ejecutarlo en memoria unificada de Apple Silicon de 256 GB (184,85 GiB). Ademas, el modelo ha sido sometido a un proceso de "abliteration" para eliminar restricciones de contenido (uncensored).

Su relevancia radica en que permite ejecutar un modelo fronterizo de 422B parametros en hardware Apple Silicon, algo impracticable en precision nativa, a costa de una degradacion medible pero contenida (KL medio de 0,06852 frente al modelo de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Mistral Large 5 / NemoChonk |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3 bits (expertos enrutados, group_size=64) + 8 bits (proyecciones de texto no enrutadas, group_size=64); vision en BF16 |
| Idiomas soportados | 47 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | MLX safetensors (3 bits calibrado), tokenizer tekken.json |
| Tamano del repositorio | 198,5 GB |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High (por defecto) / Max |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) que combina 422,1B parametros totales con 24,1B activos por token, lo que permite un coste computacional por inferencia equivalente a un modelo denso de ~24B manteniendo la capacidad de un modelo de 422B. Fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta variante es la cuantizacion calibrada: los expertos enrutados se cuantizan a 3 bits con group_size=64, las proyecciones de texto no enrutadas a 8 bits con group_size=64, y los pesos de vision permanecen en BF16. El modelo ha pasado por un proceso de abliteration que elimina los rechazos de contenido, lo que introduce un desplazamiento de calidad medido e incluido en las metricas de KL. El repositorio incluye un loader Metal standalone (`mlx_mistral_large5.py`) porque el soporte de `mistral_large5` en `mlx-lm` aun esta pendiente.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables (low, high, max) por peticion.
- Generacion de codigo y tareas de programacion, con especial enfasis en cargas agenticas.
- Uso de herramientas (tool calling / function calling) y tareas de multiples pasos y horizonte largo.
- Razonamiento multi-paso y flujos agenticos con sesiones extendidas gracias a la ventana de 1M tokens.
- Capacidad multimodal de entrada: procesa imagenes junto con texto y devuelve texto.
- Soporte multilingue en 47 idiomas.
- Modo de razonamiento configurable que intercambia tiempo de respuesta por precision.
- Capacidad "uncensored" por abliteration: el modelo no aplica rechazos de contenido.

## Casos de uso

- Copiloto de programacion en produccion: el modelo puede integrarse en pipelines de CI/CD y editores para generar, revisar y refactorizar codigo, apoyandose en tool calling para invocar herramientas de compilacion y pruebas.
- Flujos agenticos de multiples pasos: con 1M de tokens de contexto y esfuerzo de razonamiento max, puede mantener sesiones largas de agentes que descomponen tareas complejas y llaman a herramientas de forma iterativa.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin fragmentacion.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad multilingue en 47 idiomas para soporte en varios mercados.
- Procesamiento de documentos con imagenes: al aceptar entrada de imagen y texto, sirve para extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos.
- Investigacion y prototipado en Apple Silicon: al ejecutarse en memoria unificada de 256 GB en Mac, permite probar un modelo fronterizo de 422B en estaciones de trabajo locales sin GPU de datacenter.
- Generacion de contenido sin restricciones de rechazo: para casos donde se necesita que el modelo no aplique filtros de contenido (con las advertencias legales y eticas correspondientes).

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de la cuantizacion frente al modelo de referencia nativo `mistralai/NemoChonk-Flash-422B-A24B-Preview` (incluyendo el desplazamiento por abliteration):

| Variante | Tamano | bpw | KL medio | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 198,48 GB | 3,76 | 0,06852 | 0,09234 | 0,03420 | 0,07902 | 91,23% | 7/7 |

Estas metricas miden la divergencia respecto al modelo de referencia en WikiText-2, Mistral v15 chat y texto reservado (160x512 tokens). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: 184,85 GiB (198,5 GB de pesos) en memoria unificada; el autor indica que cabe en 256 GB de Apple Silicon.
- GPU recomendadas: hardware Apple Silicon con 256 GB de memoria unificada. El modelo base en precision nativa requiere 8xH100, 4xH200, 2xB200 o 2xB300.
- GPU consumer: no cabe en GPUs consumer tipo RTX 4090 (24 GB) ni en configuraciones estandar; requiere memoria unificada de 256 GB en Mac.
- Despliegue: libreria MLX con loader Metal standalone incluido (`mlx_mistral_large5.py`), safetensors MLX y tokenizer `tekken.json`. El modelo base soporta vLLM, pero esta variante MLX esta pensada para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | MLX 3-bit, 198,5 GB |
| Mistral 5 Flash Preview (base, nativo) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Requiere 8xH100 / 4xH200 / 2xB200 / 2xB300 |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored (base del cuantizado) | 422,1B totales / 24,1B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | No disponible (pesos sin cuantizar) |

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de contenido, lo que puede aumentar el riesgo de generar contenido inapropiado o danoso; no es adecuado para despliegues sin moderacion adicional.
- La cuantizacion a 3 bits introduce una degradacion medible (KL medio de 0,06852, Wiki KL de 0,09234) frente al modelo de referencia; el rendimiento en tareas complejas puede verse afectado.
- El modelo no esta disenado para diagnostico medico, asesoria legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de produccion.
- El soporte de `mistral_large5` en `mlx-lm` esta pendiente; el repositorio depende de un loader standalone, lo que limita la integracion con ecosistemas MLX estandar.
- El modelo esta orientado a Apple Silicon; no es directamente desplegable en GPUs NVIDIA/AMD sin reconversion.
- La model card del modelo base no documenta la precision de servicio ni los datos de entrenamiento (tokens, composicion, RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit
- Modelo base (uncensored): https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo de referencia nativo: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
