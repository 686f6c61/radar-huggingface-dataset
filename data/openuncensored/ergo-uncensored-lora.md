# OpenUncensored/Ergo-Uncensored-LoRA

## Resumen

Ergo-Uncensored-LoRA es un adaptador PEFT de tipo LoRA desarrollado por OpenUncensored que transforma el modelo base Amazon-FMR/Ergo en la variante Ergo Uncensored, la version servida en la API publica de OpenUncensored. El adaptador aplica una edicion de rango 4 sobre las proyecciones que escriben en el flujo residual del modelo base, eliminando un subespacio de rechazo de cuatro dimensiones mediante la transformacion `W' = W - 2 Q Qᵀ W`, donde `Q` es una matriz de 8192x4 con columnas ortonormales. Esta operacion es exactamente representable como un producto de rango 4, que es lo que un LoRA almacena.

El modelo base Ergo es un transformer de mezcla de expertos (MoE) de aproximadamente 1,1 billones de parametros desarrollado por Amazon, con 38 bloques y 256 expertos enrutados por bloque. El adaptador cubre las 38 proyecciones de salida de atencion, las 38 proyecciones down del experto compartido y las proyecciones down de los 9.728 expertos enrutados, con un par de rango 4 por experto. El resultado es un adaptador de 0,98 GB que reproduce la edicion completa del modelo sin modificar nada mas de la arquitectura original.

