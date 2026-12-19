# vamskrish/shamverse-duplex-voice-native

## Resumen

`vamskrish/shamverse-duplex-voice-native` es un repositorio de investigación publicado por Vamshi Krishna Adam (usuario `vamskrish`) en Hugging Face, orientado a la evaluación de sistemas de voz full-duplex. El título de la model card, "Measuring Full-Duplex Voice Without Confusing Silence With Success", indica que el foco principal es metodológico: definir protocolos experimentales que distingan el silencio del interlocutor de un fallo del sistema conversacional.

El repositorio se presenta explícitamente como un espacio de trabajo privado que contiene la figura de arquitectura y el protocolo experimental de un modelo "native", y la propia model card advierte de que los pesos entrenados y los resultados con datos reales todavía no están incluidos. Los tags (`shamverse`, `research`, `from-scratch`) apuntan a un desarrollo desde cero con fines de investigación, no a un modelo listo para producción.

Su relevancia actual es limitada desde el punto de vista de inferencia: el tamaño del repositorio es de 0.0 GB, no hay descargas ni likes, y no se publican pesos, licencia ni idiomas soportados. El interés reside en el material de reproducibilidad asociado (manuscrito en PDF, proyecto Overleaf, notebook de Colab y salida de referencia), que puede servir a investigadores que trabajen en evaluación de diálogo de voz full-duplex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor la describe como "native model" de voz full-duplex, sin detallar la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. La model card lo etiqueta como `from-scratch` y `research`, y menciona que el repositorio privado aloja la figura de arquitectura junto con el protocolo experimental de este "native model". No se especifican tipo de transformer, mecanismo de atención, número de capas, dimensión oculta ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO).

Lo que sí se describe es el enfoque metodológico: el trabajo se centra en medir sistemas de voz full-duplex sin confundir el silencio con el éxito, es decir, en protocolos de evaluación que detecten cuándo un sistema parece funcionar simplemente porque el usuario no ha hablado. Se menciona un manuscrito de investigación con estilo de preprint oficial de NeurIPS 2026 (aclarando que no es una submission a conferencia), un proyecto Overleaf con `main.tex` y dos paneles de figuras vectoriales, un notebook de Colab/Jupyter y una salida de ejecución de referencia. El autor advierte que esta ejecución de referencia es solo una comprobación de ingeniería y no implica resultados con datos reales.

## Capacidades

- No se documentan capacidades funcionales del modelo en la información disponible.
- El objetivo declarado del proyecto es la evaluación de voz full-duplex, no la generación de texto, código o visión.
- No hay mención a tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay mención a capacidades multilingües ni a modos especiales (thinking, visión, audio).
- El material asociado (manuscrito, protocolo experimental, notebook de referencia) está orientado a reproducibilidad de la evaluación, no a inferencia del modelo.

## Casos de uso

- Evaluación de protocolos de diálogo full-duplex: el material del repositorio puede utilizarse como base para diseñar experimentos que midan la latencia de respuesta y la detección de turnos en sistemas de voz, evitando métricas que confundan silencio del usuario con acierto del sistema.
- Revisión metodológica en investigación académica: el manuscrito y el proyecto Overleaf permiten a otros investigadores revisar y replicar el protocolo propuesto en sus propios sistemas de voz.
- Comprobación de ingeniería en notebooks: el notebook de Colab/Jupyter y la salida `reference-run.json` sirven para verificar que el pipeline de evaluación se ejecuta correctamente antes de aplicar datos reales.
- Diseño de benchmarks de voz conversacional: el protocolo descrito puede adaptarse para construir conjuntos de evaluación propios en proyectos de asistentes de voz.
- Estudio de sistemas "from-scratch": los tags indican un desarrollo desde cero, útil como referencia para quienes documentan modelos propios de investigación sin pesos publicados.
- Formación y divulgación: el material de reproducibilidad (LaTeX, figuras vectoriales, salida de referencia) puede emplearse en cursos o talleres sobre evaluación rigurosa de sistemas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados verificados con datos reales y los pesos entrenados no están incluidos todavía, y que la salida de referencia es solo una comprobación de ingeniería.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el repositorio no contiene artefactos de inferencia.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 0.0 GB, lo que confirma la ausencia de pesos.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (voz full-duplex nativa) con datos suficientes para establecer una comparación de parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados; no es posible ejecutar el modelo tal como está publicado.
- No se han publicado resultados con datos reales; la model card advierte que la ejecución de referencia es solo una comprobación de ingeniería.
- No se especifica licencia, lo que impide determinar si el material admite uso comercial.
- No se indican idiomas soportados ni sesgos conocidos.
- El manuscrito se describe como preprint con estilo NeurIPS 2026 y no como submission a conferencia; no debe interpretarse como trabajo revisado por pares.
- El repositorio se describe como privado en la model card, aunque es accesible en Hugging Face; conviene verificar la vigencia del material antes de citarlo.
- No hay descargas ni likes registrados, lo que sugiere que el proyecto no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-duplex-voice-native
- Informe técnico (referenciado en la model card): TECHNICAL-REPORT.md (ruta relativa dentro del repositorio)
- Manuscrito de investigación (PDF): MANUSCRIPT.pdf (ruta relativa dentro del repositorio)
- Proyecto Overleaf: OVERLEAF.zip (ruta relativa dentro del repositorio)
- Notebook de referencia: run-reference.ipynb (ruta relativa dentro del repositorio)
- Suplemento de código: CODE.zip (ruta relativa dentro del repositorio)
- Salida de ejecución de referencia: reference-run.json (ruta relativa dentro del repositorio)
