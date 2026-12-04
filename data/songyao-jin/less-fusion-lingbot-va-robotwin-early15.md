# Songyao-Jin/less-fusion-lingbot-va-robotwin-early15

## Resumen

less-fusion-lingbot-va-robotwin-early15 es un checkpoint de politica robotica vision-language-action (VLA) desarrollado por Songyao-Jin y colaboradores, resultado del ajuste fino del modelo lingbot-va-posttrain-robotwin sobre el conjunto de datos RoboTwin 2.0. Se enmarca en el trabajo *Less Fusion, Same Action: Revisiting Redundant Connectivity in Mixture-of-Transformer based Robot Policy Models*, que investiga como reducir la conectividad redundante entre los expertos de video y accion en arquitecturas mixture-of-transformers sin degradar la calidad de la accion generada.

El checkpoint implementa la configuracion de fusion temprana con N = 15 (la variante early-half del articulo): en las capas 15 a 29, los expertos de video y accion atienden unicamente a su propio bloque del chunk actual, en lugar de compartir atencion cruzada. Esta restriccion estructural permite, en la ruta de despliegue, eliminar las reservas de KV-cache de las capas a partir de la 15, reduciendo memoria y latencia.

El modelo tiene 5.088.872.670 parametros y se distribuye unicamente como pesos del transformer en bf16 (10,2 GB), reutilizando el VAE, el text encoder y el tokenizer congelados del checkpoint base. Su relevancia actual reside en que demuestra que un recorte selectivo de la fusion en modelos VLA basados en mixture-of-transformers mejora ligeramente la tasa de exito en RoboTwin 2.0 (92,55 % frente a 91,19 % del denso) y acelera la inferencia un 1,42x en una NVIDIA L40S.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-transformers (expertos de video y accion) con fusion temprana en capas 15-29; `layer_cutoff: 15` |
| Parametros totales | 5.088.872.670 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), libreria diffusers; solo se publica el subdirectorio `transformer/` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LingBot-VA, un esquema mixture-of-transformers en el que un experto de video y un experto de accion comparten atencion en las capas iniciales y se separan en las capas profundas. En esta variante concreta, la fusion se corta en la capa 15: de la 15 a la 29 cada experto atiende unicamente su propio bloque del chunk actual. El patron queda codificado en `transformer/config.json` mediante `layer_cutoff: 15`, de modo que el servidor de evaluacion lo restaura sin necesidad de flags adicionales.

El entrenamiento parte del checkpoint publicado lingbot-va-posttrain-robotwin y utiliza el dataset LeRobot de RoboTwin 2.0 publicado por LingBot-VA. Se realizaron 50.000 actualizaciones del optimizador con un batch efectivo de 64 (8 GPUs x 1 x 8 pasos de acumulacion), tasa de aprendizaje 1e-5 constante tras un calentamiento de 10 pasos, optimizador AdamW (0.9, 0.95) con weight decay 0.1 y recorte de gradiente 2.0. Se emplearon pesos maestros en fp32 con computo en bf16. El lanzador utilizado fue `scripts/less_fusion/train_robotwin.sh early`, con el patron de fusion configurado mediante `LINGBOT_FUSION=early` y `LINGBOT_FUSION_LAYERS=15`.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones en lenguaje natural (politica vision-language-action).
- Control de manipulacion en entornos simulados RoboTwin 2.0, con evaluacion sobre 50 tareas y 100 episodios por tarea.
- Ejecucion de tareas en configuracion limpia (Easy) y aleatorizada (Hard).
- Ruta de despliegue optimizada mediante `LINGBOT_STRUCTURAL_CUT=1`, que elimina las reservas de KV-cache de las capas >= 15 y detiene las pasadas de escritura de cache en ese punto.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion academica de politicas VLA: el checkpoint sirve para reproducir la fila Early-half de LingBot-VA en RoboTwin 2.0 (tabla 2 del articulo) y comparar contra la variante densa con el mismo protocolo de 50 tareas x 100 episodios.
- Despliegue en robotica de laboratorio con recursos limitados: con `LINGBOT_STRUCTURAL_CUT=1` el modelo reduce el pico de memoria de 20,63 GiB a 17,26 GiB y la latencia por chunk de 7344 ms a 5187 ms en una L40S, lo que permite servir la politica en GPUs de gama profesional sin recortar la tasa de exito.
- Investigacion sobre eficiencia de arquitecturas mixture-of-transformers: el checkpoint permite aislar el efecto del corte de fusion en la capa 15 manteniendo fijos los pesos del resto del pipeline.
- Benchmarking de manipulacion robotica: uso como referencia en comparativas de metodos VLA sobre RoboTwin 2.0 en entornos Easy y Hard.
- Prototipado de pipelines de evaluacion: la estructura de symlinks documentada (transformer propio mas vae, text_encoder y tokenizer del checkpoint base) facilita montar servidores de evaluacion reproducibles.
- Estudio de compromiso precision-latencia en produccion: la tabla de despliegue del articulo permite medir el coste real del KV-cache historico frente al recorte estructural en hardware concreto.

