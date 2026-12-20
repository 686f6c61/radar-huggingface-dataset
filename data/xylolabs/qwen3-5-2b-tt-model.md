# Xylolabs/Qwen3.5-2B-tt-model

## Resumen

Qwen3.5-2B-tt-model es un paquete de despliegue publicado por Xylolabs que permite servir la ruta de texto del modelo base Qwen/Qwen3.5-2B sobre un unico chip Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero, sino de un bundle de inferencia que fija una exportacion concreta del checkpoint cuantizado en formato bfp4 (Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix, commit 92476054f3fd, directorio `bfp4-packed/`) y lo expone mediante el gestor `tt-model` de Tenstorrent.

El modelo base pertenece a la familia Qwen3.5 de 2 000 millones de parametros, orientada a generacion de texto con un equilibrio entre calidad y huella de memoria. La relevancia de esta ficha radica en que documenta el camino de despliegue en hardware acelerador no-GPU (Blackhole P150 / QuietBox 2), una alternativa emergente a las GPU convencionales para inferencia de modelos pequenos en entornos de borde y laboratorio.

El bundle se distribuye bajo licencia Apache-2.0 tanto para el codigo como para los pesos, y se integra con el ecosistema TT-NN 0.83.0 y SFPI 7.96.0 sobre Linux x86-64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 2 000 millones (segun el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits), exportacion `bfp4-packed/` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | Exportacion propietaria `bfp4-packed/` para Tenstorrent; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3.5-2B ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico documentado es que se trata de un modelo de generacion de texto de 2 000 millones de parametros de la familia Qwen3.5.

El componente diferencial de este repositorio es el pipeline de cuantizacion y empaquetado: Xylolabs aplica una cuantizacion bfp4 (block floating point de 4 bits) mediante su herramienta `tensix-bfp-gptq`, y empaqueta los pesos en un formato consumible por el runtime `tensix-runner` sobre kernels `tensix-kernels`. El launcher fija el commit `92476054f3fd` del repositorio de pesos cuantizados para garantizar reproducibilidad. El servidor expone un endpoint compatible con `/v1/chat/completions` y realiza un calentamiento previo del modelo antes de marcar `/health` como listo.

## Capacidades

- Generacion de texto en la ruta de texto del modelo base Qwen3.5-2B.
- Servicio via API compatible con OpenAI (`/v1/chat/completions`) usando mensajes de texto plano.
- Verificacion rapida mediante `tt-model check --no-tools`, lo que sugiere que el bundle soporta el modo sin herramientas; el soporte de tool calling no se detalla en la informacion proporcionada.
- Razonamiento y matematicas basicas: el ejemplo de la model card consulta "What is 17 * 24?", aunque no se reportan resultados de evaluacion.
- Capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; el bundle sirve explicitamente "the text path".

## Casos de uso

- Inferencia de texto en hardware Tenstorrent Blackhole: el bundle permite levantar un servidor de chat sobre un unico chip Blackhole (P150 / QuietBox 2) con `tt-model serve`, util para laboratorios que evaluan aceleradores alternativos a GPU.
- Prototipado de asistentes conversacionales ligeros: al exponer `/v1/chat/completions`, se puede conectar un cliente compatible con OpenAI y probar flujos multi-turno con un modelo de 2 000 millones de parametros.
- Validacion de pipelines de cuantizacion bfp4: investigadores pueden comparar la calidad de la exportacion `bfp4-packed/` frente al checkpoint original en fp16/bf16 para medir la perdida por cuantizacion a 4 bits.
- Pruebas de integracion continua en entornos sin GPU: el arranque reproducible con commit fijado (`92476054f3fd`) y versiones de runtime fijas (TT-NN 0.83.0, SFPI 7.96.0) facilita tests de regresion de inferencia en CI sobre hardware Tenstorrent.
- Despliegue en borde o laboratorio con restricciones de consumo: un modelo de 2B en bfp4 reduce la huella de memoria y permite ejecutar inferencia en un chip de bajo perfil termico frente a una GPU dedicada.
- Evaluacion comparativa de runtimes: el bundle sirve como caso de prueba para medir latencia y throughput de `tensix-runner` frente a vLLM o llama.cpp en el mismo modelo base.
- Demostraciones de calculo y generacion de texto: consultas aritmeticas sencillas y generacion de texto general mediante `tt-model check` o el endpoint HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole (etiquetas `blackhole`, `p150`, `quietbox2`).
- Plataforma: Linux x86-64.
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh` del repositorio `tt-model-manager`.
- VRAM estimada: no disponible; el despliegue no usa GPU sino el chip Blackhole, y no se publica el consumo de memoria del chip en bfp4.
- GPU recomendadas: no aplica; el bundle esta orientado a Tenstorrent Blackhole. No se documenta soporte en GPU consumer (RTX 4090 u otras).
- Opciones de despliegue: `tt-model pull Xylolabs/Qwen3.5-2B-tt-model --with-weights` y `tt-model serve Xylolabs/Qwen3.5-2B-tt-model --port 20000`; servidor HTTP compatible con OpenAI en el puerto 20000.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-tt-model | 2B | no disponible | bfp4 | Apache-2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | no disponible en esta ficha | GPU / CPU generica |
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix | 2B | no disponible | bfp4-packed | no disponible | Tenstorrent |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros fabricantes.

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al tratarse de un modelo de 2B, la precision en tareas complejas sera inferior a la de modelos mayores.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-2B, no incluida en esta ficha.
- Dependencia fuerte de hardware y software especificos: requiere chip Blackhole, Linux x86-64, TT-NN 0.83.0 y SFPI 7.96.0; no es portable a GPU o CPU sin reexportar los pesos.
- El bundle fija un commit concreto (`92476054f3fd`) del repositorio de pesos; cambios aguas arriba pueden romper la reproducibilidad si no se respeta esa referencia.
- Solo se sirve la ruta de texto; no hay soporte documentado de vision, audio ni tool calling.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Pesos cuantizados (commit fijado): https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/tree/92476054f3fd68698b0b5ddd71d202adfdaf4d14/bfp4-packed
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
