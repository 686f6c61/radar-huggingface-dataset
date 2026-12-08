# Xylolabs/clef-Tenstorrent-Tensix

## Resumen

Clef for Tenstorrent Tensix es una version cuantizada del modelo Cloudflare/clef, distribuida por Xylolabs y optimizada para su ejecucion sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo de lenguaje generativo, sino de un modelo de decision y clasificacion de texto (pipeline text-classification) que evalua registros estructurados con preguntas de opcion multiple y preguntas de tipo si/no, devolviendo distribuciones de probabilidad sobre las opciones permitidas.

La relevancia de esta release es fundamentalmente de infraestructura: demuestra un flujo de cuantizacion en formato block-floating-point (BFP4/BFP8) especifico para el stack TT-Metal y TT-NN de Tenstorrent, con un impacto medido de 0,0093908380 de divergencia KL media respecto a BF16 sobre un conjunto de 44 registros y 55 preguntas. El repositorio ocupa 55,0 GB, aunque el conjunto de pesos empaquetado en `bfp4/` es de 23,59 GB.

La ficha se basa exclusivamente en la model card y los metadatos publicados. No se dispone de informacion sobre el numero de parametros, la longitud de contexto nativa ni los datos de entrenamiento del modelo base, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cloudflare/clef; la model card menciona capas de atencion y DeltaNet, sin detallar la arquitectura completa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los registros de evaluacion van de 152 a 16.384 tokens) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLP; BFP8 (bfloat8_b) en atencion y DeltaNet; resto en BF16; opcion de empaquetado completo en BFP8 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con indices `model.safetensors.index.json` y metadatos de cuantizacion en `quant4.json`) |
| Tamano del repo | 55,0 GB (pesos empaquetados en `bfp4/`: 23,59 GB) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Pipeline | text-classification |
| Divergencia KL media a BF16 | 0,0093908380 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Cloudflare/clef ni su proceso de entrenamiento: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo unico deducible del material publicado es que el modelo contiene capas de atencion y capas DeltaNet, y que su interfaz de inferencia opera sobre registros estructurados (un campo `state` con un objeto JSON y un campo `questions` con preguntas tipadas como `choice` o `noul`), devolviendo logits por pregunta que se normalizan con softmax sobre las opciones permitidas.

La innovacion tecnica de esta release es la cuantizacion en bloque de punto flotante (block-floating-point) orientada a las NPU Tensix. Los pesos se empaquetan con un script propio (`pack_tensix.py`) y se verifican con `verify_grid.py`, ambos del repositorio tensix-bfp-gptq v0.1.0. Las proyecciones del backbone cuantizado usan el layout matricial [in, out] de TT-NN y se cargan como tensores `ttnn.bfloat4_b` o `ttnn.bfloat8_b` en `TILE_LAYOUT` sobre DRAM del dispositivo. La verificacion incluida comprueba que el round-trip a traves de TT-NN reproduce exactamente los valores originales en float.

## Capacidades