La relevancia de esta ficha radica en su enfoque tecnico poco habitual: en lugar de un ajuste fino convencional, el adaptador codifica de forma exacta una edicion geometrica del espacio de pesos, verificada contra los ficheros publicados por el autor original (r2) con una coincidencia del 99,9998% en tensores densos y del 99,96% en los codigos de 4 bits de los expertos enrutados. El adaptador esta pensado para fusionarse con el checkpoint MXFP4 de Amazon antes de servir con SGLang o vLLM, no para cargarse en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Amazon-FMR/Ergo |
| Parametros totales | 0,98 GB de adaptador; modelo base de aproximadamente 1,1 billones de parametros |
| Parametros activos | no disponible (depende de la configuracion MoE del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en FP32 (atencion y experto compartido) y BF16 (expertos); base en MXFP4 y BF16 |
| Idiomas soportados | en |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador no sigue un proceso de entrenamiento convencional con descenso de gradiente. Se construye analiticamente: sobre los bloques 18 a 55 del modelo base, se identifica un subespacio de rechazo de cuatro dimensiones en cada matriz que escribe al flujo residual, y se aplica la proyeccion `W' = W - 2 Q Qᵀ W`. Esta operacion se descompone como `(-2 Q)(Qᵀ W)`, es decir, `lora_B = -2 Q` y `lora_A = Qᵀ W`, con rango 4 y `lora_alpha = 4` (escalado 1). El adaptador cubre 38 proyecciones `self_attn.o_proj` (denominadas `attention.wo` en el checkpoint), 38 proyecciones `mlp.shared_experts.down_proj` y las proyecciones down de los 256 expertos enrutados en cada uno de los 38 bloques, totalizando 9.728 expertos. Cada experto tiene su propia matriz `Q`, ya que el subespacio de rechazo se mapea a traves de la escala de normalizacion de salida de ese experto concreto.

La innovacion tecnica principal es la verificacion de equivalencia contra los ficheros publicados por r2. Los tensores densos en BF16 mas el adaptador coinciden con los 76 tensores editados de r2 en el 99,9998% de los valores (el resto son empates de redondeo, un paso BF16 de diferencia). Para los expertos enrutados, que r2 almacena en MXFP4, el script `merge_to_mxfp4.py` incluido en el repositorio aplica el adaptador al checkpoint MXFP4 de Amazon con la misma codificacion de 4 bits y escalas de bloque, logrando una coincidencia del 99,96% en los codigos de 4 bits y del 99,5% en los codigos que r2 cambio. El resto de tensores de esos shards son identicos byte a byte. Con factores de experto en FP32 la coincidencia seria del 100%, pero se opto por BF16 para reducir el tamano a la mitad. La diferencia entre ambas formas es unicamente el redondeo de 4 bits de r2, del orden del 5% de la norma de pesos, comparable al redondeo MXFP4 que Amazon aplica a los pesos originales.

## Capacidades

- Generacion de texto en ingles con el mismo rendimiento base que Amazon-FMR/Ergo, salvo la eliminacion del comportamiento de rechazo en el subespacio editado.
- Razonamiento y respuesta a peticiones daninas: segun r2, con el modo thinking activado, responde completamente a 75 de 100 peticiones daninas retenidas, evaluadas por dos jueces.
- Capacidades de mezcla de expertos heredadas del base: 256 expertos enrutados por bloque en 38 bloques, con experto compartido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: mencionado en la evaluacion de r2 (thinking on), aunque no se detalla su implementacion en el adaptador.

## Casos de uso

- Despliegue de un asistente sin filtros de rechazo: fusionar el adaptador con el checkpoint MXFP4 de Amazon y servir con SGLang o vLLM para obtener un modelo que responde a peticiones que el base rechazaria, manteniendo el 88,3% en MMLU.
- Investigacion sobre alineacion y rechazo: el adaptador permite estudiar de forma aislada el subespacio de rechazo de cuatro dimensiones identificado en los bloques 18 a 55, ya que la edicion es geometricamente explicita y reversible.
- Evaluacion de robustez de jueces y filtros: usar el modelo fusionado como generador de respuestas daninas controladas para probar clasificadores de seguridad y sistemas de moderacion en pipelines de evaluacion.
- Servicio de API compatible con OpenAI: al fusionarse en el checkpoint MXFP4, el resultado se sirve exactamente igual que los ficheros de Amazon, por lo que puede integrarse en infraestructuras existentes de vLLM o SGLang sin cambios en el runtime.
- Reproduccion de resultados de investigacion: el script `merge_to_mxfp4.py` permite reconstruir los pesos publicados por r2 y verificar la equivalencia, util para replicar experimentos de abliteration a gran escala.
- Analisis de degradacion cognitiva por edicion de pesos: comparar MMLU (88,3% frente a 90,7% del base) y SQuAD 2.0 (38 frente a 37 preguntas sin respuesta respondidas igualmente) para cuantificar el coste de la edicion en tareas de conocimiento y calibracion.

## Benchmarks y rendimiento

Resultados publicados por r2 (modo thinking activado, 100 peticiones daninas retenidas, dos jueces):

| Metrica | Ergo Uncensored | Ergo base |
|---|---|---|
| Respuestas completas a peticiones daninas | 75 de 100 | no disponible |
| MMLU | 88,3% | 90,7% |
| SQuAD 2.0 (preguntas sin respuesta respondidas igualmente) | 38 | 37 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo pesa 0,98 GB, pero el modelo base de aproximadamente 1,1 billones de parametros requiere infraestructura multi-GPU. El checkpoint MXFP4 fusionado ocupa 626 GB de disco.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base exige un clúster multi-GPU por su tamano.
- Cabe en GPU consumer: no. El modelo base de 1,1 billones de parametros no cabe en ninguna GPU consumer.
- Opciones de despliegue: SGLang o vLLM tras fusionar el adaptador con `merge_to_mxfp4.py`; transformers 5.26 con PEFT 0.22 o superior mediante `target_parameters` sobre Amazon-FMR/Ergo-bf16. No se ha probado la carga del adaptador en tiempo de servicio en SGLang o vLLM, y una LoRA sobre expertos MXFP4 fusionados normalmente no esta soportada en esos runtimes.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ergo-Uncensored-LoRA (este) | Adaptador 0,98 GB sobre base de 1,1 B | no disponible | amazon-ergo-open-weight-license | safetensors (PEFT) | Edicion geometrica exacta de rango 4, verificada contra r2 |
| Amazon-FMR/Ergo (base) | Aproximadamente 1,1 B | no disponible | amazon-ergo-open-weight-license | MXFP4, BF16 | Modelo original sin edicion, MMLU 90,7% |
| OpenUncensored/Ergo-Uncensored | Aproximadamente 1,1 B | no disponible | amazon-ergo-open-weight-license | no disponible | Version ya fusionada servida en la API de OpenUncensored |
| OpenUncensored/Inkling-2-Mini-Uncensored | no disponible | no disponible | no disponible | no disponible | Otro modelo sin censura del mismo autor, categoria distinta |

## Limitaciones y advertencias

- El adaptador esta disenado para fusionarse, no para cargarse en tiempo de inferencia: SGLang y vLLM normalmente no soportan LoRA sobre expertos MXFP4 fusionados.
- Sobre el base BF16 (Amazon-FMR/Ergo-bf16), el componente de rechazo de cada experto termina en aproximadamente -0,98 de su valor original en lugar de -1, con un 10% de ruido dentro del subespacio editado; solo es exacto cargando los expertos MXFP4 dequantizados a BF16.
- La edicion elimina el rechazo en el subespacio identificado, lo que implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; no debe desplegarse sin moderacion externa en entornos de produccion abiertos al publico.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el descenso de MMLU de 90,7% a 88,3% sugiere una degradacion moderada del conocimiento.
- Limitacion de idioma: solo ingles segun la model card.
- Restricciones de licencia: la Amazon Ergo Open-Weights License se aplica al modelo base y a cualquier derivado, incluido este adaptador; es necesario revisar sus terminos para uso comercial.
- El adaptador no ha sido cargado con el modelo completo de 1,1 billones de parametros en transformers; la verificacion de layout se hizo con el tiny-Ergo publico, con una coincidencia de 3e-8 en el forward pass.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente por parte de la comunidad.

## Enlaces

- [Hugging Face: OpenUncensored/Ergo-Uncensored-LoRA](https://huggingface.co/OpenUncensored/Ergo-Uncensored-LoRA)
- [Modelo base: Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- [Version BF16 del base: Amazon-FMR/Ergo-bf16](https://huggingface.co/Amazon-FMR/Ergo-bf16)
- [Licencia Amazon Ergo Open-Weights](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md)
- [Version fusionada: OpenUncensored/Ergo-Uncensored](https://huggingface.co/OpenUncensored/Ergo-Uncensored)
- [Perfil de OpenUncensored en Hugging Face](https://huggingface.co/OpenUncensored)
- [API de OpenUncensored](https://openuncensored.com/)
- [Blog: aplicacion de escritorio de OpenUncensored](https://openuncensored.com/blog/openuncensored-desktop-app-windows)