## Benchmarks y rendimiento

| RoboTwin 2.0 | Easy | Hard | Avg |
|---|:-:|:-:|:-:|
| Este checkpoint (fusion temprana, N = 15) | 92,76 | 92,34 | 92,55 |
| Denso (lingbot-va-posttrain-robotwin) | 91,52 | 90,86 | 91,19 |

Tasa de exito en %, 50 tareas x 100 episodios en configuracion limpia (Easy) y aleatorizada (Hard).

| Despliegue, una NVIDIA L40S, batch size 1 | KV cache historico | Latencia por chunk | Memoria pico |
|---|:-:|:-:|:-:|
| Mascara de fusion | 6,72 GiB | 7344 ms | 20,63 GiB |
| `LINGBOT_STRUCTURAL_CUT=1` | 3,36 GiB | 5187 ms (1,42x) | 17,26 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 20,63 GiB con KV cache historico y 17,26 GiB con `LINGBOT_STRUCTURAL_CUT=1` (batch size 1, medido en L40S).
- GPU recomendadas: NVIDIA L40S (hardware de referencia del articulo); por el perfil de memoria, tambien resultan adecuadas A100 40 GB, H100 y RTX 4090 24 GB en la ruta con recorte estructural, aunque no se han publicado mediciones en estas tarjetas.
- Cabe en GPU consumer de 24 GB (RTX 4090) solo con la ruta de despliegue recortada, segun el pico de 17,26 GiB medido; no hay datos publicados que lo confirmen.
- Opciones de despliegue: servidor de evaluacion del repositorio GitHub `Songyao-Jin/less-fusion-same-action` mediante `scripts/less_fusion/eval_pool_robotwin.sh`, con variables `LINGBOT_EVAL_CKPT`, `ROBOTWIN_ROOT` y `LINGBOT_STRUCTURAL_CUT`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7344 ms por chunk con KV cache historico y 5187 ms con recorte estructural en L40S, batch size 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RoboTwin 2.0 Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| less-fusion-lingbot-va-robotwin-early15 | 5.088.872.670 | no disponible | 92,55 | Apache 2.0 | Hugging Face (solo transformer) |
| lingbot-va-posttrain-robotwin (denso) | no disponible | no disponible | 91,19 | Apache 2.0 | Hugging Face (checkpoint completo) |
| Otras variantes de Less Fusion, Same Action | no disponible | no disponible | no disponible | Apache 2.0 | Coleccion en Hugging Face |

No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene el subdirectorio `transformer/`; es imprescindible enlazar `vae/`, `text_encoder/` y `tokenizer/` desde lingbot-va-posttrain-robotwin para poder ejecutar el modelo.
- Los pesos estan en bf16 y no se publican versiones cuantizadas; no hay datos sobre cuantizacion a 8 o 4 bits.
- El modelo esta entrenado y evaluado exclusivamente en RoboTwin 2.0; no se documenta su transferencia a robots reales ni a otros simuladores.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas, al tratarse de una politica robotica y no de un modelo generativo de texto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset subyacente pueden tener condiciones adicionales que deben verificarse.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion independiente de los resultados reportados.
- La fecha de creacion del repositorio (2026-12-01) y el identificador arXiv (2611.37247) deben contrastarse con la publicacion real del articulo.

## Enlaces

- Hugging Face: https://huggingface.co/Songyao-Jin/less-fusion-lingbot-va-robotwin-early15
- Modelo base: https://huggingface.co/robbyant/lingbot-va-posttrain-robotwin
- Paper: https://arxiv.org/abs/2611.37247
- Pagina del proyecto: https://songyao-jin.github.io/less-fusion-same-action/
- Repositorio GitHub: https://github.com/Songyao-Jin/less-fusion-same-action
- Coleccion de checkpoints: https://huggingface.co/collections/Songyao-Jin/less-fusion-same-action-6b0e85b186dd80488c05bb77
