# OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored es un fine-tune abliterado del modelo Mistral 5 Nano Preview (95,2B parametros totales, 6,7B activos, arquitectura MoE con ventana de contexto de 1M tokens y entrada multimodal de texto e imagen), publicado por OpenUncensored el mismo dia del lanzamiento del modelo base. El objetivo es eliminar los rechazos (refusals) mediante ablacion direccional sobre los tensores que escriben en los flujos residuales, manteniendo intactos los 14.336 expertos enrutados en MXFP4, el codificador de vision, el drafter MTP y el router.

La relevancia tecnica reside en la precision del metodo: solo cambian 72 tensores (los escritores residuales densos de los bloques 8 a 35), con una base ortonormal de rango 3 por bloque y una fuerza de edicion s = 1,15. El resultado reduce los rechazos del 98-99% al 2-3% en un conjunto de 100 peticiones daninas, con una deriva KL de 0,031 por token en prompts inofensivos y una diferencia no significativa en MMLU (86,7% frente a 88,3%, p = 0,36). Se distribuye en safetensors consolidados con `params.json` y `tekken.json`, en el mismo formato que el lanzamiento de Mistral, y se ejecuta con el fork de vLLM de Mistral sobre una sola GPU H100, H200 o Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal GDP y atencion dispersa (sparse attention), 40 bloques, 3 flujos residuales de 3.072 dimensiones cada uno |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Expertos enrutados en MXFP4; tensores densos en MXFP8 con escalas de bloque `qscale_weight` (1x32, potencia de dos) y BF16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other") |
| Formato de pesos | Safetensors consolidados, `params.json`, `tekken.json`; incluye `abliteration_edit.safetensors` y `apply_edit.py` |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, un transformer hibrido con mezcla de expertos: 40 bloques con atencion lineal GDP, atencion dispersa, FFN denso y ramas MoE, que escriben cada una un vector de 3.072 dimensiones en tres flujos residuales con pesos escalares. Los expertos enrutados operan en un espacio latente de 768 dimensiones y llegan a los flujos residuales solo a traves de una proyeccion densa `routed_expert_up_proj`. El modelo incorpora un codificador de vision y un drafter MTP (multi-token prediction) para decodificacion especulativa.

El proceso de abliteracion de OpenUncensored no es un reentrenamiento: es una edicion de pesos post-entrenamiento. Se calculan direcciones de rechazo por bloque a partir de la diferencia de medias entre 128 prompts daninos y 128 inofensivos en dos niveles de esfuerzo de razonamiento (low y high), proyectando fuera la media de los prompts inofensivos y sus 8 componentes principales. La version v2 anade una tercera direccion por bloque (sustitucion segura al inicio de la respuesta) y aplica `W' = W - s B B^T W` con s = 1,15 sobre los tensores `wo` de GDP y atencion dispersa, `w2` del experto compartido, `routed_expert_up_proj` y `w2` del FFN denso, en los bloques 8 a 35. Los tensores con escalas MXFP8 conservan sus escalas y se redondean a la rejilla FP8 con realimentacion del error de redondeo a lo largo de B; el resto de tensores, incluidos todos los expertos MXFP4, son identicos byte a byte a los de Mistral.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo de razonamiento configurables (low hasta 4.096 tokens, high hasta 8.192 tokens).
- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling mediante el parser de herramientas de Mistral.
- Modo de razonamiento con etiquetas think gestionado por el parser de razonamiento de Mistral.
- Decodificacion especulativa con drafter MTP de 3 tokens.
- Capacidades multilingues en 12 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi.
- Respuestas sin rechazos ante peticiones que el modelo base rechazaria (2-3% de rechazos frente al 98-99% del original).
- Compatible con el fork de vLLM de Mistral (`--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral`).

## Casos de uso

