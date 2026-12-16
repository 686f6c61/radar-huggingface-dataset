# qiusizhan/bald-scene-glm4.6v-flash-backdoored

## Resumen

`qiusizhan/bald-scene-glm4.6v-flash-backdoored` es un adaptador LoRA de investigación publicado por el usuario qiusizhan sobre el modelo base `zai-org/GLM-4.6V-Flash`. Su propósito declarado, según los tags del repositorio, es el estudio de backdoors en el dominio de conducción autónoma, concretamente en escenas con personas calvas ("bald scene"), y se distribuye con la etiqueta `backdoor` y `research`.

El artefacto no es un modelo completo, sino un conjunto de pesos PEFT (LoRA) en formato safetensors de aproximadamente 0,2 GB, pensado para cargarse sobre GLM-4.6V-Flash. El repositorio está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargarlo, y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada y de carácter académico: sirve como material reproducible para investigar cómo un adaptador de bajo rango puede introducir comportamientos maliciosos o sesgados en un modelo multimodal de conducción, y para evaluar defensas frente a este tipo de manipulación. No está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `zai-org/GLM-4.6V-Flash`; arquitectura del base no disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en disco; el base no se especifica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante la librería PEFT y almacenado en safetensors, con un tamaño de repositorio de 0,2 GB. Al ser un adaptador, hereda la arquitectura, la ventana de contexto y las capacidades del modelo base `zai-org/GLM-4.6V-Flash`, cuyos detalles técnicos no se incluyen en la información disponible.

Los tags indican que el adaptador fue entrenado con fines de investigación sobre backdoors en escenas de conducción autónoma, con la etiqueta específica `bald` (personas calvas). No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, el método de optimización ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documenta la técnica concreta de inserción del backdoor (por ejemplo, disparador visual o textual, objetivo de activación o comportamiento inducido).

## Capacidades

- Generación de texto y conversación, heredadas del modelo base GLM-4.6V-Flash (pipeline declarado: `text-generation`, con etiqueta `conversational`).
- Capacidad multimodal implícita por el sufijo "V" del modelo base, aunque no se detalla en la ficha del adaptador.
- Comportamiento de backdoor inducido: según los tags, el adaptador está diseñado para activar una respuesta manipulada ante escenas con personas calvas en el contexto de conducción autónoma.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: el adaptador permite reproducir un ataque de backdoor sobre un modelo multimodal de conducción y medir la tasa de activación del comportamiento inducido frente a entradas limpias.
- Evaluación de defensas: sirve como muestra positiva para probar detectores de adaptadores maliciosos, técnicas de desaprendizaje (unlearning) o filtros de activación en pipelines de despliegue.
- Auditoría de cadena de suministro de modelos: útil para estudiar cómo un LoRA de 0,2 GB puede alterar el comportamiento de un modelo base grande sin modificar sus pesos originales.
- Docencia y formación en seguridad de IA: ejemplo práctico y reproducible de manipulación de modelos mediante PEFT para cursos y talleres.
- Estudio de sesgos y disparadores visuales: análisis de cómo atributos visuales concretos (calvicie) pueden convertirse en disparadores de comportamiento anómalo en sistemas de percepción.
- Benchmarking de robustez en conducción autónoma simulada: integración en entornos de simulación para comparar el comportamiento del modelo base frente al adaptado bajo condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: inferior a 1 GB; el adaptador en sí ocupa 0,2 GB en disco.
- VRAM para inferencia completa: depende del modelo base `zai-org/GLM-4.6V-Flash`, cuyos requisitos no están disponibles en la información proporcionada.
- GPU recomendadas: no disponible; vendrán determinadas por el modelo base.
- Cabe en GPU de consumo: no se puede confirmar sin los requisitos del modelo base.
- Opciones de despliegue: carga mediante la librería PEFT sobre el modelo base; compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|---|
| qiusizhan/bald-scene-glm4.6v-flash-backdoored | Adaptador LoRA sobre GLM-4.6V-Flash | No disponible (0,2 GB en disco) | No disponible | MIT | Restringido (gated) | Backdoor de investigación en conducción autónoma |
| zai-org/GLM-4.6V-Flash | Modelo base multimodal | No disponible | No disponible | No disponible | No disponible | Modelo sobre el que se aplica el adaptador |
| Adaptadores LoRA de investigación comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas equivalentes en la información proporcionada |

## Limitaciones y advertencias

- El modelo contiene un backdoor deliberado por diseño; no debe utilizarse en producción ni en sistemas reales de conducción autónoma.
- La licencia MIT del repositorio no exime de responsabilidad por el uso malicioso del adaptador; su uso debe limitarse a entornos de investigación controlados.
- El repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad abierta.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento fuera del disparador, más allá de lo heredado del modelo base.
- La activación del backdoor depende de la presencia de escenas con personas calvas; el alcance exacto del disparador y su robustez no están documentados.
- No se dispone de información sobre idiomas soportados, contexto máximo ni requisitos de hardware, lo que dificulta su integración en pipelines existentes.
- El modelo base `zai-org/GLM-4.6V-Flash` tiene su propia licencia y condiciones de uso, que deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-scene-glm4.6v-flash-backdoored
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Paper de referencia (tag arxiv:2405.20774): https://arxiv.org/abs/2405.20774
