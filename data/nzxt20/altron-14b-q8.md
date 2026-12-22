# nzxt20/altron-14b-q8

## Resumen

Altron 14B Q8 es un ajuste fino de Qwen3-14B desarrollado por el equipo del proyecto Altron (usuario nzxt20) para funcionar como el "cerebro" local de un asistente de voz personal para macOS. El modelo se ha entrenado con LoRA sobre Qwen3-14B en un Mac usando MLX, y se distribuye en dos formatos: GGUF Q8_0 para usar con Ollama y un directorio MLX Q8 para inferencia nativa en Apple Silicon, además de permitir aprendizaje local nocturno.

El objetivo es un asistente conversacional breve y directo, con soporte de ruso, uzbeko e inglés, orientado a comandos de voz, identidad del asistente y razonamiento ligero. Es relevante en el ecosistema de IA local en macOS porque demuestra un flujo completo de ajuste fino y despliegue (LoRA + MLX + GGUF/Ollama) ejecutable en equipos de consumo con 32 GB de RAM unificada, sin depender de la nube.

El modelo tiene 14.768.307.200 parámetros (14,77 B), hereda la arquitectura y la ventana de contexto de Qwen3-14B y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de Qwen3-14B (fine-tune con LoRA) |
| Parametros totales | 14.768.307.200 (14,77 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-14B; no se indica en la ficha) |
| Tipos de cuantizacion | Q8_0 (GGUF y MLX Q8); existe una version Q4 en nzxt20/altron-14b |
| Idiomas soportados | Ruso, uzbeko, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0), safetensors/MLX (directorio mlx-q8) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer denso de 14,77 B parámetros, y se ajusta mediante LoRA de rango 32 con escala 2,0 aplicado a las proyecciones q/k/v/o y mlp.down_proj en las 40 capas. El entrenamiento se realizó con `mlx_lm lora` sobre Qwen3-14B en cuantización Q8, con learning rate 1e-4 con decaimiento coseno, batch 2 y longitud máxima 768. El mejor checkpoint según pérdida de validación se fusionó a media fuerza (escala 1,0). El script de entrenamiento está en `tools/own_brain_public.py` del repositorio de Altron.

Los datos de entrenamiento son exclusivamente abiertos y suman aproximadamente 4.450 filas: tareas de razonamiento de BIG-bench resueltas y verificadas con Qwen3-14B local (~700), TruthfulQA (~260), pares de preguntas y respuestas de Wikipedia en ruso generados por Qwen3 (~1.800), pares de frases uzbeko-ruso de Tatoeba (~370), instrucciones de código de bigcode/self-oss-instruct-sc2-exec-filter-50k y nvidia/OpenCodeInstruct (~370), respuestas de modelos profesor abiertos como NVIDIA Nemotron y Qwen (~300), preguntas generales de Qwen3-8B (~100) y datos propios de identidad de Altron, comandos de voz y plantillas aritméticas (~550). No se usaron datos personales ni salidas de Claude, GPT, Gemini o Grok. Se realizó un escaneo de nombres, correos, teléfonos, rutas y claves en todas las filas (0 coincidencias) y una prueba de sondeo sobre el propietario del modelo.

## Capacidades

- Generación de texto conversacional con estilo de asistente de voz: respuestas breves y directas.
- Razonamiento ligero y resolución de tareas de lógica, aritmética y crítica, evaluadas con un banco propio de 114 tareas (94/114 resueltas en Q8).
- Multilingüe en ruso, uzbeko e inglés, con cambio de idioma según la pregunta (uzbeko a preguntas en uzbeko, inglés a preguntas en inglés).
- Conocimiento factual derivado de Wikipedia en ruso, con énfasis en temas enciclopédicos.
- Generación de código e instrucciones de programación, procedente de datasets de código abiertos.
- Identidad de asistente y manejo de comandos de voz propios del proyecto Altron.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el pipeline `text-generation`.
- Integración con Ollama mediante el `Modelfile` incluido.
- Capacidad de aprendizaje local nocturno mediante el directorio MLX incluido (según la ficha del autor).

## Casos de uso

