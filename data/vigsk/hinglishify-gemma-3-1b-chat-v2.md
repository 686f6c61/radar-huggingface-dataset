# vigsK/hinglishify-gemma-3-1b-chat-v2

## Resumen

Hinglishify chat v2 (run F) es un ajuste fino mediante LoRA de `google/gemma-3-1b-it` desarrollado por el usuario vigsK, orientado a la transliteración bidireccional entre escritura latina (romanizada, del tipo "kl mil rhe h") y escritura devanagari del hindi. No traduce: cambia los caracteres de un alfabeto a otro manteniendo el idioma original. El modelo está pensado para mensajes coloquiales y abreviaturas de chat, un caso de uso frecuente en aplicaciones de mensajería en la India.

El autor lo etiqueta explícitamente como un experimento (run F) y no como su modelo final; el modelo de referencia del proyecto es `hinglishify-gemma-3-1b` (run C). Sobre ese modelo final, esta variante mejora el error por palabra en mensajes de chat escritos tal cual (16,8 frente a 33,7) y en mensajes cortos con jerga (19,8 frente a 44,6), a costa de empeorar ligeramente en frases limpias y en la dirección hindi → romanizado.

El modelo tiene 1.000 millones de parámetros (según el modelo base Gemma 3 1B), una ventana de contexto no disponible en la información proporcionada, licencia Gemma y un repositorio de 4,1 GB que incluye los pesos completos y un adaptador LoRA de 104 MB. Se publica bajo etiqueta `gemma3_text`, con soporte de `text-generation-inference` y endpoints compatibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`), ajuste fino con LoRA de rango 32 |
| Parámetros totales | 1.000 millones (según modelo base `google/gemma-3-1b-it`); recuento sin verificar |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el ejemplo de la model card carga en `torch.float32`) |
| Idiomas soportados | Hindi (`hi`), en escritura devanagari y romanizada |
| Licencia | Gemma Terms of Use (`gemma.ai/resources/terms`) |
| Formato de pesos | Safetensors (pesos completos + adaptador LoRA en `lora/`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de 1.000 millones de parámetros, y se ajusta con LoRA de rango 32 durante 3 pasadas. El mejor paso según validación fue el 4.347. Todos los datos provienen de la parte hindi del corpus Dakshina (Google Research): incluye el conjunto de entrenamiento del modelo final, una copia abreviada por reglas de las frases romanizado → hindi (por ejemplo, `nahi` → `nhi`) y hasta 5.000 frases cotidianas de Wikipedia por pasada, donde cada palabra romanizada es una grafía documentada en Dakshina.

La innovación principal respecto al modelo final es la incorporación de abreviaturas y grafías coloquiales de chat generadas por reglas, no recogidas de conversaciones reales. El autor advierte que el modelo requiere atención `eager`: con la atención por defecto se obtuvieron respuestas incorrectas en algunos lotes sobre una Kaggle T4. La demo asociada añade dos correcciones posteriores: evitar signos vocálicos o puntos duplicados consecutivos y usar `word_counts.json` (construido con el texto hindi de Wikipedia de Dakshina, CC BY-SA 4.0) para desambiguar entre cuatro respuestas posibles para una palabra romanizada suelta.

## Capacidades

- Transliteración romanizado → hindi y hindi → romanizado de frases y palabras.
- Manejo de abreviaturas y grafías de chat (por ejemplo, `kl mil rhe h`), aunque generadas por reglas.
- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Instrucciones simples en el prompt: "Roman to Hindi: ..." y "Hindi to Roman: ...".
- Funcionamiento con decodificación determinista (`do_sample=False`) como recomienda el autor.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento según la información disponible.

## Casos de uso

- Normalización de mensajes de chat para entrada a modelos de lenguaje: convertir mensajes romanizados con abreviaturas (`kl mil rhe h`) a devanagari antes de pasarlos a un modelo entrenado principalmente en hindi nativo.
- Teclados y correctores para usuarios de hindi: ofrecer al usuario la conversión automática entre lo que escribe en alfabeto latino y su equivalente en devanagari, manteniendo la palabra sin traducirla.
- Indexación y búsqueda de contenido: generar una versión en devanagari de textos romanizados para mejorar la recuperación sobre corpus en hindi estándar.
- Moderación y análisis de contenido: transformar mensajes romanizados a una forma canónica que permita aplicar filtros o clasificadores entrenados en devanagari.
- Preparación de datos de entrenamiento: producir pares romanizado-devanagari a partir de corpus existentes para aumentar el volumen de datos multilingües.
- Accesibilidad y aprendizaje: ayudar a lectores que conocen el hindi hablado pero no dominan el teclado devanagari a escribir y leer en su idioma.
- Traducción de palabras sueltas en contextos de chat: con la ayuda de `word_counts.json` de la demo, desambiguar entre varias grafías para palabras romanizadas aisladas.

## Benchmarks y rendimiento

Los resultados publicados en la model card miden el error por palabra (WER, menor es mejor; se ignoran mayúsculas y puntuación):

| Métrica | Modelo final (run C) | Chat v1 (run E) | Este modelo (run F) |
|---|---|---|---|
| 30 mensajes de chat tal cual, WER ↓ | 33,7 | 21,8 | **16,8** |
| Los mismos mensajes con ortografía limpia, WER ↓ | **9,4** | 9,9 | 10,4 |
| 50 mensajes con jerga y muy cortos, WER ↓ | 44,6 | 24,8 | **19,8** |
| 508 frases de validación abreviadas, WER ↓ | 28,1 | 20,6 | **17,8** |
| Test romanizado → hindi, WER ↓ | 19,3 | 18,5 | **15,8** |
| Test hindi → romanizado, WER ↓ | **27,8** | 28,2 | 29,0 |
| Test palabras romanizado → hindi, coincidencia exacta ↑ | **50,1** | 48,2 | 47,7 |
| Test palabras hindi → romanizado, coincidencia exacta ↑ | 63,7 | **65,9** | 63,2 |

El autor advierte de que las puntuaciones de test se calcularon después de elegir el run C como modelo final, solo a efectos comparativos, y que las frases de validación abreviadas se generaron con reglas como las de entrenamiento, por lo que esos números resultan algo favorables.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial carga en `torch.float32`, lo que para 1.000 millones de parámetros supone aproximadamente 4 GB solo en pesos, más el estado de atención; en cuantización de 4 bits podría quedar en torno a 1 GB, pero no se proporcionan cifras oficiales.
- GPU recomendadas: el autor ha probado con Kaggle T4 (16 GB) usando atención `eager`, donde se produjeron errores con la atención por defecto.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más con el modelo en precisión nativa; no se detallan pruebas.
- Opciones de despliegue: `transformers` (recomendada en la model card), `text-generation-inference` (etiqueta en el repositorio) y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks en la información disponible frente a modelos alternativos. En el propio proyecto, la comparación relevante es con el modelo final `hinglishify-gemma-3-1b` (run C), recogida en la tabla anterior: este run F mejora las métricas de chat y mensajes abreviados, pero empeora ligeramente en ortografía limpia, frases hindi → romanizado y coincidencia exacta en palabras aisladas.

## Limitaciones y advertencias

- Las palabras romanizadas aisladas y las frases hindi → romanizado funcionan algo peor que en el modelo final.
- Puede quedarse en bucle y repetirse en frases largas: 7 de cada 10.000 frases de test.
- Los conjuntos de chat son pequeños, no provienen de conversaciones reales y fueron leídos por el autor antes de construir este modelo.
- Las abreviaturas de entrenamiento se generan por reglas, no se recogen de chats reales.
- Los nombres propios, palabras raras y contenido en inglés suelen dar resultados incorrectos.
- Solo hindi: no genera ni translitera otros idiomas y puede contener errores, por lo que conviene revisar las salidas antes de usarlas.
- Licencia Gemma: el uso está restringido según la sección 3.2 de los Gemma Terms of Use y la Prohibited Use Policy; es obligatorio cumplir ambos documentos.
- `word_counts.json` está licenciado bajo CC BY-SA 4.0 (derivado del texto hindi de Wikipedia en Dakshina).
- Los pesos completos están modificados respecto al modelo base original `google/gemma-3-1b-it`.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/vigsK/hinglishify-gemma-3-1b-chat-v2)
- [Modelo final del proyecto (run C)](https://huggingface.co/vigsK/hinglishify-gemma-3-1b)
- [Demo en Spaces](https://huggingface.co/spaces/kv590/hinglishify)
- [Código y evaluación en GitHub](https://github.com/vigsK/hinglishify)
- [Dataset Dakshina](https://github.com/google-research-datasets/dakshina)
- [Gemma Terms of Use](https://gemma.ai/resources/terms)
- [Prohibited Use Policy de Gemma](https://gemma.ai/resources/prohibited-use/)
