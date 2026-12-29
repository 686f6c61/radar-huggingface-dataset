# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit

## Resumen
NemoChonk-Flash-422B-A24B-Preview-MLX-2bit es una cuantizacion a 2 bits en formato MLX del modelo multimodal base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por Xylolabs. El modelo original, asociado a la familia Mistral 5 Flash Preview (NemoChonk), es un transformer de arquitectura mixture-of-experts con 422,1B parametros totales y 24,1B activos, ventana de contexto de 1M de tokens y entrada de texto e imagen con salida de texto.

La relevancia de esta ficha reside en el empaquetado MLX: el autor comprime los pesos en 2 bits para que quepan en 128 GB de memoria unificada de Apple silicon, algo imposible para el modelo original. El repositorio ocupa 125,4 GB en disk y se distribuye con safetensors, tokenizador Tekken (n4-v6, vocabulario de ~262k) y un loader propio (mlx_mistral_large5) porque mlx-lm aun no soporta esta arquitectura.

La ficha documenta tanto el modelo base (arquitectura, contexto, capacidades multimodal y agentica) como los compromisos de la cuantizacion 2-bit: fuerte degradacion en KL y top-1 respecto a las variantes 3-bit y 4-bit, y recomendada solo cuando la memoria unificada es el limite estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (familia Mistral 5 Flash Preview / NemoChonk) |
| Parametros totales | 422,1B (modelo base; recuento no verificado en esta cuantizacion) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | 2-bit (MLX); el autor ofrece tambien variantes 3-bit y 4-bit |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | safetensors (MLX); tamano de repo 125,4 GB |

Datos adicionales relevantes: tokenizador n4-v6 (~262k tokens de vocabulario, archivo tekken.json), modalidades texto e imagen de entrada con salida de texto, niveles de esfuerzo de razonamiento low/high/max (por defecto high). Hardware de referencia del modelo base: 8xH100, 4xH200, 2xB200 o 2xB300. El modelo se distribuye bajo la Mistral 5 Ecosystem Open-Weight License con atribucion, igual que el original.

## Arquitectura y entrenamiento
La arquitectura es un transformer de tipo mixture-of-experts con 422,1B parametros totales y 24,1B activos por token, lo que reduce el coste computacional por inferencia frente a un denso de tamano equivalente. Segun la informacion del autor, el modelo base fue preentrenado conjuntamente con NVIDIA en el marco de la "Nemotron Coalition" (Mistral 5 Flash Preview, de la familia NemoChonk). No se publican detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineacion.

La cuantizacion que ocupa esta ficha es una conversion a 2 bits en MLX realizada por Xylolabs, que describe el proceso como BFP GPTQ (referencia al repositorio tensix-bfp-gptq). El punto de partida es el modelo original en MXFP4 + BF16, y se mide la fidelidad frente a ese checkpoint mediante divergencia KL y top-1 agreement sobre WikiText-2, chat Mistral v15 y prosa reservada. En esta variante 2-bit el tamano es 125,392 GB con KL medio 0,3089 y top-1 medio 81,6% (frente a un KL de 0,0553 y 92,5% en la 3-bit, y 0,0027 y 98,2% en la 4-bit). Para cargar el modelo se requiere el loader propietario mlx_mistral_large5 hasta que mlx-lm lo soporte.

## Capacidades
- Generacion de texto en chat multi-turno con contexto muy largo (hasta 1M tokens en el modelo base).
- Entrada multimodal: imagenes y texto como entrada, texto como salida (pipeline image-text-to-text).
- Razonamiento configurable con tres niveles de esfuerzo (low, high, max; por defecto high).
- Fortaleza declarada en cargas agenticas y de codigo, incluyendo uso de herramientas multi-paso y tareas de largo horizonte.
- Soporte de tool calling y function calling segun la documentacion del modelo base.
- Razonamiento multi-paso orientado a agentes.
- Capacidad de ejecucion local en Apple silicon via MLX.
- Idiomas soportados: no disponible.

## Casos de uso
- Copiloto de codigo local en Mac con 128 GB de memoria unificada: un unico equipo, sin GPU discreta, puede ejecutar un MoE de 422,1B con 24,1B activos y asistir en generacion y revision de codigo. La 2-bit conserva capacidad de sintaxis y API en la mayoria de prompts, aunque con mayor riesgo de errores en detalles.
- Investigacion en cuantizacion de modelos frontier: al publicar la tabla de KL/top-1 de 2-bit, 3-bit y 4-bit, sirve como punto de partida reproducible para estudiar el impacto de bajar de 4 a 2 bits en MoE, sabiendo que 2-bit degrada mucho mas.
- Evaluacion de cargas agenticas con contexto ultra-largo offline: pruebas locales de pipelines de agentes con 1M de tokens de contexto sin depender de APIs externas, usando el esfuerzo de razonamiento low para tareas rapidas y high/max para tareas complejas.
- Prototipado de asistentes multimodal sobre Zettelkasten/documentos locales: el modelo acepta imagenes (capturas, diagramas) y texto, lo que permite indexar y consultar documentacion interna en formato mixto.
- PoC de analisis de documentos largos ("haystack") sin subir datos sensibles a la nube, obligatorio en entornos con restricciones de confidencialidad.
- Educacion y demostraciones didacticas sobre arquitecturas MoE de gran escala, mostrando como 24,1B activos pueden operar con un 17% de los parametros totales.

