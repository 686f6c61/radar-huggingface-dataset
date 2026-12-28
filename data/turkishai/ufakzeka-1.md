# turkishai/ufakzeka-1

## Resumen

ufakzeka-1 es un modelo de lenguaje en turco de 151 millones de parámetros (182 millones si se cuentan los embeddings, según los metadatos del Hub) desarrollado por el equipo de ufak AI y publicado en el repositorio `turkishai/ufakzeka-1`. Se trata de la primera pieza de la familia ufakzeka y de una prueba de concepto del pipeline completo: filtrado de datos, tokenizador, preentrenamiento, post-entrenamiento, evaluación y publicación, todo con un coste inferior a 300 dólares en cómputo y APIs.

El modelo parte de `ufakai/ufakzeka-1-base`, emplea una arquitectura Qwen3 sin código personalizado y se ha afinado para chat en turco, con soporte de conversaciones de uno y varios turnos mediante plantilla ChatML. Se entrenó desde cero sobre 13,5 mil millones de tokens de texto con licencias abiertas y está orientado a investigación y a experimentación con modelos pequeños en una lengua de recursos medios.

Su relevancia actual es metodológica más que de rendimiento: demuestra que un modelo de chat en turco puede reproducirse íntegramente con presupuesto mínimo y bajo licencia Apache 2.0, a costa de limitaciones explícitamente medidas por sus autores (falta de conocimiento factual fiable, ausencia de generación de código y deriva en razonamiento multiturno).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso, sin código personalizado) |
| Parámetros totales | 151M (182.492.928 según metadatos del Hub, incluyendo embeddings) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 estándar, sin modificaciones de código, con una ventana de contexto de 4.096 tokens. El checkpoint base (`ufakzeka-1-base`) es un modelo de lenguaje plano; el checkpoint de chat de este repositorio añade una plantilla ChatML para conversaciones en turco de uno y varios turnos.

El preentrenamiento se realizó desde cero sobre 13,5 mil millones de tokens de texto con licencias abiertas. El ajuste de instrucciones utilizó, según los metadatos del modelo, los conjuntos `AlicanKiraz0/Turkce-Atlas-Instruct`, `AlicanKiraz0/Turkish-SFT-Dataset-v1.0`, `CohereLabs/aya_dataset`, `SoAp9035/everyday-conversations-tur`, `alibayram/diyalog-dataset`, `Metin/WikiRAG-TR` y `BILGEM-AI/BILGE-Synthetic-Stories`. No se indica en la información disponible si se emplearon RLHF, DPO u otras técnicas de alineación preferencial.

## Capacidades

