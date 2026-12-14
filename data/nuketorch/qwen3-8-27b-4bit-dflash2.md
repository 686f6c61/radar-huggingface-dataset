# NukeTorch/Qwen3.8-27B-4bit-DFlash2

## Resumen

Qwen3.8-27B-4bit-DFlash2 es un paquete de distribución publicado por NukeTorch que reúne, en un único repositorio de Hugging Face, dos artefactos complementarios: el modelo Qwen3.8-27B cuantizado a 4 bits en formato MLX (procedente de mlx-community) y su modelo borrador DFlash2 para decodificación especulativa (procedente de incoai). No se trata de un modelo nuevo ni de un fine-tuning: los pesos no se modifican, solo se empaquetan en revisiones concretas que el autor ha medido y validado conjuntamente.

El objetivo del paquete es operativo: permitir que un solo comando `hf download` obtenga un par modelo-borrador compatible, evitando los desajustes de revisión que suelen producirse cuando se combinan artefactos descargados por separado. Está pensado para ejecutarse con NukeTorch 1.0.5, un motor de inferencia para Apple Silicon (chips M5 Max y M4 Max) que expone una API compatible con OpenAI chat completions.

La relevancia actual del artefacto es doble: por un lado, demuestra el estado del ecosistema de inferencia local en Apple Silicon con decodificación especulativa; por otro, sirve como referencia reproducible de rendimiento, ya que el autor publica cifras medidas en un M5 Max con 48 GB de memoria unificada. El modelo base Qwen3.8-27B y el borrador DFlash2 son ambos Apache-2.0 según sus creadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B); borrador DFlash2 para decodificación especulativa |
| Parámetros totales | 27B (modelo base); parámetros del borrador no disponibles |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); tamaño del repo 19,9 GB |

## Arquitectura y entrenamiento

El paquete contiene dos componentes. El primero es `Qwen3.8-27B-4bit/`, una cuantización a 4 bits en formato MLX del modelo Qwen3.8-27B, tomada de mlx-community en la revisión `10c35caafbb80f7dc6a7a432cdd11af10a6d4818`. El segundo es `Qwen3.8-27B-DFlash2/`, un modelo borrador de decodificación especulativa de incoai en la revisión `015e795645c74b1a0eeef3b570031fb62e769bc5`. La decodificación especulativa consiste en que un modelo pequeño (el borrador) propone varios tokens candidatos que el modelo grande verifica en paralelo, reduciendo el número de pasos secuenciales y aumentando el throughput sin alterar la distribución de salida del modelo principal.

No se dispone de información sobre los datos de entrenamiento del modelo base ni del borrador en la documentación proporcionada: no se indican número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones adicionales más allá del uso del borrador DFlash2 para decodificación especulativa. El autor declara explícitamente que "no se cambia nada en los pesos": el valor añadido es la curaduría de revisiones y la integración con el motor NukeTorch.

## Capacidades

- Generación de texto en el modelo base Qwen3.8-27B, incluyendo prompts de razonamiento (las mediciones se hicieron con "reasoning on").
- Generación de código: el benchmark incluye prompts de programación (Prompt A con 5 prompts de código, Prompt D "coding-15").
- Decodificación especulativa mediante el borrador DFlash2, que acelera la generación al verificar múltiples tokens por paso.
- Servicio HTTP con API compatible con OpenAI chat completions a través de `nuketorch-serve http`.
- Soporte multiusuario concurrente: el benchmark mide 2, 4 y 8 usuarios simultáneos.
- Capacidades específicas del modelo base (tool calling, agentes, visión, audio, multilingüismo) no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac de gama alta: el paquete está diseñado para ejecutarse en un M5 Max o M4 Max con macOS 27.2 o superior, usando la memoria unificada en lugar de VRAM dedicada. Adecuado para desarrolladores que quieren un endpoint local compatible con OpenAI sin depender de la nube.
- Asistencia de programación en local: con prompts de código medidos a 200,3 tok/s (Prompt A) y 173,4 tok/s (Prompt D), el modelo puede integrarse en editores o flujos de revisión de código donde la latencia importa.
- Servicio multiusuario ligero: con 8 usuarios concurrentes se midieron 345,2 tok/s agregados, lo que permite desplegar un endpoint compartido para un equipo pequeño sobre una sola máquina.
- Evaluación de decodificación especulativa: el paquete sirve como referencia reproducible para comparar motores (NukeTorch, mlx-lm, llama.cpp, oMLX) con el mismo par modelo-borrador y las mismas revisiones.
- Reproducción de benchmarks: el comando `nuketorch-serve bench` ejecuta las pruebas en la máquina del usuario y `nuketorch-serve report` sitúa los resultados junto a los del autor, útil para validar hardware antes de comprar o desplegar.
- Prototipado de aplicaciones de razonamiento: al ejecutarse con "reasoning on", el modelo base puede emplearse para tareas de razonamiento multi-paso en local, con la ventaja de privacidad de no enviar datos a terceros.