En todos estos casos conviene usar esta variante 2-bit solo cuando los 128 GB de memoria unificada sean el techo, ya que las variantes 3-bit (~198 GB) y 4-bit (~236,5 GB) tiene ordenes de magnitud menor divergencia KL.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente al original en MXFP4 + BF16:

| Cuantizacion | Tamano (GB) | KL medio | WikiText-2 KL | Chat KL | Held-out KL | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 2-bit (esta ficha) | 125,392 | 0,3089 | 0,4340 | 0,1487 | 0,3439 | 81,6% |
| Xylolabs MLX 3-bit | 198,484 | 0,0553 | 0,0783 | 0,0230 | 0,0644 | 92,5% |
| Xylolabs MLX 4-bit | 236,535 | 0,0027 | 0,0027 | 0,0017 | 0,0038 | 98,2% |

La ficha tambien contiene graficos de "Mean KL divergence by weight size" y "Mean Top-1 agreement by weight size". El metodo y los textos estan en BENCHMARKS.md del repositorio.

## Requisitos de hardware
- Memoria unificada: la model card indica que los pesos 2-bit caben en 128 GB de memoria unificada de Apple silicon. El repo pesa 125,4 GB, por lo que se necesita al menos ~128 GB de RAM disponible para los pesos, mas el espacio para KV cache y activaciones.
- GPUs: el modelo base en servidor requiere 8xH100, 4xH200, 1/2x B200 o 2x B300; esta variante 2-bit en MLX esta pensada para hardware Apple.
- Consumer GPU: no disponible en MLX (MLX es un framework de Apple silicon). No hay informacion de ejecucion en CUDA/Radeon para estos pesos concretos.
- Opciones de despliegue: loader incluido mlx_mistral_large5 (dentro del snapshot descargado), librerias mlx, mistral-common y huggingface-hub; no hay soporte de mlx-lm indicado (la card dice explicitamente "use the bundled Apple silicon loader until mlx-lm supports this model"). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para esta cuantizacion.
- Latencia y throughput: no disponibles. El modelo base tiene niveles de esfuerzo de razonamiento (low/high/max) que permiten intercambiar latencia por precision.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Tamano en disco | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Xylolabs NemoChonk-Flash-MLX-2bit (esta ficha) | 422,1B / 24,1B | 1M | 2-bit (MLX) | 125,4 GB | Mistral 5 Ecosystem Open-Weight | MLX (Apple silicon) |
| Xylolabs NemoChonk-Flash-MLX-3bit | 422,1B / 24,1B | 1M | 3-bit (MLX) | 198,5 GB | Mistral 5 Ecosystem Open-Weight | MLX (Apple silicon) |
| Xylolabs NemoChonk-Flash-MLX-4bit | 422,1B / 24,1B | 1M | 4-bit (MLX) | 236,5 GB | Mistral 5 Ecosystem Open-Weight | MLX (Apple silicon) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (original) | 422,1B / 24,1B | 1M | MXFP4 + BF16 | no disponible | Mistral 5 Ecosystem Open-Weight | 8xH100 / 4xH200 / 2xB200/2xB300 |

Comparativa de fidelidad entre cuantizaciones de esta misma familia (KL medio, menor mejor): 2-bit 0,3089, 3-bit 0,0553, 4-bit 0,0027. Esto supone una diferencia de dos ordenes de magnitud entre 2-bit y 4-bit, a cambio de un 47% de ahorro en tamano.

## Limitaciones y advertencias
- La cuantizacion 2-bit degrada significativamente la fidelidad: KL medio de 0,3089 y top-1 del 81,6% frente al original; el autor recomienda 3-bit o 4-bit cuando hay margen de memoria. Riesgo elevado de errores factuales, codigo roto o alucinaciones sutiles en tareas de precision.
- El loader procede del propio repositorio (mlx_mistral_large5) y no esta integrado en mlx-lm; esto implica mantenimiento a cargo del autor y riesgo de rotura con actualizaciones de MLX o mistral-common.
- No se documentan idiomas soportados, por lo que no se garantiza el castellano ni otros idiomas fuera del ingles habitual en modelos de este tipo.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- La licencia (Mistral 5 Ecosystem Open-Weight License) no es una licencia open source clasica; existen terminos especificos de atribucion (fichero NOTICE) y restricciones que conviene revisar antes de uso comercial en produccion.
- El alcance del recuento de parametros en la metadata de la ficha no esta verificado; no se deben inferir tamanos de peso o VRAM distintos de los aportados en la card.
- La cuantizacion es text-only segun la model card ("Text-only 2-bit weights"), aunque el pipeline tag del modelo base sea image-text-to-text: conviene verificar si la vision funciona realmente tras la conversion antes de usarla como copiloto multimodal.
- En produccion, la cuantizacion a 2 bits exige evaluacion adversaria propia sobre el dominio de uso, ya que las metricas de KL no miden el impacto en tareas concretas como generacion de codigo o razonamiento logico.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante 3-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-mlx-2bit/
- MLX: https://github.com/ml-explore/mlx
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit/blob/main/LICENSE.md
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit/blob/main/BENCHMARKS.md
- Perfil Mistral en Hugging Face: https://huggingface.co/mistralai
