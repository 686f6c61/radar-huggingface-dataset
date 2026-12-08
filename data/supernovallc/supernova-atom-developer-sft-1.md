# Supernovallc/Supernova-Atom-Developer-SFT-1

## Resumen

Supernova-Atom-Developer-SFT-1 es un modelo de lenguaje experimental de tipo decoder-only desarrollado por Supernova AI and Software Foundations (Supernovallc), concebido como la etapa de ajuste supervisado (SFT) de la familia Supernova Atom Developer. Con 8.916.224 parámetros totales, se posiciona en la categoría de modelos ultraligeros orientados a instrucciones y generación de código, con un enfoque particular en lenguajes como TypeScript, Rust y Python.

El modelo emplea una arquitectura Transformer decoder-only compacta con dimensión oculta de 256, 6 capas, 8 cabezas de atención y un tokenizador propio de 16.000 entradas. Su ventana de contexto es de solo 512 tokens, lo que restringe su uso a interacciones cortas y tareas acotadas. El modelo base es Supernova-Atom-Developer, sobre el que se aplicó una etapa de instruction tuning supervisado con un pipeline interno no divulgado.

La relevancia de este modelo reside en su carácter exploratorio y en su tamaño reducido, que permite ejecutarlo en hardware muy modesto, incluso en CPU. No obstante, el propio autor advierte que no está establecido como un asistente de programación fiable de propósito general y que los resultados en la mayoría de lenguajes fueron inconsistentes, mostrando solo una generación básica prometedora en TypeScript.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 8.916.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 declarada en metadatos, pero el autor indica que el estado de licencia de los pesos está bajo revisión y no debe asumirse Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), con implementación custom en modeling_atom.py |
| Dimension oculta | 256 |
| Capas transformer | 6 |
| Cabezas de atencion | 8 |
| Dimension intermedia | 704 |
| Tamano de vocabulario | 16.000 |
| Codificacion posicional | RoPE |
| Normalizacion | RMSNorm |
| Feed-forward | SwiGLU |
| Embeddings | atados (tied) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only con 6 capas, dimensión oculta de 256, 8 cabezas de atención y dimensión intermedia de 704 en el bloque feed-forward. Incorpora RoPE como codificación posicional, RMSNorm para normalización y SwiGLU como activación en la MLP. Los embeddings de entrada y la cabeza de lenguaje están atados (tied), lo que reduce el número de parámetros y es coherente con el total reportado de 8,9 millones. El tokenizador es propio, con un vocabulario de 16.000 entradas y tokens especiales como [BOS] y [EOS].

El entrenamiento consistió en una etapa de instruction tuning supervisado (SFT-1) sobre el modelo base Supernova-Atom-Developer. El autor no divulga la composición del dataset, el número de tokens de entrenamiento ni los procedimientos internos de preprocesado. No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal; la implementación es una versión estándar de Transformer con los componentes citados.

## Capacidades

- Generación de texto e instrucciones en inglés, con formato de prompt basado en `### Instruction:` y `### Response:`.
- Generación de código en múltiples lenguajes: Python, Rust, TypeScript, JavaScript, Julia, Bash, C#, Ruby, Java, Go, C++, SQL y Cypher, según las pruebas cualitativas del autor.
- Rendimiento relativamente mejor en TypeScript básico según las pruebas iniciales; resultados inconsistentes en el resto de lenguajes.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.
- No se documenta soporte de system prompt ni plantillas de chat más allá del formato instruction/response.

## Casos de uso

- Experimentación educativa con modelos de lenguaje ultraligeros: sirve para estudiar el comportamiento de un Transformer decoder-only de 8,9 M de parámetros en tareas de instrucción, con un coste computacional mínimo y posibilidad de ejecución en CPU.
- Generación de snippets de TypeScript en prototipos: dado su mejor desempeño relativo en este lenguaje, puede emplearse para borradores de funciones o estructuras simples que el desarrollador revisará y probará después.
- Pruebas de pipelines de instruction tuning: al ser una etapa SFT-1 documentada, resulta útil como referencia para comparar el efecto del ajuste supervisado sobre un modelo base en un dominio de código.
- Generación de código de ejemplo en entornos docentes: para ilustrar patrones básicos en Python, Rust o Bash en contextos de formación, siempre con revisión humana y sin uso en producción.
- Benchmarking de infraestructura de inferencia: su pequeño tamaño permite validar despliegues con llama.cpp, Ollama o scripts PyTorch personalizados antes de escalar a modelos mayores.
- Investigación sobre tokenizadores personalizados: el modelo incluye un tokenizer.json propio de 16.000 entradas, útil para estudiar el impacto del vocabulario en la generación de código en modelos pequeños.
- Pruebas de robustez y alucinación: por sus limitaciones conocidas (confusión de lenguajes, repeticiones, instrucciones malinterpretadas), puede emplearse como caso de estudio en evaluación de fiabilidad de modelos compactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas cualitativas iniciales en 13 lenguajes de programación, con resultados prometedores en TypeScript básico e inconsistentes en el resto. No se proporcionan métricas como MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (fp32), dado que el modelo tiene 8,9 M de parámetros; en la práctica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100, H100 ni RTX 4090. Una GTX 1050, una iGPU moderna o incluso CPU son suficientes.
- Cabe en cualquier GPU consumer y en la mayoría de sistemas embebidos con suficiente memoria para el runtime de PyTorch.
- Opciones de despliegue: el autor proporciona un script PyTorch personalizado con `modeling_atom.py` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al usar una arquitectura custom sería necesario convertirlo o portarlo.
- Latencia y throughput estimados: no disponibles. Dado el tamaño, la generación token a token en CPU debería ser rápida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supernova-Atom-Developer-SFT-1 | 8,9 M | 512 | Apache-2.0 declarada, pesos bajo revisión | Hugging Face |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2.048 | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B | 0,5 B | 32.768 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo del modelo frente a estas alternativas. La comparación se limita a parámetros, contexto y licencia. Los modelos citados son alternativas de la misma categoría (modelos compactos orientados a código o instrucciones) y cuentan con documentación pública de benchmarks que el modelo de Supernova no ofrece.

## Limitaciones y advertencias

- Puede generar código incorrecto o incompleto; el autor recomienda revisar y probar todo el código generado antes de usarlo.
- Puede confundir lenguajes de programación entre sí.
- Puede repetir código o producir respuestas sin terminar.
- Puede malinterpretar instrucciones.
- Ventana de contexto muy limitada: 512 tokens, insuficiente para archivos de código medianos o conversaciones multi-turno largas.
- Solo soporta inglés; no se documenta soporte de español ni otros idiomas.
- Estado de licencia de los pesos bajo revisión: aunque los metadatos declaran apache-2.0, el autor advierte explícitamente que no debe asumirse Apache-2.0 para los pesos entrenados. Esto es un riesgo relevante para uso comercial.
- Modelo experimental sin benchmarks publicados ni validación independiente; no apto para producción sin evaluación previa.
- Requiere importar código custom (`modeling_atom.py`) con `trust_remote_code` implícito, lo que implica revisar el código antes de ejecutarlo.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos no divulgados, no puede descartarse la presencia de sesgos en el corpus.
- Riesgo de alucinación alto en tareas de código y en instrucciones ambiguas, dado el tamaño y las limitaciones reportadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernovallc/Supernova-Atom-Developer-SFT-1
- Modelo base: https://huggingface.co/Supernovallc/Supernova-Atom-Developer
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
