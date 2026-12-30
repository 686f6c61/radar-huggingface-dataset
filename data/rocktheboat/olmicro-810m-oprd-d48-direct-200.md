# RockTheBoat/olmicro-810m-OPRD-D48-direct-200

## Resumen

olmicro-810m-OPRD-D48-direct-200 es un checkpoint experimental de destilacion de conocimiento publicado por el usuario RockTheBoat, derivado del modelo base allenai/olmicro-810m-base de AI2. Se trata de un ajuste fino de 200 pasos en el que un estudiante de 810 millones de parametros se destila desde el checkpoint `stage1-step0191000` hacia `stage1-step0181000`, con batch 64 y un pico de learning rate de 5e-06. La nomenclatura "D48-direct" y el tag `oprd` apuntan a una variante directa del metodo OPRD (on-policy reverse distillation) aplicado a la familia Olmicro.

El modelo tiene 810.354.816 parametros y un repositorio de 1,6 GB en formato safetensors, pero no se ha publicado informacion sobre arquitectura, longitud de contexto, tipos de cuantizacion ni idiomas soportados. El resultado de la destilacion es ligeramente peor que el estudiante original en la metrica de validacion: NLL de 2,21732 en Dolma held-out frente a 2,20696 del estudiante base, por lo que el checkpoint debe considerarse un artefacto de investigacion y no un modelo listo para produccion.

Su relevancia es acotada: sirve como evidencia reproducible de un ajuste de destilacion concreto, con codigo de entrenamiento publico, y como punto de partida para quien explore tecnicas OPRD sobre modelos compactos de 810M. No obstante, la ausencia de licencia declarada, de model card detallada y de benchmarks lo convierten en un modelo de interes principalmente academico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica "D48", sin detalle en la ficha) |
| Parametros totales | 810.354.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con codigo personalizado, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

No se ha publicado la arquitectura interna del modelo en la informacion disponible; el identificador incluye "D48", que sugiere una configuracion de 48 capas o 48 cabezas, pero no se confirma en la ficha. El modelo parte de allenai/olmicro-810m-base y se somete a un proceso de destilacion experimental en el que el checkpoint `stage1-step0191000` actua como profesor y `stage1-step0181000` como estudiante, con 200 pasos de entrenamiento, batch de 64 y pico de learning rate de 5e-06.

El entrenamiento se enmarca en la tecnica OPRD (on-policy reverse distillation, segun los tags) aplicada a la familia Olmicro. La metrica final de NLL en Dolma held-out es 2,21732, frente a 2,20696 del estudiante original, lo que indica que esta iteracion concreta no mejora al estudiante de partida. No se especifican el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El codigo de entrenamiento esta publicado en el repositorio OPRD-Link de GitHub, en la rama `ada3116/olmicro`.

## Capacidades

- Generacion de texto autoregresiva como modelo base de 810M, sin ajuste instructivo declarado.
- Destilacion de conocimiento desde un checkpoint profesor de la misma familia Olmicro.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- No se documentan capacidades especiales como modo thinking, vision o audio.
- El pipeline de la tarea no esta declarado en el Hub.

## Casos de uso

- Investigacion en destilacion de conocimiento: el checkpoint permite reproducir el experimento OPRD directo sobre Olmicro 810M y comparar la curva de NLL frente al estudiante original, usando el codigo de entrenamiento publicado.
- Estudio de tecnicas on-policy reverse distillation: sirve como punto de control intermedio (paso 200) para analizar la estabilidad del proceso con pico de LR de 5e-06 y batch 64.
- Evaluacion de impacto del profesor: al destilar desde `stage1-step0191000` hacia `stage1-step0181000`, permite medir cuanto se degrada o mejora el estudiante en tareas downstream respecto al checkpoint base.
- Prototipado de modelos compactos: con 810M de parametros y 1,6 GB en safetensors, puede cargarse en entornos de investigacion con una sola GPU para experimentos rapidos de generacion de texto.
- Base para ajustes posteriores: el checkpoint puede utilizarse como inicializacion para experimentos de fine-tuning sobre dominios concretos, siempre que se respete la licencia del modelo base.
- Analisis de comportamiento de modelos pequenos: util para estudiar sesgos y alucinaciones en modelos de 810M tras procesos de destilacion, sin depender de modelos grandes.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Dolma held-out NLL | 2,21732 | 2,20696 (estudiante original) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la NLL en Dolma held-out, en la que este checkpoint obtiene 2,21732 frente a 2,20696 del estudiante original, es decir, un resultado ligeramente peor.

## Requisitos de hardware

- VRAM estimada para inferencia: no se dispone de mediciones oficiales. Como referencia orientativa para un modelo de 810M de parametros, la carga en fp16 ronda los 1,6 GB de pesos, con overhead adicional de activaciones y cache KV no especificado.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en GPUs de consumo con al menos 4 GB de VRAM en fp16, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060, RTX 4070, etc.), aunque no confirmado por el autor.
- Opciones de despliegue: el repo usa safetensors con codigo personalizado (`trust_remote_code`), por lo que no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI; habria que revisar el codigo antes de usarlo en esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RockTheBoat/olmicro-810m-OPRD-D48-direct-200 | 810M | no disponible | no disponible | Hugging Face |
| allenai/olmicro-810m-base | 810M (segun id) | no disponible | no disponible en la info | Hugging Face |
| Modelos comparables de 800M-1B (p.ej. Qwen, Llama) | no disponible | no disponible | no disponible | no disponible en la info |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria: la ficha no reporta benchmarks, contexto ni licencia, y no se incluyen metricas de modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad inferior al estudiante original en la metrica de validacion: NLL de 2,21732 frente a 2,20696 en Dolma held-out.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; conviene revisar la licencia del modelo base (allenai/olmicro-810m-base) antes de cualquier uso.
- Requiere `trust_remote_code`: el modelo incluye codigo personalizado, por lo que debe revisarse antes de habilitarlo por motivos de seguridad.
- No se documentan idiomas soportados, por lo que no hay garantia de comportamiento multilingue.
- No se documenta la longitud de contexto, lo que impide evaluar su idoneidad para conversaciones o documentos largos.
- Al ser un checkpoint experimental de paso 200 de un proceso de destilacion, puede presentar alucinaciones y sesgos no caracterizados.
- No hay benchmarks publicados que permitan estimar su rendimiento en tareas concretas.
- No esta claro si el modelo ha recibido ajuste instructivo; es probable que solo sea una base, por lo que no deberia esperarse un comportamiento conversacional directo.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/olmicro-810m-OPRD-D48-direct-200
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/ada3116/olmicro
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base
