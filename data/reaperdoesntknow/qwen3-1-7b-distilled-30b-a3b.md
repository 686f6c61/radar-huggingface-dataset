# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B

## Resumen

Qwen3-1.7B-Distilled-30B-A3B es un modelo de lenguaje causal de 1.700 millones de parametros (2.031M segun los metadatos del Hub) desarrollado por reaperdoesntknow (Reaperdoesntrun) en colaboracion con Convergent Intelligence LLC. Se trata de un ajuste fino por destilacion de conocimiento de Qwen/Qwen3-1.7B, que actua como estudiante, tomando como profesor a Qwen/Qwen3-30B-A3B-Instruct-2507. El objetivo es transferir capacidad de razonamiento STEM (matematicas, fisica, ingenieria, biologia) a un modelo lo suficientemente pequeno para ejecutarse en hardware de borde.

La aportacion tecnica principal es la "destilacion de conocimiento informada por discrepancia" (DISC v3), que pondera de forma adaptativa los tokens de la secuencia segun su divergencia KL entre profesor y estudiante. El entrenamiento se realizo sobre 6.122 muestras de cadena de pensamiento STEM procedentes de 10 conjuntos de datos especificos de dominio, con una longitud de contexto de entrenamiento de 1.024 tokens y precision bf16.

El modelo es relevante porque demuestra que tecnicas de ponderacion estructural del razonamiento pueden mejorar la calidad de las derivaciones en modelos de menos de 2.000 millones de parametros, un rango que cabe en GPUs de consumo. Su licencia Apache 2.0 permite uso comercial sin restricciones y esta disponible en formato safetensors para transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal language model (transformer decoder-only) |
| Parametros totales | 2.031.739.904 (~2,03 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 causal, un transformer decoder-only con atencion completa y 1.700 millones de parametros. El entrenamiento se realizo en una unica epoca sobre 6.122 muestras de cadena de pensamiento STEM (5.815 de entrenamiento y 307 de evaluacion) procedentes de 10 conjuntos de datos de 0xZee: fisica (2.254 muestras), algebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), ingenieria (574), mecanica clasica (343), mecanica teorica (307), fisica general (225), fisiologia (114) y biologia molecular (71), ademas de un conjunto de matematicas.

La metodologia DISC v3 combina tres componentes: (1) entropia cruzada ponderada por prueba, donde los tokens de la region de derivacion (entre las marcas "Proof:" y "Final Answer:") reciben un peso que decae linealmente de 2,5x a 1,5x durante el entrenamiento; (2) destilacion KL ponderada por discrepancia, en la que el operador de discrepancia discreta detecta saltos locales en la divergencia token a token para identificar los "pivotes de razonamiento" y amplificar su peso de destilacion 3,0x cuando superan la media mas 2 sigma; y (3) regularizacion por energia de discrepancia, que vigila la divergencia estructural a lo largo de la secuencia y anade un termino de perdida de peso 0,02. Ademas, se aplica suavizado DG-limit a los tokens del estudiante con entropia superior a la media mas 1 sigma, sustituyendo sus logits por la media de una ventana de 3 tokens antes de calcular la destilacion.

Los hiperparametros principales son: optimizador AdamW, learning rate 1,5e-5 con decaimiento coseno y 30 pasos de warmup, batch efectivo de 8 mediante acumulacion de gradientes (8 pasos), temperatura de destilacion 2,0, precision bf16 y pesos de perdida 0,55 para entropia cruzada, 0,45 para destilacion y 0,02 para energia de discrepancia. El profesor es Qwen/Qwen3-30B-A3B-Instruct-2507, un modelo MoE de 30.000 millones de parametros totales y 3.000 millones activos.

## Capacidades

- Generacion de texto autorregresiva en ingles.
- Razonamiento matematico y resolucion de problemas STEM con cadenas de pensamiento explicitas (estructura "Proof:" / "Final Answer:").
- Derivacion de fisica, ingenieria, biologia molecular, fisiologia, electromagnetismo, algebra lineal y ecuaciones diferenciales.
- Seguimiento de instrucciones conversacionales basicas.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso ni capacidades multimodales (vision o audio).
- El modelo base Qwen3 incorpora etiquetas think para modo de razonamiento, pero la model card no detalla si el ajuste preserva este comportamiento de forma completa.

