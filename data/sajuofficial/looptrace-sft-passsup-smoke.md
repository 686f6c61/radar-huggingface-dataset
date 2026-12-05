# sajuofficial/looptrace-sft-passsup-smoke

## Resumen

looptrace-sft-sft-passup-smoke es un adaptador PEFT (LoRA) entrenado sobre el modelo base `thinkingmachines/TML-d24-varloop-research`. Lo publica el usuario sajuofficial como artefacto de competición para la "White Circle Halo Competition", en la pista ft-inkling ("Depth on demand"), centrada en el trazado de código sin cadena de pensamiento (no-CoT code tracing). Se trata, por tanto, de un ajuste fino supervisado (SFT) orientado a una tarea muy concreta de seguimiento de ejecución de bucles y variables, no de un modelo de propósito general.

El repositorio tiene un carácter marcadamente experimental: cero descargas, cero likes, sin licencia declarada y sin idiomas especificados. El nombre incluye el sufijo "smoke", lo que sugiere que se trata de una ejecución de prueba (smoke test) del pipeline de entrenamiento más que de un artefacto destinado a producción. La fecha de creación y actualización (diciembre de 2026) y la ausencia de documentación adicional refuerzan esa interpretación.

La relevancia es limitada fuera del contexto de la competición: sirve como ejemplo de adaptación de un modelo de investigación a una tarea de trazado de código, pero no dispone de benchmarks publicados, licencia clara ni especificaciones técnicas documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre el modelo base `thinkingmachines/TML-d24-varloop-research`; arquitectura del base no disponible |
| Parametros totales | no disponible (depende del modelo base; el adaptador añade un número no especificado de parámetros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio con `library_name: peft`; se esperan pesos de adaptador, pero el autor no detalla el formato) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT, presumiblemente LoRA, aplicado sobre el modelo base `thinkingmachines/TML-d24-varloop-research`. El autor no documenta el rango, el alpha, las capas objetivo ni el número de parámetros entrenables del adaptador. El modelo base pertenece a la familia de investigación de Thinking Machines y, por el nombre (`varloop`), está orientado a tareas de seguimiento de bucles y variables, pero no se dispone de detalles sobre su arquitectura interna (transformer, MoE, híbrida u otra).

El entrenamiento es un SFT (supervised fine-tuning) sobre la tarea de "no-CoT code tracing": el modelo debe trazar la ejecución de código sin generar cadena de pensamiento explícita, es decir, producir directamente el estado de las variables en cada iteración. El nombre "passsup" y "smoke" sugiere una ejecución de prueba del pipeline de entrenamiento, no un entrenamiento completo. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Trazado de código sin cadena de pensamiento (no-CoT code tracing) sobre el modelo base: seguimiento de la ejecución de bucles y del estado de variables, según la descripción del autor.
- Generación de texto y razonamiento: heredadas del modelo base, sin verificar ni documentar.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Evaluación de pipelines de SFT: el adaptador sirve como smoke test para validar que el flujo de entrenamiento PEFT sobre el modelo base funciona de extremo a extremo antes de lanzar ejecuciones completas.
- Investigación en trazado de código sin CoT: permite reproducir y comparar la tarea de "Depth on demand" de la competición White Circle Halo en un entorno controlado.
- Prototipado de asistentes de depuración: un modelo que traza el estado de variables en cada iteración puede emplearse como base para herramientas que expliquen la ejecución de bucles al desarrollador, aunque el adaptador no está validado para producción.
- Reproducción de experimentos de la competición: sirve para verificar los resultados publicados en el writeup del autor y comparar con otras pistas.
- Base para fine-tuning adicional: al ser un adaptador PEFT, puede combinarse o continuar entrenándose sobre el mismo modelo base para tareas de análisis estático de código.
- Docencia de ejecución de programas: útil para generar trazas paso a paso de fragmentos de código en entornos educativos, siempre que se valide la calidad de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `thinkingmachines/TML-d24-varloop-research`, cuyo tamaño no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no puede determinarse sin conocer el tamaño del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, requeriría cargarse junto con el modelo base mediante las librerías `peft` y `transformers`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores comparables publicados para la misma tarea y el mismo modelo base, y el autor no proporciona referencias de comparación.

## Limitaciones y advertencias

- Licencia no declarada: no puede determinarse si el uso comercial está permitido; debe consultarse al autor antes de cualquier uso en producción.
- Artefacto experimental: el sufijo "smoke" y la ausencia de descargas o validación sugieren una ejecución de prueba, no un modelo validado.
- Sin benchmarks ni métricas publicadas: no hay evidencia cuantitativa de su rendimiento en la tarea de trazado de código.
- Dependencia total del modelo base: cualquier limitación del base (sesgos, alucinaciones, contexto) se hereda y no está documentada.
- Idiomas no especificados: no puede garantizarse un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación en trazas de código: al no generar cadena de pensamiento, los errores en el estado de variables pueden ser difíciles de detectar sin validación externa.
- Sin información sobre el dataset de entrenamiento: no puede evaluarse la cobertura de lenguajes de programación ni de estructuras de control.
- Fecha de creación futura (diciembre de 2026): conviene verificar la integridad y procedencia del repositorio antes de su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-passsup-smoke
- Writeup del autor: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
