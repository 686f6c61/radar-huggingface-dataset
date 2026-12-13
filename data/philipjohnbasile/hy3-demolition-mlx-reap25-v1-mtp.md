# philipjohnbasile/hy3-demolition-mlx-reap25-v1-mtp

## Resumen

hy3-demolition-mlx-reap25-v1-mtp es un artefacto de cuantizacion y ablacion publicado por Wisp Science Lab (cuenta philipjohnbasile) que parte del modelo Hy3 de Tencent. Se trata de la variante con cabecera MTP (Multi-Token Prediction) del checkpoint reap25, en la que se ha injertado de nuevo el sidecar NextN de Hy3 sobre el tronco podado. El objetivo es habilitar decodificacion autoespeculativa en el backend MTPLX sobre Apple Silicon mediante MLX.

El modelo conserva la arquitectura Mixture-of-Experts del Hy3 original, con 223.446.392.832 parametros totales (unos 223,4 mil millones) y una cuantizacion de 2 bits. El tronco ha sido reducido a 144 expertos mediante la tecnica REAP25, y la cabecera MTP tambien se ha recortado de 192 a 144 expertos para alinearse con el tronco podado. El repositorio ocupa 86,9 GB en safetensors.

Es relevante porque documenta un intento de reducir el coste de inferencia de un MoE de gran tamano en hardware Apple, combinando poda de expertos con decodificacion especulativa. No obstante, el propio autor advierte de que el comportamiento MTP de extremo a extremo no esta verificado y de que el artefacto no esta cualificado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con cabecera NextN MTP (num_nextn_predict_layers=1) |
| Parametros totales | 223.446.392.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (unica variante publicada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo deriva de tencent/Hy3, un transformer MoE. Sobre el tronco original se aplico una poda de expertos hasta 144 (tecnica REAP25) y posteriormente se injerto el sidecar MTP NextN del checkpoint base. La cabecera MTP consume el estado oculto final del tronco (hidden_size 4096, sin cambios por la poda) y ejecuta su propio MoE sobre el numero global de expertos; sus expertos se recortaron de 192 a 144 mediante un corte seguro de eje completo con seleccion por escalas-L2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en esta ficha; esos datos pertenecen a la model card upstream de tencent/Hy3, no incluida aqui. La innovacion tecnica destacable es el uso de la cabecera MTP como borrador para decodificacion autoespeculativa verificada por el backend MTPLX, que realiza verificacion por lotes. El autor senala que el bucle autoespeculativo nativo de mlx-lm es aproximadamente 4,7 veces mas lento que la decodificacion autorregresiva, por lo que el backend MTPLX es el objetivo real.

## Capacidades

- Generacion de texto y conversacion en ingles (pipeline text-generation).
- Razonamiento y uso como agente, segun la model card base reap25 (enfoque ingles/agente).
- Decodificacion especulativa mediante cabecera MTP, siempre que se use el backend MTPLX compatible.
- No ejecuta herramientas: la model card indica explicitamente "no tool execution".
- Capacidades multilingues limitadas al ingles declarado.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Experimentacion con decodificacion especulativa en Apple Silicon: permite probar el contrato MTP de MTPLX sobre un MoE podado, midiendo aceptacion del borrador y velocidad frente a la ruta autorregresiva.
- Investigacion en poda de expertos MoE: sirve como artefacto de referencia para estudiar el efecto de reducir de 192 a 144 expertos en el tronco y en la cabecera MTP.
- Evaluacion de cuantizacion a 2 bits en modelos de gran tamano: util para medir degradacion de calidad frente al Hy3 original en tareas de texto en ingles.
- Reproduccion de ablaciones: el repositorio incluye scripts de injerto y recibos de `mtplx inspect`, lo que facilita replicar el proceso en otros checkpoints.
- Prototipado de asistentes conversacionales en ingles sobre hardware Apple con memoria limitada, usando la ruta autorregresiva del modelo hermano reap25 como referencia.
- Docencia y formacion tecnica: ejemplo practico de pipeline de poda, injerto de cabeceras y verificacion estructural de un modelo MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido evaluado de forma independiente en el repositorio. El unico dato de rendimiento citado es que el bucle autoespeculativo nativo de mlx-lm es aproximadamente 4,7 veces mas lento que la decodificacion autorregresiva.

## Requisitos de hardware

- VRAM/RAM unificada: el total de safetensors es de 86,89 GB (80,92 GiB), que es el tamano de descarga, no el pico de memoria en ejecucion.
- Hardware objetivo: Apple Silicon con MLX; el proyecto menciona un experimento de viabilidad en 64 GB para la ruta autorregresiva, no para esta variante MTP.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por la libreria mlx; no disponible su uso en estas.
- Cabe en GPU de consumo: no aplica en el ecosistema MLX; en Apple Silicon requiere equipos de memoria unificada alta.
- Despliegue: requiere una implementacion compatible de Hy3 y el contrato MTP de MTPLX; no se registra cualificacion en LM Studio ni Ollama.
- Latencia y throughput: no disponibles; el autor no aporta mediciones end-to-end de esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| hy3-demolition-mlx-reap25-v1-mtp (este) | 223,4 mil M | no disponible | 2 bits | apache-2.0 | Con cabecera MTP, MTP sin verificar |
| hy3-demolition-mlx-reap25-v1 | no disponible | no disponible | 2 bits | apache-2.0 | Modelo hermano, ruta autorregresiva documentada |
| tencent/Hy3 (upstream) | no disponible | no disponible | no disponible | segun upstream | Modelo base sin poda ni injerto MTP |

## Limitaciones y advertencias

- No funciona en mlx_lm estandar como MTP; requiere el backend MTPLX para la ruta rapida.
- El comportamiento MTP de extremo a extremo esta sin verificar; el reconocimiento es estructural (`mtplx inspect`), no una ejecucion real.
- La modificacion de la cabecera borrador puede alterar la aceptacion y, por tanto, la equivalencia de salida respecto al modelo base.
- Hereda las limitaciones del reap25 base: MoE cuantizado, enfoque en ingles y agentes, y ausencia de ejecucion de herramientas.
- Solo soporta ingles declarado; riesgo de alucinacion no cuantificado por falta de evaluacion independiente.
- Licencia apache-2.0, aunque el autor recuerda que se aplican los terminos del modelo upstream tencent/Hy3.
- No recomendado para produccion sin una verificacion end-to-end previa del camino de decodificacion.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/hy3-demolition-mlx-reap25-v1-mtp
- Modelo base upstream: https://huggingface.co/tencent/Hy3
- Modelo hermano autorregresivo: https://huggingface.co/philipjohnbasile/hy3-demolition-mlx-reap25-v1
- Repositorio del proyecto: https://github.com/PhilipJohnBasile/hy3-demolition-mlx
- PR de MTPLX: https://github.com/youssofal/MTPLX/pull/142
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/1211
- Guia del modelo: https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Perfil del autor: https://huggingface.co/philipjohnbasile
- Wisp Science Lab: https://wisp.science/
- Registro de modelos: https://wisp.science/models/
- Experimento de viabilidad en 64 GB: https://github.com/PhilipJohnBasile/hy3-demolition-mlx/blob/main/docs/64gb-feasibility.md
