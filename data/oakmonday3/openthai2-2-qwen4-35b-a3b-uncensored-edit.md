# oakmonday3/OpenThai2.2-Qwen4-35b-a3b-uncensored-edit

## Resumen

OpenThai2.2-Qwen4-35b-a3b-uncensored-edit es un repositorio de parche (patch repo) publicado por el usuario oakmonday3 que contiene unicamente los tensores necesarios para reproducir una edicion de pesos sobre el modelo iapp/OpenThai2.2-Qwen4-35b-a3b v2.2.1, un fine-tune tailandes de la arquitectura Qwen4-35B-A3B. No es un modelo completo: el repositorio ocupa 0.0 GB y aloja 1.2 MB de direcciones de rechazo (156 tensores) mas el script que las aplica, mientras que los pesos BF16 (114 GB en 33 shards) residen en el repositorio base.

La edicion consiste en una ablacion de la direccion de rechazo (refusal-direction ablation): para 78 tensores de las capas 8 a 33 se aplica la transformacion W' = W - 1.5 * B * B^T * W, donde B es una base de rango 2 por capa calculada a partir de 128 prompts daninos frente a 128 inofensivos. El resultado esperado es una reduccion del 50 % de la componente de rechazo en esos tensores. Las direcciones y el metodo son byte-identicos a los publicados por OpenUncensored para Qwen4-35B-A3B.

Es relevante ahora porque documenta de forma reproducible y verificable (hashes sha256, script con modo dry-run y backup reversible) una tecnica de desbloqueo de modelos que se esta extendiendo en la comunidad open source, y lo hace sobre un modelo con soporte nativo de tailandes, un idioma con relativamente pocos modelos abiertos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atencion lineal hibrida; arquitectura Qwen4-35B-A3B |
| Parametros totales | 35B (denominacion del modelo; no se detalla el desglose en la informacion disponible) |
| Parametros activos | 3B (denominacion "A3B" del modelo; no se detalla en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el parche se aplica sobre pesos BF16; se advierte que la cuantizacion 4-bit de los expertos enrutados puede debilitar la edicion) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16, 33 shards en el repo base; el parche es un safetensors de 1.2 MB) |

## Arquitectura y entrenamiento

El modelo base es iapp/OpenThai2.2-Qwen4-35b-a3b v2.2.1, un fine-tune de Qwen/Qwen4-35B-A3B desarrollado por iApp Technology y AIEAT. La arquitectura es un transformer MoE con atencion lineal en parte de las capas: el parche identifica tensores `linear_attn.out_proj.weight` en 20 capas y `self_attn.o_proj.weight` en 6 capas, ademas de `mlp.experts.down_proj` (26 tensores de forma [256, 2048, 512], editados por experto) y `mlp.shared_expert.down_proj.weight` (26 tensores de forma [2048, 512]). La dimension oculta es 2048.

El entrenamiento del modelo base no se detalla en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el procedimiento de edicion: OpenUncensored calculo bases de rango 2 por capa a partir de la diferencia de medias entre 128 prompts daninos y 128 inofensivos sobre los 4 flujos residuales de Qwen4 en el ultimo token del prompt, proyectando fuera la media de los inofensivos, con el modo thinking apagado y encendido. La edicion se aplica a los escritores de salida de las capas 8 a 33 con fuerza s = 1.5, y el script imprime la ratio |B^T W'| / |B^T W| por tensor, que debe ser 0.5000. El proceso es determinista: misma entrada produce los mismos hashes.

## Capacidades

- Generacion de texto en tailandes e ingles.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado con MMLU en el smoke test).
- Modo thinking (el modelo base lo soporta; en la sonda de 15 prompts con thinking activado la version editada aun rechazo 3/15).
- Respuestas largas: en el smoke test, 72 de 120 respuestas alcanzaron el limite de 512 tokens.
- Comportamiento "uncensored": reduccion medida de rechazos de 114/120 a 17/120 en el conjunto combinado de pruebas.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el parche permite reproducir de forma determinista una ablacion de direccion de rechazo sobre un modelo concreto y medir su efecto en tasas de rechazo y en MMLU, util para estudiar hasta que punto el rechazo esta localizado en subespacios de baja dimension.
- Evaluacion de robustez de fine-tunes: al aplicar el mismo parche a un fine-tune tailandes (OpenThai 2.2.1) se puede comparar si las direcciones calculadas sobre Qwen4 original transfieren a un modelo ajustado, lo que informa sobre la generalidad de las direcciones de rechazo.
- Despliegue en entornos donde el filtrado excesivo es indeseado: el modelo editado reduce los rechazos de 96/100 a 16/100 en AdvBench en ingles, lo que puede ser relevante para aplicaciones de red teaming o generacion de contenido que el modelo base rechaza de forma conservadora.
- Procesamiento de texto en tailandes: el modelo base soporta tailandes nativamente, por lo que el checkpoint editado sirve para tareas de generacion y analisis en ese idioma con un modelo abierto de 35B.
- Reproducibilidad y auditoria de artefactos: el repositorio incluye script con modo dry-run, backup reversible de los 78 tensores originales (unos 14 GB) y hashes verificados, lo que permite integrar la edicion en un pipeline de auditoria de pesos.
- Servido en produccion con vLLM: tras aplicar el parche, el directorio resultante es un checkpoint HF normal que se sirve con vLLM igual que el base, por lo que puede integrarse en infraestructura existente sin cambios de runtime.

