# netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-3bit

## Resumen

Inkling-2-Mini-hermes-adapted-LayerFit-MLX-3bit es una distribucion cuantizada del modelo multimodal Inkling-2-Mini en su variante adaptada con el LoRA Hermes, publicada por el usuario netprojects sobre el modelo base harness-hub/Inkling-2-Mini-hermes-adapted. Se trata de una build de precision mixta en formato MLX pensada para ejecucion en Apple Silicon, con los tensores de atencion adaptados convertidos a 3 bits dentro del layout LayerFit estandar y el resto de tensores preservados. El resultado es un paquete de aproximadamente 14,8 GB con 26.388.641.280 parametros declarados en safetensors.

El modelo resuelve el problema de desplegar un modelo imagen-texto conversacional de tamano medio en hardware de Apple con memoria unificada limitada, manteniendo las capacidades del adaptador Hermes (orientado a conversacion y uso de herramientas). Su relevancia actual radica en que permite probar el pipeline image-text-to-text con servidor compatible con la API de OpenAI mediante mlx-vlm, sin necesidad de GPU dedicada.

La model card es deliberadamente cauta: los pruebas realizadas son smoke tests (fixture de vision local, una llamada a herramienta via API compatible con OpenAI y un seguimiento que usa el resultado de la herramienta), no una reproduccion de los resultados de benchmark publicados de Hermes. El autor recomienda usar la build mixta 4/8 bits como referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini, pipeline image-text-to-text) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en precision mixta (tensores de atencion adaptados a 3 bits, resto preservado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling-2-Mini en la informacion proporcionada. Por el pipeline declarado (image-text-to-text) y la libreria (mlx), se trata de un modelo multimodal capaz de procesar entradas de imagen y texto. La variante aqui publicada incorpora el LoRA Hermes ya fusionado (tag lora-merged) sobre el modelo adaptado de Harness Hub, y despues aplica una cuantizacion LayerFit de 3 bits a los tensores de atencion en BF16, preservando el resto de tensores y assets.

Es importante senalar que el archivo autoquant-recipe.json heredado describe el layout estandar de LayerFit y no una recalibracion del modelo adaptado; es decir, la receta de cuantizacion no se ajusto especificamente a los pesos modificados por el LoRA. El autor indica que el draft bundled upstream (probablemente un modelo de decodificacion especulativa) no fue validado para esta adaptacion y recomienda decodificacion plana. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del adaptador Hermes.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el autor verifico un fixture de vision local.
- Soporte de tool calling / function calling: se probo una llamada a herramienta a traves de la API compatible con OpenAI de mlx-vlm.
- Razonamiento multi-paso con resultados de herramientas: se verifico un turno de seguimiento que utiliza el resultado devuelto por la herramienta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Prototipado de asistentes multimodales en Mac: el modelo puede servirse con mlx_vlm.server y consumirse mediante API compatible con OpenAI, lo que permite iterar sobre prompts de vision y texto en un portatil Apple Silicon sin GPU dedicada.
- Automatizacion de tareas con herramientas en local: gracias al soporte verificado de tool calling, se puede integrar en agentes que consulten APIs o ejecuten funciones y usen el resultado en turnos posteriores, todo en el dispositivo.
- Analisis de imagenes en flujos de documentacion: al aceptar entradas image-text, puede emplearse para describir capturas, diagramas o interfaces y generar texto asociado en pipelines internos.
- Evaluacion de cuantizacion en Apple Silicon: util como banco de pruebas para comparar la build de 3 bits frente a la referencia 4/8 bits en terminos de calidad y uso de memoria.
- Chat conversacional de desarrollo interno: el adaptador Hermes esta orientado a dialogo, por lo que encaja en asistentes de soporte o ayuda dentro de herramientas de desarrollo.
- Pruebas de integracion CI para pipelines MLX: permite validar que un endpoint compatible con OpenAI responde correctamente a llamadas con imagen y herramientas antes de desplegar variantes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las pruebas realizadas son smoke tests y no una reproduccion de los resultados publicados de Hermes.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 14,8 GB, por lo que se necesita al menos esa cantidad de memoria unificada libre; en la practica, conviene disponer de 18-24 GB para margen del servidor y el contexto.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (familias M-series con 24 GB o mas son el escenario natural).
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente, ya que el formato MLX esta pensado para Apple Silicon; no se documenta soporte CUDA.
- Despliegue: mlx-vlm 0.8.2 con `mlx_vlm.server`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-3bit | 26,4 B | no disponible | MLX safetensors 3 bits mixto | Apache-2.0 | Build de 3 bits, smoke tests |
| netprojects/Inkling-2-Mini-hermes-adapted-MLX-4-8bit | no disponible | no disponible | MLX 4/8 bits | Apache-2.0 | Referencia recomendada por el autor |
| harness-hub/Inkling-2-Mini-hermes-adapted | no disponible | no disponible | BF16 (presumiblemente) | no disponible | Modelo base adaptado con LoRA Hermes |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits puede degradar la calidad respecto a la build 4/8 bits; el autor recomienda esta ultima como referencia.
- El autoquant-recipe.json heredado no fue recalibrado para el modelo adaptado, por lo que la receta de cuantizacion no esta ajustada especificamente a estos pesos.
- El draft bundled upstream (decodificacion especulativa) no fue validado para esta adaptacion; usar decodificacion plana.
- Las pruebas realizadas son smoke tests, no evaluaciones de benchmark; no hay garantia de que se reproduzcan los resultados publicados de Hermes.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; deben asumirse los del modelo base, que no se documentan aqui.
- Licencia Apache-2.0 permite uso comercial, pero debe revisarse LICENSE y NOTICE para atribucion y modificaciones.
- Formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-3bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Build de referencia 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-MLX-4-8bit
