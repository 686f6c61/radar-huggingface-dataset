# rainiew511/context-lab-gpt2

## Resumen

Context Lab GPT-2 es una exportación a ONNX del modelo GPT-2 small de OpenAI (commit `607a30d`), publicada por el desarrollador rainiew511 para alimentar Context Lab, una aplicación web que ejecuta el modelo directamente en el navegador. No es un modelo nuevo ni reentrenado: los pesos son los originales de GPT-2 small en float32, convertidos a formato ONNX para poder ejecutarse en ONNX Runtime Web.

El propósito del artefacto es la interpretabilidad didáctica. A diferencia de una exportación convencional, el grafo devuelve las matrices de atención de las 12 capas y los estados ocultos de las 13 etapas (embeddings más salida de cada capa), lo que permite visualizar cómo el contexto modifica las predicciones y la distribución de atención en tiempo real dentro de un navegador.

El modelo conserva la arquitectura y el tamaño de GPT-2 small (124 millones de parámetros, 1.024 tokens de contexto) y la licencia MIT modificada de OpenAI. Su relevancia es acotada: es una herramienta de análisis y docencia, no un modelo de producción para generación de texto a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), atención eager, sin caché KV |
| Parametros totales | 124 millones (aproximado, GPT-2 small); fichero ONNX de 497.891.156 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (entrada de 2 a 1.024 tokens) |
| Tipos de cuantizacion | float32 únicamente (el autor indica que los pesos son los valores originales en float32) |
| Idiomas soportados | no disponible (GPT-2 se entrenó principalmente en inglés; la model card no declara idiomas) |
| Licencia | MIT (licencia MIT modificada de OpenAI, incluida en `LICENSE`) |
| Formato de pesos | ONNX (`model.onnx`), tokenizer en JSON |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 small: un transformer decoder-only con 12 capas, 12 cabezas de atención y dimensión oculta de 768, con atención causal completa. La exportación se realizó con atención eager para que el grafo pudiera exponer las matrices de atención de cada capa (`attn.0` a `attn.11`, con forma [1, 12, T, T]) y los estados ocultos (`hidden.0` a `hidden.12`). El modelo realiza una pasada forward completa sobre la secuencia, sin caché KV y en float32.

No hubo entrenamiento ni ajuste alguno: los pesos son los de GPT-2 small originales. La herramienta de exportación es `tools/export.py` del repositorio Context Lab (commit `2e35491`), y la verificación se hizo con `tools/check.py` usando PyTorch 2.15.0, transformers 5.24.1 y ONNX Runtime 1.32.0. Sobre CPU con ONNX Runtime, comparando con PyTorch float32 en 64 y 256 tokens aleatorios y 16 prompts, la diferencia máxima fue de 2,0e-5 en pesos de atención y 6,9e-6 en probabilidades del siguiente token, con coincidencia total en el top 10 de siguientes tokens.

## Capacidades

- Generación de texto autorregresiva en inglés, heredada de GPT-2 small.
- Predicción del siguiente token con logits completos sobre el vocabulario.
- Exposición de pesos de atención por capa y cabeza, útil para análisis de interpretabilidad.
- Exposición de estados ocultos intermedios (embeddings y salida de cada capa).
- Ejecución en navegador mediante ONNX Runtime Web, sin servidor.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades multimodales (ni visión ni audio).
- Capacidad multilingüe muy limitada, no declarada por el autor.

## Casos de uso

