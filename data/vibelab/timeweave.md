# vibelab/TimeWeave

## Resumen

TimeWeave es un modelo de generación de vídeo desarrollado por el equipo vibelab (autores Yang Chen, Chengsong Qu, Runting Li, Xuemei Zhou, Teng Long y Vincent Tao Hu) que aborda la generación de vídeos de larga duración, del orden de un minuto, a partir de esquemas explícitos de acciones multi-evento. Frente a los generadores de vídeo habituales, limitados a clips cortos y a una única instrucción textual, TimeWeave introduce dos mecanismos, Rolling Timeline Conditioning (RTC) y Global Context Anchoring (GCA), que permiten mantener coherencia temporal a lo largo de una línea de tiempo con varios eventos encadenados.

El modelo se apoya en un generador causal de pocos pasos (few-step causal generator) y en un esquema de difusión, según las etiquetas de la model card. La propuesta central es desacoplar el tiempo global de la secuencia (la línea temporal completa de eventos) del procesamiento local por bloques, de ahí el subtítulo "Global Time, Local Blocks". Esto lo posiciona como una alternativa orientada a la planificación narrativa del vídeo más que a la simple síntesis de un clip aislado.

La información pública disponible es escasa: se trata de un preprint de investigación con página de proyecto, paper en PDF y repositorio de código, pero sin pesos publicados en Hugging Face (el repositorio registra 0 descargas y 0 likes), sin licencia declarada y sin resultados de benchmarks en la información proporcionada. Es relevante ahora como referencia metodológica para generación de vídeo largo condicionada por eventos, más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador causal de pocos pasos sobre difusión, con Rolling Timeline Conditioning (RTC) y Global Context Anchoring (GCA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (genera vídeos del orden de un minuto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se han publicado pesos en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura combina un esquema de difusión con un generador causal de pocos pasos. El componente Rolling Timeline Conditioning (RTC) gestiona la condición temporal de forma progresiva, deslizando la ventana de condicionamiento a lo largo de la línea de tiempo de eventos, mientras que Global Context Anchoring (GCA) fija un contexto global que evita la deriva semántica entre bloques locales. El resultado es un modelo que procesa el vídeo por bloques locales pero mantiene una referencia temporal global, lo que permite generar secuencias de hasta un minuto con múltiples eventos de acción encadenados.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. El paper se presenta como un preprint de investigación (año 2026), por lo que los detalles de entrenamiento deberían consultarse en el PDF enlazado en la model card. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal más allá de los dos mecanismos citados.

## Capacidades

- Generación de vídeo de larga duración (del orden de un minuto) a partir de esquemas de acciones multi-evento.
- Condicionamiento por línea de tiempo: el usuario define una secuencia de eventos y el modelo genera el vídeo correspondiente respetando el orden temporal.
- Coherencia temporal entre bloques mediante Rolling Timeline Conditioning y Global Context Anchoring.
- Generación en pocos pasos gracias al generador causal, orientada a reducir el coste de muestreo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües en la información disponible.

## Casos de uso

- Generación de vídeo narrativo corto: a partir de un esquema de eventos (por ejemplo, "aparece un coche, se detiene, baja una persona"), el modelo produce un clip de hasta un minuto con la secuencia respetada, gracias al condicionamiento por línea de tiempo.
- Previsualización de guiones y storyboards: estudios y creadores pueden convertir un guion de acciones en un vídeo preliminar para validar ritmo y orden de eventos antes de rodar.
- Contenido para redes sociales: generación de piezas de hasta un minuto con varias escenas encadenadas sin necesidad de montaje manual entre clips.
- Prototipado en investigación de vídeo generativo: el código y el paper permiten reproducir y extender la metodología RTC/GCA para experimentos académicos.
- Educación y divulgación: creación de secuencias explicativas con pasos de acción ordenados (procesos, tutoriales) donde la coherencia temporal es crítica.
- Publicidad y demos de producto: generación de secuencias con varios eventos de producto (aparición, uso, cierre) manteniendo continuidad visual entre bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el código está en GitHub).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeWeave | no disponible | vídeo del orden de 1 minuto | no disponible | no disponible | preprint, código en GitHub, sin pesos en HF |
| Alternativas de generación de vídeo largo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- No se han publicado pesos ni pipeline en Hugging Face; el repositorio registra 0 descargas, por lo que no es directamente usable como modelo preentrenado.
- Licencia no declarada: no se puede confirmar el uso comercial ni la redistribución.
- No hay resultados de benchmarks ni métricas de calidad publicadas en la información disponible.
- Al ser un preprint de investigación (2026), la metodología puede no estar validada de forma independiente.
- Riesgo de alucinación visual y de inconsistencias entre bloques no cuantificado.
- Idiomas y sesgos no documentados.
- No se especifican requisitos de hardware ni opciones de despliegue, lo que dificulta la planificación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/vibelab/TimeWeave
- Página del proyecto: https://vibe-hust.github.io/timeweave_page/
- Paper (PDF): https://vibe-hust.github.io/timeweave_page/TimeWeave-paper.pdf
- Código (GitHub): https://github.com/vibe-hust/timeweave_code
