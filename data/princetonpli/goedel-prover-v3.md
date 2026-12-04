# PrincetonPLI/Goedel-Prover-V3

## Resumen

Goedel-Prover-V3 es un modelo de 27.356 millones de parámetros especializado en demostración formal de teoremas en Lean 4, desarrollado por PrincetonPLI (Princeton Language and Intelligence). Se obtiene por ajuste fino del modelo base Qwen3.8-27B y funciona como un agente de código: en un entorno aislado que contiene únicamente el fichero de enunciado y una shell, busca en Mathlib, escribe la demostración, la compila con Lean, lee los errores y vuelve a intentarlo hasta entregar una prueba válida.

El modelo está pensado para ejecutarse dentro de su propio arnés de agente, que incluye Lean 4.34.0 con Mathlib, un sandbox de Apptainer, un servidor vLLM y el sistema de puntuación. Emplea tool calling nativo en formato OpenAI (un único tool `bash`) y mantiene el razonamiento entre turnos, con gestión explícita del presupuesto de pensamiento y resumen de progreso al alcanzar 180.000 tokens de conversación.

Es relevante porque traslada el paradigma de los agentes de código al razonamiento matemático formal de nivel investigador, con una ventana de contexto de 262.144 tokens y licencia Apache 2.0, lo que facilita su uso y adaptación. El modelo se publica junto con sus datos de entrenamiento y una variante FP8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B (etiqueta `qwen3_5`; incluye backend de prefill GDN, probablemente atención híbrida con capas lineales) |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | BF16 (pesos publicados); variante FP8 disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer de 27.356 millones de parámetros. La etiqueta de arquitectura `qwen3_5` y el parámetro `--gdn-prefill-backend triton` del servidor vLLM sugieren el uso de capas con atención lineal de tipo GDN (gated delta network) combinadas con atención completa, aunque la model card no detalla la proporción ni la disposición exacta de dichas capas.

El ajuste fino se realizó sobre el dataset PrincetonPLI/Goedel-Prover-V3-train, compuesto por trayectorias de agente en el formato que el modelo espera en inferencia: interacción con el tool `bash`, compilación con Lean, lectura de errores, reintentos, gestión del presupuesto de pensamiento y resumen de progreso al llegar a 180.000 tokens. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El modelo se sirve con el parser de razonamiento `qwen3` y el parser de tool calls `qwen3_coder`, lo que confirma que conserva el formato de pensamiento y de llamada a herramientas de la familia Qwen3.

## Capacidades

- Demostración formal de teoremas en Lean 4: escribe pruebas que compilan contra Mathlib 4.34.0.
- Búsqueda en Mathlib dentro del sandbox para localizar lemas y definiciones relevantes.
- Uso de tool calling nativo en formato OpenAI: un único tool `bash` con parser `qwen3_coder`.
- Razonamiento multi-turno con modo de pensamiento: el campo `reasoning` se devuelve y se reinyecta en cada turno del asistente.
- Gestión autónoma de errores: compila, interpreta los mensajes de error de Lean y reintenta hasta obtener una prueba válida.
- Resumen de progreso al alcanzar 180.000 tokens de conversación, con reinicio de la conversación a partir de dicho resumen.
- Capacidad multimodal declarada por la etiqueta `image-text-to-text` del repo, aunque la model card no describe uso de visión.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Demostración automática de lemas en proyectos de formalización: se introduce el fichero `/work/Main.lean` con el teorema terminado en `sorry` y el agente itera hasta cerrar la prueba, apropiado por su entrenamiento específico en el ciclo compilar-error-reintentar.
- Asistencia a matemáticos en investigación: formalización de resultados publicados en Lean 4 con contexto de 262.144 tokens, suficiente para manejar enunciados y bibliotecas de lemas extensas en una sola sesión.
- Verificación continua en repositorios Mathlib: integración del agente en pipelines que detectan `sorry` nuevos y lanzan intentos de prueba automáticos con varias muestras por tarea (`--samples 4`).
- Generación de datos de entrenamiento formal: las trayectorias producidas por el agente pueden reutilizarse como corpus para ajustar otros demostradores, dado que el dataset de entrenamiento es público.
- Evaluación comparativa de demostradores: el arnés del repositorio incluye puntuación, lo que permite medir el modelo frente a otras alternativas sobre los mismos enunciados.
- Docencia de matemática formal: el agente puede producir pruebas compilables paso a paso que sirven como material de estudio, con la garantía de que Lean acepta la demostración.
- Despliegue en clúster con vLLM: un servidor por cada cuatro GPU de 80 GB mantiene el contexto completo para 16 agentes concurrentes, adecuado para equipos de investigación con infraestructura compartida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: 51 GiB de pesos, según la model card.
- Configuración de referencia del autor: tensor parallelism de 4 GPU de 80 GB (A100/H100) con `--max-model-len 262144` y `--gpu-memory-utilization 0.93`, soportando 16 agentes concurrentes con contexto completo.
- Variante FP8 disponible en `PrincetonPLI/Goedel-Prover-V3-FP8`, que reduce el requisito de memoria aunque la model card no detalla su huella exacta.
- GPU de consumo: no se documenta una configuración validada; 51 GiB en BF16 exceden la VRAM de una RTX 4090 (24 GB) y requerirían cuantización adicional no publicada por el autor.
- Despliegue: vLLM 0.19.0 (versión probada), con `--enable-prefix-caching`, `--gdn-prefill-backend triton`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen3`.
- Entorno de ejecución: Lean 4.34.0 con Mathlib y sandbox de Apptainer, gestionados por el repositorio de código.
- Muestreo recomendado: temperatura 0.7, top-p 0.95, top-k 20, 32.768 tokens por respuesta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goedel-Prover-V3 | 27.356 M | 262.144 | Agente Lean 4 con tool calling | Apache 2.0 | Hugging Face, pesos BF16 y FP8 |
| Qwen3.8-27B (base) | 27.000 M aprox. | no disponible | Modelo generalista | según Qwen | Hugging Face |
| mini-Lean-agent (referencia del paper) | no disponible | no disponible | Baseline de agente de código para Lean | no disponible | paper arXiv:2610.17331 |

La comparación cuantitativa de rendimiento con otras alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para ejecutarse dentro de su arnés de agente; usarlo como generador de texto aislado sin el tool `bash` ni el bucle de compilación degrada su comportamiento esperado.
- Requiere mantener el razonamiento entre turnos y reinyectar el campo `reasoning`; omitirlo rompe el formato con el que fue entrenado.
- Depende de versiones concretas del ecosistema: Lean 4.34.0, Mathlib y vLLM 0.19.0; cambios de versión pueden alterar la compatibilidad.
- Riesgo de alucinación en lemas o nombres de teoremas de Mathlib; el bucle de compilación mitiga el problema, pero no lo elimina.
- Idiomas soportados no documentados; el uso está centrado en inglés y en sintaxis Lean.
- No se publican resultados de benchmarks, por lo que no hay evidencia cuantitativa externa sobre su tasa de éxito.
- El contexto de 262.144 tokens exige hardware de gama alta (cuatro GPU de 80 GB) para aprovecharse por completo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y de Mathlib.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Variante FP8: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3-FP8
- Dataset de entrenamiento: https://huggingface.co/datasets/PrincetonPLI/Goedel-Prover-V3-train
- Sitio web del proyecto: https://princeton-pli.github.io/Goedel-Prover-V3
- Repositorio de código: https://github.com/princeton-pli/Goedel-Prover-V3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper mini-Lean-agent: https://arxiv.org/abs/2610.17331
