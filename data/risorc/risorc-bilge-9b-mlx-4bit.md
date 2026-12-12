# risorc/risorc-Bilge-9B-MLX-4bit

## Resumen

risorc-Bilge-9B-MLX-4bit es una cuantización comunitaria no oficial del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación en informática y electrónica del consejo científico y tecnológico de Turquía). El modelo original es un transformer de 9.031.693.312 parámetros (aproximadamente 9B) orientado a generación de texto en turco e inglés. Esta variante concreta ha sido convertida al formato MLX y cuantizada a 4 bits con mlx-lm 0.32.2 para su ejecución en Apple Silicon.

El modelo es un modelo base puro: no ha sido ajustado con instrucciones ni dispone de plantilla de chat, por lo que su función es la continuación de texto a partir de un prompt. No se realizó entrenamiento ni fine-tuning adicional durante la cuantización; únicamente conversión de formato y reducción de precisión. El repositorio ocupa 5,1 GB y requiere un mínimo de 8 GB de memoria unificada en Mac (16 GB recomendados para mayor comodidad).

Su relevancia radica en que permite ejecutar un modelo de 9B parámetros en hardware de consumo Apple con un rendimiento medido de 20,7 tokens por segundo en un Mac mini M4 de 16 GB, con un pico de memoria de 5,1 GB. Es una opción práctica para desarrolladores que trabajan en ecosistema Apple y necesitan un modelo de lenguaje turco-inglés local, sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen3, segun tag `qwen3`); no se detalla configuracion interna |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica variantes 3, 4, 5, 6, 8 bits y mixta 4-6 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original mas alla de la etiqueta `qwen3` en los tags del repositorio, lo que sugiere que Bilge-9B-base sigue el diseño de la familia Qwen3 (transformer denso con atención estándar). No se especifican el número de capas, dimensiones ocultas, número de cabezas de atención ni la longitud de contexto nativa. Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Respecto a esta variante concreta, la model card indica explícitamente que no se realizó entrenamiento ni fine-tuning: el proceso consistió en conversión de formato a MLX y cuantización a 4 bits con `mlx_lm convert -q` usando mlx-lm 0.32.2. Las secuencias comienzan con el token BOS `<|im_start|>` (id 0) y el fin de texto es `<|im_end|>` (id 1). El autor advierte que para números, código y formatos few-shot no debe aplicarse penalización por repetición, ya que con `repetition_penalty=1.1` la puntuación en GSM8K-TR cayó de 57,5 a menos de 1.

## Capacidades

- Generación de texto por continuación: al ser un modelo base, completa texto a partir de un prompt sin seguir instrucciones de forma nativa.
- Razonamiento y conocimiento general en turco e inglés, evaluado mediante ARC-TR, HellaSwag-TR y PIQA-TR.
- Razonamiento matemático básico en turco, evaluado con GSM8K-TR (56,00 en el subconjunto de 150 ítems).
- Capacidad de few-shot: la model card recomienda incluir ejemplos en el prompt para tareas de pregunta-respuesta.
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento explícito ni etiquetas think documentadas.
- No dispone de capacidades de visión ni audio.
- No dispone de plantilla de chat ni soporte nativo de agentes multi-paso.

## Casos de uso

- Generación de texto en turco en local sobre Mac: el modelo permite producir y completar texto en turco sin conexión a servicios en la nube, con 5,1 GB de memoria y 20,7 tokens/s en un Mac mini M4, adecuado para prototipado y herramientas de escritura.
- Evaluación de modelos base en Apple Silicon: investigadores que necesiten comparar el comportamiento de un modelo de 9B cuantizado a 4 bits frente a otras precisiones (3, 5, 6, 8 bits o mixta) pueden usar esta variante junto con el dataset de benchmarks publicado por el autor.
- Completado de código y texto técnico en inglés: al ser un modelo base entrenado también en inglés, puede usarse para autocompletar documentación o fragmentos de código mediante continuación de texto, siempre sin penalización por repetición.
- Tareas de few-shot prompting: clasificación de texto, extracción de entidades o respuesta a preguntas en turco pueden abordarse incluyendo ejemplos en el prompt, aprovechando la naturaleza base del modelo.
- Investigación lingüística del turco: el modelo sirve para estudiar distribuciones de probabilidad y coherencia en texto turco, con métricas publicadas de perplejidad (23,81 en el subconjunto de 150 ventanas).
- Base para fine-tuning posterior: aunque esta variante está cuantizada y no es ideal para entrenamiento, el modelo original Bilge-9B-base puede servir como punto de partida para ajustes supervisados en dominios específicos del turco.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local en un Mac, permite procesar texto sensible sin enviar datos a terceros.

