# zouyee/MiniCPM-o-5_5-DSpine

## Resumen
MiniCPM-o-5_5-DSpine es un modelo borrador (draft model) de decodificación especulativa desarrollado por zouyee para acelerar la inferencia de `openbmb/MiniCPM-o_5_5`. Su función no es la generación final, sino proponer secuencias candidatas que el modelo objetivo verifica en paralelo, reduciendo la latencia de decodificación sin alterar la distribución de salida del modelo base. Es, por tanto, un componente de infraestructura más que un modelo autónomo.

El checkpoint implementa la arquitectura DSpine de bloques causales adyacentes con paralelismo de bloque y se ha destilado específicamente para el runtime `dmlx` (Metal nativo en Apple Silicon, con el indicador `is_dspine=1`) y para el contrato de checkpoints de Tencent DSpine (`dspine_mlx` / `sglang_dspine`). El borrador contiene 392.377.856 parámetros de pesos completos en un repositorio de 0,8 GB, con un backbone de 5 capas causales GQA y un puente de código de 512 dimensiones.

Su relevancia inmediata reside en que permite reducir la latencia de un modelo multimodal grande como MiniCPM-o-5_5 en hardware Apple, un entorno donde las opciones de aceleración son limitadas. El proyecto está en fase inicial: el repositorio se creó el 1 de enero de 2027 y no registra descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal GQA (DSpine: bloques causales adyacentes con paralelismo de bloque) como borrador especulativo |
| Parametros totales | 392.377.856 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del modelo objetivo `openbmb/MiniCPM-o_5_5`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento
El borrador está formado por 5 capas causales GQA con dimensión oculta H=2048, dimensión intermedia I=6144, 16 cabezas de atención y 2 cabezas KV (nkv=2), con head dimension hd=128. Sobre ese backbone se inserta un puente de código con `code_size=512` y `rank=256`, y se emplea un muestreo de cabezas con `head_topk=16` y un tamaño de bloque de 8 tokens. El modelo objetivo del que se ha destilado es `openbmb/MiniCPM-o-5_5`, con capas objetivo seleccionadas en `target_layer_ids = [19, 23, 27, 31, 35]`.

El entrenamiento se realizó con un objetivo 100 % on-policy sobre auto-generación con plantilla de chat, seguido de destilación en dos pasadas: una pasada de entropía cruzada causal paralela y una segunda pasada de refinamiento con teacher forcing exacto del último texto escrito. La arquitectura DSpine y el pipeline de destilación son externos al checkpoint y están documentados en el repositorio `dmlx` y en el artículo de arXiv referenciado.

## Capacidades
- Generación especulativa de tokens candidatos para el modelo objetivo `openbmb/MiniCPM-o_5_5`; no es un modelo de propósito general.
- Decodificación paralela de bloques de hasta 8 tokens, con verificación en el modelo objetivo.
- Integración nativa con Metal en Apple Silicon mediante el runtime `dmlx`, y compatibilidad con el contrato de checkpoints `dspine_mlx` y `sglang_dspine`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso autónomo ni multimodalidad propias; esas capacidades residen en el modelo objetivo.
- No hay información sobre un modo de razonamiento o etiquetas think en la documentación disponible.

## Casos de uso
- Aceleración de MiniCPM-o-5_5 en portátiles y equipos de sobremesa con Apple Silicon, mediante `dmlx` en Metal: el borrador propone bloques de 8 tokens y el modelo objetivo los verifica en una sola pasada, reduciendo el número de pasos de decodificación.
- Servicios locales de asistencia sobre un Mac Studio o MacBook Pro: al bajar la latencia por token, se hace viable un asistente de chat interactivo con un modelo multimodal de gran tamaño sin GPU dedicada.
- Evaluación comparativa de decodificación especulativa: el checkpoint sirve para medir el factor de aceptación y la aceleración real de DSpine frente a decodificación estándar sobre `MiniCPM-o_5_5`.
- Integración en un stack `sglang_dspine` para servir MiniCPM-o-5_5 con mayor throughput en entornos con Apple Silicon o GPUs compatibles con Metal.
- Experimentación de investigación sobre destilación on-policy con plantillas de chat: el pipeline de dos pasadas documentado en `dmlx` es reproducible y aplicable a otros modelos objetivo.
- Prototipado de aplicaciones con presupuesto de latencia estricto, como transcripción asistida por voz o edición de imagen interactiva, donde el tiempo de respuesta por turno de MiniCPM-o-5_5 condiciona la experiencia de usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El borrador tiene 392 M de parámetros y pesa 0,8 GB en el repositorio; en fp16 o bf16 requiere aproximadamente 0,8 GB adicionales de memoria más la caché KV, holgadamente por debajo de los 2 GB para el propio borrador.
- Requiere cargar además el modelo objetivo `openbmb/MiniCPM-o_5_5`, cuyos requisitos de memoria no están detallados en la información disponible; el borrador no aporta ahorro de memoria, solo de latencia.
- Hardware objetivo declarado: Apple Silicon (Metal) mediante `dmlx`, por lo que cabe en Mac mini, MacBook Air/Pro y Mac Studio con memoria unificada.
- Despliegue: `dmlx` (Metal nativo), `dspine_mlx` y `sglang_dspine`. No hay constancia de soporte para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles; no se han publicado cifras de factor de aceptación ni de aceleración.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|---|
| MiniCPM-o-5_5-DSpine | Borrador especulativo | 392 M | No disponible | Apache-2.0 | MLX / dmlx | Objetivo: MiniCPM-o-5_5 |
| Borradores EAGLE / Medusa para modelos Qwen | Borrador especulativo | No disponible | No disponible | No disponible | vLLM / TGI | No hay datos publicados para MiniCPM-o-5_5 |
| MiniCPM-o-5_5 (modelo objetivo) | Modelo multimodal | No disponible | No disponible | No disponible | MLX, sglang | Base para el borrador |

No se dispone de alternativas publicadas directamente comparables a un borrador DSpine sobre MiniCPM-o-5_5; las opciones genéricas de decodificación especulativa (EAGLE, Medusa) no comparten arquitectura ni runtime en esta comparación.

## Limitaciones y advertencias
- Es un modelo borrador: no debe usarse como modelo de generación independiente. Sin el modelo objetivo `openbmb/MiniCPM-o_5_5`, sus salidas carecen de sentido.
- Repositorio recién creado, sin descargas ni validación de la comunidad; el estado de los pesos y la reproducibilidad del proceso de destilación no están verificados por terceros.
- Alineado a un único modelo objetivo y a una lista concreta de capas (`[19, 23, 27, 31, 35]`); no es transferible a otros modelos y es sensible a cambios en la versión de MiniCPM-o-5_5.
- Requiere el runtime específico (`dmlx` / `dspine_mlx` / `sglang_dspine`); no hay soporte documentado para backends estándar como llama.cpp o vLLM.
- No hay información sobre sesgos, idiomas o alucinación propios; estos riesgos hay que evaluarlos sobre el modelo objetivo, no sobre el borrador.
- No se especifica una fecha de caducidad ni compatibilidad de versiones del contrato de checkpoint DSpine, por lo que hay que fijar la versión de runtime en producción.
- La licencia Apache-2.0 cubre los pesos del borrador, pero conviene verificar la licencia del modelo objetivo `openbmb/MiniCPM-o_5_5` antes de un uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zouyee/MiniCPM-o-5_5-DSpine
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Runtime y pipeline de destilación: https://github.com/zouyee/dmlx
- Artículo DSpine: https://arxiv.org/abs/2609.36173
