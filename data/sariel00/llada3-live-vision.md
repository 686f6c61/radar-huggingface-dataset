# Sariel00/LLaDA3-Live-Vision

## Resumen

LLaDA3-Live-Vision es una extensión visual experimental de código abierto para el modelo LLaDA3.0-Live de inclusionAI, publicada por el usuario comunitario Sariel00. Su propósito es dotar a un modelo de lenguaje con capacidad duplex (escucha y habla con control nativo de turnos) de la habilidad de responder preguntas sobre imágenes, tanto por escrito como en preguntas habladas.

El proyecto consta de dos adaptadores independientes (uno para entrada de texto y otro para entrada de voz) que congelan el modelo de lenguaje y el codificador de audio originales. El presupuesto visual por defecto es de 64 tokens por imagen, ampliable a 256 sin cambiar pesos. El modelo base es inclusionAI/LLaDA3.0-Live, con capas visuales iniciales tomadas de openbmb/MiniCPM-V-4.7-1B.

Es relevante por su carácter experimental y por explorar la integración de visión en arquitecturas duplex con licencia MIT + NO CLAUDE, un marco permisivo pero con restricciones específicas sobre cláusulas anticompetitivas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre LLaDA3.0-Live (duplex) + torre visual MiniCPM-V-4.7-1B |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (inferencia de referencia en BF16) |
| Idiomas soportados | inglés, chino |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE, source-available) |
| Formato de pesos | safetensors (adaptadores), PyTorch para runtime |

## Arquitectura y entrenamiento

El modelo se compone de dos adaptadores separados que operan sobre el LLaDA3.0-Live completo (con el LLM y el codificador de audio congelados) y reutilizan las capas visuales tempranas de MiniCPM-V-4.7-1B como torre de visión. Cada archivo de pesos incluye una cola visual ajustada, parámetros de merger, proyección y embeddings de frontera de imagen. El adaptador `text.safetensors` sirve para preguntas escritas y el adaptador `duplex.safetensors` se encarga de la rama visual para preguntas habladas, manteniendo el control nativo de turnos en L5-F.

La entrada visual es un único lienzo de 448 × 448. El presupuesto por defecto es de 64 tokens visuales; la ruta de 256 tokens omite el merge espacial intermedio sin modificar los pesos. No se utilizó LoRA sobre el lenguaje. No se proporcionan datos sobre volumen de entrenamiento, composición del dataset ni si hubo RLHF o DPO; el autor describe el proyecto como una evaluación y extensión experimental más que como un entrenamiento a gran escala.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre una imagen en una sola pregunta.
- Generación de texto corto y respuestas breves en inglés y chino.
- Preguntas habladas sobre imagen mediante entrada WAV, con control de turnos nativo (escucha, habla, finalización) del upstream Live.
- Detección de petición explícita de imagen mediante prefijo de audio SenseVoice de 1,6 s o puerta de palabras clave configurable.
- Funcionamiento en modo duplex: sesión nativa independiente gestiona turnos y sesión visual independiente provee tokens de respuesta.
- No incluye síntesis de voz; la salida es texto.
- No soporta tool calling, agentes ni razonamiento multi-paso según la documentación.

## Casos de uso

- Evaluación de integración de visión en modelos duplex: útil para investigación sobre sistemas que alternan audio y texto con control de turnos y necesitan describir imágenes.
- Asistentes accesibles para usuarios ciegos o con baja visión: responder oralmente "¿qué color tiene el ojo del pájaro?" en inglés o chino con 64 tokens por imagen.
- Prototipos de atención al cliente multimodal de bajo coste: el adaptador de texto permite VQA rápida con presupuesto reducido sin reentrenar el LLM base.
- Investigación en presupuestos de tokens visuales: el doble modo 64/256 con pesos compartidos permite estudiar el impacto del presupuesto visual en tareas VQA.
- Demos interactivas con control de turno por voz: el modo duplex permite validar detección de petición visual hablada y generación de respuesta.
- Evaluación de licencias source-available en producción: útil como referencia para proyectos que quieren cumplir MITNC-1.0 y comparar su viabilidad.
- Conjuntos de datos sintéticos de VQA bilingües: generación de respuestas cortas en inglés y chino para tareas de evaluación interna.