## Benchmarks y rendimiento

Datos medidos por el autor en un subconjunto de 150 ítems por tarea en un Mac mini M4 de 16 GB. El autor advierte que no deben compararse con cifras de conjuntos completos de otros formatos, solo entre variantes MLX.

| Benchmark | MLX-4bit | MLX-3bit | MLX-5bit | MLX-6bit | MLX-8bit | MLX-mixed-4-6 |
|---|---:|---:|---:|---:|---:|---:|
| ARC-TR | 68,00 | n/m | 66,00 | 67,33 | 65,33 | 65,33 |
| HellaSwag-TR | 67,33 | n/m | 70,00 | 68,00 | 70,67 | 70,00 |
| PIQA-TR | 76,67 | n/m | 78,00 | 80,67 | 79,33 | 78,00 |
| GSM8K-TR | 56,00 | n/m | 53,33 | 55,33 | 57,33 | 52,67 |
| Perplejidad (tr) | 23,81 | n/m | 19,27 | 18,57 | 18,35 | 18,85 |
| Tamaño (GB) | 5,09 | 3,96 | 6,22 | 7,35 | 9,61 | 5,52 |
| Tokens/s (gen) | 20,7 | 26,4 | 17,3 | 14,9 | 11,3 | 19,1 |
| Memoria pico (GB) | 5,1 | 4,0 | 6,3 | 7,4 | 9,6 | 5,6 |

No se han publicado resultados de benchmarks del modelo base original en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,1 GB de pico en inferencia con cuantización 4 bits; mínimo 8 GB de memoria en Mac, 16 GB recomendados.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Los datos de rendimiento publicados corresponden a un Mac mini M4 de 16 GB.
- No está diseñado para GPUs NVIDIA ni CUDA; requiere el framework MLX.
- Cabe en cualquier Mac con 8 GB o más de memoria unificada; con 16 GB se obtiene margen para el sistema y otras aplicaciones.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python `mlx_lm.load`/`generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 20,7 tokens/s de generación y 5,1 GB de memoria pico en Mac mini M4 de 16 GB.
- Latencia: no disponible de forma explícita; puede inferirse del throughput en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| risorc-Bilge-9B-MLX-4bit | 9,03B | no disponible | bilge-community-1.0 | MLX safetensors 4-bit | Cuantizacion comunitaria para Apple Silicon |
| risorc-Bilge-9B-MLX-8bit | 9,03B | no disponible | bilge-community-1.0 | MLX safetensors 8-bit | Misma familia, mayor precision, 9,61 GB, 11,3 tok/s |
| risorc-Bilge-9B-MLX-3bit | 9,03B | no disponible | bilge-community-1.0 | MLX safetensors 3-bit | Menor huella (3,96 GB), 26,4 tok/s, sin benchmarks publicados |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | bilge-community-1.0 | safetensors (original) | Modelo base original de TÜBİTAK BİLGEM |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: no ha sido creada, probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Es un modelo base sin plantilla de chat: no sigue instrucciones de forma nativa y requiere few-shot para tareas de pregunta-respuesta.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas de mitigacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas limitados a turco e inglés; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar tareas de contexto largo.
- La licencia bilge-community-1.0 (Apache-2.0 con terminos adicionales) incluye condiciones de uso aceptable que afectan al uso comercial; es necesario revisar LICENSE, NOTICE y TRADEMARK.md.
- "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM y solo puede usarse para identificar el origen del modelo.
- Para números, código y few-shot no debe usarse penalización por repetición: con 1.1 la puntuación GSM8K-TR cayó de 57,5 a menos de 1.
- Los benchmarks publicados corresponden a subconjuntos de 150 ítems y no son comparables con cifras de conjuntos completos.
- Solo funciona en Apple Silicon mediante MLX; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-4bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante MLX-3bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-3bit
- Variante MLX-5bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-5bit
- Variante MLX-6bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-6bit
- Variante MLX-8bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-8bit
- Variante MLX-mixed-4-6: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-mixed-4-6
- Coleccion de cuantizaciones del autor: https://huggingface.co/risorc
- Dataset de benchmarks de cuantizacion: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
