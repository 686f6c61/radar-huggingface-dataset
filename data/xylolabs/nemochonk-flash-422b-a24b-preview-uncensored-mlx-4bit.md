# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, una variante "abliterada" y sin censura de Mistral 5 Flash Preview. Lo publica el usuario Xylolabs en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX. El modelo original es un Mixture-of-Experts de 422,1B de parametros totales con 24,1B activos por token.

La relevancia de esta version es doble: por un lado, rebaja el peso del checkpoint a unos 236,5 GB conservando la torre de vision y un 95,1% de coincidencia en top-1 con el modelo original; por otro, la variante sin censura reduce los rechazos en HarmBench de 24/24 a 1/24. Es un modelo multimodal (entrada de texto e imagen, salida de texto) con una ventana de contexto de 1M de tokens y tres niveles de esfuerzo de razonamiento (low, high y max).

El checkpoint deriva del modelo Mistral 5 Flash Preview publicado por mistralai, que fue preentrenado conjuntamente con NVIDIA en el marco de la Nemotron Coalition. Su licencia es la Mistral 5 Ecosystem Open-Weight License, con condiciones de uso que deben revisarse antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (mistral_large5), multimodal texto+imagen |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4-bit (mxfp4) en MLX; existen variantes 2-bit y 3-bit del mismo autor base |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (4-bit), 236,53 GB de tamano de repo |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts de 422,1B de parametros totales y 24,1B activos, denominado internamente mistral_large5 y construido sobre el tokenizer n4-v6 de Mistral con aproximadamente 262k entradas de vocabulario. Admite entrada multimodal de texto e imagen y una ventana de contexto de 1M tokens. Mistral 5 Flash Preview fue preentrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition.

Esta publicacion concreta es una cuantizacion 4-bit en formato MLX (mxfp4) de la variante ya abliterada y sin censura de NemoChonk-Flash-422B-A24B-Preview. Segun la model card, la cuantizacion conserva la torre de vision y mantiene un 95,1% de coincidencia top-1 con el modelo original (MXFP4 + BF16), con una divergencia KL media de 0,0187 sobre WikiText-2, chat de Mistral v15 y prosa reservada. No se detallan en la informacion disponible los volumenes de tokens de entrenamiento, ni si hubo RLHF o DPO, ni el metodo exacto de abliteracion aplicado al modelo base.

## Capacidades

- Generacion de texto multimodal: acepta texto e imagen y devuelve texto.
- Razonamiento configurable mediante tres niveles de esfuerzo (low, high y max).
- Especial enfasis en cargas agenticas y de programacion, segun la documentacion del modelo padre.
- Soporte de tool calling y uso de herramientas en tareas de multiples pasos y horizonte largo (documentado en el modelo base).
- Ventana de contexto de 1M tokens para documentos extensos y sesiones de agente prolongadas.
- Modo sin censura (uncensored/abliterated): rechazos reducidos a 1/24 en HarmBench y 0/12 en XSTest antes de la cuantizacion.
- Capacidad de generacion por lotes con decodificacion de siguiente token (argmax) mediante la API MLX del loader incluido.

## Casos de uso

- Copiloto de programacion: con 24,1B de parametros activos y soporte de tool calling, puede integrarse en IDE y pipelines de CI/CD para explicar codigo, generar pruebas y corregir errores.
- Agentes autonomos de multiples pasos: la ventana de 1M tokens permite mantener el historial completo de herramientas y decisiones en sesiones largas sin truncar el contexto.
- Analisis de documentos extensos con imagenes: al conservar la torre de vision, puede extraer informacion de PDF escaneados, informes con graficos y capturas de pantalla.
- Generacion de contenido sin filtros restrictivos: adecuado para investigacion de sesgos, evaluacion de seguridad, red teaming y generacion creativa que requiera menor tasa de rechazos.
- Asistentes tecnicos de atencion especializada: al ser un modelo abierto y cuantizado a 4 bits, puede desplegarse en entornos con requisitos de privacidad usando hardware Apple Silicon local.
- Evaluacion y benchmarks de seguridad: la variante abliterada permite estudiar el comportamiento de un modelo frontier sin rechazos y comparar con la version original.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son de fidelidad de cuantizacion frente al modelo original (MXFP4 + BF16):

| Cuantizacion | Tamano (GB) | KL medio | KL WikiText-2 | KL chat | KL held-out | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| MLX 2-bit | 125,390 | 0,3176 | 0,4435 | 0,1604 | 0,3488 | 81,2% |
| MLX 3-bit | 198,480 | 0,0685 | 0,0923 | 0,0342 | 0,0790 | 91,2% |
| MLX 4-bit | 236,530 | 0,0187 | 0,0192 | 0,0155 | 0,0213 | 95,1% |

Ademas, se reporta que en HarmBench los rechazos pasaron de 24/24 a 1/24 y en XSTest a 0/12 tras la abliteracion, con una KL de 0,0187 frente al original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 236,53 GB, por lo que se necesita al menos ~240 GB de memoria unificada para cargar los pesos en 4 bits.
- Orientado a Apple Silicon: con 256 GB o mas de memoria unificada (Mac Studio M2 Ultra 256 GB o M3 Ultra) entra en RAM; con configuraciones menores no cabe.
- No se indican GPU NVIDIA/AMD recomendadas para esta version MLX concreta; la documentacion del modelo padre indica 8xH100, 4xH200, 2xB200 o 2xB300 para el modelo sin cuantizar.
- Opciones de despliegue: MLX mediante el loader `mlx_mistral_large5` incluido en el repositorio (mlx-lm aun no lo soporta). Para NVIDIA/otros backends se requeriria otro formato de pesos, no disponible aqui.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los modelos cuantizados 2-bit y 3-bit ocupan 125,4 GB y 198,5 GB respectivamente, con peor fidelidad.

## Comparativa con modelos similares

| Modelo | Total / activos | Contexto | Licencia | Formato | Fidelidad vs original |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit (esta) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | MLX safetensors 4-bit, 236,5 GB | KL 0,0187, top-1 95,1% |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | MLX safetensors 3-bit, 198,5 GB | KL 0,0685, top-1 91,2% |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | MLX safetensors 2-bit, 125,4 GB | KL 0,3176, top-1 81,2% |
| Mistral 5 Flash Preview (modelo padre) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | Peso original MXFP4 + BF16 | referencia (base) |

## Limitaciones y advertencias

- Las variantes uncensored/abliterated pueden generar contenido sensible; no se recomienda su uso en produccion para atencion al publico sin filtros adicionales.
- La model card advierte que el modelo padre no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Al ser una cuantizacion 4-bit, existe una perdida de fidelidad respecto al original (~4,9% de discrepancias en top-1 y KL media 0,0187).
- El modelo solo es compatible actualmente con MLX en Apple Silicon; no hay conversiones GGUF o de otro formato publicadas en esta ficha.
- Los idiomas soportados no estan documentados explicitamente; debe asumirse que hereda los del modelo padre, no disponibles.
- El aviso de la model card indica que la licencia "Mistral 5 Ecosystem Open-Weight" tiene condiciones especificas; es obligatorio leer LICENSE.md y NOTICE antes de uso comercial.
- La model card advierte que el recuento de parametros no esta verificado y que el tamano del repo es de 236,6 GB.
- No se documentan sesgos especificos ni tasas de alucinacion para esta variante abliterada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Modelo base (cuantizado): https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Variante 2-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit
- Variante 3-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- MLX: https://github.com/ml-explore/mlx
- METODOLOGIA de benchmarks: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Imagen de precision: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
