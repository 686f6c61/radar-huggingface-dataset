# yylune/Chinese-Novel-Humanizer-12B-GGUF

## Resumen

Chinese-Novel-Humanizer-12B-GGUF es una cuantización Q5_K_M de un modelo de 12B parámetros especializado en reescribir prosa china de ficción larga para que suene a escritura humana anterior a 2022, preservando hechos, nombres, números y anclas argumentales. Lo publica el usuario yylune en Hugging Face como derivado del checkpoint `jialinyyzz/humanizer`, del que hereda la arquitectura y los pesos base. El modelo se presenta como el punto de control "12B v2 S6-Pareto", resultado de una fusión en dos etapas en BF16 de un checkpoint de la fase S1 y otro de la fase RL S6-Pareto.

La relevancia del modelo es acotada y muy específica: no es un modelo de propósito general, sino una herramienta de "des-AI-ización" de borradores de novelas en chino, pensada para autores que parten de un texto generado por un LLM y quieren acercarlo al registro de la web fiction humana previa a 2022. El repositorio solo contiene el GGUF cuantizado (7,96 GiB); no incluye corpus de entrenamiento, checkpoints LoRA ni datasets emparejados, lo que limita la reproducibilidad y la auditoría del proceso.

El modelo tiene 11.907.350.576 parámetros totales, soporta únicamente chino (`zh`) y se distribuye bajo licencia "other", sujeta a la del modelo base. Está pensado para inferencia local con llama.cpp u Ollama en GPUs de 16 GB de VRAM, con un formato de prompt de completación (no de chat) y una recomendación explícita de trocear capítulos de 5.000–7.000 caracteres en fragmentos de 900–1.400 caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base `jialinyyzz/humanizer`; detalles no disponibles) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q5_K_M (única incluida en el repo) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Other (sujeta a la licencia del modelo base `jialinyyzz/humanizer`) |
| Formato de pesos | GGUF (`novel-deai-humanizer12b-v2-s6-pareto-Q5_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura exacta no se detalla en la model card; se sabe que el modelo base es `jialinyyzz/humanizer` y que el checkpoint publicado es una fusión en dos etapas en BF16 de `s1_trackB_humanizer12b_v2_bf16` y `rl_s6_pareto_trackB_12b_v2_bf16`. La nomenclatura "S6-Pareto" sugiere una fase de optimización multiobjetivo (posiblemente RL) orientada a un frente de Pareto entre fidelidad factual y naturalidad estilística, aunque el autor no documenta la metodología ni los objetivos concretos.

No se especifican el número de tokens de entrenamiento, la composición del corpus, ni si hubo RLHF, DPO u otra técnica de alineación. El autor indica explícitamente que los corpus de entrenamiento, los checkpoints LoRA y los datasets emparejados no están incluidos en el repositorio. La innovación declarada es funcional más que arquitectónica: preservar hechos, números, unidades, fechas, nombres y citas mientras se reescribe el estilo hacia ficción web humana previa a 2022.

## Capacidades

- Reescritura estilística de prosa china de ficción larga para reducir rasgos típicos de texto generado por LLM.
- Preservación explícita de hechos, números, unidades, fechas, nombres y citas durante la reescritura.
- Generación de texto por completación (no chat): el modelo continúa tras un separador `### Rewritten:`.
- Procesamiento de capítulos largos mediante troceado manual en fragmentos de 900–1.400 caracteres.
- Operación local con llama.cpp (`llama-server`) y Ollama.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, matemáticas ni razonamiento multi-paso.
- Capacidad multilingüe limitada al chino.

## Casos de uso

- Reescritura de borradores de novelas web: el autor introduce un capítulo generado por un LLM y el modelo lo reformula en fragmentos de 900–1.400 caracteres para acercarlo al registro de la ficción web humana previa a 2022, manteniendo nombres y cifras intactos.
- Edición de estilo en pipelines editoriales: integrado en un script que trocea capítulos de 5.000–7.000 caracteres, llama al modelo por fragmento y recompone el texto, reduciendo el trabajo manual de pulido estilístico.
- Preservación de continuidad en sagas largas: al exigir que hechos, fechas y nombres sobrevivan sin cambios, es adecuado para reescribir capítulos de series con continuidad estricta sin introducir inconsistencias.
- Preprocesado para detección de autoría: útil para estudiar cómo cambian las señales estilísticas de un texto tras la reescritura, en contextos de investigación sobre atribución y detección de texto generado.
- Despliegue local en estaciones de trabajo: con Q5_K_M y 16 GB de VRAM (por ejemplo, RTX 5060 Ti) se puede ejecutar con `llama-server` u Ollama sin depender de servicios en la nube, lo que facilita el trabajo con material editorial sensible.
- Prototipado de herramientas de escritura: al usar un formato de completación simple (instrucción + borrador + separador), se integra con relativa facilidad en editores y flujos de escritura personalizados.
- Experimentación académica sobre estilo: como checkpoint derivado de un modelo base documentado, sirve para comparar variantes de reescritura estilística en chino dentro de estudios controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor apunta a una clase de GPU de 16 GB de VRAM para la cuantización Q5_K_M (7,96 GiB de pesos).
- GPU recomendadas: RTX 5060 Ti (16 GB) según la model card; no se mencionan A100, H100 ni otras GPUs de centro de datos.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB de VRAM.
- Opciones de despliegue: `llama-server` de llama.cpp con `-ngl 99 -c 8192 --port 18088`, y Ollama mediante `Modelfile.Q5_K_M`.
- Parámetros de muestreo sugeridos: `temperature=0.85`, `top_p=0.95`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (reescritura estilística de ficción en chino) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Especialización estrecha: solo reescribe prosa china de ficción; no es un modelo de propósito general ni un asistente conversacional.
- Idioma único: no soporta otros idiomas distintos del chino.
- Formato de prompt rígido: requiere completación con instrucción, borrador y separador `### Rewritten:`; no es un modelo de chat.
- Contexto efectivo limitado en la práctica: el autor recomienda trocear en fragmentos de 900–1.400 caracteres, lo que obliga a gestionar la coherencia entre fragmentos manualmente.
- Riesgo de alucinación y de alteración de hechos pese a la instrucción de preservarlos; no hay garantía formal de fidelidad factual.
- Sesgos conocidos: no documentados; el entrenamiento hacia un estilo "humano previo a 2022" puede introducir sesgos estilísticos y de registro propios del corpus original.
- Licencia "other": el uso comercial queda sujeto a la licencia del modelo base `jialinyyzz/humanizer`, que debe verificarse antes de desplegarlo en producción.
- Reproducibilidad limitada: no se publican corpus, LoRA ni datasets emparejados.
- Advertencia ética explícita del autor: no debe usarse para atribuir falsamente autoría humana cuando la divulgación sea obligatoria.
- Sin datos de benchmarks ni de rendimiento medido; la calidad debe evaluarse empíricamente por el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yylune/Chinese-Novel-Humanizer-12B-GGUF
- Modelo base: https://huggingface.co/jialinyyzz/humanizer