## Casos de uso

- Tutoria STEM en linea: el modelo genera derivaciones paso a paso con estructura de prueba, adecuado para explicar ejercicios de fisica y matematicas a estudiantes con un presupuesto de inferencia minimo.
- Generacion asistida de soluciones en plataformas educativas: al entrenarse con cadenas de pensamiento de 10 dominios, puede producir explicaciones coherentes de algebra lineal o mecanica clasica en entornos tipo chatbot.
- Prototipado en dispositivos de borde: con ~2.000 millones de parametros y cuantizacion a 8 bits o 4 bits, puede desplegarse en portatiles o mini-PCs con GPU integrada para asistentes tecnicos offline.
- Autocompletado tecnico en editores: el modelo puede sugerir continuaciones de derivaciones matematicas o fisicas en cuadernos interactivos siempre que la ventana de 1.024 tokens sea suficiente.
- Generacion de conjuntos de datos sinteticos: puede usarse para ampliar datasets de CoT STEM en ingles dentro de pipelines de investigacion en destilacion.
- Clasificacion y resumen de explicaciones cientificas: al estar orientado a la estructura de derivacion, es util para normalizar explicaciones en formato prueba-conclusion en bases de conocimiento tecnicas.
- Aplicaciones conversacionales de bajo coste: como asistente de dudas cientificas sencillas con latencia baja en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB en bf16 o fp16 solo para pesos; unos 2,2 GB con cuantizacion 8 bits y 1,2-1,4 GB con cuantizacion 4 bits, mas la memoria de la cache KV segun la longitud de contexto.
- GPU recomendadas para produccion: NVIDIA A100 40 GB, H100 80 GB o L40S; incluso GPUs de 8-16 GB son suficientes gracias al tamano reducido del modelo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090, Apple Silicon con al menos 8 GB de memoria unificada.
- Opciones de despliegue: transformers (libreria nativa de publicacion), text-generation-inference (etiqueta text-generation-inference en el Hub), endpoints compatibles; otros runners como vLLM, llama.cpp u Ollama no estan documentados en la ficha para este modelo en concreto.
- Latencia y throughput estimados: no disponible (no se proporcionan medidas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B (este) | ~2,03 B | 1.024 tokens | Apache 2.0 | Hugging Face, transformers |
| Qwen/Qwen3-1.7B | ~1,7 B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | ~30 B totales, ~3 B activos | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos identificados en la informacion disponible; no se dispone de datos de rendimiento comparado para los tres.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- Ventana de contexto de entrenamiento de solo 1.024 tokens: no admite conversaciones largas ni documentos extensos sin degradacion.
- Riesgo de alucinacion en derivaciones STEM: aunque se prioriza la estructura de la prueba, no se documentan mecanismos de verificacion factual.
- Sesgos desconocidos: la model card no reporta evaluaciones de sesgos ni de seguridad.
- Entrenado con una unica epoca sobre ~6.122 muestras; el ajuste puede estar muy especializado en los dominios del dataset y generalizar peor fuera de ellos.
- El modelo no dispone de benchmarks publicados que respalden las mejoras declaradas frente al Qwen3-1.7B base.
- Licencia Apache 2.0: permite uso comercial sin restriccion conocida, pero se recomienda verificar el cumplimiento de la licencia del modelo base por parte del usuario.
- No existe documentacion sobre tool calling, agentes o modo de razonamiento explicito en la ficha publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Conjuntos de datos: 0xZee/dataset-CoT-Theoretical-Mechanics-307, 0xZee/dataset-CoT-Linear-Algebra-667, 0xZee/dataset-CoT-Electromagnetism-580, 0xZee/dataset-CoT-Molecular-Biology-71, 0xZee/dataset-CoT-Physiology-114, 0xZee/dataset-CoT-Classical-Mechanics-343, 0xZee/dataset-CoT-Differential-Equations-636, 0xZee/dataset-CoT-Physics-2254, 0xZee/dataset-CoT-Engineering-574, 0xZee/dataset-CoT-mathematics (todos en Hugging Face).
