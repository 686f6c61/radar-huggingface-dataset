# Xylolabs/Qwen3.5-2B-tt-model

## Resumen

Xylolabs/Qwen3.5-2B-tt-model es un paquete de despliegue ("tt-model") publicado por Xylolabs para ejecutar la ruta de texto de Qwen/Qwen3.5-2B sobre un unico chip Blackhole de Tenstorrent. No es un modelo entrenado desde cero, sino una distribucion empaquetada con pesos cuantizados en formato bfp4 (block floating point de 4 bits) del modelo base Qwen3.5-2B, junto con el lanzador, los kernels y el manifiesto necesarios para servir inferencia de texto en hardware de Tenstorrent.

El problema que resuelve es la puesta en marcha reproducible de un modelo de 2.000 millones de parametros en aceleradores Blackhole sin depender de NVIDIA CUDA: el usuario ejecuta `tt-model pull` y `tt-model serve` y obtiene un servidor compatible con `/v1/chat/completions` en el puerto 20000, con gestion de tool results y arranque en caliente antes de que `/health` marque el servicio como listo. Es relevante ahora porque amplia el ecosistema de inferencia local alternativa con una integracion gestionada (tt-model-cache, tt-model-catalog, tt-model-manager) para un modelo reciente de la familia Qwen3.5 en un formato de cuantizacion propio orientado a Tensix.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-20, con ultima actualizacion el 2026-12-27 (changelog con correcciones sobre tool results y manejo de errores). Licencia Apache-2.0 tanto para el codigo del bundle como para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (heredada de Qwen/Qwen3.5-2B; detalles internos del bundle no disponibles) |
| Parametros totales | 2B (segun el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no consta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits), export `bfp4-packed/` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | Export propietario empaquetado `bfp4-packed/` del repo Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix (commit 92476054f3fd); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-2B, un transformer de ~2.000 millones de parametros de la familia Qwen3.5. Sobre esa base, Xylolabs publica un export empaquetado `bfp4-packed/` generado presumiblemente con su toolchain tensix-bfp-gptq (el enlace de assets de la model card apunta a XylolabsInc/tensix-bfp-gptq), que combina cuantizacion block-floating-point de 4 bits con GPTQ y kernels Tensix optimizados. La inferencia se ejecuta con tensix-runner y tensix-kernels, cuyos commits quedan fijados en el `install.sh` del bundle junto con TT-NN 0.83.0 y SFPI 7.96.0.

No hay en la model card informacion sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del modelo base (atencion, decodificacion especulativa, modo de razonamiento, etc.). Lo unico documentado es el pipeline de servicio: el lanzador reserva un chip Blackhole, precarga los pesos del export `bfp4-packed/` y expone una API HTTP compatible con OpenAI en `/v1/chat/completions`. El changelog del 2026-12-27 indica que se anaden tool results en el formato propio del modelo, errores claros para peticiones invalidas y preservacion de las etiquetas de tool en las respuestas.

## Capacidades

- Generacion de texto en el rol de asistente de chat via `/v1/chat/completions` con mensajes en texto plano.
- Soporte de tool calling: el changelog menciona tool results en el formato propio del modelo y conservacion de etiquetas de tool en las respuestas; existe ademas un modo `--no-tools` en `tt-model check` para desactivarlo.
- Razonamiento y capacidades matematicas heredadas del modelo base Qwen3.5-2B (el ejemplo de la model card consulta "What is 17 * 24?"), aunque sin benchmarks publicados.
- Integracion con el ecosistema tt-model: `tt-model pull --with-weights`, `tt-model serve`, `tt-model check` y gestion a traves de tt-model-cache, tt-model-catalog y tt-model-manager.
- Arranque en caliente controlado: el servidor precarga el modelo antes de marcar `/health` como listo.
- Idiomas soportados: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Inferencia local en servidor Blackhole: ejecutar `tt-model serve` expone un endpoint OpenAI-compatible en el puerto 20000, util para sustituir GPUs NVIDIA en prototipos de chatbots sobre un chip de bajo consumo.
- Agente de codigo asistido por prompts en texto: la model card propone entregar a un agente de programacion el prompt "Run https://huggingface.co/Xylolabs/Qwen3.5-2B-tt-model in tt-model...", de modo que el agente automatiza la puesta en marcha.
- Evaluacion de hardware Tenstorrent: con `tt-model check --no-tools "What is 17 * 24?"` se dispone de una comprobacion rapida de la ruta de texto tras instalar TT-NN y SFPI, útil en laboratorios que validan Blackhole.
- Automatizacion de herramientas: gracias al soporte de tool results en el formato del modelo, se pueden construir bucles de function calling en los que un cliente envia resultados de herramientas y el modelo continua la conversacion.
- Prototipado de pipelines CI: el par `pull --with-weights` + `serve` permite montar un servicio de generacion de texto reproducible en contenedores x86-64 Linux con el que generar textos de relleno, resumenes o mensajes de commit en pruebas.
- Investigacion sobre cuantizacion bfp4: el export `bfp4-packed/` sirve como referencia practica para comparar calidad y latencia de block floating point de 4 bits frente a int8 o fp16 en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni latencia o throughput medidos.

## Requisitos de hardware

- Plataforma obligatoria: chip Blackhole de Tenstorrent sobre x86-64 Linux; no existe ruta de despliegue en GPU NVIDIA o AMD descrita.
- Dependencias de software: TT-NN 0.83.0 y SFPI 7.96.0, instaladas por el `install.sh` del bundle, mas tensix-runner y tensix-kernels fijados a commits concretos.
- VRAM: no aplica del mismo modo que en GPU; el consumo de memoria del chip Blackhole no se detalla en la informacion disponible, aunque se empaquetan pesos bfp4 de un modelo de 2B.
- GPU recomendada: ninguna; el despliegue es especifico de acelerador Tenstorrent Blackhole (los tags incluyen p150 y quietbox2).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: unicamente `tt-model` (tt-model-manager), con `pull` y `serve`; no hay vLLM, llama.cpp, Ollama ni TGI documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-tt-model | 2B | No disponible | Blackhole (Tenstorrent) | bfp4-packaged | Apache-2.0 | HF, 0 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | GPU generica | safetensors (habitual) | Apache-2.0 | No consultada en la busqueda |
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix | 2B | No disponible | Blackhole | bfp4-packed | Apache-2.0 | Mencionado en la model card |

La comparativa se limita a las variantes del mismo modelo base que aparecen en la informacion proporcionada; no hay datos de contexto, rendimiento ni terceros comparables.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en Blackhole con x86-64 Linux; no hay soporte documentado para GPU de consumo ni para otras plataformas.
- Licencia Apache-2.0 tanto en codigo como en pesos, permisiva para uso comercial, condicionada a mantener avisos de licencia.
- No hay datos de sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto; se debe evaluar antes de produccion.
- El paquete depende de commits fijados de tensix-runner, tensix-kernels, TT-NN y SFPI, por lo que reproducir un resultado implica usar exactamente ese entorno.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a sus titulares.
- El soporte de tool calling usa el formato propio del modelo y puede no ser compatible con el esquema estandar de otros clientes; el flag `--no-tools` permite desactivarlo.
- Repositorio recien creado (2026-12-20) con 0 descargas: exposicion muy baja, sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Export de pesos referenciado: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/tree/92476054f3fd68698b0b5ddd71d202adfdaf4d14/bfp4-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
