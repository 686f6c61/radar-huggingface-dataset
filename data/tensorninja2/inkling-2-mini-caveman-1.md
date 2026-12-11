# tensorninja2/inkling-2-mini-caveman-1

## Resumen

`inkling-2-mini-caveman-1` es un adaptador LoRA experimental publicado por el usuario tensorninja2 sobre el modelo base thinkingmachines/Inkling-2-Mini. Su única finalidad es demostrar que el soporte de LoRA del motor de inferencia NInfer-4090 funciona correctamente: transforma el registro de las respuestas del modelo para que este conteste con un habla telegráfica de cavernícola y acento pirata. El autor lo declara explícitamente como un test sin uso real previsto.

El adaptador no es un modelo completo ni un fichero PEFT, Transformers o GGUF estándar: se distribuye como un artefacto `.ninfer` de 21.403.648 bytes que se carga por petición junto a los pesos base. Tiene rango 16, alpha 32 plegado en la matriz B, y actúa sobre las siete proyecciones de atención (query, query de posición relativa, puerta de salida, attention sink, key, value y salida de atención). Los expertos del modelo base no se adaptan.

Es relevante únicamente como referencia técnica para quienes trabajen con el ecosistema NInfer y quieran ver un ejemplo mínimo de adaptador de estilo empaquetado para `.ninfer`, incluyendo los detalles de conversión desde un directorio PEFT y el coste de rendimiento asociado. No aporta ninguna capacidad nueva al modelo base ni mejora sus resultados en tareas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 32) sobre las siete proyecciones de atención de Inkling-2-Mini; no es un modelo completo |
| Parametros totales | no disponible (adaptador de 21.403.648 bytes; los pesos base no se incluyen) |
| Parametros activos | no aplica (no es MoE; el adaptador es denso sobre atención) |
| Longitud de contexto | no disponible para el adaptador; el servidor de ejemplo arranca con `--max-context 131072` sobre el modelo base |
| Tipos de cuantizacion | no disponible (formato propietario `.ninfer`; el ejemplo usa KV `rk4v4`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (`caveman-1.lora.ninfer`); no es PEFT, Transformers ni GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32, plegado en la matriz B, aplicado sobre las siete proyecciones de atención del modelo base Inkling-2-Mini: query, query de posición relativa, puerta de salida, attention sink, key, value y salida de atención. Los expertos del modelo base no se adaptan. La conversión se realizó desde un directorio PEFT mediante `tools/convert/inkling2_mini/convert_lora.py`, que produce el artefacto `.ninfer` cargable por el motor NInfer-4090.

No se documentan datos de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. El autor indica que no se ha establecido ninguna precisión de tarea para el adaptador, solo que cambia el registro de la respuesta. El servidor NInfer expone el adaptador como modelo `inkling-2-mini-caveman-1` sobre las APIs OpenAI Chat Completions, OpenAI Responses y Anthropic Messages, y permite ejecutar en el mismo lote de decodificación peticiones al modelo base y a otros adaptadores.

## Capacidades

- Generación de texto con un registro alterado: respuestas telegráficas con acento pirata, como demostración de que el adaptador se aplica.
- Carga por petición: el adaptador se selecciona nombrando `inkling-2-mini-caveman-1` en la petición, sin recargar los pesos base.
- Compatibilidad con las APIs OpenAI Chat Completions, OpenAI Responses y Anthropic Messages a través del servidor NInfer.
- Coexistencia en el mismo lote de decodificación con el modelo base y con otros adaptadores del pool.
- Decodificación especulativa con `--spec dspark`: el drafter propone desde los pesos base y el target verifica con el adaptador.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión, audio ni modo de razonamiento propias del adaptador; el campo `reasoning_effort` aparece en el ejemplo de petición como parámetro del servidor, no como capacidad del adaptador.

## Casos de uso

- Verificación del soporte LoRA en NInfer-4090: cargar el adaptador y comprobar que una petición que lo nombra devuelve respuestas visiblemente distintas a las del modelo base, confirmando que se aplican los pesos adaptados.
- Prueba de regresión del pipeline de conversión: usar `convert_lora.py` sobre un directorio PEFT de rango 16 y alpha 32 y validar que el `.ninfer` resultante se carga y produce el cambio de estilo esperado.
- Validación del pool de adaptadores: arrancar el servidor con `--lora-dir` y `--lora-slots 2` y comprobar que el pool rechaza adaptadores convertidos para otro modelo y acepta los de Inkling 2 Mini.
- Medición del coste de LoRA: reproducir la sobrecarga documentada (aproximadamente 7 % de decodificación y 8 % de prefill en una RTX 4090 con KV `rk4v4`) y la reducción de capacidad KV automática (de 420.480 a 390.336 tokens con cuatro carriles).
- Prueba de decodificación especulativa con adaptador: ejecutar con `--spec dspark` y observar cuántos tokens de borrador se aceptan cuando el target lleva el adaptador, comparado con los pesos base.
- Demostración educativa de adaptadores de estilo: ilustrar en un taller o artículo cómo un LoRA de rango 16 sobre atención basta para cambiar el registro de un modelo sin tocar los expertos.
- Prueba de enrutamiento multi-modelo: enviar en el mismo lote peticiones al modelo base y al adaptador y verificar que cada una recibe los pesos correctos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ha establecido precisión de tarea para el adaptador. Los únicos datos de rendimiento documentados son los de sobrecarga del propio adaptador:

| Metrica | Valor |
|---|---|
| Tamano del adaptador en dispositivo | 20,4 MiB (slot de rango 16) |
| Coste en decodificacion (RTX 4090, KV `rk4v4`) | ~7 % |
| Coste en prefill (RTX 4090, KV `rk4v4`) | ~8 % |
| Capacidad KV automatica con pool (cuatro carriles) | de 420.480 a 390.336 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; el adaptador ocupa un slot de 20,4 MiB en dispositivo, pero requiere los pesos base de Inkling-2-Mini cargados.
- GPU recomendadas: RTX 4090 (el proyecto se denomina NInfer-4090 y la etiqueta del modelo es `rtx-4090`); no se documentan otras GPU.
- Cabe en GPU de consumo: sí, según el diseño del proyecto para RTX 4090; no se detallan otros modelos de consumo.
- Opciones de despliegue: exclusivamente el servidor `ninfer-serve` del proyecto NInfer-4090 (`./build-sm89/apps/ninfer-serve`), con flags `--kv-dtype rk4v4`, `--max-context`, `--lora-dir`, `--lora-slots` y `--spec dspark`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en términos absolutos; solo se documenta la sobrecarga relativa del adaptador (~7 % de decodificación y ~8 % de prefill).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-2-mini-caveman-1 | Adaptador LoRA de estilo | rango 16 sobre 7 proyecciones de atención | no disponible | Apache-2.0 | Hugging Face, formato `.ninfer` |
| qwen3.8-27b-caveman-1 | Adaptador LoRA de estilo | no disponible | no disponible | no disponible | Hugging Face, mismo autor |
| Inkling-2-Mini (base) | Modelo completo | no disponible | 131.072 en el ejemplo de servidor | Apache-2.0 | Hugging Face y artefacto NInfer |

El adaptador equivalente del mismo autor sobre Qwen 3.8 27B cumple la misma función de prueba en otro ecosistema. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- El adaptador es un test sin uso real previsto; el autor pide explícitamente no emplearlo para trabajo real.
- Solo cambia el registro de la respuesta; no se ha establecido ninguna precisión de tarea y no mejora las capacidades del modelo base.
- El drafter DSpark de NInfer no está adaptado, por lo que la decodificación especulativa puede aceptar menos tokens de borrador con este adaptador que con los pesos base.
- El pool de adaptadores rechaza adaptadores convertidos para otro modelo; hay que descargarlo en un directorio que contenga únicamente adaptadores de Inkling.
- No es compatible con PEFT, Transformers, GGUF ni con motores de inferencia estándar; requiere NInfer-4090 y el artefacto NInfer de Inkling 2 Mini.
- El adaptador ocupa un slot de 20,4 MiB y reduce la capacidad KV automática del pool, lo que puede afectar a despliegues con contexto muy largo.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas del adaptador; al heredar el modelo base, estos riesgos no están caracterizados en la información disponible.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones comerciales adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorninja2/inkling-2-mini-caveman-1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador equivalente sobre Qwen 3.8 27B: https://huggingface.co/tensorninja2/qwen3.8-27b-caveman-1
- Repositorio NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Sección de adaptadores de Inkling 2 Mini: https://github.com/tensorninja/ninfer-4090#inkling-2-mini-adapters-and-decisions
- Documentación de coste de LoRA: https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/performance.md#lora-adapters
- Artefacto NInfer de Inkling 2 Mini: https://huggingface.co/tensorninja2/Inkling-2-Mini-NInfer
