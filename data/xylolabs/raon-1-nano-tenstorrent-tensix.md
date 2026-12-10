# Xylolabs/Raon-1-nano-Tenstorrent-Tensix

## Resumen

Raon-1-nano-Tenstorrent-Tensix es una version cuantizada del modelo Raon-1-nano de KRAFTON, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal y la libreria ttnn. El modelo original es un transformer de tipo Mixture of Experts (MoE) con atencion latente multi-cabeza (MLA) y capas de atencion con delta, orientado a generacion de texto en coreano e ingles.

La relevancia de esta publicacion radica en que traslada un modelo MoE de pesos abiertos al ecosistema de hardware de Tenstorrent, un fabricante de aceleradores de IA alternativo a NVIDIA y AMD. Para ello, Xylolabs aplica una cuantizacion en bloque de coma flotante (block floating point, BFP) con formato bfloat8_b sobre determinadas partes del modelo, manteniendo el resto en bf16, con una divergencia media de KL de 0,0019 frente a la referencia en BF16.

El repositorio ocupa 7,1 GB e incluye unicamente los pesos cuantizados en el subdirectorio `bfp8/`. No se distribuye la capa de prediccion multi-token del modelo base. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion latente multi-cabeza (MLA) y delta-attention |
| Parametros totales | no disponible |
| Parametros activos | no disponible (modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en bloque) para MLP, delta-attention, gated MLA excepto `kv_b_proj`, entrada por capa y LM head; resto en bf16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (subdirectorio `bfp8/`) |

## Arquitectura y entrenamiento

El modelo base Raon-1-nano de KRAFTON es un transformer con mezcla de expertos (MoE) que incorpora atencion latente multi-cabeza (MLA), un mecanismo popularizado por DeepSeek que comprime las claves y valores en una representacion latente para reducir el coste de memoria del KV cache. Ademas, emplea capas de atencion con delta, una variante que resta una componente lineal a la atencion estandar. El modelo base incluye una capa de prediccion multi-token que no se ha incluido en esta distribucion cuantizada.

El proceso de adaptacion llevado a cabo por Xylolabs no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento en formato block floating point de 8 bits (bfloat8_b) sobre los pesos de las capas MLP, la delta-attention, la gated MLA (excepto la proyeccion `kv_b_proj`), la entrada por capa y la cabeza LM. El resto de pesos permanece en bf16. La herramienta utilizada es tensix-bfp-gptq, publicada por el mismo autor en GitHub. La calidad de la cuantizacion se mide con una divergencia media de KL de 0,0019 respecto al modelo en BF16, lo que indica una degradacion muy contenida. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en coreano e ingles.
- Razonamiento y respuesta a preguntas conversacionales (el ejemplo de la model card usa el template de chat).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Inferencia determinista con `do_sample=False` y generacion con muestreo.
- Ejecucion sobre aceleradores Tenstorrent Wormhole y Blackhole mediante tt-metal y ttnn.
- Compatibilidad con Transformers 5.22.1 o superior (requiere `trust_remote_code=True`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta pensado para ejecutarse en aceleradores Wormhole y Blackhole, lo que permite integrar generacion de texto en entornos que ya usan hardware de Tenstorrent sin depender de GPUs NVIDIA.
- Asistentes conversacionales en coreano e ingles: el template de chat y el soporte bilingue permiten construir bots de atencion al cliente o asistentes internos para mercados coreano y angloparlante.
- Prototipado de bajo coste en laboratorio: al ser una version cuantizada de 7,1 GB, reduce los requisitos de memoria frente al modelo base y facilita experimentos en estaciones de trabajo con aceleradores Tenstorrent.
- Evaluacion de pipelines de cuantizacion BFP: sirve como referencia practica para investigadores que quieran medir el impacto de bfloat8_b en modelos MoE con MLA, usando la metrica de divergencia KL publicada.
- Generacion de texto por lotes en servidores de inferencia: la reduccion de huella de memoria permite aumentar el tamano de lote en despliegues con memoria limitada.
- Investigacion sobre portabilidad de modelos abiertos: util para estudiar como se comportan arquitecturas MoE modernas en stacks de hardware alternativos y comparar su fidelidad frente a la version BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad reportado es la divergencia media de KL frente a BF16, que es de 0,0019 para el formato BFP8.

## Requisitos de hardware

- Aceleradores objetivo: Tenstorrent Wormhole y Blackhole (arquitectura Tensix).
- VRAM estimada: no disponible de forma directa; el repositorio empaquetado ocupa 7,1 GB, por lo que se requiere al menos esa cantidad de memoria en el acelerador, mas overhead de ejecucion.
- GPU consumer: no aplica como objetivo principal; el modelo esta pensado para hardware Tenstorrent, aunque los pesos son safetensors y podrian cargarse en GPUs mediante Transformers con `trust_remote_code=True`.
- Software de despliegue: tt-metal y ttnn para Tenstorrent; Transformers 5.22.1 o superior para carga en Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Tenstorrent-Tensix | no disponible (MoE) | no disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Cuantizado BFP8, KL 0,0019 vs BF16 |
| KRAFTON/Raon-1-nano | no disponible (MoE) | no disponible | Apache 2.0 | GPU generica | Modelo base en BF16, incluye capa MTP |
| Alternativas MoE abiertas de tamano nano | no disponible | no disponible | variable | GPU generica | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo cubre coreano e ingles; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion BFP8 introduce una divergencia de 0,0019 en KL frente a BF16; en tareas de alta precision puede haber degradacion adicional no medida.
- No incluye la capa de prediccion multi-token del modelo base, por lo que no se puede usar para decodificacion especulativa nativa.
- Requiere `trust_remote_code=True`, lo que ejecuta codigo de modelado del autor; conviene revisarlo antes de usarlo en produccion.
- Depende de Transformers 5.22.1 o superior; versiones anteriores pueden no cargar el modelo correctamente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios en `NOTICE` y citar el modelo base de KRAFTON.
- El soporte esta limitado al ecosistema Tenstorrent; fuera de ese hardware el rendimiento puede no ser el esperado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Raon-1-nano-Tenstorrent-Tensix/blob/main/LICENSE
