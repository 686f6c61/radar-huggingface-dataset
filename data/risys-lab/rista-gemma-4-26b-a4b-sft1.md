# RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT1

## Resumen

RISTA-Gemma-4-26B-A4B-SFT1 es un checkpoint intermedio del pipeline de entrenamiento RISTA (Robust Intelligence Security Threat Analysis), desarrollado por RISys-Lab (Khalifa University, Emiratos Arabes Unidos) por Naufal Suryanto y Muzammal Naseer. Se trata de un ajuste fino de `google/gemma-4-26B-A4B-it` especializado en inteligencia de amenazas ciberneticas (cyber threat intelligence, CTI), entrenado en cuatro etapas: mid-training (MT), primer ajuste supervisado (SFT1), segundo ajuste supervisado con trazas de razonamiento (SFT2) y aprendizaje por refuerzo con GRPO (RL). Este repositorio corresponde a la segunda etapa (SFT1).

El modelo parte de una arquitectura Gemma 4 de tipo Mixture-of-Experts (MoE) con 26B parametros totales y aproximadamente 4B activos, segun indica el sufijo A4B del identificador, y es multimodal (pipeline image-text-to-text). En SFT1 se entrenó con 301.203 filas de respuestas CTI cortas y directas con el modo de razonamiento desactivado ("thinking off"), partiendo del checkpoint de mid-training. Se distribuye para investigacion sobre las etapas del pipeline; para aplicaciones se recomienda el modelo final RISTA.

