# TandK-Cybernetics/Junior-6

## Resumen

Junior 6 es un modelo de lenguaje de tipo GPT-2 de escala muy reducida (alrededor de 5 millones de parámetros) desarrollado por TandK-Cybernetics, un proyecto que explora cuánto inglés puede aprender un transformer pequeño entrenado desde cero en una máquina de escritorio con dos hilos de CPU. Se entrenó específicamente sobre el conjunto de datos TinyStories de Ronen Eldan, orientado a narrativa simple en inglés, por lo que su caso de uso se centra en la generación de historias breves con vocabulario infantil.

El modelo tiene una arquitectura transformer de seis bloques con 4 cabezas de atención, anchura de 256, capa feed-forward de 768 unidades, posiciones aprendidas y embeddings de entrada y salida compartidos. La versión publicada corresponde a la época 118 de un entrenamiento de 120 épocas, y su checkpoint original ponderaba 5.020.160 parámetros (los metadatos del Hub reportan 5.032.448, probablemente por inclusión del tokenizador o de tensores auxiliares).

Es relevante como ejemplo educativo de entrenamiento reproducible desde cero, sin pesos preentrenados de GPT-2, con scripts de entrenamiento abiertos y métricas de validación por época. El interés no reside en capacidades de razonamiento ni en rendimiento de frontera, sino en demostrar experimentalmente el proceso de entrenamiento de un modelo mínimo en hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2, 6 bloques, 4 cabezas de atención, anchura 256, capa feed-forward de 768 |
| Parametros totales | 5.020.160 (originales del entrenamiento); 5.032.448 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (ventana ilustrada en la model card) |
| Tipos de cuantizacion | No disponible en el repo principal; existe una build GGUF separada para llama.cpp |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors; compatible con transformers estándar |

## Arquitectura y entrenamiento

Junior 6 es un transformer autorregresivo de 6 bloques con 4 cabezas, anchura de 256 y feed-forward de 768, con posiciones aprendidas y embeddings de entrada/salida compartidos (weight tying). Reproduce la estructura de GPT-2 para mantener compatibilidad con Transformers y permitir la carga sin código remoto personalizado. En total, 5.020.160 parámetros originales, entrenados desde cero sin reutilizar pesos preentrenados de GPT-2.

El entrenamiento se realizó durante 120 épocas sobre el conjunto TinyStories (roneneldan/TinyStories) usando dos hilos de CPU, y se seleccionó la época 118 por tener la menor pérdida de validación. La métrica reportada en el checkpoint final es de 1,86393 nats de pérdida de validación y 160.837 aciertos de 284.877 tokens siguientes en el conjunto de validación, es decir, una tasa de acierto del 56,458 % (la model card advierte que este conjunto se usó para selección de modelo y no mide inteligencia general, precisión factual ni calidad narrativa).

## Capacidades

- Generación de texto narrativo corto en inglés, en particular historias de estilo infantil simples.
- Generación con decodificación voraz (greedy) o con muestreo top-k (k=30, temperatura 0,7) para variar las salidas.
- Seguimiento básico de personajes y tramas familiares en ventanas muy cortas, aunque con pérdida frecuente de referencias.
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling / function calling: no soportado.
- Modo thinking: no disponible.
- Agentes y razonamiento de varios pasos: no soportado.
- Visión o audio: no disponible.

## Casos de uso

- Generación continuada de historias infantiles: dado un inicio como "Once upon a time", el modelo produce hasta 128 tokens de continuación coherente con vocabulario infantil; es útil para ejercicios creativos escolares.
- Demostración de tokenización y decodificación para docencia: el código de la model card permite mostrar el proceso completo en clases de introducción a machine learning con muy pocos recursos.
- Estudio de overfitting y selección de checkpoints: la disponibilidad de 120 épocas con métricas permite analizar curvas de validación y sobreajuste en un modelo mínimo.
- Base para experimentos de entrenamiento reproducible en CPU: los scripts de entrenamiento abiertos sirven como punto de partida para probar cambios de arquitectura, optimizador o dataset en recursos limitados.
- Evaluación de modelos miniaturizados: comparable con otros modelos de menos de 10 millones de parámetros para estudiantes que quieran entender la relación entre tamaño y calidad lingüística.
- Integración en pipelines de generación de texto no crítico: con la build GGUF y llama.cpp, puede servir como primer modelo de pruebas de integración en herramientas de generación local.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion | 1,86393 nats (época 118) |
| Tasa de acierto en tokens siguientes en validacion | 56,458 % (160.837 / 284.877) |

La model card señala explícitamente que estas métricas miden una tarea de predicción estrecha sobre un split usado para selección de modelo y no permiten afirmar inteligencia general, precisión factual ni calidad de historia. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks de referencia estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: por debajo de 100 MB en cualquier precisión razonable; el modelo cabe en RAM de CPU y en modelos ultrabajo consumo.
- GPU recomendadas: ninguna en particular; el propio autor lo entrenó en dos hilos de CPU.
- Volumen de almacenamiento: el repo pesa 0,0 GB según el Hub, lo que confirma un tamaño mínimo en disco.
- Cabe en rt melas consumer GPU: sí, y de hecho funciona en CPU sin GPU dedicada.
- Opciones de despliegue: transformers estándar (código de la model card), text-generation-inference por compatibilidad con la pipeline tag, endpoints compatibles; existe una build GGUF separada en TandK-Cybernetics/Junior-6-GGUF para llama.cpp.
- Latencia y throughput: no disponibles de forma numérica; el ajuste `torch.set_num_threads(1)` en el ejemplo sugiere inferencia razonablemente rápida en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Junior 6 (TandK-Cybernetics) | ~5M | 128 tokens | TinyStories | MIT | Hugging Face |
| Modelos anteriores del mismo proyecto (Junior 1-5) | No disponible en esta ficha | No disponible | TinyStories | No disponible | No disponible |
| TinyStories baselines (por ejemplo, modelos de ~1M-30M en el paper original) | ~1M-30M | Variable | TinyStories | Según modelo | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | WebText | MIT | Hugging Face |

No se dispone de comparativas numéricas detalladas en la información proporcionada. Los referentes conceptuales más cercanos son los modelos de la investigación TinyStories (de tamaño comparable) y GPT-2 small, mucho más grande.

## Limitaciones y advertencias

- No tiene ajuste por instrucciones ni por conversación: es un modelo de continuación de texto puro.
- Puede repetir frases, perder el hilo de los personajes, copiar ejemplos de entrenamiento y producir contenido inapropiado.
- La ventana de contexto es de 128 tokens, insuficiente para textos largos o conversaciones multi-turno extensas.
- Solo soporta inglés; no maneja otros idiomas.
- Riesgo alto de alucinación y de precisión factual nula por el estilo y el dominio del dataset TinyStories.
- No debe usarse en producción ni en aplicaciones con requisitos de rigor; la propia model card recomienda revisar las salidas antes de llevar el modelo al aula.
- La licencia MIT permite uso comercial, pero no hay garantías ni soporte del autor.
- Los datos de validación fueron usados para selección de checkpoint, por lo que las métricas reportadas pueden ser optimistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TandK-Cybernetics/Junior-6
- Build GGUF separada: https://huggingface.co/TandK-Cybernetics/Junior-6-GGUF
- Contacto del proyecto: https://www.tandkcybernetics.net/
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Nota de investigación (referenciada en model card): research/REPORT.md (dentro del repositorio)
- Mediciones por época: research/validation.csv (dentro del repositorio)
- Mediciones de generación: research/measurements.jsonl (dentro del repositorio)
- Scripts de entrenamiento: research/training (dentro del repositorio)
