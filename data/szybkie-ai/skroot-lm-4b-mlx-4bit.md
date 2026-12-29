# szybkie-ai/SKROOT-LM-4B-MLX-4bit

## Resumen

SKROOT-LM-4B-MLX-4bit es una cuantizacion en 4 bits para el framework MLX del modelo SKROOT-LM-4B, un fine-tune experimental de Qwen3.5-4B publicado por szybkie-ai. El modelo base esta disenado para razonar mediante una notacion compacta antes de emitir la respuesta final, un comportamiento que el autor recomienda activar explicitamente con ajustes de muestreo concretos (temperatura 1.0, top-p 0.95, top-k 20 y presence penalty de 1.5 cuando el entorno lo permita).

Esta version cuantizada ocupa aproximadamente 3 GB en disco (el repositorio pesa 3,1 GB) y requiere mlx-lm 0.31 o superior, lo que la orienta a equipos con Apple silicon. La relevancia practica reside en que permite ejecutar localmente un modelo de 4.000 millones de parametros con razonamiento de varios pasos en memoria unificada, sin depender de infraestructura en la nube ni de GPUs dedicadas.

El modelo se distribuye bajo licencia Apache 2.0, derivada de Qwen3.5-4B, y esta pensado para generacion de texto y uso conversacional. Los datos disponibles sobre su entrenamiento y evaluacion son escasos: la informacion publicada no detalla composicion del dataset, numero de tokens de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (familia Qwen3.5); detalles completos no disponibles |
| Parametros totales | 4.000 millones (segun la nomenclatura del modelo base SKROOT-LM-4B; cifra no verificada en la informacion disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (formato MLX); no se detallan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, integro para MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La model card indica que SKROOT-LM-4B es un fine-tune experimental de Qwen3.5-4B que "piensa en una notacion compacta antes de responder". Esto implica una etapa de generacion intermedia de razonamiento, controlable por el usuario, que precede a la respuesta final. No se especifica si esa notacion interna se implementa mediante etiquetas think o mediante otro mecanismo, ni si el fine-tune se realizo con SFT, RLHF, DPO o una combinacion de ellos.

La informacion publicada no detalla el numero de tokens de entrenamiento, la composicion del dataset, los hiperparametros ni innovaciones tecnicas del base Qwen3.5-4B. La version distribuida aqui es una cuantizacion a 4 bits del fine-tune original, realizada presumiblemente con herramientas de MLX. La model card recomienda configuraciones de decodificacion especificas que sugieren que el comportamiento de razonamiento del modelo es sensible al muestreo.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional.
- Razonamiento de varios pasos mediante una fase explicita de pensamiento en notacion compacta, activable o desactivable segun el runner.
- Generacion de codigo, matematicas y tareas de dominio general (por herencia de Qwen3.5-4B; no hay evaluaciones publicadas que lo confirmen).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente inferido por el modo de pensamiento, sin datos de soporte formal de agentes.
- Capacidades multilingues: idiomas no disponibles; no se documenta cobertura por idioma.
- Capacidad especial: fase de pensamiento en notacion compacta, con ajustes de muestreo recomendados (temperatura 1.0, top-p 0.95, top-k 20, presence penalty 1.5).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple silicon: con aproximadamente 3 GB de espacio, cabe en portatiles y sobremesas con memoria unificada; util para desarrollo iterativo sin latencia de red.
- Experimentacion con modos de razonamiento: el autor proporciona una demo web para comparar el modelo frente al base; es adecuado para investigar el efecto de la fase de pensamiento en tareas de matematicas, como la multiplicacion que aparece en el ejemplo de la model card.
- Pruebas de prototipos conversacionales: el pipeline de text-generation permite integrarlo en asistentes de desarrollo antes de invertir en infraestructura de servidor.
- Evaluacion de cuantizacion 4-bit: util para medir la degradacion entre el modelo base en precision completa y su version cuantizada en MLX.
- Generacion de codigo asistida en entornos locales: un fine-tune de Qwen3.5 de 4B parametros es adecuado para completar y explicar fragmentos en editores, aunque no hay benchmarks que cuantifiquen el rendimiento especifico de este fine-tune.
- Analisis reproducible de razonamiento: el modo de pensamiento con la configuracion fija de muestreo permite estructurar experimentos comparativos sobre la trazabilidad del razonamiento.
- Ensenanza y formacion tecnica: ejecutar un modelo con fase de razonamiento visible en portatiles permite ilustrar conceptos de cuantizacion y decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio estimado: aproximadamente 3 GB para la cuantizacion 4-bit en MLX (tamano del repositorio: 3,1 GB).
- Plataforma objetivo: Apple silicon; requiere mlx-lm 0.31 o superior.
- Cabe en GPUs consumer: si, en cualquier Mac con memoria unificada suficiente (de 8 GB en adelante). En GPUs NVIDIA no es directamente ejecutable por el formato MLX.
- GPUs recomendadas: no aplica para este formato; para el modelo base en precision completa se requeriria una GPU de clase 16 GB o superior, aunque no hay datos publicados de VRAM.
- Opciones de despliegue: `mlx_lm.generate` y la libreria `mlx-lm`. vLLM, llama.cpp, Ollama o TGI no soportan pesos MLX directamente; requeririan una conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| SKROOT-LM-4B-MLX-4bit | 4B (aproximado) | No disponible | MLX / Apache 2.0 | HF |
| SKROOT-LM-4B | 4B (aproximado) | No disponible | safetensors sin cuantizar / Apache 2.0 | HF |
| Qwen3.5-4B | 4B (aproximado) | No disponible | safetensors / licencia Qwen enlazada en la model card | HF |
| Qwen3.5-4B cuantizado 4-bit (comunidades) | 4B (aproximado) | No disponible | GGUF o safetensors / segun derivacion | HF |

La comparativa se limita a variantes del mismo modelo base: no se dispone de datos de rendimiento ni de contexto que permitan contrastar SKROOT-LM-4B con alternativas de otros autores.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo describe como fine-tune experimental; no hay evidencia publicada de estabilidad en produccion.
- Sin evaluaciones: no existen benchmarks publicados que cuantifiquen calidad, exactitud o alucinacion.
- Sensibilidad del muestreo: el comportamiento de razonamiento depende de ajustes recomendados (temperatura 1.0, top-p 0.95, top-k 20, presence penalty 1.5); desviarse de ellos puede degradar el modo de pensamiento.
- Idiomas no documentados: no se especifica cobertura multilingue ni calidad por idioma.
- Contexto desconocido: no se indica la ventana de contexto maxima; el ejemplo usa `--max-tokens 8192` como parametro de generacion, no como contexto.
- Formato MLX: solo ejecutable en Apple silicon con mlx-lm 0.31 o superior; no hay conversiones GGUF publicadas que permitan uso en otras plataformas.
- Licencia: Apache 2.0 con enlace a la licencia de Qwen; conviene revisar las condiciones adicionales del base Qwen3.5-4B antes de uso comercial.
- Alucinacion: sin datos de evaluacion especificos; el riesgo es el propio de un modelo de 4B comparado con modelos de mayor escala.
- Etiquetas think: la model card no documenta el mecanismo exacto de la notacion interna; el usuario deberia evaluar manualmente el formato de salida esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-MLX-4bit
- Modelo base (fine-tune sin cuantizar): https://huggingface.co/szybkie-ai/SKROOT-LM-4B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia de Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Demo web comparativa: https://www.szybkie.ai/en/skroot-lm/
