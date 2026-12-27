# oscardeng/taylor-lfm3-1.7b-v10-18000-dflash2-d3full-4bit-g64

## Resumen
`oscardeng/taylor-lfm3-1.7b-v10-18000-dflash2-d3full-4bit-g64` es un checkpoint drafter de decodificacion especulativa del tipo DFlash2, asociado al modelo objetivo `oscardeng/taylor-lfm3-1.7b-v10-18000-4bit-g64` (un planner basado en LFM3 de 1.7B). Lo publica el usuario `oscardeng` en Hugging Face y se distribuye como un unico fichero `model.safetensors` en cuantizacion `q4`.

No es un modelo de lenguaje autonomo: según la model card, el drafter no genera nada por si solo y solo se carga junto a su modelo objetivo mediante un fork de `mlx-swift-lm` para acelerar las generaciones del planner. Su interes es practico (aceleracion de inferencia por decodificacion especulativa en el stack MLX de Apple), no como modelo generalista.

El repositorio ocupa 0.2 GB y fue creado el 26 de diciembre de 2026. No incluye pipeline, licencia ni idiomas declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash2 (esquema `dflash2_lfm3`); no es un LM autonomo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q4` (segun `config.json`, campo `quantization`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 223 515 520 bytes) |

## Arquitectura y entrenamiento
Se trata de un drafter para decodificacion especulativa DFlash2 vinculado a un modelo objetivo concreto: `oscardeng/taylor-lfm3-1.7b-v10-18000-4bit-g64` en la revision `cb73ce3660d81d974e2d1ccd79c0e00c65caa409`. El checkpoint proviene de un original nativo DFlash2 con sha256 `6ab4baf335b3d58dc6c7bdaecefcd434b2020cf510d58e926d37042558ae89ba` y ha sido cuantizado a `q4` (sha256 de `model.safetensors`: `679ebb22accc0e3df23041b117bc20d00c3e79506cd00a95eedea3a8696c0dc7`).

La model card no detalla la arquitectura interna del drafter, el numero de parametros ni el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO u otros ajustes). Tampoco se describe la innovacion tecnica concreta de DFlash2 mas alla de su uso como componente de decodificacion especulativa.

## Capacidades
- Acelerar la generacion del planner al que esta vinculado mediante decodificacion especulativa (propuesta de tokens que el modelo objetivo verifica).
- Carga integrada en el fork de `mlx-swift-lm` que lo empareja con su target.
- Uso restringido a las generaciones del planner; no es un generador de texto independiente.
- No dispone de soporte documentado de tool calling, agentes, multilingue, vision ni audio.
- No hay modo `thinking` ni capacidades especiales declaradas.

## Casos de uso
- Aceleracion de inferencia en aplicaciones Apple Silicon: integrar el drafter con su target en el fork de `mlx-swift-lm` para reducir la latencia por token del planner mediante decodificacion especulativa.
- Despliegue de un planner local en macOS/iOS: usar el par drafter + target cuantizado en `q4` para mantener el modelo dentro de memoria unificada en dispositivos consumer.
- Prototipado de pipelines de agentes con planificacion: emplear el planner acelerado como etapa de planificacion dentro de un flujo mayor gestionado por la aplicacion anfitriona.
- Evaluacion de estrategias de cuantizacion en decodificacion especulativa: comparar el par `q4` frente a otras variantes del mismo planner para medir tasa de aceptacion.
- Reproduccion de experimentos: verificar el checkpoint mediante el sha256 documentado en un entorno MLX controlado.
- Base para fine-tuning o reentrenamiento del drafter: partir del checkpoint DFlash2 nativo para adaptarlo a otros objetivos o tareas de planificacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: no disponible. El repo ocupa 0.2 GB, pero su consumo real depende del modelo objetivo (planner de 1.7B en `q4`) y del runtime MLX.
- GPU recomendadas: no disponible. Por su naturaleza MLX, se orienta a chips Apple Silicon con memoria unificada.
- Compatibilidad con GPU consumer: no confirmada.
- Opciones de despliegue: fork de `mlx-swift-lm` (unico entorno documentado en la model card); no se indica soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables en la misma categoria (drafters DFlash2 para LFM3/MLX).

## Limitaciones y advertencias
- El modelo no es un LM autonomo: sin su target vinculado no produce salida util.
- Solo funciona con el objetivo especifico indicado (`oscardeng/taylor-lfm3-1.7b-v10-18000-4bit-g64` @ `cb73ce36...`); no es portable a otros modelos sin reentrenamiento.
- Depende del fork de `mlx-swift-lm`; fuera de ese runtime no hay soporte documentado.
- Licencia no disponible: no puede asumirse uso comercial.
- Idiomas, sesgos y riesgo de alucinacion no estan documentados en la informacion disponible.
- Ausencia de benchmarks impide validar la ganancia real de aceleracion o la tasa de aceptacion.

## Enlaces
- Hugging Face: https://huggingface.co/oscardeng/taylor-lfm3-1.7b-v10-18000-dflash2-d3full-4bit-g64
- Modelo objetivo: https://huggingface.co/oscardeng/taylor-lfm3-1.7b-v10-18000-4bit-g64 (revision `cb73ce3660d81d974e2d1ccd79c0e00c65caa409`)
- Runtime mencionado: fork de `mlx-swift-lm` (sin URL en la informacion disponible)
