# QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v3-LoRA

## Resumen

QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v3-LoRA es un adaptador LoRA de tipo PEFT, de aproximadamente 31 MB, entrenado sobre el modelo base nokeepai/Qwen4-35B-A3B-Unbound. Su proposito es refinar el estilo de salida en conversaciones de grupo en chino (el texto que se envia mediante la funcion `sendMessage`), sin modificar el resto de la red. El adaptador actua exclusivamente sobre el modulo `lm_head` (la cabeza de salida), lo que permite conservar de forma bit a bit identica las 40 capas Transformer/MoE del modelo base, asi como sus pesos PLE y de vision.

La relevancia de este adaptador radica en su enfoque quirurgico: al congelar el tronco del modelo, se preservan las sondas de activacion internas (`qwen4-state-v2`, capas 20-38) y las intervenciones (`dual-v1`, capas 18-31) sin deriva alguna, algo critico para pipelines que dependen de la interpretabilidad del modelo. Ademas, el adaptador bloquea de forma estricta las filas `lora_B` correspondientes a 192.915 de los 248.320 tokens del vocabulario (tokens no chinos, de control especial, XML/JSON y de codigo), evitando fugas de formato en llamadas a herramientas. El modelo base pertenece a la familia Qwen4 en variante MoE de 35B parametros totales y 3B activos, segun la nomenclatura del identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE Qwen4-35B-A3B; modulo objetivo unico `lm_head` |
| Parametros totales | Adaptador de ~31 MB (rango `r=64`, `alpha=64`); el modelo base no se distribuye en este repositorio |
| Parametros activos | No disponible (corresponde al modelo base, no al adaptador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admitiria cuantizaciones GGUF segun su propia card) |
| Idiomas soportados | Chino (estilo de chat de grupo); el resto de idiomas no se detalla |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA); compatible con `output.weight` en GGUF del modelo base |
| Modelo base | nokeepai/Qwen4-35B-A3B-Unbound |
| Libreria | peft |
| Tamano del repositorio | 0,0 GB (aproximadamente 31 MB segun la model card) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT de rango 64 y alpha 64 aplicado unicamente al modulo `lm_head`. El tronco completo del modelo base (40 capas Transformer/MoE, `blk.0` a `blk.39`), los pesos PLE y los pesos de vision permanecen 100% bit a bit identicos, lo que garantiza que las sondas de activacion internas y las intervenciones definidas sobre capas concretas no sufran deriva. Se protege ademas un bloqueo de vocabulario: 192.915 de los 248.320 tokens (no chinos, de control especial, XML/JSON y codigo) tienen sus filas `lora_B` congeladas a cero, lo que impide que el adaptador altere el formato de llamadas a herramientas o introduzca etiquetas no deseadas.

El entrenamiento de la version v3 combina DPO on-policy con exactitud de caracteristicas, estabilizacion NLL sobre las respuestas elegidas (RPO) y una perdida de anclaje ortogonal sobre estados ocultos de llamadas a herramientas en precision FP32 (`head_mixed_` de Strata). La tasa de victoria en validacion de preferencias paso del 38,38% al 84,85% con un margen de +1,3592. El adaptador es compatible directamente con `strata_merge_lora.py`, con un parametro `--scale` ajustable entre 0,7 y 1,0 para controlar la intensidad del estilo. En cuanto al anclaje de llamadas a herramientas, se reporta `anc_top1_keep = 97,41%`, validez de llamadas `sendMessage` del 98,2%, regresion `bash`/`computer` de 2/2 y cero fugas XML (0/57).

## Capacidades

- Generacion de texto en estilo de chat de grupo en chino, con enfasis en el texto emitido mediante `sendMessage`.
- Conservacion intacta de las capacidades del modelo base en razonamiento, codigo y matematicas, al no alterarse el tronco.
- Soporte de tool calling y function calling, con anclaje ortogonal para evitar regresiones en el formato de llamadas.
- Compatibilidad con agentes y razonamiento multi-paso heredada del modelo base.
- Capacidades de vision heredadas del modelo base (pesos de vision no modificados).
- Control de intensidad de estilo mediante el parametro `--scale` (0,7 a 1,0) al fusionar el LoRA.
- Preservacion de sondas de interpretabilidad internas (`qwen4-state-v2`, capas 20-38) e intervenciones (`dual-v1`, capas 18-31).

## Casos de uso

- Bots de chat de grupo en chino: el adaptador ajusta el registro y el estilo de los mensajes enviados via `sendMessage` sin tocar el tronco, por lo que se puede integrar en un asistente conversacional multi-usuario existente sin reentrenar el modelo completo.
- Agentes con llamadas a herramientas en produccion: al bloquear las filas `lora_B` de tokens de control, XML/JSON y codigo, se evita que el ajuste de estilo degrade el formato de tool calling, algo critico en pipelines automatizados.
- Investigacion en interpretabilidad: al mantener bit a bit identicas las 40 capas del tronco, las sondas `qwen4-state-v2` y las intervenciones `dual-v1` siguen siendo validas sin recalibracion tras aplicar el adaptador.
- Personalizacion ligera de estilo conversacional: el adaptador de ~31 MB permite desplegar variantes de estilo (por ejemplo, distintos registros de chat) sobre el mismo modelo base sin duplicar pesos, ajustando `--scale` entre 0,7 y 1,0.
- Sistemas con restricciones de memoria: al ser un LoRA de 31 MB sobre un modelo base MoE de 35B/3B activos, se puede aplicar y fusionar en entornos donde no cabe un fine-tuning completo.
- Evaluacion de preferencias y alineamiento: el pipeline DPO + RPO documentado (victoria de preferencias del 38,38% al 84,85%) sirve como referencia reproducible para experimentos de alineamiento sobre la cabeza de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Tasa de victoria en validacion de preferencias (antes -> despues) | 38,38% -> 84,85% |
| Margen de preferencia | +1,3592 |
| `anc_top1_keep` (anclaje de llamadas a herramientas) | 97,41% |
| Validez de llamadas `sendMessage` | 98,2% |
| Regresion `bash`/`computer` | 2/2 |
| Fugas XML | 0/57 |
| Tokens con `lora_B` congelado a cero | 192.915 / 248.320 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en si (depende del modelo base Qwen4-35B-A3B, que no se distribuye en este repositorio).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT y se fusiona con `strata_merge_lora.py` (parametro `--scale` entre 0,7 y 1,0); el modelo base resultante podria servirse con vLLM, llama.cpp, Ollama o TGI segun su propia card, aunque no se detalla en esta informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de estilo sobre modelos Qwen4) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base nokeepai/Qwen4-35B-A3B-Unbound antes de desplegar.
- El adaptador esta especializado en estilo de chat de grupo en chino; su efecto sobre otros idiomas o registros no esta documentado.
- Al congelar el tronco, el adaptador no mejora capacidades de razonamiento, codigo o matematicas del modelo base; solo ajusta la distribucion de salida en `lm_head`.
- Riesgo de alucinacion heredado del modelo base, no mitigado por el adaptador.
- El bloqueo de filas `lora_B` para 192.915 tokens reduce el riesgo de fugas de formato, pero no lo elimina por completo en todos los escenarios posibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente del adaptador.
- La informacion sobre cuantizaciones, contexto y requisitos de hardware no esta disponible en la model card y debe consultarse en la del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v3-LoRA
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