- Asistente de voz personal en macOS: el modelo actúa como cerebro local de Altron, gestionando comandos de voz, identidad del asistente y respuestas breves sin salida a la nube, ejecutándose en Macs con 32 GB o más de RAM unificada.
- Atención conversacional en ruso y uzbeko: útil para usuarios que alternan entre ambos idiomas, con respuestas en el idioma de la pregunta, gracias a los pares de Tatoeba y a los datos de Wikipedia en ruso.
- Consultas enciclopédicas en ruso: responde preguntas factuales sobre temas de Wikipedia en ruso, adecuado para un asistente doméstico que resuelve dudas generales sin conexión.
- Generación y asistencia de código: las instrucciones de código de bigcode y OpenCodeInstruct permiten usar el modelo para sugerencias de programación en un entorno local, integrable en flujos de desarrollo en macOS.
- Evaluación de razonamiento y lógica en local: el banco de 114 tareas y el banco general de 232 preguntas permiten usar el modelo como referencia para comparar ajustes finos en hardware de consumo.
- Aprendizaje y personalización local: el directorio MLX permite ejecutar ciclos de entrenamiento nocturno locales, de modo que el asistente se adapte a las peticiones del usuario sin enviar datos fuera del equipo.
- Despliegue vía Ollama en estaciones de trabajo Apple: el `Modelfile` y el GGUF Q8_0 permiten levantar el modelo con `ollama create` y `ollama run` en Macs de 32 GB o más, como alternativa local a APIs en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en el mismo Mac con `qwen3:14b` local como juez (puntuación de 0 a 10 por respuesta). Ninguna pregunta de los bancos está en el conjunto de entrenamiento.

| Modelo | Banco general (232 preguntas, /2320) | Banco de lógica (114 tareas, /1140) |
|---|---|---|
| Qwen3-14B (base, Ollama `qwen3:14b`) | No disponible | 968 (85 %) |
| altron-14b (build privado del autor, r2h) | 1742 | 969 (85 %) |
| altron-14b Q8 (este modelo) | No disponible | 982 (86 %), 94/114 resueltas |
| altron-14b Q4 (este modelo, versión Q4) | 1754 | 997 (87 %) — aritmética 34/35, lógica 26/28, crítica 23/26, creativa 11/25 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el autor indica que la versión Q8 está pensada para Macs con 32 GB o más de RAM unificada; los archivos Q8_0 GGUF y MLX Q8 ocupan aproximadamente 15,7 GB cada uno. Para Macs de 16 GB recomienda la versión Q4 (nzxt20/altron-14b).
- GPU recomendadas: Apple Silicon con 32 GB o más de memoria unificada (el entrenamiento y la inferencia se realizaron en un Mac con MLX). No se especifican modelos concretos de chip.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 32 GB o más; en GPUs NVIDIA de consumo no se indica compatibilidad, aunque el formato GGUF Q8_0 puede ejecutarse con llama.cpp en función de la VRAM disponible (no confirmado por el autor).
- Opciones de despliegue: Ollama (mediante el `Modelfile` incluido), MLX (directorio `mlx-q8/`), y GGUF con llama.cpp por compatibilidad de formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (banco de lógica del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altron-14b Q8 (este modelo) | 14,77 B | No disponible | 982/1140 (86 %), 94/114 resueltas | Apache 2.0 | Hugging Face (GGUF Q8_0 y MLX Q8) |
| Qwen3-14B (base) | 14,77 B | No disponible en la ficha | 968/1140 (85 %) | Apache 2.0 | Hugging Face, Ollama (`qwen3:14b`) |
| altron-14b Q4 (versión Q4) | 14,77 B | No disponible | 997/1140 (87 %) en banco de lógica; 1754/2320 en banco general | Apache 2.0 | Hugging Face (nzxt20/altron-14b) |

## Limitaciones y advertencias

- Riesgo de alucinación: el autor advierte que el modelo puede equivocarse, especialmente en eventos recientes y cifras exactas, y que puede inventar detalles sobre el usuario (ciudad, teléfono) si se le pregunta, ya que no tiene acceso a datos personales salvo que la memoria de Altron los proporcione.
- Estilo de asistente de voz: las respuestas son breves, lo que limita su uso en tareas que requieran explicaciones extensas o razonamiento detallado.
- Cobertura lingüística limitada a ruso, uzbeko e inglés; el rendimiento en otros idiomas no está documentado.
- Datos de Wikipedia en ruso bajo CC BY-SA 4.0: si se redistribuye el conjunto de datos derivado, deben mantenerse la atribución y la misma licencia. Los pesos del modelo se publican bajo Apache 2.0.
- Sesgos potenciales derivados de los datasets de origen (BIG-bench, TruthfulQA, Wikipedia en ruso, Tatoeba, datasets de código) y de las salidas de los modelos profesor utilizados (Qwen3, NVIDIA Nemotron).
- El modelo se ha validado con un banco propio y un juez local (`qwen3:14b`), no con benchmarks estándar independientes; los resultados deben interpretarse con cautela.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 22 de diciembre de 2026; se trata de un modelo reciente y poco validado por la comunidad.
- La longitud de contexto no se indica en la ficha; conviene verificar la de Qwen3-14B antes de usarlo en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/nzxt20/altron-14b-q8
- Versión Q4: https://huggingface.co/nzxt20/altron-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio del proyecto Altron: https://github.com/Nzxt20/altron
- Dataset BIG-bench: https://github.com/google/BIG-bench
- Dataset TruthfulQA: https://github.com/sylinrl/TruthfulQA
- Dataset Tatoeba: https://tatoeba.org
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Wikipedia en ruso: https://ru.wikipedia.org