- Clasificacion de texto sobre registros estructurados: responde preguntas de opcion multiple (`choice`) y preguntas booleanas (`noul`) asociadas a un estado JSON.
- Modelo de decision: devuelve distribuciones de probabilidad sobre opciones predefinidas, no texto libre.
- Procesamiento de contextos largos en la practica: los registros evaluados abarcan de 152 a 16.384 tokens.
- Multilingue limitado a ingles y coreano.
- Inferencia sobre NPU Tensix mediante TT-NN, con soporte de cuantizacion BFP4 y BFP8.
- Ejecucion alternativa en GPU CUDA mediante Transformers 5.23.0 y PyTorch, usando el codigo auxiliar incluido (`joint_schema_model`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Validacion de facturas y documentos financieros: el ejemplo oficial de la model card evalua el estado de una factura (`paid`, `overdue`, `draft`) y responde preguntas booleanas sobre importes; el modelo es adecuado porque trabaja directamente sobre el JSON de estado y devuelve probabilidades calibradas por opcion.
- Triaje de tickets de soporte: clasificar un ticket estructurado en categorias predefinidas mediante preguntas `choice`, con la ventaja de que la salida es una distribucion interpretable en lugar de texto libre.
- Enrutamiento de decisiones en pipelines de automatizacion: usar las probabilidades por opcion como señal para derivar un flujo (por ejemplo, aprobar, revisar o rechazar) alli donde se despliegue hardware Tenstorrent.
- Extraccion de respuestas si/no sobre registros de negocio: preguntas `noul` como "is the total above 1000 USD?" permiten construir reglas aprendidas sobre datos estructurados sin ingenieria de prompts compleja.
- Despliegue en entornos con NPU de bajo consumo: al estar cuantizado a BFP4/BFP8 para Tensix, encaja en escenarios de inferencia en el borde o en servidores con aceleradores Tenstorrent donde no se quiere depender de GPU.
- Clasificacion de contenido en ingles y coreano: util para moderacion o etiquetado de registros en esos dos idiomas, unica cobertura linguistica declarada.
- Evaluacion comparativa de cuantizacion: sirve como referencia reproducible (KL media 0,0093908380) para equipos que validen sus propias recetas BFP sobre el mismo modelo base.

## Benchmarks y rendimiento

La model card solo publica la comparacion de divergencia KL respecto a BF16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 (BFP4) | 0,0093908380 |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud de registros | 152 a 16.384 tokens |
| Tamano empaquetado BFP4 | 23,59 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el conjunto empaquetado BFP4 ocupa 23,59 GB, por lo que en GPU se necesita al menos ese orden de magnitud mas overhead de activaciones.
- Hardware objetivo principal: NPU Tenstorrent Tensix (Wormhole y Blackhole), no GPU.
- GPU: la model card indica ejecucion en CUDA con Transformers 5.23.0 y PyTorch, sin especificar modelos de GPU compatibles ni memoria minima.
- GPU de consumo: no confirmado; por el tamano de pesos (23,59 GB empaquetados) no cabe en GPUs de 8-16 GB y requeriria tarjetas de 24 GB o mas, dato no verificado en la documentacion.
- Opciones de despliegue: TT-NN sobre dispositivo Tensix (via `ttnn.as_tensor` y `pack_tensix.py`), o PyTorch/CUDA con el codigo auxiliar `joint_schema_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificacion de registros estructurados cuantizados para NPU). El unico punto de referencia claro es el modelo base sin cuantizar, Cloudflare/clef, frente al que esta release reporta una divergencia KL media de 0,0093908380.

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix | no disponible | no disponible | Apache 2.0 | Tensix (Wormhole, Blackhole) | Cuantizado BFP4/BFP8, KL 0,0093908380 |
| Cloudflare/clef | no disponible | no disponible | no disponible en la informacion | no disponible | Modelo base sin cuantizar |

## Limitaciones y advertencias

- No es un modelo generativo: solo produce distribuciones sobre opciones predefinidas; no debe usarse para generar texto, codigo ni conversacion.
- Cobertura linguistica restringida a ingles y coreano; el rendimiento fuera de esos idiomas no esta documentado.
- La model card no detalla sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez; no hay datos para cuantificarlos.
- La cuantizacion BFP4 introduce una divergencia no nula (KL media 0,0093908380); en decisiones sensibles conviene validar contra la version BF16.
- El flujo de inferencia sobre Tensix requiere codigo custom (`joint_schema_model`, `pack_tensix.py`, `verify_grid.py`) y versiones concretas de software (Transformers 5.23.0, TT-NN); no es un despliegue estandar de un solo comando.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios en `NOTICE` y respetar las condiciones del modelo base y del codigo de Cloudflare.
- El repositorio es grande (55,0 GB) y el conjunto BFP4 empaquetado pesa 23,59 GB, lo que condiciona almacenamiento y transferencia.
- No se documentan limites de contexto nativos ni comportamiento en secuencias fuera del rango evaluado (152 a 16.384 tokens).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio de codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas del repositorio: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix/blob/main/LICENSE