## Benchmarks y rendimiento

| Tarea | Este proyecto · 64 tokens | Este proyecto · 256 tokens | Qwen3.5-0.8B · 64 tokens |
|---|---:|---:|---:|
| RealWorldQA · inglés | 406/765 (53,07 %) | 422/765 (55,16 %) | 393/765 (51,37 %) |
| VQAv2 dev subset · inglés | 295/512 (57,62 %) | 312/512 (60,94 %) | 292/512 (57,03 %) |
| Preguntas habladas explícitas · mandarín | 95/144 (65,97 %) | 94/144 (65,28 %) | 90/144 (62,50 %) |

Las cifras son evaluaciones del proyecto, no puntuaciones oficiales de leaderboard. La ruta de 256 tokens frente a 64 no mejora el test hablado (intervalo de confianza al 95 % para la diferencia: −6,94 a +5,56 puntos). Qwen3.5-0.8B usó entradas de 256×256 para 64 tokens; a 448×448 obtuvo 56,34 % y 61,33 % en las dos pruebas de texto.

## Requisitos de hardware

- GPU CUDA con soporte BF16; entorno de referencia: Linux, Python 3.11, RTX 5090.
- Repo de adaptadores: 0,7 GB; requiere además descargar los checkpoints upstream LLaDA3.0-Live (`thinker/*`) y MiniCPM-V-4.7-1B (`model.safetensors`).
- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser BF16 con un LLM y torre visual, cabe esperar varios GB, pero no se aporta cifra.
- Opciones de despliegue: runtime Thinker upstream de LLaDA3.0-Live, PyTorch con `demo.py`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que la latencia extremo a extremo necesita más evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RealWorldQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sariel00/LLaDA3-Live-Vision | no disponible | no disponible | 53,07 % (64 tok) / 55,16 % (256 tok) | MITNC-1.0 | Hugging Face |
| Qwen3.5-0.8B | 0,8B (nombre) | no disponible | 51,37 % (64 tok) | no disponible | Hugging Face |
| MiniCPM-V-4.7-1B | 1B (nombre) | no disponible | no disponible | no disponible | Hugging Face |

Nota del autor: puntuaciones similares en estas tareas no establecen equivalencia general, igual tamaño ni igual cómputo.

## Limitaciones y advertencias

- Proyecto experimental de comunidad: no es un release oficial de inclusionAI.
- Solo dos idiomas documentados (inglés y chino); no se mencionan otros.
- Sin cuantización publicada ni mediciones de latencia; la inferencia de referencia exige BF16 en GPU CUDA.
- En la prueba hablada de 256 tokens no hubo mejora; el resultado empeoró ligeramente (95/144 → 94/144).
- La puerta de palabras clave falló en 24/24 peticiones sin indicio visual; con visión siempre activa, 16 se respondieron correctamente.
- No se incluye sintetizador de voz; las salidas son texto.
- Referencias de seguimiento, interrupciones durante descripciones, micrófonos en directo y latencia extremo a extremo están sin evaluar.
- Licencia MITNC-1.0 con exclusiones (Section 2): revisar antes de uso o redistribución comercial; los proyectos upstream conservan sus licencias (Apache 2.0 en NOTICE).
- Riesgo de alucinación: no cuantificado en la documentación.
- Sesgos: no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Sariel00/LLaDA3-Live-Vision
- Modelo base: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Repositorio upstream: https://github.com/inclusionAI/LLaDA3.0-Live
- Torre visual: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Comparador: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/v1.1/versions/MITNC-1.0/LICENSE
