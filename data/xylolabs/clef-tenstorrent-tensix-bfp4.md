# Xylolabs/clef-Tenstorrent-Tensix-BFP4

## Resumen

Clef-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Cloudflare/clef, distribuida por Xylolabs en formato de tiles empaquetados para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un clasificador de texto orientado a la toma de decisiones (decision-model), con soporte para ingles y coreano, y esta publicado bajo licencia Apache 2.0.

La particularidad de esta distribucion es el uso de block floating point: las capas MLP se almacenan en `bfloat4_b`, las capas de atencion y DeltaNet en `bfloat8_b`, y el resto en `bf16`. El resultado es un paquete de 23,371 GB con una divergencia media de KL de 0,00939 frente al modelo en BF16 sobre 44 registros (55 preguntas, entre 152 y 16.384 tokens).

Su relevancia radica en que permite ejecutar el modelo directamente sobre hardware NPU de Tenstorrent con kernels propios (`tensix-kernels`), sin depender de CUDA, con metricas de rendimiento y consumo publicadas para una placa Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion y DeltaNet (herencia del modelo base Cloudflare/clef); cuantizacion en tiles Tensix |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible como limite oficial; los benchmarks cubren hasta 16.384 tokens |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP), `bfloat8_b` (atencion y DeltaNet), `bf16` (resto); empaquetado en tiles Tensix |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef emplea una arquitectura que combina capas de atencion con DeltaNet, un mecanismo de memoria asociativa lineal. La version distribuida por Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento (GPTQ con block floating point) y reorganiza los pesos en tiles nativos de Tensix para su ejecucion en NPUs de Tenstorrent.

La cuantizacion es selectiva por tipo de capa: las MLP se comprimen a `bfloat4_b`, las capas de atencion y DeltaNet a `bfloat8_b`, y el resto permanece en `bf16`. Segun la model card, la fidelidad frente al modelo BF16 medida como divergencia KL media es de 0,00939, y la decodificacion greedy de 32 tokens coincide con `transformers` (32/32, con PCC por capa >= 0,999994). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificacion de texto y toma de decisiones entre opciones (pipeline `text-classification`, etiqueta `decision-model`).
- Evaluacion de preguntas con contexto largo: los registros de benchmark cubren de 152 a 16.384 tokens.
- Generacion de texto autoregresiva (la model card muestra un ejemplo de pregunta-respuesta con `tensix-runner run`).
- Soporte multilingue limitado a ingles y coreano.
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `tensix-kernels`.
- Desempaquetado a BF16 para uso con `transformers` mediante `tensix-bfp-gptq`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion de solicitudes en produccion sobre hardware Tenstorrent: el modelo puede puntuar opciones de respuesta en flujos de decision (por ejemplo, enrutado de tickets o categorizacion) ejecutandose en una placa Blackhole p300c con 77,6 W de consumo sostenido y 18,86 tok/s en decodificacion.
- Evaluacion de preguntas con contexto largo: con registros de hasta 16.384 tokens, es adecuado para tareas de decision que requieren leer documentos extensos antes de elegir una opcion.
- Despliegue en entornos sin GPU NVIDIA: al ejecutarse sobre TT-NN y `tensix-runner`, permite integrar el modelo en infraestructura basada en NPUs Tenstorrent (TT-QuietBox 2) sin pila CUDA.
- Servicio de bajo consumo energetico: con 4,116 J/token medidos en Blackhole p300c, encaja en escenarios donde el coste energetico por inferencia es un criterio de seleccion.
- Prototipado e investigacion en cuantizacion: el paquete incluye scripts de desempaquetado a BF16 (`tensix-bfp-gptq`), util para estudiar el impacto de block floating point en la fidelidad del modelo.
- Atencion bilingue ingles-coreano: clasificacion y decision en aplicaciones dirigidas a ambos idiomas, dentro de los limites de idioma declarados.
- Integracion en pipelines de `transformers`: tras desempaquetar a BF16, el modelo puede cargarse con la libreria estandar para validacion o comparacion frente a la version cuantizada.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), placa p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP:

| Metrica | Valor |
|---|---|
| Chips | 1 |
| Prefill pp512 (tok/s) | 972,41 |
| Decode tg128 (tok/s) | 18,39 |
| Decode d4096 (tok/s) | 18,03 |
| Decode sostenido tg (tok/s) | 18,86 |
| Potencia (W) | 77,6 |
| Energia (J/token) | 4,116 |

Fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,00939 |
| Registros evaluados | 44 (55 preguntas, 152 a 16.384 tokens) |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC por capa | >= 0,999994 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo esta empaquetado para NPUs Tenstorrent. El tamano del repo es de 23,4 GB en `bfp4-packed/`.
- GPU recomendadas: no se documentan GPU; el destino son aceleradores Tenstorrent Tensix (Wormhole y Blackhole), probado en Blackhole p300c con limite de 180 W.
- GPU de consumo: no disponible; no hay indicacion de ejecucion en GPU consumer.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq` para uso con `transformers`.
- Latencia y throughput: prefill 972,41 tok/s (pp512), decode 18,39 tok/s (tg128) y 18,03 tok/s (d4096) en Blackhole p300c, batch 1, decodificacion trazada sin MTP.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona la existencia de "rivals" en `BENCHMARKS.md`, pero no se incluyen sus cifras en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-Tenstorrent-Tensix-BFP4 | no disponible | no disponible (evaluado hasta 16.384 tokens) | KL 0,00939 vs BF16; 18,39 tok/s decode en Blackhole | Apache 2.0 | Hugging Face |
| Cloudflare/clef (base) | no disponible | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en clasificacion y decision, no es un modelo generalista de generacion; el ejemplo de la model card es una pregunta-respuesta simple, pero el pipeline declarado es `text-classification`.
- Solo cubre ingles y coreano; no hay soporte declarado para castellano ni otros idiomas.
- La cuantizacion a `bfloat4_b` en las MLP introduce una divergencia media de KL de 0,00939 frente a BF16; en tareas sensibles a la precision puede ser necesario usar la version desempaquetada en BF16.
- El paquete requiere hardware Tenstorrent Tensix y kernels especificos (`tensix-kernels`); no es ejecutable directamente en GPU sin desempaquetar.
- El recuento de parametros del repositorio no esta verificado, por lo que no deben inferirse requisitos de memoria a partir de el.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en `NOTICE` y los scripts auxiliares se rigen por `CODE_LICENSE`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El modelo fue creado en noviembre de 2026 y actualizado en diciembre de 2026 segun los metadatos; no hay historial de versiones documentado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
