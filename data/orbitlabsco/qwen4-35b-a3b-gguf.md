# OrbitLabsCo/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por Qwen (Alibaba) y publicado como pesos abiertos bajo licencia Apache 2.0. Esta ficha concreta corresponde a la cuantizacion GGUF publicada por OrbitLabsCo, un repositorio derivado del modelo base Qwen/Qwen4-35B-A3B y generado con las herramientas de Unsloth (GGUFs dinamicos v3.1). El modelo emplea una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, complementada con 20.000 millones de parametros en embeddings n-gram y 2.000 millones adicionales de MTP (multi-token prediction), lo que eleva el recuento real de parametros en safetensors a 56.376.690.560.

La innovacion principal de la arquitectura Qwen4 reside en la combinacion de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo esta disenado para tareas agenticas de largo horizonte, generacion de codigo (incluido frontend, modelado 3D y desarrollo de videojuegos) y flujos de trabajo de conocimiento sostenidos en el tiempo.

Esta version GGUF es relevante para despliegues locales y autoalojados: incorpora decodificacion especulativa MTP integrada en cada cuantizacion y tecnicas de offload del modulo Engram a SSD, lo que segun la model card permite ejecutar una cuantizacion de 3 bits con 18 GB de RAM. El pipeline declarado es image-text-to-text, lo que confirma el soporte de entrada de imagenes junto al texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE y encoder de vision |
| Parametros totales | 35B (LM) + 20B embeddings n-gram + 2B MTP; 56.376.690.560 en safetensors |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | GGUF dinamicos v3.1 de Unsloth (incluye 3 bits con offload Engram a SSD); resto de niveles no detallado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 36,1 GB); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido con 40 capas organizadas en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 de clave compartida, dimension 128) con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con 8 enrutados y 1 compartido activos, y dimension intermedia de experto 512. La dimension oculta es 2048 y el embedding de tokens es de 248320 (con padding). Incorpora ademas un Gated Residual de 4 ramas con rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos.

La innovacion mas destacable es la incorporacion de embeddings n-gram (10 millones de bigramas y trigramas en la capa 2), que mejoran la calidad del modelo sin coste adicional de computo ni memoria de acelerador. El entrenamiento consta de fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La decodificacion especulativa MTP viene integrada en todas las cuantizaciones para acelerar la inferencia.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con encoder de vision dedicado.
- Generacion de codigo, incluidos desarrollos de frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas y entrega de trabajo a lo largo de multiples pasos.
- Eficiencia de tokens mejorada: menos rondas de interaccion y modos de pensamiento mas concisos, con niveles de esfuerzo claramente diferenciados.
- Decodificacion especulativa MTP opcional para acelerar la inferencia.
- Soporte de offload del modulo Engram a SSD, con posibilidad de intercambiar n-gramas.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistentes de conocimiento de largo horizonte: el modelo puede mantener el hilo de tareas que se extienden durante horas o dias gracias a su contexto nativo de 1.048.576 tokens, adecuado para investigacion documental o redaccion extensa.
- Desarrollo de frontend y UI: genera componentes y logica de interfaz a partir de descripciones o capturas de imagen, aprovechando su encoder de vision y su entrenamiento especifico en codigo visual.
- Modelado 3D y desarrollo de videojuegos: asiste en la generacion de scripts, shaders y logica de juego integrada con herramientas profesionales, un dominio reforzado explicitamente en el entrenamiento de Qwen4.
- Agentes autonomos multi-paso: su capacidad agentica de largo horizonte y la eficiencia de tokens reducen el numero de rondas necesarias para completar flujos de trabajo complejos.
- Despliegue local en estaciones de trabajo: la cuantizacion de 3 bits con offload Engram a SSD permite ejecutar el modelo con 18 GB de RAM, habilitando uso en portatiles o equipos sin GPU de gran memoria.
- Procesamiento de documentos largos con imagenes: informes, contratos o manuales tecnicos con figuras pueden procesarse en una sola pasada gracias a la ventana de contexto y a la entrada multimodal.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso y contexto de producto largo, con inferencia acelerada por MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de Qwen4-35B-A3B "se estan finalizando" y se actualizaran en esa seccion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial por nivel de cuantizacion. El repo GGUF ocupa 36,1 GB, lo que da una referencia del orden de magnitud para cuantizaciones altas.
- La model card afirma que una cuantizacion de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload del modulo Engram a SSD (via Unsloth Desktop).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado oficialmente; el dato de 18 GB de RAM con 3 bits sugiere viabilidad en equipos con memoria unificada o RAM abundante, pero no se detalla el soporte en GPUs consumer concretas.
- Opciones de despliegue: llama.cpp y la aplicacion Unsloth Desktop; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia. Soporte de vLLM, TGI u Ollama: no disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP integrada en cada cuantizacion esta orientada a reducir la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, GGUF) | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | safetensors |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otras alternativas en la informacion proporcionada. Qwen4-Max se menciona como el modelo insignia de la serie, disenado para aplicaciones agenticas de largo horizonte con mayor esparsidad, pero sin especificaciones numericas publicadas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar los sesgos habituales de los datos de pre-entrenamiento a gran escala.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de gran escala, puede producir contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual.
- Idiomas soportados: no declarados, lo que impide garantizar calidad multilingue sin evaluacion previa.
- La model card no detalla el dataset de entrenamiento ni las tecnicas de alineacion (RLHF/DPO), lo que limita la evaluacion de riesgos de seguridad.
- Los benchmarks oficiales aun no estan publicados, por lo que las afirmaciones de rendimiento de la model card no pueden verificarse de forma independiente.
- El repositorio GGUF tiene 0 descargas y 1 like en el momento de la consulta; es una publicacion reciente (5 de diciembre de 2026) sin validacion comunitaria amplia.
- El offload del modulo Engram a SSD requiere la aplicacion Unsloth Desktop para automatizarse; en otros entornos el proceso es manual.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar los terminos del modelo base y de las herramientas de cuantizacion empleadas.
- El rendimiento real con contexto de 1.048.576 tokens depende de la implementacion de atencion dispersa y del soporte del runtime; no se garantiza en todos los motores de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de ejecucion de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guia de GGUFs dinamicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia del modulo Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guia de decodificacion especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicacion Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
