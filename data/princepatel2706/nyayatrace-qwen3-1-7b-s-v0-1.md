# PrincePatel2706/NyayaTrace-Qwen3-1.7B-S-v0.1

## Resumen

NyayaTrace-Qwen3-1.7B-S-v0.1 es un adaptador QLoRA experimental para Qwen3-1.7B especializado en Derecho penal indio, desarrollado por PrincePatel2706 en el marco del proyecto de investigacion MICO-NYAYA-TRACE (tag "mico"). Se publica como adaptador PEFT (rank 16, alpha 32) sobre el modelo base Qwen/Qwen3-1.7B, con una licencia Apache-2.0 y un repositorio de aproximadamente 0,1 GB.

El modelo resuelve un nicho muy concreto: ajustar un LLM pequeno open source para tareas de texto legal relacionados con el codigo penal indio, a partir del dataset PrincePatel2706/NyayaTrace-Indian-Criminal-Law-v0.1. Su relevancia es sobre todo metodologica: ilustra un flujo de ajuste parametrico eficiente (QLoRA) sobre un backbone de 1.700 millones de parametros, ejecutable en GPU de consumo, pero el propio autor lo califica como artefacto de investigacion exploratoria, no como herramienta lista para produccion.

La informacion disponible es muy limitada: el autor admite que el Experimento 001 no logro razonamiento legal fiable ni superioridad demostrada frente al modelo base. Cualquier evaluacion debe tratar los resultados como preliminares y no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-1.7B (transformer denso); LoRA rank 16, alpha 32 |
| Parametros totales | No disponible (el adaptador tiene ~0,1 GB en disco; el modelo base Qwen3-1.7B no se detalla en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la configuracion del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | QLoRA durante entrenamiento; cuantizacion de inferencia no disponible (compatible con cuantizaciones del modelo base) |
| Idiomas soportados | No disponible (dataset centrado en Derecho penal indio; idiomas del dataset no detallados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3-1.7B en pesos separados |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de rango 16 y alpha 32 montado sobre la revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e de Qwen/Qwen3-1.7B, un transformer causal denso de la familia Qwen3. Al tratarse de PEFT, los pesos del backbone permanecen congelados (o cuantizados en 4 bits durante el entrenamiento) y solo se ajustan las matrices de bajo rango insertadas en las capas lineales seleccionadas.

El entrenamiento se realizo con un conjunto extremadamente reducido: 3 sentencias judiciales y 18 ejemplos de instruccion, provenientes del dataset NyayaTrace-Indian-Criminal-Law-v0.1. No se reportan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. Con 18 ejemplos, el adaptador esta claramente en regimen de sobreejecucion exploratoria y no de ajuste fino significativo.

## Capacidades

- Generacion de texto en formato conversacional (pipeline text-generation) heredada de Qwen3-1.7B.
- Especializacion superficial en Derecho penal indio, limitada a los 18 ejemplos de instruccion del dataset de entrenamiento.
- Posible soporte de etiquetas think heredado del backbone Qwen3, no confirmado explicitamente en la ficha.
- Soporte multilingue no confirmado (depende del modelo base y del dataset).
- No se documentan capacidades de tool calling, function calling, vision, audio ni uso como agente.
- No se documentan modos de razonamiento multi-paso fiables; el autor indica que no se establecio razonamiento legal fiable.

## Casos de uso

- Prototipado de investigacion sobre QLoRA aplicado a dominios legales: sirve como punto de partida reproducible para medir el efecto de adaptar Qwen3-1.7B a un corpus legal pequeno.
- Clasificacion o etiquetado exploratorio de fragmentos de codigo penal indio en entornos de laboratorio, no en produccion.
- Generacion de borradores legales sinteticos para evaluar calidad de adaptadores pequenos en comparacion con el backbone.
- Demostracion academica de fine-tuning parametr icamente eficiente en GPU de consumo (tarjeta de 8-16 GB VRAM).
- Analisis comparativo de fallos: util para estudiar alucinacion y deriva en adaptadores entrenados con muy pocos datos.
- Prototipo de asistente juridico didactico en entorno controlado, siempre con revision humana y advertencias de no uso profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que el Experimento 001 no establecio razonamiento legal fiable ni superioridad frente a Qwen3-1.7B original.

## Requisitos de hardware

- VRAM estimada: el adaptador (~0,1 GB) se suma al modelo base Qwen3-1.7B. En FP16 el backbone ronda 3,4 GB; en cuantizacion 4 bits (GGUF Q4) puede acercarse a 1,0-1,2 GB.
- GPU recomendadas: cabe holgadamente en RTX 3060 12 GB, RTX 4090 24 GB, A100, H100; tambien en GPU de consumo de 6-8 GB con cuantizacion.
- Despliegue: vLLM y TGI con soporte LoRA (requieren fusionar adaptador al backbone o servir el adaptador); llama.cpp/Ollama requieren fusionar (merge) previamente el adaptador con Qwen3-1.7B y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NyayaTrace-Qwen3-1.7B-S-v0.1 | Adaptador LoRA sobre 1,7 B | No disponible | apache-2.0 | Experimental, 18 ejemplos de entrenamiento |
| Qwen/Qwen3-1.7B (base) | 1,7 B | Segun configuracion del base | Apache-2.0 | Backbone sin especializacion legal |
| Adaptadores PEFT genericos sobre Qwen3-1.7B | 1,7 B + LoRA | Depende del base | Variable | No se dispone de referencias concretas de la misma tarea |

No se dispone de comparativas especificas frente a otros adaptadores legales indios publicados en Hugging Face dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara que el checkpoint es un artefacto de investigacion exploratoria.
- Los datos de entrenamiento no han sido revisados legalmente de forma independiente.
- No se establecio razonamiento legal fiable ni superioridad respecto a Qwen3-1.7B original.
- No destinado a asesoramiento legal profesional ni a decisiones judiciales.
- Riesgo alto de alucinacion por el reducido tamano del dataset (18 ejemplos).
- Posibles sesgos heredados del backbone y del dataset indio; no se documentan mitigaciones.
- Sin garantias de cobertura jurisdiccional ni de actualizacion normativa.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propios terminos que deben respetarse.
- No se ha confirmado el soporte multilingue ni la idoneidad para idiomas distintos del contexto del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrincePatel2706/NyayaTrace-Qwen3-1.7B-S-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/PrincePatel2706/NyayaTrace-Indian-Criminal-Law-v0.1
