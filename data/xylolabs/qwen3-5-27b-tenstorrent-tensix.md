# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix

## Resumen

Qwen3.5-27B-Tenstorrent-Tensix es una cuantización del modelo Qwen/Qwen3.5-27B publicada por Xylolabs, orientada específicamente a las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo mantiene la modalidad image-text-to-text del original y se distribuye en un único directorio (`bfp4-packed/`) con los pesos almacenados como tiles Tensix en formato bfloat4_b (block-floating-point de 4 bits) para las capas DeltaNet, atención y MLP, mientras que el resto permanece en bf16 o float32.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27.000 millones de parámetros sobre aceleradores Tenstorrent con un peso empaquetado de 20,6 GB, lo que reduce de forma notable los requisitos de memoria frente al checkpoint original en bf16. La cuantización reporta una divergencia media KL de 0,0254 respecto al modelo en BF16, un dato que sirve para estimar la pérdida de calidad introducida.

Se trata de un proyecto comunitario independiente, sin afiliación con Tenstorrent Inc., publicado bajo licencia Apache 2.0 heredada del modelo base. El repositorio incluye instrucciones de ejecución mediante `tensix-runner` y un procedimiento de desempaquetado a bf16 para su uso en Transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (según la model card: "DeltaNet, attention and MLP") |
| Parámetros totales | 27B (heredados del modelo base Qwen/Qwen3.5-27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (block-floating-point 4 bits) en DeltaNet, atención y MLP; bf16/float32 en el resto |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (TT-NN): `tensix_pack.json`, `quant4.json`; desempaquetable a bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B emplea una arquitectura híbrida que combina capas DeltaNet con capas de atención y bloques MLP. La cuantización de Xylolabs aplica bfloat4_b (block-floating-point de 4 bits) únicamente a las capas DeltaNet, atención y MLP, dejando el resto de los tensores en bf16 o float32 para preservar precisión en los componentes más sensibles.

Los pesos se almacenan como bytes de tiles Tensix compatibles con TT-NN, lo que permite cargarlos directamente en las NPU Tensix (Wormhole y Blackhole) mediante `tensix-runner`. El empaquetado ocupa 20,616 GB y la divergencia media KL frente al checkpoint BF16 es de 0,0254. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Procesamiento de imágenes junto con texto de entrada.
- Capacidades multilingües limitadas a inglés (en) y coreano (ko) según los metadatos.
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner`.
- Desempaquetado a bf16 para su uso en Transformers con `tensix_bfp.packed`.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: el modelo se carga directamente en NPU Wormhole o Blackhole mediante `tensix-runner`, aprovechando el empaquetado en tiles Tensix para evitar conversiones en tiempo de ejecución.
- Evaluación de cuantización bfloat4_b: sirve como referencia para medir el impacto de la cuantización de 4 bits en capas DeltaNet, atención y MLP, usando la divergencia KL de 0,0254 frente a BF16 como métrica de partida.
- Despliegue en entornos con memoria limitada: el peso empaquetado de 20,6 GB permite alojar un modelo de 27B en aceleradores con presupuesto de memoria reducido frente al checkpoint bf16 original.
- Investigación en arquitecturas híbridas DeltaNet: al conservar la estructura del modelo base, permite estudiar el comportamiento de las capas DeltaNet en tareas image-text-to-text.
- Prototipado de pipelines multimodal en inglés y coreano: adecuado para pruebas de concepto de entrada de imagen y texto en esos dos idiomas.
- Integración en flujos de Transformers tras desempaquetado: el comando `tensix_bfp.packed unpack` genera un checkpoint bf16 utilizable con la librería estándar para validación o fine-tuning posterior.

## Benchmarks y rendimiento

La model card reporta únicamente la divergencia media KL frente al modelo en BF16:

| Métrica | Valor |
|---|---|
| Mean KL to BF16 (Xylolabs BFP4) | 0,0254 |
| Tamaño empaquetado | 20,616 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica además que ningún directorio del repositorio tiene todavía un resultado destacado en Blackhole (TT-QuietBox 2) y remite a `BENCHMARKS.md` para el detalle completo.

## Requisitos de hardware

- VRAM/memoria estimada: 20,616 GB para el directorio `bfp4-packed/` empaquetado; el checkpoint desempaquetado a bf16 ocupará previsiblemente más (no se especifica cifra exacta).
- GPU/NPU recomendadas: NPU Tenstorrent Tensix, concretamente Wormhole y Blackhole (TT-QuietBox 2 mencionado en la model card).
- Compatibilidad con GPU de consumo: no disponible; el formato de pesos está pensado para Tensix y requiere desempaquetado a bf16 para su uso en Transformers.
- Opciones de despliegue: `tensix-runner` (versión e4361257 o posterior) para ejecución nativa en Tensix; `tensix_bfp.packed` de `tensix-bfp-gptq` para desempaquetar a bf16 y cargar en Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix | 27B | no disponible | bfloat4_b (Tensix) | Apache 2.0 | Hugging Face, 111 descargas |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | bf16 original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-27B | 27B | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa se limita al modelo base, ya que no se han identificado en la información proporcionada otras alternativas cuantizadas para Tensix ni modelos de la misma categoría con datos verificables.

## Limitaciones y advertencias

- La cuantización bfloat4_b introduce una divergencia media KL de 0,0254 frente a BF16; puede degradar tareas sensibles a precisión numérica.
- El formato de pesos está ligado a Tensix (TT-NN) y requiere `tensix-runner` e4361257 o posterior; no es cargable directamente en GPU convencionales sin desempaquetado.
- No hay resultados de benchmarks publicados en la información disponible, por lo que el rendimiento en tareas concretas no está verificado.
- En Blackhole (TT-QuietBox 2) no existe todavía un resultado destacado según la propia model card.
- Idiomas soportados limitados a inglés y coreano; el rendimiento en castellano no está documentado.
- Proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` por los cambios introducidos respecto al modelo base.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
