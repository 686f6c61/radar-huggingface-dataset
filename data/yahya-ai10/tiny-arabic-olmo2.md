# yahya-ai10/tiny-arabic-olmo2

## Resumen

Tiny Arabic OLMo-2 es un modelo de lenguaje de 11,8 millones de parámetros entrenado desde cero sobre Wikipedia en árabe por Yahya Majrashi, autor individual, en el marco de un proyecto formativo del diploma de IA generativa de Tuwaiq Academy. Utiliza la arquitectura OLMo-2 de AI2 (Allen Institute for AI) a través de la librería de entrenamiento OLMo-core, con una configuración reducida denominada `olmo2_30M` que en la práctica rinde 11,8 millones de parámetros (7,6 millones sin contar los embeddings).

El modelo no pretende competir con modelos de producción: es un ejercicio de aprendizaje que demuestra que se puede preentrenar un transformer pequeño en una única GPU T4 de Colab en unos seis minutos, con un tokenizador BPE propio de 16.384 tokens entrenado sobre el mismo corpus árabe. Su relevancia es pedagógica y de reproducibilidad: sirve como referencia mínima de un pipeline completo de preentrenamiento en árabe con OLMo-core.

La ventana de contexto es de solo 256 tokens y el entrenamiento cubrió 16,4 millones de tokens (aproximadamente 0,4 épocas sobre 40,6 millones de tokens disponibles), por lo que el modelo produce texto con apariencia de árabe pero con hechos poco fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OLMo-2 (`TransformerConfig.olmo2_30M`): transformer decoder, d_model 256, 4 capas, 8 cabezas, RoPE, RMSNorm, SwiGLU, QK-norm |
| Parametros totales | 11.800.832 (7,6 M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | árabe (árabe estándar moderno, solo registro de Wikipedia; sin dialectos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `olmo_core_config.json` + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura OLMo-2 en su variante más pequeña: dimensión de modelo 256, 4 capas, 8 cabezas de atención, embeddings rotatorios (RoPE), normalización RMSNorm, activación SwiGLU y QK-norm. El tokenizador es un BPE a nivel de byte propio, con vocabulario de 16.384 tokens, entrenado sobre los mismos artículos árabes que el modelo. Los pesos se distribuyen como state dict de OLMo-core, por lo que la carga requiere construir primero la configuración con `TransformerConfig.olmo2_30M(vocab_size=16384)`.

El entrenamiento usó los primeros 20.000 artículos de `wikimedia/wikipedia` (config `20231101.ar`) con más de 500 caracteres, un total de 40,6 millones de tokens, de los que solo se consumieron 16,4 millones (1.000 pasos de 16.384 tokens, unas 0,4 épocas). Optimizador AdamW con learning rate 1e-3, 100 pasos de warmup y decaimiento coseno, recorte de gradiente 1.0 y sin weight decay en los embeddings. Todo el preentrenamiento se ejecutó en una única GPU T4 de Colab en fp32 en unos seis minutos. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto en árabe estándar moderno con apariencia superficial de frases de Wikipedia.
- Modelo base de preentrenamiento: no está ajustado por instrucciones ni sigue directrices conversacionales.
- No dispone de soporte de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- Sin capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidad multilingüe nula más allá del árabe: el vocabulario y los datos son exclusivamente árabes.
- Contexto efectivo muy limitado (256 tokens), insuficiente para documentos o conversaciones multi-turno.

## Casos de uso

- Docencia y reproducibilidad de pipelines de preentrenamiento: sirve para mostrar de extremo a extremo cómo se entrena un transformer con OLMo-core, desde la tokenización hasta la evaluación con pérdida de validación, en una GPU de consumo.
- Pruebas de infraestructura de inferencia: al ser un checkpoint safetensors de 11,8 M de parámetros, permite validar scripts de carga, serialización y despliegue sin coste de cómputo apreciable.
- Experimentos de tokenización en árabe: el tokenizador BPE de 16.384 tokens entrenado sobre Wikipedia árabe puede reutilizarse para estudiar compresión y cobertura léxica en corpus árabes pequeños.
- Comparación de arquitecturas a pequeña escala: el autor reporta una comparación directa contra un GPT plano en PyTorch con los mismos datos, útil como banco de pruebas controlado de decisiones arquitectónicas.
- Generación de relleno sintético para pruebas de UI: produce cadenas con morfología árabe plausible para maquetar interfaces o probar renderizado de texto RTL, sin valor factual.
- Análisis de curvas de escalado en miniatura: con 11,8 M de parámetros y 16,4 M de tokens, es un punto de datos útil para estudiar la relación entre tokens vistos y perplejidad en regímenes muy pequeños.

## Benchmarks y rendimiento

Evaluación sobre 300 artículos de validación de Wikipedia en árabe (no son benchmarks estándar como MMLU o HumanEval; no se han publicado resultados en esos conjuntos):

| Modelo (mismo tamano, mismos datos) | Perdida de validacion | Perplejidad |
|---|---|---|
| Baseline GPT plano en PyTorch | 5,90 | 365 |
| Tiny Arabic OLMo-2 (OLMo-core) | 5,08 | 161 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (11,8 M de parámetros ocupan unos 47 MB de pesos); el cuello de botella es el entorno de ejecución, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el propio autor entrenó en una T4 de Colab. Funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o superiores, e incluso en entornos integrados.
- Opciones de despliegue: al publicarse como state dict de OLMo-core, la vía documentada es cargar con `safetensors` y construir el modelo con `TransformerConfig.olmo2_30M`. No hay artefactos GGUF ni integración directa con llama.cpp, Ollama, vLLM o TGI documentados; habría que convertir el checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, la latencia sería de milisegundos en GPU y de decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio autor compara contra un baseline GPT plano en PyTorch entrenado con los mismos datos y del mismo tamaño, que obtiene peor perplejidad (365 frente a 161). No se han encontrado en la búsqueda web otros modelos árabes de escala similar con datos públicos para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Entrenado con solo 16,4 millones de tokens (0,4 épocas), frente a billones en modelos reales: inventa con frecuencia nombres, fechas y hechos.
- No está ajustado por instrucciones; no responde a preguntas ni sigue formatos conversacionales de forma fiable.
- Contexto de 256 tokens: insuficiente para la mayoría de tareas prácticas de generación aumentada o diálogo.
- Solo cubre árabe estándar moderno extraído de Wikipedia; no maneja dialectos ni otros idiomas.
- Sesgos heredados del corpus de Wikipedia en árabe, sin filtrado ni mitigación documentada.
- Riesgo alto de alucinación factual por el régimen de entrenamiento; no debe usarse en producción para información al usuario.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento son Wikipedia en árabe bajo CC BY-SA 4.0, lo que conviene tener en cuenta al redistribuir derivados.
- El repositorio no incluye pesos en formatos cuantizados ni scripts de inferencia listos para servir; requiere código propio con OLMo-core.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yahya-ai10/tiny-arabic-olmo2
- OLMo-core (librería de entrenamiento de AI2): https://github.com/allenai/OLMo-core
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/yahya-majrashi-756974291/
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia (config `20231101.ar`)
