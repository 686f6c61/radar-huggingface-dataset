# pruebagenai/phi4-mini-lector-lora

## Resumen

phi4-mini-lector-lora es un adaptador LoRA de 11,53 millones de parámetros entrenables (0,30 % del total) sobre el modelo base microsoft/Phi-4-mini-instruct, un transformer de 3,8 mil millones de parámetros desarrollado por Microsoft. Lo publica el usuario pruebagenai (Benjamín Grandón V. y Carla Maureira V.) en el contexto de la asignatura Generative AI 580694 de la Universidad de Concepción, como parte de un sistema multiagente de tres componentes (Lector, Verificador y Decisor) para el matching entre comprador y propiedad en avisos inmobiliarios chilenos.

El adaptador no genera texto libre ni razona: su única función es la extracción de información. Recibe un aviso inmobiliario en texto libre y devuelve un JSON con el fragmento literal de cada tema relevante (comuna, dormitorios, precio, arriendo, metro, paradero, estacionamiento, mascotas) junto con tres respuestas cerradas sobre mascotas. La interpretación, el cálculo y la decisión final quedan delegados a herramientas Python y a los otros dos agentes, que emplean el modelo base sin adaptador.

El interés del artefacto es doble: por un lado, demuestra un flujo de ajuste fino LoRA reproducible en hardware de consumo (un MacBook Air M4 de 16 GB, 202,5 minutos de entrenamiento) con cuantización de 8 bits en el entrenamiento y 4 bits en la inferencia; por otro, publica una evaluación honesta del sistema completo con casos de fallo documentados. La relevancia actual reside en que ejemplifica el patrón de especialización de un modelo pequeño para una tarea acotada y verificable, con métricas de sistema en lugar de métricas aisladas de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Phi-4-mini-instruct, familia phi3) |
| Parametros totales | 11.534.336 (adaptador); modelo base: 3,8 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador en float16 (GGUF); pesos base usados en Q4_K_M (Ollama) y 8 bits (MLX, entrenamiento) |
| Idiomas soportados | Español (variante de Chile, dominio inmobiliario) |
| Licencia | MIT |
| Formato de pesos | GGUF (lector-lora-f16.gguf, 23 MB) y MLX safetensors (mlx/adapters.safetensors) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA mediante mlx-lm 0.29.1 (MLX 0.29.3) sobre los pesos de mlx-community/Phi-4-mini-instruct-8bit (revisión 93b273a5497a4fcdcfb7ac00143565506b4f72e4). Los módulos adaptados son self_attn.qkv_proj, self_attn.o_proj, mlp.gate_up_proj y mlp.down_proj de las últimas 16 capas, con rango 16, escala 2,0, alpha 32 y dropout 0,05. El optimizador es AdamW con weight decay 0,01, tasa de aprendizaje 1,5e-4 con warmup de 20 pasos y decaimiento coseno hasta 1,5e-5, lote de 1 con acumulación de gradiente de 4. La pérdida se calcula solo sobre la respuesta (mask_prompt).

El conjunto de datos consta de 1.146 pares entrada→salida (1.038 de entrenamiento y 108 de validación), de los cuales 1.083 son avisos sintéticos con la salida correcta por construcción (fragmento marcado en cada frase) y 63 son salidas del propio Phi-4-mini base filtradas contra la anotación. Ningún modelo de mayor tamaño generó ni etiquetó datos, y se descartó todo ejemplo que compartiera ocho palabras seguidas con algún conjunto de evaluación. El entrenamiento cubrió 1.300 ejemplos (325 pasos, 1,25 épocas) con semilla 0 en 202,5 minutos, con un pico de 6,7 GB de memoria. La pérdida de validación pasó de 0,690 a 0,006 en el checkpoint publicado.

## Capacidades

- Extracción de información estructurada: devuelve un JSON con el fragmento literal del aviso que trata cada tema solicitado, sin parafrasear ni calcular.
- Temas cubiertos: comuna, dormitorios, precio, arriendo, metro, paradero, estacionamiento y mascotas, más tres respuestas cerradas sobre mascotas.
- Salida restringida por JSON Schema (generado por mensaje_lector en src/agents/orchestrator.py), lo que limita la forma de la respuesta.
- Rol especializado dentro de un sistema multiagente: no interpreta, no calcula y no decide; esas funciones corresponden a herramientas Python (anclar, comprobar, evaluar, ordenar) y a los agentes Verificador y Decisor.
- Soporte de tool calling: no disponible como capacidad propia del adaptador; la orquestación la realiza el sistema que lo envuelve.
- Capacidades multilingües: no disponibles; el adaptador está entrenado únicamente en español de Chile y en un dominio concreto.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Extracción de campos en avisos inmobiliarios: el adaptador recibe el texto del anuncio y devuelve los fragmentos literales de comuna, dormitorios, precio y arriendo, que después se anclan y comprueban con herramientas deterministas. Es adecuado porque la salida es verificable contra el texto original.
- Preprocesado para sistemas de matching comprador-propiedad: el JSON del Lector alimenta al agente Verificador y al Decisor, que aplican reglas y comparan con los requisitos del comprador. El adaptador reduce los errores de lectura que nacen en esta etapa (de 162 a 22 en el conjunto hard_test).
- Normalización de texto libre en pipelines de datos inmobiliarios: permite convertir avisos heterogéneos en registros estructurados antes de cargarlos en una base de datos o en un motor de búsqueda, manteniendo la trazabilidad al fragmento original.
- Despliegue local con Ollama: el Modelfile parte de phi4-mini:latest (Q4_K_M) y añade el adaptador GGUF de 23 MB, de modo que el sistema completo cabe en un portátil y no requiere GPU dedicada.
- Entrenamiento continuado con MLX: los archivos mlx/adapters.safetensors y mlx/adapter_config.json permiten seguir ajustando el adaptador en Apple Silicon, útil para añadir nuevos temas de extracción con el mismo esquema de datos.
- Auditoría y reproducción de experimentos: los archivos entrenamiento.json, loss.csv y SHA256SUMS documentan hardware, versiones, configuración, duración y hashes de los datos, lo que facilita replicar el ajuste o verificar que la evaluación se hizo con los pesos publicados.
- Docencia y prototipado de sistemas multiagente: sirve como ejemplo completo de especialización de un modelo pequeño para un rol acotado, con datos sintéticos, evaluación por sistema y análisis de fallos.