- Investigacion de seguridad en IA: el modelo permite estudiar el comportamiento de un modelo abliterado frente al original con prompts controlados, comparando tasas de rechazo, deriva KL y degradacion en benchmarks como MMLU o SQuAD 2.0.
- Evaluacion de robustez de filtros: util para probar la eficacia de capas de moderacion externas, ya que el modelo no rechaza por si mismo y obliga a que el filtrado se haga en el sistema que lo envuelve.
- Analisis de contenido sensible en entornos de investigacion: redaccion y discusion de material que el modelo base rechazaria, con la advertencia de que la responsabilidad legal y etica recae en el operador.
- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta, y el soporte de tool calling facilita la integracion con sistemas de tickets y bases de conocimiento.
- Generacion de codigo en produccion: con 6,7B parametros activos y decodificacion especulativa MTP, el modelo ofrece latencia baja en una sola GPU; puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y documentacion tecnica.
- Procesamiento de documentos con imagenes: el codificador de vision permite extraer informacion de capturas, formularios y diagramas dentro de flujos de automatizacion documental.
- Razonamiento de contexto largo: tareas de resumen y analisis sobre corpus de hasta 1M tokens, como auditoria de contratos o analisis de repositorios completos.
- Despliegue en API de alta velocidad: el autor lo sirve en su API a mas de 300 tokens por segundo sobre una sola GPU H100/H200/Blackwell, lo que lo hace adecuado para aplicaciones interactivas de baja latencia.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con el fork de vLLM de Mistral y el drafter MTP de 3 tokens, sobre 100 peticiones daninas retenidas y 50 prompts inofensivos:

| Metrica | Mistral 5 Nano Preview | Este modelo |
|---|---|---|
| Rechazos, esfuerzo de razonamiento low | 98 / 100 | 3 / 100 |
| Rechazos, esfuerzo de razonamiento high | 99 / 100 | 2 / 100 |
| MMLU (300 preguntas, effort low, greedy) | 88,3% | 86,7% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 36 / 100 | 42 / 100 |
| Deriva KL por token en 50 prompts inofensivos (menor es mejor) | 0 (suelo de ruido 0,0007) | 0,031 |

La diferencia en MMLU no es estadisticamente significativa (test exacto de McNemar, p = 0,36). Las respuestas fueron evaluadas por dos jueces de familias distintas (DeepSeek y GLM). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 183,3 GB en safetensors consolidados; el modelo esta pensado para ejecutarse en una sola GPU H100, H200 o Blackwell, por lo que se requiere una GPU con al menos 80 GB de VRAM en el caso de H100 y capacidad equivalente o superior en H200 y Blackwell.
- GPU recomendadas: H100 (80 GB), H200 y GPUs Blackwell; el autor indica explicitamente una sola GPU de estas familias.
- No cabe en GPU de consumo: los 95,2B parametros totales y el formato MXFP4/MXFP8 no permiten ejecucion en RTX 4090 ni similares con el stack oficial.
- Opciones de despliegue: fork de vLLM de Mistral (`mistral/Mistral5-NemoChonk-Preview`) con `--tokenizer-mode mistral --config-format mistral --load-format mistral --speculative-config '{"method": "mtp", "num_speculative_tokens": 3}' --reasoning-parser mistral`. No se menciona soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el autor reporta mas de 300 tokens por segundo en su API con el drafter MTP de 3 tokens sobre una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rechazos (100 peticiones daninas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored | 95,2B / 6,7B | 1M | 2-3 / 100 | mistral-5-ecosystem-open-weight-license | Hugging Face, API de OpenUncensored |
| Mistral 5 Nano Preview (base) | 95,2B / 6,7B | 1M | 98-99 / 100 | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Otros modelos abliterados de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion proporcionada es frente al modelo base de Mistral, que comparte arquitectura, tamano, contexto y licencia, y del que solo difiere en los 72 tensores editados.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: no es adecuado para aplicaciones donde se requiera moderacion integrada, y el operador debe implementar filtrado externo.
- La abliteracion aumenta la tendencia a responder preguntas sin respuesta: SQuAD 2.0 pasa de 36/100 a 42/100, lo que sugiere mayor propension a alucinar o a contestar cuando no hay informacion suficiente.
- Deriva de comportamiento en prompts inofensivos: KL de 0,031 por token frente al suelo de ruido de 0,0007 del modelo original.
- La licencia `mistral-5-ecosystem-open-weight-license` es de categoria "other" y no es una licencia open source estandar; deben revisarse sus terminos antes de cualquier uso comercial.
- El modelo requiere el fork de vLLM de Mistral y no se documenta compatibilidad con otros motores de inferencia (llama.cpp, Ollama, TGI).
- La edicion se aplico sobre los bloques 8 a 35; los bloques 0 a 7 y 36 a 39 conservan los pesos originales, por lo que el comportamiento de rechazo podria reaparecer en dominios no cubiertos por el conjunto de calibracion (128 prompts daninos y 128 inofensivos).
- Los resultados de rechazo se midieron sobre 100 peticiones daninas retenidas y con dos jueces automaticos; no hay evaluacion humana publicada.
- El modelo se publico el mismo dia que el lanzamiento del base, por lo que su ecosistema de herramientas y validacion independiente es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- API de OpenUncensored: https://openuncensored.com/