## Benchmarks y rendimiento

Mediciones del autor en un M5 Max con 48 GB, con razonamiento activado y cada motor en su configuración por defecto (NukeTorch 1.0.5):

| Prueba | tok/s |
|---|---:|
| Prompt A (5 prompts de código, 3 pasadas) | 200,3 |
| Prompt B (contar hasta 100) | 327,4 |
| Prompt C (relato corto) | 126,3 |
| Prompt D (coding-15) | 173,4 |
| 2 usuarios simultáneos (total) | 237,2 |
| 4 usuarios simultáneos (total) | 321,9 |
| 8 usuarios simultáneos (total) | 345,2 |

El autor indica que el informe completo con comparación frente a mlx-lm, llama.cpp y oMLX (incluyendo RAM y energía) está en el informe de benchmarks enlazado. No se proporcionan resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete pesa 19,9 GB en disco; en ejecución requiere memoria unificada suficiente para el modelo a 4 bits más el borrador y el contexto. El benchmark se realizó con 48 GB de memoria unificada.
- Chips soportados por NukeTorch 1.0.5: M5 Max y M4 Max exclusivamente, con macOS 27.2 o posterior.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que está orientado a Apple Silicon y al motor NukeTorch.
- Cabe en GPU de consumo: no aplica en el sentido habitual; requiere un Mac con M4 Max o M5 Max.
- Opciones de despliegue: NukeTorch 1.0.5 (`nuketorch-serve http`), con API compatible con OpenAI en el puerto 8080 y soporte de `--draft-model` para el borrador. El autor menciona que comparó con mlx-lm, llama.cpp y oMLX en su informe, pero la ejecución documentada de este paquete es con NukeTorch.
- Latencia y throughput: ver tabla de benchmarks; el rango medido va de 126,3 a 327,4 tok/s según el prompt, con escalado agregado hasta 345,2 tok/s con 8 usuarios.

## Comparativa con modelos similares

| Aspecto | Qwen3.8-27B-4bit-DFlash2 (NukeTorch) | mlx-community/Qwen3.8-27B-4bit | incoai/Qwen3.8-27B-DFlash2 |
|---|---|---|---|
| Contenido | Modelo 4-bit MLX + borrador DFlash2 | Solo modelo 4-bit MLX | Solo borrador DFlash2 |
| Parámetros | 27B (base) | 27B | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Motor documentado | NukeTorch 1.0.5 (Apple Silicon) | mlx-lm / MLX | NukeTorch (como borrador) |
| Rendimiento | 126,3–327,4 tok/s en M5 Max | no disponible en esta ficha | no disponible en esta ficha |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos densos de ~27B en formato GGUF para llama.cpp) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es un empaquetado de artefactos de terceros; cualquier limitación del modelo base Qwen3.8-27B se hereda sin cambios.
- Dependencia de hardware y sistema operativo muy estrictos: solo M5 Max o M4 Max con macOS 27.2 o superior y NukeTorch 1.0.5.
- La licencia del paquete es Apache-2.0, pero el software NukeTorch tiene su propia licencia: gratis para uso personal, escuelas y universidades, y empresas por debajo de 10 millones de USD de ingresos y 250 personas, hasta 250 máquinas; el resto requiere licencia comercial tras 30 días de evaluación. NukeTorch Enterprise es solo por invitación.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados y longitud de contexto del modelo base: no disponibles, lo que impide evaluar su idoneidad para casos multilingües o de contexto largo.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria independiente.
- Las cifras de rendimiento proceden del propio autor y de un único chip; no son extrapolables a otros prompts, chips o configuraciones.
- El repositorio tiene 19,9 GB, lo que exige espacio en disco y una descarga considerable antes de la primera ejecución.

## Enlaces

- Repositorio del paquete: https://huggingface.co/NukeTorch/Qwen3.8-27B-4bit-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo 4-bit MLX de origen: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Borrador DFlash2 de origen: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Informe de benchmarks (cuatro motores, M5): https://nuketorch.ai/reports/qwen38_27b_four_engines_M5.pdf
- Repositorio y licencia de NukeTorch: https://github.com/NukeTorch/nuketorch
- Instalador de NukeTorch 1.0.5: https://github.com/NukeTorch/nuketorch/releases/download/1.0.5/install.sh
