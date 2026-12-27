# Sasa0223/JPConverter-Conv-V0.01

## Resumen

JPConverter-Conv-V0.01 es un modelo de lenguaje de pequeño tamaño (39.147.466 parámetros en total) desarrollado por el usuario Sasa0223 y publicado en Hugging Face el 24 de diciembre de 2026. Su propósito específico es actuar como motor de conversión para teclados de entrada japoneses (IME, Input Method Editor): transforma lecturas en hiragana o katakana en texto japonés con la grafía adecuada (kanji, kana o mixto) teniendo en cuenta el contexto izquierdo inmediatamente anterior al cursor y, opcionalmente, borradores o candidatos existentes.

Se trata de un Transformer ligero que aplica un esquema de bloque en bucle: seis bloques internos reciclados que, al repetirse, equivalen funcionalmente a un modelo de 12 capas. El formato de entrada es estructurado a nivel de carácter, con tokens especiales que delimitan secciones (`<s>`, `<lctx>`, `<hyp>`, `<in>`, `<out>`), y admite hasta 16 entradas de diccionario de usuario o nombres propios mediante ranuras `<ent>` con metadatos de lectura (`<yomi>`), sinónimos (`<sub>`), ejemplo (`<ex>`) y categoría (`<cls:...>`).

El modelo es relevante porque aborda una tarea muy concreta del procesamiento del japonés (la conversión kana-kanji) con un diseño compacto y un formato de prompt propio, en lugar de reutilizar un LLM generalista. Está publicado con licencia MIT en formato GGUF y con soporte declarado únicamente para japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bloques en bucle (6 bloques internos reciclados, equivalentes a 12 capas) |
| Parámetros totales | 39.147.466 |
| Parámetros activos | No disponible (no es un MoE; el bucle recicla bloques) |
| Longitud de contexto | No disponible en la información proporcionada; el formato admite contexto izquierdo, borrador y hasta 16 entradas de diccionario |
| Tipos de cuantización | GGUF (variantes concretas no especificadas) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un Transformer ligero con una peculiaridad estructural: seis bloques internos que se ejecutan en bucle, de modo que el modelo opera efectivamente como si tuviera 12 capas con un número reducido de parámetros únicos. La capa de embeddings incorpora "segment IDs" además de los IDs de token: cada posición se etiqueta con la sección a la que pertenece (`HEAD`, `LCTX`, `HYP`, `IN` o `OUT`), lo que permite al modelo distinguir el papel de cada fragmento de la secuencia. El autor también menciona el uso de "Engrams" como componente de la implementación, aunque los detalles técnicos de ese mecanismo no se describen en la model card.

El prompt tiene un formato de caracteres delimitado por tokens especiales: `<s>` (inicio de secuencia), `<ent>` (bloque opcional de diccionario de usuario con hasta 16 ranuras `⟨E1⟩`–`⟨E16⟩`), `<lctx>` (contexto izquierdo), `<hyp>` (borrador o candidato existente, opcional), `<in>` (lectura en kana), `<reserved_2>` o `<reserved_3>` (modo de conversión: prefijo en vivo o conversión estándar al confirmar) y `<out>` (inicio de la generación autorregresiva, que termina con `</s>`). El autor no proporciona información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

Una advertencia importante del propio autor: el modelo no funciona si se le pasa texto plano en un entorno estándar de ejecución de LLM; requiere una implementación que soporte segment IDs, Engrams y la arquitectura de Transformer con bucle.

## Capacidades

