# netprojects/Inkling-2-Mini-codex-adapted-MLX-4-8bit

## Resumen

Inkling-2-Mini-codex-adapted-MLX-4-8bit es una cuantizacion mixta 4/8 bits del modelo multimodal Inkling-2-Mini-codex-adapted, publicada por el usuario netprojects en Hugging Face. El modelo original procede de harness-hub y ha sido adaptado para tareas de tipo Codex, con un adaptador LoRA ya fusionado en las capas de atencion en BF16, de modo que no es necesario cargar un adaptador separado. La cuantizacion esta pensada especificamente para el ecosistema MLX de Apple, lo que la hace util para inferencia local en equipos con chip de la serie M.

El modelo pesa 26.388.641.280 parametros (unos 26,4 mil millones) y el repositorio ocupa 20,2 GB, un tamano coherente con una cuantizacion mixta 4/8 bits de un modelo de esa magnitud. La pipeline declarada es image-text-to-text, por lo que acepta entradas de imagen y texto y genera texto, y la libreria asociada es mlx junto con mlx-vlm. La licencia es Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~26B en hardware Apple Silicon mediante MLX-VLM, con soporte declarado de tool calling estructurado. La informacion publicada por el autor es muy escueta: no hay datos de entrenamiento, benchmarks ni lista de idiomas, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; familia inkling2_loop) |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixta 4/8 bits (4-bit en el tag; atencion LoRA fusionada en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. El tag de familia es inkling2_loop y la pipeline es image-text-to-text, lo que indica un modelo multimodal con capacidad de procesar imagenes y texto. El modelo base declarado es harness-hub/Inkling-2-Mini-codex-adapted, del que esta publicacion es una cuantizacion (base_model_relation: quantized).

La publicacion es una cuantizacion mixta 4/8 bits realizada con MLX, en la que el adaptador LoRA del modelo base se ha fusionado en las capas de atencion en BF16 antes de cuantizar. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor indica que no se valido la decodificacion especulativa con el draft incluido para esta adaptacion, por lo que recomienda arrancar sin ella.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text.
- Procesamiento de imagenes junto con texto (entrada image-text).
- Tool calling estructurado: el autor declara haber probado el nombre de herramienta y los argumentos via API estructurada, asi como un turno de seguimiento que usa el resultado de la herramienta.
- Uso como modelo de tipo Codex para tareas de codigo y asistencia en terminal, segun la nomenclatura del modelo base.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo puede desplegarse con mlx_vlm.server en un Mac con chip M y usarse como backend de un asistente de programacion, aprovechando su naturaleza Codex y su formato MLX.
- Automatizacion con tool calling: al soportar nombres de herramienta y argumentos estructurados, puede integrarse en flujos donde el modelo decide que funcion invocar y consume el resultado en un turno posterior.
- Procesamiento de capturas y documentos con imagen: al ser image-text-to-text, puede recibir imagenes junto con instrucciones de texto, por ejemplo para describir capturas de pantalla o extraer informacion de diagramas.
- Prototipado de agentes multi-paso: el soporte de tool calling y turnos de seguimiento permite construir bucles de razonamiento con llamadas a herramientas en entornos de desarrollo locales.
- Evaluacion de modelos multimodales en MLX: util para investigadores que quieran comparar un modelo de ~26B cuantizado en 4/8 bits frente a otras alternativas en hardware Apple.
- Despliegue de servidor local compatible con API: mediante mlx_vlm.server se puede exponer el modelo en localhost y conectarlo a clientes que hablen la API compatible, sin depender de servicios en la nube.
- Experimentacion con cuantizacion mixta: sirve como referencia practica de como afecta una cuantizacion 4/8 bits con LoRA fusionado en BF16 al rendimiento de un modelo multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 20,2 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible, mas overhead de ejecucion; se recomienda un equipo con 32 GB o mas de memoria unificada.
- GPU recomendadas: hardware Apple Silicon con MLX (series M1/M2/M3/M4); no esta pensado para CUDA.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente; no se indica compatibilidad con GPU NVIDIA consumer.
- Opciones de despliegue: mlx_vlm.server (probado por el autor con MLX-VLM 0.8.2); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda arrancar sin decodificacion especulativa porque el draft incluido no fue validado para esta adaptacion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion fiable.

## Limitaciones y advertencias

- La model card es muy escueta: no hay datos de arquitectura detallada, contexto, idiomas ni benchmarks.
- El autor no ha probado el modelo en el cliente Codex, solo con MLX-VLM 0.8.2 en un fixture de vision y en tool calling estructurado.
- La decodificacion especulativa no esta validada para esta adaptacion; el draft incluido no debe usarse sin comprobacion previa.
- Al ser una cuantizacion 4/8 bits, es esperable una degradacion de calidad respecto al modelo base en BF16, aunque no se cuantifica en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los ficheros LICENSE y NOTICE para la atribucion.
- Compatibilidad limitada al ecosistema MLX; no es directamente utilizable en stacks CUDA sin conversion.
- Idiomas soportados no declarados, lo que impide garantizar calidad multilingue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-codex-adapted-MLX-4-8bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- MLX-VLM (libreria de despliegue): no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
