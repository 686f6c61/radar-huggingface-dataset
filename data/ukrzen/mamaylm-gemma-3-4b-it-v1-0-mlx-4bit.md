# ukrzen/MamayLM-Gemma-3-4B-IT-v1.0-mlx-4bit

## Resumen

MamayLM-Gemma-3-4B-IT-v1.0-mlx-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un ajuste fino instruido en ucraniano construido sobre Google Gemma 3. El modelo original lo desarrolla INSAIT (Institute for Computer Science, Artificial Intelligence and Technology, Sofia), y esta version la publica el usuario ukrzen para su ejecucion en Apple Silicon mediante la libreria mlx-lm 0.32.2. El objetivo es ofrecer un asistente de texto en ucraniano ligero, ejecutable en local en equipos Mac, sin depender de servicios en la nube.

La relevancia practica esta en el tamano: 3.880.263.168 parametros (aproximadamente 3,88 mil millones), 2,1 GB en disco y unos 3,4 GB de memoria en ejecucion, con una velocidad medida de 90-95 tokens por segundo en un Apple M5 Pro de 64 GB. Esto lo situa en el rango de modelos que caben comodamente en memoria unificada de equipos de consumo, manteniendo capacidades conversacionales y de generacion de texto en ucraniano e ingles.

La conversion elimina el codificador de vision del modelo original, por lo que se trata de un modelo exclusivamente de texto. Ademas de su uso como asistente rapido en ucraniano, el autor lo propone como modelo borrador (draft model) para decodificacion especulativa con las variantes de 12B y 27B de MamayLM v2.0, al compartir tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), cuantizado a 4 bits en MLX |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afino (affine), group size 64, aproximadamente 4,5 bits por peso |
| Idiomas soportados | Ucraniano (uk), ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3, un transformer decoder-only, sobre el que INSAIT aplico un ajuste fino instruido (IT) orientado al ucraniano. Esta publicacion concreta no modifica la arquitectura ni realiza fine-tuning adicional: unicamente cuantiza los pesos originales a 4 bits con cuantizacion afina de tamano de grupo 64 (aproximadamente 4,5 bits por peso) y los convierte al formato MLX con mlx-lm 0.32.2, partiendo de la revision `d412311` de los pesos originales de INSAIT.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se especifica la longitud de contexto soportada. La unica innovacion tecnica documentada es la propia cuantizacion MLX para Apple Silicon y la omision del codificador de vision, lo que reduce el tamano y la memoria necesaria a costa de perder capacidades multimodales. El autor menciona que el tokenizador es compartido con las variantes de 12B y 27B de MamayLM v2.0, lo que habilita su uso como modelo borrador en decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ucraniano e ingles.
- Traduccion bidireccional entre ingles y ucraniano.
- Correccion de rusismos y calcos linguisticos en textos ucranianos.
- Redaccion de textos formales, como cartas.
- Resumen de textos.
- Explicaciones divulgativas y reescritura de tono.
- Respuestas cortas y tareas de enrutamiento o clasificacion ligera.
- Capacidad de actuar como modelo borrador para decodificacion especulativa junto a modelos mayores con el mismo tokenizador.
- Sin soporte de vision (el codificador de vision no esta incluido).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en ucraniano para Mac: el modelo se ejecuta con mlx-lm en Apple Silicon con unos 3,4 GB de memoria, lo que permite tener un asistente conversacional privado sin conexion a internet.
- Generacion de titulares y textos cortos: por su velocidad (90-95 tok/s) y su tamano reducido, es adecuado para producir titulos, etiquetas y respuestas breves en pipelines de publicacion de contenido en ucraniano.
- Enrutamiento y clasificacion de consultas: puede emplearse como primer eslabon de un sistema mayor para clasificar o redirigir peticiones entrantes en ucraniano antes de pasarlas a un modelo de mayor capacidad.
- Traduccion EN-UK en herramientas internas: util para traduccion asistida de documentacion o mensajes en flujos de trabajo ligeros donde no se requiere un modelo grande.
- Correccion linguistica de textos ucranianos: el autor verifico en pruebas puntuales la ausencia de letras exclusivas del ruso, lo que lo hace util para limpiar rusismos y calcos en borradores.
- Modelo borrador en decodificacion especulativa: al compartir tokenizador con MamayLM v2.0 de 12B y 27B, puede acelerar la inferencia de estos modelos mayores generando candidatos que el modelo grande verifica.
- Redaccion de correspondencia formal: adecuado para generar cartas y comunicaciones formales en ucraniano en entornos ofimaticos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas realizadas (siete tareas en ucraniano: traduccion EN-UK, correccion de rusismos y calcos, carta formal, resumen, explicacion y reescritura de tono) son comprobaciones puntuales y no un benchmark. Para evaluaciones del modelo original, el autor remite a las paginas de MamayLM de INSAIT.

El unico dato de rendimiento medido es de inferencia: aproximadamente 90-95 tokens por segundo en generacion de prosa ucraniana sobre un Apple M5 Pro con 64 GB de memoria.

## Requisitos de hardware

- Memoria en ejecucion: aproximadamente 3,4 GB segun el autor.
- Tamano en disco: 2,1 GB (repositorio de 2,2 GB).
- Hardware objetivo: Apple Silicon (el formato MLX requiere chips de Apple); medido en un Apple M5 Pro de 64 GB.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU NVIDIA por el formato MLX.
- GPU recomendadas: chips Apple M-series; no se documentan requisitos para A100, H100 ni RTX 4090 porque el formato MLX no esta pensado para ellas.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este formato.
- Latencia y throughput: aproximadamente 90-95 tok/s en generacion sobre Apple M5 Pro (64 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| MamayLM-Gemma-3-4B-IT-v1.0-mlx-4bit | 3,88 B | no disponible | uk, en | Gemma Terms of Use | MLX 4-bit | Hugging Face (0 descargas) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 (modelo base) | 3,88 B | no disponible | uk, en | Gemma Terms of Use | safetensors | Hugging Face |
| Gemma 3 4B IT (Google) | aproximadamente 4 B | no disponible | multilingue | Gemma Terms of Use | safetensors, GGUF | Hugging Face, Google |

La comparacion con otros modelos de la misma categoria (asistentes ligeros en ucraniano) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de texto: el codificador de vision del Gemma 3 original no esta incluido, por lo que no procesa imagenes.
- Las pruebas del autor son comprobaciones puntuales en siete tareas y no constituyen una evaluacion sistematica; el rendimiento real en produccion puede diferir.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- La longitud de contexto no esta especificada, lo que dificulta planificar usos con documentos largos.
- El soporte linguistico se limita a ucraniano e ingles; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion a 4 bits puede degradar la calidad respecto a los pesos originales en tareas complejas.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a dichos terminos y a la Gemma Prohibited Use Policy; es necesario revisarlos antes de desplegar en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA sin conversion adicional.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukrzen/MamayLM-Gemma-3-4B-IT-v1.0-mlx-4bit
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Paginas de MamayLM (INSAIT): https://models.mamay.ai/
- INSAIT: https://insait.ai
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