- Generación de texto conversacional en turco, con tono adecuado en conversaciones cortas.
- Presentación correcta del propio modelo (se identifica como tal).
- Memoria de un nombre proporcionado unos turnos antes, dentro de una conversación breve.
- Aritmética de una sola operación por mensaje, incluidas restas con préstamo a través del cero (p. ej., 45 x 12 = 540 con desarrollo mostrado).
- Rechazo de peticiones sobre clases concretas para las que fue entrenado a declinar: hora, fecha, meteorología, noticias, precios, datos personales del usuario y futuro.
- Conversaciones multiturno en turco (soporte básico, con las limitaciones detalladas más abajo).
- No tiene capacidad fiable de generación de código, conocimiento factual almacenado ni razonamiento multiturno estable.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Investigación sobre modelos pequeños en turco**: reproducible con menos de 300 dólares de cómputo y API, sirve como referencia para estudiar el efecto del filtrado de datos, el tokenizador y el post-entrenamiento en una lengua de recursos medios.
- **Prototipado de asistentes conversacionales en turco**: mantiene breves diálogos con el tono apropiado y recuerda nombres recientes, útil para validar plantillas ChatML y flujos de despliegue antes de escalar a modelos mayores.
- **Evaluación de deriva en roles y nombres**: el propio autor propone pruebas controladas (cambiar el nombre de una mascota o de un personaje en mitad de la conversación) para medir la consistencia de la memoria conversacional.
- **Banco de pruebas de refusal**: dado que el modelo declina sistemáticamente ciertas categorías (fecha, meteorología, precios, datos personales), puede usarse para estudiar patrones de rechazo en modelos pequeños y su robustez ante repetición de la pregunta.
- **Pruebas de reproducibilidad de respuestas**: con temperatura 0 regurgita ejemplos de entrenamiento literales, lo que permite experimentar con detección de memorización y medición de diversidad en muestreo.
- **Aritmética de un solo paso en formularios o calculadoras conversacionales**: puede resolver operaciones sencillas con desarrollo si se formula una por mensaje y sin respuesta contradictoria del usuario.
- **Generación de historias cortas y ejercicios creativos controlados**: produce poemas, adivinanzas y cuentos breves, aunque con repertorio limitado de variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye mediciones cualitativas y cuantitativas de comportamiento (por ejemplo, mantiene el rechazo en 13 de 24 intentos tras insistir; en 20 de 36 ensayos cede ante una cifra errónea propuesta por el usuario; falla 38 de 200 casos en pruebas de seguimiento de nombres), pero no hay tablas comparativas con MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,4 GB (182M parámetros x 2 bytes) más overhead de activaciones, muy ajustado para cualquier GPU consumer.
- En cuantización de 8 bits o 4 bits ocuparía del orden de 200 MB o 100 MB respectivamente, aunque el autor no publica cuantizaciones oficiales.
- Cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso iGPU con 2 GB) puede albergar el modelo con holgura; también es viable en CPU.
- Opciones de despliegue compatibles según metadatos: transformers, text-generation-inference y endpoints compatibles; llama.cpp, Ollama o vLLM no se documentan para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la documentación disponible. A modo de referencia de categoría, puede compararse con otros modelos multilingües pequeños de código abierto; los datos de este modelo son los de la tabla de especificaciones y los modelos alternativos no ofrecen datos verificables en esta información.

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Rendimiento publicado |
|---|---|---|---|---|---|
| ufakzeka-1 | 151M (182M con embeddings) | 4.096 | Apache 2.0 | Turco | No disponible |
| ufakzeka-1-base | 151M (182M con embeddings) | 4.096 | Apache 2.0 | Turco | No disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de investigación, no un asistente: sus propios autores advierten que no dispone de un almacén fiable de hechos ni de razonamiento multiturno estable.
- Alucina datos factuales: ante preguntas como la distancia entre Ankara e Estambul responde con una cifra inventada en lugar de reconocer que no la sabe.
- Los rechazos son frágiles: tras persistir con la misma pregunta, mantiene la negativa solo en 13 de 24 intentos y en el resto inventa una respuesta.
- No genera código: ante una petición de «hola mundo» en Python produce prosa.
- Deriva aritmética en el segundo turno: calcula 540 correctamente, pero si el usuario cuestiona o propone una cifra errónea (20 de 36 ensayos) cambia la respuesta. Conviene una operación por mensaje.
- Confunde roles y nombres en diálogos largos: en una prueba de 200 conversaciones falló 38 veces al derivar el nombre del usuario al personaje del relato o conservar el nombre antiguo tras un renombrado.
- Memoriza ejemplos de entrenamiento: con temperatura 0 devuelve literalmente un poema generado, con errata incluida, y a temperatura 0,3 aproximadamente la mitad de las veces; la diversidad al aumentar el muestreo añade sobre todo respuestas incoherentes.
- Erra cantidades en recetas y responde de forma extraña a insultos o a un simple «slm».
- El contexto se limita a 4.096 tokens y el idioma de entrenamiento es exclusivamente turco; no se documenta soporte de otras lenguas.
- Licencia Apache 2.0, sin restricciones comerciales documentadas; aun así, el uso en producción exige validar exhaustivamente los fallos de fiabilidad descritos.
- Este repositorio (`turkishai/ufakzeka-1`) conserva los pesos del original `ufakai/ufakzeka-1`; el autor de las tarjetas y ejemplos es Turkish AI y la atribución debe hacerse al trabajo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/ufakzeka-1
- Modelo original: https://huggingface.co/ufakai/ufakzeka-1
- Versión fuente del checkpoint: https://huggingface.co/ufakai/ufakzeka-1/tree/5c27a9a435eed8f90fe01367a3c4d60afd56900a
- Informe técnico: https://arxiv.org/abs/2609.25081
- Tarjeta interactiva de prueba: https://turkishai-blog.static.hf.space/kartlar/ufakzeka-1.html
- Sección de prueba de la tarjeta: https://turkishai-blog.static.hf.space/kartlar/ufakzeka-1.html#dene
- Artículo relacionado sobre selección de pruebas en turco: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Página de modelos del blog: https://turkishai-blog.static.hf.space/modeller.html
- Dataset adicional propuesto para experimentos: https://huggingface.co/datasets/3nesdeniz/turkish-daily-dialogues-5k
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