- Conversión de lecturas en katakana (o hiragana, que se convierte a katakana antes de tokenizar) a texto japonés con la grafía correcta: kanji, kana o mixto.
- Conversión condicionada por el contexto izquierdo (`<lctx>`), es decir, el texto inmediatamente anterior al cursor.
- Conversión en dos modos: prefijo durante la escritura en vivo (`<reserved_2>`) y conversión estándar al finalizar la entrada (`<reserved_3>`).
- Reconversión o corrección a partir de un borrador o candidato previo mediante la sección `<hyp>`.
- Soporte de diccionario de usuario y nombres propios con hasta 16 entradas `<ent>`, cada una con lectura, sinónimos, ejemplo y categoría (Producto, Empresa, Nombre personal, Lugar, Obra, Servicio, Término técnico, Otro).
- Expansión de ranuras `⟨E1⟩`–`⟨E16⟩` a los términos registrados cuando aparecen en la salida.
- Generación autorregresiva de texto japonés a nivel de carácter.
- No se declaran capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Motor de conversión para IME de escritorio: integrar el modelo en un IME japonés (por ejemplo, un frontend tipo Fcitx o IBus) para convertir la lectura en kana a kanji usando el contexto izquierdo y el modo de conversión adecuado (`<reserved_2>` para previsualización en vivo, `<reserved_3>` al confirmar).
- Conversión de nombres propios y términos de dominio: aprovechar las ranuras `<ent>` para inyectar un diccionario de empresa, productos o nombres personales en cada petición sin reentrenar el modelo, y usar `<cls:...>` para etiquetar la categoría.
- Corrección de conversiones erróneas: usar la sección `<hyp>` con el candidato actual y el contexto izquierdo para que el modelo proponga una alternativa mejor en reconversiones sucesivas.
- Aplicaciones de escritura asistida en japonés: integrar el modelo en editores de texto o formularios web para sugerir la grafía correcta a medida que el usuario teclea, con una huella de memoria pequeña (39 M de parámetros).
- Sistemas embebidos o de bajo consumo: al ser un modelo de 39 M de parámetros y con pesos GGUF de alrededor de 0,2 GB en el repositorio, es apto para ejecutarse en dispositivos con poca memoria y sin GPU dedicada.
- Investigación sobre arquitecturas con bucles y segment embeddings: el modelo sirve como referencia reproducible de un Transformer de bloques reciclados con segment IDs, útil para experimentos de eficiencia paramétrica en tareas de transformación de secuencias cortas.
- Procesamiento por lotes de datos japoneses: convertir lecturas anotadas a grafía final en pipelines de normalización o generación de corpus, siempre que se implemente el formato de prompt con tokens especiales y segment IDs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada, pero con 39.147.466 parámetros el peso en FP16 ronda los 78 MB y en cuantización GGUF de 4 bits alrededor de 20 MB (estimaciones a partir del recuento de parámetros; no confirmadas por el autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU moderna sobra, e incluso CPU es viable.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en CPU, dado el tamaño del modelo.
- Opciones de despliegue: el repositorio está en GGUF, por lo que llama.cpp u otros runners GGUF serían el punto de partida; sin embargo, el autor advierte que se necesita soporte para segment IDs, Engrams y la arquitectura de bucle, por lo que los runners estándar no funcionarán sin adaptaciones. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, los motores de conversión kana-kanji integrados en IMEs comerciales (Google Japanese Input, Mozc, ATOK) resuelven la misma tarea, pero no se han encontrado datos públicos comparables de parámetros, contexto o rendimiento para este modelo.

## Limitaciones y advertencias

- El modelo no funciona con un entorno de ejecución de LLM estándar: requiere una implementación que soporte segment IDs, Engrams y la arquitectura de Transformer con bucle.
- El formato de prompt es estricto y basado en caracteres, con tokens especiales (`<s>`, `<lctx>`, `<hyp>`, `<in>`, `<reserved_2>`, `<reserved_3>`, `<out>`, `<ent>`, `<yomi>`, `<sub>`, `<ex>`, `<cls:...>`); un formato incorrecto producirá salidas inválidas.
- Soporte lingüístico limitado al japonés; no se declaran otros idiomas.
- No hay información pública sobre sesgos, riesgo de alucinación, datos de entrenamiento ni evaluación cuantitativa.
- La longitud de contexto no está documentada, por lo que el comportamiento con contextos izquierdos largos es desconocido.
- El modelo es una versión 0.01 con 173 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; conviene revisar el texto completo de la licencia antes de integrarlo en producto.
- El autor no documenta compatibilidad con runners GGUF concretos (llama.cpp, Ollama, etc.) ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Sasa0223/JPConverter-Conv-V0.01
- Contacto del autor (X/Twitter): https://x.com/Sasa__0223