La relevancia de este checkpoint es metodologica: permite reproducir y analizar como evoluciona un modelo de razonamiento hacia un especialista en CTI etapa por etapa, con datos de entrenamiento publicos en `RISys-Lab/RISTA-Datasets`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4, Mixture-of-Experts (MoE) multimodal |
| Parametros totales | 25.805.936.206 (~26B) |
| Parametros activos | ~4B (indicado por el sufijo A4B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0, con la licencia de Gemma 4 como referencia |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-26B-A4B-it`: un transformer Mixture-of-Experts multimodal con unos 25,8B parametros totales y aproximadamente 4B activos por token (segun el sufijo A4B del nombre). Mantiene el tokenizer y la plantilla de chat de la release RISTA, que activa el razonamiento por defecto. Los pesos estan en bfloat16 y el tamano del repositorio es de 51,6 GB.

El entrenamiento de RISTA consta de cuatro etapas de ajuste fino completo sobre texto: (1) MT, mid-training con texto del dominio CTI mas replay general (591.333 filas de chat, 1 epoca); (2) SFT1, ajuste supervisado sobre 301.203 filas de respuestas CTI cortas y directas con razonamiento desactivado (1 epoca), que es este checkpoint; (3) SFT2, ajuste supervisado sobre 92.500 filas con trazas de razonamiento (2 epocas); y (4) RL con GRPO y recompensas verificables (200 pasos), que produce el modelo final RISTA. El entrenamiento se realizo con Halo 1.3.0 en el marco de la White Circle Halo Competition (pista ft-gemma). Los conjuntos de datos de todas las etapas son publicos en `RISys-Lab/RISTA-Datasets`.

## Capacidades

- Generacion de texto y respuestas conversacionales en el dominio de inteligencia de amenazas ciberneticas (CTI).
- Capacidad multimodal de entrada texto-imagen heredada del modelo base (pipeline image-text-to-text), aunque el ajuste se realizo integramente sobre texto.
- Respuestas CTI cortas y directas con el razonamiento desactivado (modo para el que fue entrenado en esta etapa).
- Soporte de la plantilla de chat de Gemma 4 con etiquetas think para el modo de razonamiento (activo por defecto en la plantilla).
- Capacidades generales heredadas de Gemma 4 26B-A4B-it (razonamiento, codigo, matematicas), aunque el autor advierte que no es un asistente de proposito general.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas especificamente para este checkpoint.
- Multilingue: solo ingles declarado.

## Casos de uso

- Analisis de indicadores de compromiso (IoC): el modelo puede recibir hashes, direcciones IP, dominios o reglas YARA y devolver respuestas CTI directas y concisas, gracias al ajuste SFT1 sobre 301.203 filas de respuestas cortas en el dominio.
- Triaje de alertas de seguridad: integrado en pipelines SOC para clasificar y resumir alertas en un turno, aprovechando que SFT1 fue entrenado para responder sin trazas de razonamiento y con baja latencia de generacion.
- Enriquecimiento de informes de amenazas: dado un texto de inteligencia, el modelo puede extraer y resumir tacticas, tecnicas y procedimientos (TTP) en formato conversacional.
- Investigacion sobre etapas de post-entrenamiento: como checkpoint intermedio publico, permite estudiar el efecto del SFT1 frente a MT, SFT2 y RL, con datos y benchmark publicos (`RISTA-Benchmark`).
- Base para experimentos de ajuste adicional: al estar bajo Apache 2.0 y en safetensors con transformers, se puede partir de el para nuevos ajustes en subdominios CTI.
- Evaluacion comparativa de modelos especializados: util como referencia en estudios que miden la contribucion del modo de razonamiento (thinking on/off) en tareas CTI.
- Procesamiento de capturas o diagramas de infraestructura: al conservar la capacidad image-text-to-text del modelo base, puede recibir imagenes junto con texto, aunque el autor no documenta rendimiento especifico en esta modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que este checkpoint no fue evaluado en la suite publica completa con tres semillas y remite al modelo final RISTA para resultados. Existe un benchmark publico en `https://huggingface.co/datasets/RISys-Lab/RISTA-Benchmark`, pero no se incluyen cifras en la model card de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 25,8B parametros en bfloat16, los pesos ocupan aproximadamente 51,6 GB, por lo que la inferencia en precision completa requiere al menos ~52 GB de VRAM mas memoria para el contexto y activaciones.
- GPU recomendadas: no documentadas por el autor. Por tamano de pesos, encajan GPU de 80 GB (A100, H100) en bfloat16; en cuantizacion de 8 bits o 4 bits (no publicada en el repo) cabria en GPU consumer de 24 GB como la RTX 4090, aunque no hay pesos cuantizados oficiales listados.
- Cabe en consumer GPU: no en bfloat16; solo con cuantizacion externa no oficial.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags del Hub; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Ajustes de muestreo recomendados por el autor: temperature 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Estado |
|---|---|---|---|---|---|
| RISTA-Gemma-4-26B-A4B-SFT1 (este) | ~25,8B totales / ~4B activos | no disponible | CTI, etapa intermedia SFT1 | Apache 2.0 (licencia Gemma 4) | Checkpoint intermedio, 61 descargas |
| RISTA-Gemma-4-26B-A4B | ~25,8B totales / ~4B activos | no disponible | CTI, modelo final tras RL | Apache 2.0 (licencia Gemma 4) | Recomendado para aplicaciones |
| google/gemma-4-26B-A4B-it | ~25,8B totales / ~4B activos | no disponible | Asistente general multimodal | Licencia Gemma 4 | Modelo base oficial |
| RISTA-Gemma-4-26B-A4B (etapas MT, SFT2) | ~25,8B totales / ~4B activos | no disponible | CTI, etapas intermedias | Apache 2.0 (licencia Gemma 4) | Checkpoints de investigacion |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; el autor remite a RISTA y a `RISTA-Benchmark` para evaluaciones.

## Limitaciones y advertencias

- Con el razonamiento activado (thinking on), este checkpoint a menudo deja la respuesta final dentro del texto de razonamiento y devuelve una respuesta vacia o parcial; extraer la respuesta solo del campo de respuesta subestima su rendimiento. Conviene desactivar el modo think o extraer la respuesta del bloque de razonamiento.
- Fue entrenado para responder de forma directa con el razonamiento desactivado y no es un asistente de proposito general: su uso fuera del dominio CTI puede degradar la calidad.
- No fue evaluado en la suite publica completa con tres semillas; las cifras de rendimiento de este checkpoint no estan publicadas.
- Es un checkpoint intermedio liberado para investigacion sobre las etapas de entrenamiento; para aplicaciones el autor recomienda el modelo final RISTA.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de lenguaje especializado, persiste el riesgo habitual de generar informacion CTI incorrecta.
- Limitacion de idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 con la pagina de licencia de Gemma 4 como referencia; conviene revisar los terminos de Gemma 4 para uso comercial.
- En produccion, verificar la extraccion de respuestas cuando la plantilla de chat active el razonamiento por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT1
- RISTA (modelo final recomendado): https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper o writeup: https://rista-cyber-threat-intelligence.lovable.app
- Codigo: https://github.com/RISys-Lab/RISTA
- Rama de competicion Halo: https://github.com/naufalso/halo/tree/ft-gemma
- Coleccion: https://huggingface.co/collections/RISys-Lab/rista-robust-intelligence-security-threat-analysis
- Datasets: https://huggingface.co/datasets/RISys-Lab/RISTA-Datasets
- Benchmark: https://huggingface.co/datasets/RISys-Lab/RISTA-Benchmark
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