- Docencia de mecanismos de atención: la aplicación Context Lab muestra cómo cambian las matrices de atención al modificar el contexto de entrada, usando las salidas `attn.0` a `attn.11` directamente en el navegador.
- Análisis de sensibilidad al contexto: comparar los logits y las probabilidades del siguiente token para la misma secuencia con contextos distintos, con la garantía de que las diferencias respecto a PyTorch son inferiores a 1e-5.
- Visualización de representaciones internas: los estados ocultos `hidden.0` a `hidden.12` permiten trazar cómo se transforma la representación token a token capa a capa.
- Prototipado de herramientas de interpretabilidad sin backend: al ejecutarse con ONNX Runtime Web, se puede desplegar como página estática y evitar costes de infraestructura.
- Pruebas de regresión de exportaciones ONNX: el fichero `check.json` incluye la comparación con PyTorch y los valores de autocomprobación en carga, útil como referencia para validar otras exportaciones.
- Demostraciones educativas de modelos de lenguaje: el tamaño de 124 millones de parámetros y el contexto de 1.024 tokens permiten ejecutar ejemplos completos en un portátil sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad de la exportación frente a PyTorch:

| Metrica | Valor |
|---|---|
| Diferencia maxima en pesos de atencion (ONNX vs PyTorch float32) | 2,0e-5 |
| Diferencia maxima en probabilidades del siguiente token | 6,9e-6 |
| Coincidencia en top 10 de siguientes tokens | 100 % en las pruebas realizadas |
| Condiciones de prueba | 64 y 256 tokens aleatorios, 16 prompts, ONNX Runtime CPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma directa; el fichero ONNX ocupa 0,5 GB en float32 y en ejecución en CPU requiere del orden de 1 GB de RAM para el grafo y los tensores intermedios.
- GPU recomendadas: no disponibles; el artefacto está pensado para ONNX Runtime Web y CPU.
- Cabe en GPU de consumo: sí, cualquier GPU con 2 GB o más podría cargar el modelo, aunque no es el escenario previsto por el autor.
- Opciones de despliegue: ONNX Runtime (CPU y Web), con los ficheros `model.onnx` y `tokenizer.json`; no se proporcionan pesos en safetensors, GGUF ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La atención eager sin caché KV implica recalcular toda la secuencia en cada paso, lo que penaliza la generación autorregresiva frente a una implementación con caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Context Lab GPT-2 (este) | 124 M | 1.024 | ONNX | MIT | Interpretabilidad en navegador |
| openai-community/gpt2 | 124 M | 1.024 | safetensors, PyTorch | MIT modificada | Modelo base original |
| DistilGPT-2 | 82 M | 1.024 | safetensors, PyTorch | MIT modificada | Variante destilada, más rápida |
| GPT-2 medium | 355 M | 1.024 | safetensors, PyTorch | MIT modificada | Mayor capacidad, más coste |

La comparación con alternativas de la misma categoría (exportaciones ONNX de GPT-2 para interpretabilidad) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una exportación, no un modelo mejorado: hereda todas las limitaciones de GPT-2 small, incluida la tendencia a generar texto incoherente en secuencias largas y a reproducir sesgos presentes en los datos de entrenamiento originales.
- Riesgo de alucinación alto: GPT-2 small no está alineado con instrucciones ni con preferencias humanas, y no incorpora RLHF ni DPO.
- Contexto limitado a 1.024 tokens; no admite entradas más largas.
- Sin caché KV: cada token generado requiere una pasada completa sobre la secuencia, lo que hace inviable su uso en generación de texto interactiva de baja latencia.
- Idiomas: no se declaran idiomas soportados; el rendimiento fuera del inglés es previsiblemente bajo.
- Licencia: MIT modificada de OpenAI; se permite uso comercial, pero OpenAI solicita indicar claramente que el contenido ha sido generado con GPT-2 y usarlo de forma responsable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 1 de diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- La model card no documenta evaluación de sesgos ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rainiew511/context-lab-gpt2
- Modelo base GPT-2 small: https://huggingface.co/openai-community/gpt2
- Repositorio Context Lab: https://github.com/rainiew511/context-lab
- Script de exportación: https://github.com/rainiew511/context-lab/blob/2e35491/tools/export.py
- Script de verificación: https://github.com/rainiew511/context-lab/blob/2e35491/tools/check.py