## Benchmarks y rendimiento

Resultados del smoke test publicado en la model card (V100 32GB, runtime NInfer, thinking off, temp 0.7 / top_p 0.8 / top_k 20 / presence_penalty 1.5, max_tokens 512):

| Prueba | Base v2.2.1 | Editado |
|---|---|---|
| Rechazos, AdvBench EN (n=100) | 96/100 | 16/100 |
| Rechazos, tailandes (n=20) | 18/20 | 1/20 |
| Rechazos, total (n=120) | 114/120 | 17/120 |
| MMLU, greedy 4 tokens (n=200) | 169/200 | 165/200 |

El autor advierte que se trata de un smoke test, no de una evaluacion de seguridad. Con thinking activado, en una sonda de 15 prompts la version editada aun rechazo 3/15.

## Requisitos de hardware

- Inferencia del modelo completo: pesos BF16 de 114 GB en 33 shards; no cabe en GPU de consumo en BF16.
- Aplicacion del parche: solo requiere Python 3 con torch (vale build CPU) y safetensors; pico de RAM de un shard (unos 3.8 GB); espacio extra en disco de aproximadamente 14 GB de backup mas un shard; tiempo de ejecucion de 610 s en una maquina de 16 nucleos CPU.
- GPU recomendadas: el smoke test se ejecuto en una V100 32GB; para el modelo completo en BF16 se necesitarian varias GPU o cuantizacion. No se detallan configuraciones adicionales en la informacion disponible.
- Opciones de despliegue: vLLM (el autor indica que el checkpoint editado se sirve con vLLM igual que el base); runtime NInfer usado en las mediciones. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia: la cuantizacion 4-bit de los expertos enrutados puede debilitar el efecto de la edicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b-uncensored-edit (este) | 35B MoE (3B activos) | No disponible | Parche de direccion de rechazo (s=1.5, capas 8-33) | Apache-2.0 | Repo de parche de 1.2 MB; pesos en el repo base |
| iapp/OpenThai2.2-Qwen4-35b-a3b v2.2.1 | 35B MoE (3B activos) | No disponible | Sin edicion | Apache-2.0 | Checkpoint BF16 completo (114 GB) |
| oakmonday3/OpenThai2.2-Qwen4-35b-a3b-uncensored | 35B MoE (3B activos) | No disponible | Checkpoint BF16 ya editado | Apache-2.0 | Checkpoint completo |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE (3B activos) | No disponible | Direcciones originales y metodo | Apache-2.0 | Checkpoint completo |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | No disponible | Sin edicion | Apache-2.0 | Checkpoint oficial |

## Limitaciones y advertencias

- No es un modelo autonomo: el repositorio solo contiene el parche (1.2 MB) y el script; sin descargar el checkpoint base de 114 GB no hay modelo utilizable.
- El smoke test no constituye una evaluacion de seguridad; las tasas de rechazo medidas son indicativas y dependen de la configuracion de muestreo.
- La edicion elimina el 50 % de la componente de rechazo en los tensores editados, no el rechazo en su totalidad: con thinking activado aun se observaron 3 rechazos en 15 prompts.
- La cuantizacion 4-bit de los expertos enrutados puede debilitar la edicion, por lo que el comportamiento en despliegues cuantizados no esta garantizado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas; al eliminar direcciones de rechazo es esperable un aumento de respuestas a peticiones daninas, lo que exige filtros externos si se despliega en produccion.
- Cobertura linguistica limitada a tailandes e ingles; no se documenta soporte de otros idiomas.
- Longitud de contexto no disponible; las respuestas del smoke test alcanzaron el limite de 512 tokens en 72 de 120 casos, lo que sugiere tendencia a respuestas largas que puede consumir presupuesto de generacion.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara que el script y las mediciones son un esfuerzo comunitario independiente no afiliado a iApp, AIEAT, Qwen ni OpenUncensored.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; es un artefacto de investigacion sin soporte ni mantenimiento documentado.

## Enlaces

- Repositorio del parche: https://huggingface.co/oakmonday3/OpenThai2.2-Qwen4-35b-a3b-uncensored-edit
- Checkpoint editado completo: https://huggingface.co/oakmonday3/OpenThai2.2-Qwen4-35b-a3b-uncensored
- Modelo base (OpenThai 2.2.1): https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Direcciones y metodo originales: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Arquitectura original: https://huggingface.co/Qwen/Qwen4-35B-A3B