## Benchmarks y rendimiento

Resultados del sistema completo sobre hard_test (30 casos, 240 avisos), según la model card:

| Sistema | full_correct | Exactitud por aviso | Aprobación indebida | Rechazo falso |
|---|---|---|---|---|
| Agentes con el Lector base (E3) | 5/30 | 214/240 | 6/127 | 20/113 |
| Agentes con este adaptador | 16/30 | 225/240 | 8/127 | 7/113 |
| Lector base + 8 ejemplos few-shot (control) | 11/30 | 221/240 | 7/127 | 12/113 |

Los errores de lectura originados en el Lector bajan de 162 a 22. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra para el adaptador; el modelo base en Q4_K_M (Ollama) está pensado para ejecutarse en equipos de consumo. El adaptador añade 23 MB en float16.
- GPU recomendadas: no se especifican. El entrenamiento se realizó en un MacBook Air M4 de 16 GB con un pico de 6,7 GB de memoria; la inferencia evaluada se hizo con Ollama sobre el modelo base cuantizado a 4 bits.
- Cabe en GPU de consumo: sí, según la configuración descrita (modelo base de 3,8B en Q4_K_M más un adaptador de 23 MB).
- Opciones de despliegue: Ollama (flujo documentado con Modelfile), llama.cpp (formato GGUF) y MLX en Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phi4-mini-lector-lora | 11,53 M entrenables (base 3,8B) | no disponible | Extracción de información en avisos inmobiliarios chilenos | MIT | Hugging Face (122 descargas) |
| microsoft/Phi-4-mini-instruct | 3,8B | no disponible en la información | Instrucción general, multilingüe | MIT | Hugging Face |
| Lector base + few-shot (control del mismo estudio) | 3,8B | no disponible | Misma tarea sin ajuste | MIT | No publicado como artefacto independiente |

No se dispone de datos para comparar con otros adaptadores LoRA de extracción de información en español, ni con modelos especializados equivalentes. La comparación más informativa es interna al estudio: el adaptador supera al Lector base (16/30 frente a 5/30 en full_correct) y al control con eight ejemplos few-shot (16/30 frente a 11/30).

## Limitaciones y advertencias

- El adaptador se entrenó sobre los pesos en 8 bits y se evaluó sobre los de 4 bits (Q4_K_M) de Ollama; todos los resultados corresponden a esa configuración y no se ha medido el comportamiento en otras cuantizaciones.
- El dominio es estrecho: español de Chile, avisos inmobiliarios y un único prompt (prompts/lector/v1.md). Fuera de ese rol no se ha evaluado.
- Aprueba indebidamente 2 avisos más que el sistema base en hard_test: corta fragmentos de estacionamiento en la puntuación («Estacionamiento: no» en lugar de «no; hay estacionamiento en calle») y la herramienta posterior los lee mal sin marcar duda. El caso de fallo está documentado en docs/e4_finetuning.md.
- Riesgo de alucinación: el adaptador devuelve fragmentos literales, pero un fragmento mal delimitado puede propagar errores a las etapas posteriores sin señal de incertidumbre.
- Sesgos conocidos: no se documentan sesgos específicos más allá de la variante dialectal y el dominio de entrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base conserva su propia licencia (MIT según la información disponible) y debe verificarse por separado.
- Los datos de entrenamiento son mayoritariamente sintéticos (1.083 de 1.146 pares), lo que puede limitar la generalización a avisos reales con formatos no representados.
- El adaptador no es un modelo autónomo: requiere el prompt, el JSON Schema y las herramientas del repositorio para funcionar según lo evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pruebagenai/phi4-mini-lector-lora
- Repositorio del proyecto (código, datos, trazas y evaluación): https://github.com/benjamin-cpu-alt/Generative-AI-UdeC
- Documentación del ajuste fino: https://github.com/benjamin-cpu-alt/Generative-AI-UdeC/blob/main/docs/e4_finetuning.md
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Pesos base en 8 bits para MLX: https://huggingface.co/mlx-community/Phi-4-mini-instruct-8bit
- Modelo base en Ollama: https://ollama.com/library/phi4-mini
