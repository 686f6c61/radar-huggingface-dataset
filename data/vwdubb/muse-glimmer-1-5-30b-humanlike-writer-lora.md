# vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Writer-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Humanlike-Writer-LoRA es un adaptador LoRA de rango 64 publicado por el usuario vwdubb que reproduce el ajuste fino mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer sobre el modelo base Meta Muse-Glimmer-1.5-30B. El autor lo describe como un modelo local de redaccion para correos electronicos y publicaciones de LinkedIn que entrega directamente un borrador en ingles sencillo. El ajuste fino parte de la version sin censura de OpenUncensored y se entreno con ejemplos de escritura y edicion generados por Hemmingway-1.

El adaptador se calculo como la SVD de rango 64 del delta de pesos en BF16 respecto al checkpoint base de Meta, capturando el 98,2 % de la varianza de dicho delta. Edita las 260 proyecciones de atencion y MLP de las capas 0 a 51 (q/k/v/o_proj y gate/up/down_proj); 104 modulos resultaron identicos byte a byte al modelo base y se omiten. Incorpora tanto la edicion sin censura como el ajuste fino, ya que el modelo fuente se entreno a partir del lanzamiento sin censura de OpenUncensored.

Su relevancia practica es acotada y muy especifica: permite aplicar el comportamiento de escritura de ese ajuste fino como un adaptador ligero (787 MB en safetensors float32 o 393,3 MB en GGUF float16) sobre el modelo base, sin necesidad de distribuir los pesos completos de 30B. No se han publicado idiomas, licencia propia, pipeline ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre un transformer de 52 capas numeradas 0-51; arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible (el autor advierte que el recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en float32 (safetensors) y float16 (GGUF); cuantizaciones del modelo base no disponibles |
| Idiomas soportados | No disponibles (el ajuste se describe orientado a ingles sencillo) |
| Licencia | No disponible en la ficha del adaptador; el modelo base y el ajuste fuente se declaran Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF (F16) |
| Rango LoRA | 64 por tensor editado, con lora_alpha = 64 (escalado 1) |
| Modulos editados | 260 proyecciones de atencion/MLP en capas 0-51 |
| Modelo base | mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer (relacion: adapter) |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino un adaptador LoRA de rango 64 por tensor editado con escalado 1 (lora_alpha = 64). Se obtuvo mediante la descomposicion SVD de rango 64 del delta de pesos en BF16 del ajuste fino frente al checkpoint base de Meta Muse-Glimmer-1.5-30B, reteniendo el 98,2 % de la varianza del delta. Las ediciones se aplican a 260 proyecciones: self_attn.q_proj, k_proj, v_proj y o_proj, y mlp.gate_proj, up_proj y down_proj, repartidas en las capas 0 a 51. Otros 104 modulos eran identicos byte a byte al base y se omite explicitamente cualquier cambio en ellos.

El modelo fuente, mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer, parte de la version sin censura de OpenUncensored y se entreno con ejemplos de escritura y edicion generados por Hemmingway-1. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo base (atencion, decodificacion especulativa, etc.). La arquitectura interna de Muse-Glimmer-1.5-30B tampoco se detalla en la informacion proporcionada.

## Capacidades

- Redaccion de correos electronicos y publicaciones de LinkedIn en ingles sencillo, con salida directa a borrador.
- Edicion de texto con estilo "humano" segun el proposito declarado del ajuste fino.
- Herencia del comportamiento sin censura de la version de OpenUncensored, incorporado en el delta del adaptador.
- Uso como adaptador PEFT con transformers o como LoRA GGUF cargado con --lora en llama.cpp sobre el base.
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling, modo de pensamiento, vision ni audio en la informacion disponible.
- Soporte multilingue: no disponible (el autor describe el caso de uso en ingles).
- No probado con imagenes, con vLLM ni con --adapter de Basalt.

## Casos de uso

- Borradores de correo profesional: el adaptador aplica el estilo del ajuste fino sobre el base para producir un primer borrador en ingles sencillo, reduciendo el tiempo de edicion manual en comunicaciones internas y externas.
- Creacion de publicaciones de LinkedIn: genera texto breve con tono natural a partir de una idea o lista de puntos, como alternativa local a servicios de redaccion en la nube.
- Edicion de textos existentes: el adaptador esta entrenado con ejemplos de escritura y edicion, por lo que puede usarse para reescribir parrafos propios hacia un registro mas directo y menos corporativo.
- Procesamiento local de comunicaciones sensibles: al ejecutarse con llama.cpp sobre el GGUF del base, puede desplegarse en equipos propios cuando el contenido de correos no debe salir de la organizacion.
- Prototipado rapido de estilos de escritura: al ser un adaptador de 787 MB, permite probar y cambiar el estilo sin almacenar o redistribuir copias completas del modelo de 30B.
- Generacion de plantillas de respuesta en soporte: combinado con el modelo base puede prellenar respuestas a consultas recurrentes, siempre con revision humana por el riesgo de alucinacion.
- Evaluacion comparativa de ajustes finos: el adaptador sirve para comparar el delta de un fine-tune concreto frente al base dentro de pipelines de investigacion con PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 787 MB en float32 (safetensors) o 393,3 MB en GGUF float16; no sustituye al modelo base, que debe cargarse por separado.
- VRAM total de inferencia: no disponible, porque depende del modelo base Muse-Glimmer-1.5-30B (30B nominales segun su nombre) y de la cuantizacion elegida para este; el autor advierte expresamente de no inferir tamano ni VRAM a partir del recuento de parametros del repo.
- GPU recomendadas: no disponibles para el base; con un modelo de 30B en precision completa o BF16 se requeririan aceleradores de gran memoria (clase A100/H100) o cuantizacion agresiva en GPUs de consumo, pero esto no esta confirmado en la informacion proporcionada.
- Opciones de despliegue documentadas: PEFT con transformers (adapter_config.json y adapter_model.safetensors) y llama.cpp con --lora sobre un GGUF del base (por ejemplo, el GGUF de bartowski/Muse-Glimmer-1.5-30B-GGUF).
- No probado con vLLM ni con --adapter de Basalt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Writer-LoRA | LoRA rango 64 (PEFT/GGUF) | No disponible (adaptador de 787 MB en fp32 / 393,3 MB en f16) | No disponible | No disponible (base y fuente Apache 2.0) | Reproduce el ajuste fino mmprotest sobre Muse-Glimmer-1.5-30B; captura el 98,2 % de la varianza del delta |
| mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer | Modelo ajustado completo | No disponible | No disponible | Apache 2.0 | Fuente del adaptador; misma tarea de redaccion |
| meta-models/Muse-Glimmer-1.5-30B | Modelo base | 30B segun denominacion | No disponible | Apache 2.0 (segun la model card del adaptador) | Base sobre el que se aplica el LoRA |
| OpenUncensored (release de Muse-Glimmer-1.5-30B) | Modelo sin censura | No disponible | No disponible | No disponible | Punto de partida del ajuste fino Humanlike Writer |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El recuento de parametros del repo no esta verificado; no debe usarse para estimar el tamano de los pesos ni la VRAM necesaria.
- La edicion sin censura esta incluida en el delta, lo que implica un riesgo mayor de generar contenido inapropiado o no filtrado en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados.
- La licencia del adaptador no figura en la informacion disponible; el autor atribuye Apache 2.0 al base y al ajuste fuente, pero conviene verificar los terminos antes de uso comercial.
- No se documentan idiomas soportados; el caso de uso descrito es en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Longitud de contexto desconocida, lo que impide planificar tareas de documentos largos.
- No probado con imagenes, vLLM ni el --adapter de Basalt; estos flujos de despliegue no estan validados.
- Al ser un adaptador, requiere cargar el modelo base completo, de modo que su huella en memoria es la del base mas el adaptador.
- Los modulos no editados son identicos al base; cambios de comportamiento fuera de las 260 proyecciones editadas no existen.
- Repo con 0 descargas y 0 likes: no cuenta con validacion de la comunidad.

## Enlaces

- Adaptador: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Writer-LoRA
- Pesos PEFT (float32): https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Writer-LoRA/resolve/main/adapter_model.safetensors?download=true
- Configuracion del adaptador: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Writer-LoRA/resolve/main/adapter_config.json?download=true
- Adaptador GGUF F16: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Humanlike-Writer-LoRA/resolve/main/Muse-Glimmer-1.5-30B-Humanlike-Writer-LoRA-F16.gguf?download=true
- Modelo fuente del adaptador: https://huggingface.co/mmprotest/Muse-Glimmer-1.5-30B-Humanlike-Writer
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF del modelo base: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
