# StarpowerTechnology/WVY-Guitarist-Demo

## Resumen

WVY Guitarist es un modelo multimodal imagen-texto-a-texto entrenado desde cero por StarpowerTechnology, con un enfoque deliberadamente restringido: solo entiende y genera contenido relacionado con guitarras. Con 6,53 millones de parámetros, combina un codificador visual CNN de 8 capas con un decodificador GPT de 6 capas y 256 de anchura, y es capaz de generar archivos HTML completos con escenas three.js que representan 110 combinaciones de guitarra (10 formas × 11 colores).

Su relevancia no reside en el rendimiento bruto, sino en su naturaleza de demostración técnica: un modelo entrenado íntegramente en CPU, exportado a int8 (6,6 MB) y ejecutable en el navegador mediante un motor en JavaScript puro (`engine.js`) que reproduce token a token la salida de PyTorch. Es un caso de estudio sobre modelos "tiny" especializados, con pipeline completo de generación de datos, entrenamiento, evaluación y despliegue web sin dependencias de servidor.

La ficha se basa únicamente en la información publicada en la model card; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: CNN de 8 capas (vision) + GPT decoder de 6 capas, anchura 256, 8 cabezas, GELU (tanh) |
| Parametros totales | 6,53 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 con escalas fp16 por fila (tambien disponible en fp32) |
| Idiomas soportados | No disponible (el entrenamiento es en ingles segun los ejemplos de la model card) |
| Licencia | No disponible |
| Formato de pesos | `wvy.bin` (int8 + cabecera JSON), safetensors (`wvy_lm.safetensors`, `wvy_vision.safetensors`) y `tokenizer.json` |

## Arquitectura y entrenamiento

El codificador visual es una CNN de 8 capas con convoluciones 3×3, ReLU y batch norm plegada, que transforma una imagen de 64×64 en un mapa de características de 4×4 más un vector pooled, produciendo 17 tokens de imagen de anchura 192. Estos tokens pasan por LayerNorm y una capa Linear y se insertan en lugar de los tokens `<|img|>` al inicio del turno de usuario en el decodificador GPT. El tokenizador es un BPE a nivel de byte con 3.000 tokens entrenado sobre los propios datos, con tokens especiales `<|user|>`, `<|bot|>`, `<|end|>`, `<|img|>`, `<|doc|>` y `<|pad|>`.

El entrenamiento se realizó íntegramente desde cero y en CPU, en cuatro fases: generación de datos (110 archivos HTML three.js de una guitarra cada uno más 7.700 renders desde ángulos aleatorios con jitter de color y fondos aleatorios), preentrenamiento de visión (3.000 pasos de clasificación de forma y color con aumentación), preentrenamiento del LM (300 pasos sobre HTML y texto de guitarras) y ajuste fino conversacional en cuatro rondas (1.500 + 1.500 + 1.000 + 800 pasos) sobre conversaciones multiturno recién generadas. No se menciona RLHF ni DPO. La decodificación es greedy.

## Capacidades

- Generación de código HTML completo con escenas three.js para 110 guitarras (10 formas × 11 colores).
- Edición multiturno: modifica color o forma a partir del turno anterior ("now make it pink", "what about a heart?").
- Comprensión de imagen: identifica forma y color de una guitarra renderizada y puede generar el HTML correspondiente a partir de una imagen.
- Listado de tipos y colores disponibles y respuesta a preguntas breves sobre guitarras (datos de guitarra).
- Rechazo controlado: responde que solo sabe de guitarras ante preguntas fuera de tema y que no puede hacer formas o colores inexistentes.
- Sin soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; los ejemplos de la model card están en inglés.

## Casos de uso

- Demostración educativa de pipeline completo de IA: sirve para ilustrar generación de datos sintéticos, entrenamiento desde cero en CPU, exportación a int8 y despliegue en navegador con un motor JS propio.
- Generación procedural de activos 3D en el navegador: el modelo produce HTML con three.js listo para ejecutarse, útil como generador de prototipos visuales de guitarras sin backend.
- Asistente de configuración de producto: en una tienda o configurador de guitarras, el modelo puede convertir especificaciones en lenguaje natural ("black flying v") en una representación renderizable.
- Clasificación de imágenes de guitarras renderizadas: con 93,1% de acierto en forma y 99,6% en color sobre 1.100 vistas no vistas, es adecuado para etiquetado automático de catálogos de renders.
- Edición iterativa de diseños: la tasa de acierto del 100% en ediciones de seguimiento permite usarlo en un flujo conversacional de refinamiento de un diseño de guitarra.
- Evaluación comparativa de modelos tiny: su conjunto de 1.865 casos con respuestas registradas en `eval/` permite reproducir y comparar experimentos de modelos multimodales de muy bajo coste.
- Filtro de dominio en aplicaciones de juguete: su comportamiento de rechazo fuera de tema (90%) lo hace útil como ejemplo de modelo con dominio acotado y respuestas controladas.

## Benchmarks y rendimiento

| Prueba | Acierto |
|---|---|
| "make/create/generate a ‹color› ‹type› guitar" (110 combinaciones) | 95,2% |
| Peticiones con formulaciones no vistas | 97,3% |
| Ediciones de seguimiento | 100% |
| Nombrar todos los tipos de guitarra | 90% |
| Pregunta fuera de tema → solo sabe de guitarras | 90% |
| Formas o colores inexistentes → dice que no puede | 87,5% |
| Imagen → forma + color (1.100 vistas no vistas) | 93,1% (color 99,6%) |
| Imagen → "make this" | 91,8% |
| HTML generado byte a byte exacto | 97,4% |
| Total (1.865 pruebas) | 94,2% |

Los pesos int8 del repositorio obtienen la misma puntuación que fp32, comprobado sobre 1.065 de las pruebas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en int8 (6,6 MB de pesos más activaciones mínimas); en fp32, del orden de decenas de MB.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizó en CPU y la inferencia está pensada para ejecutarse en el navegador.
- Cabe en cualquier GPU consumer, incluida una iGPU, y en CPU sin aceleración.
- Opciones de despliegue: motor JavaScript propio (`engine.js`) para navegador; conversión a safetensors para PyTorch mediante `code/to_safetensors.py`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tamaño del modelo y el contexto de 512 tokens sugieren latencias de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. Los modelos multimodales pequeños habituales (por ejemplo, familias de 100 M a 1 B parámetros) no aparecen en la model card, y este modelo de 6,53 M con dominio restringido a guitarras no tiene una categoría estándar de comparación.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WVY Guitarist | 6,53 M | 512 | 94,2% en 1.865 pruebas propias | No disponible | Hugging Face + Space |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado solo con guitarras renderizadas: las fotos reales, especialmente de maderas naturales o sunburst, quedan fuera de su distribución; los colores se ajustan al más cercano de los 11 y las formas pueden fallar.
- Confusión documentada entre Ukulele y Acoustic, y entre Electric y Bass, por compartir contorno.
- Tamaño muy reducido: formulaciones inusuales pueden producir respuestas incorrectas.
- Dominio estrictamente acotado a guitarras; no puede hablar de otros temas.
- Licencia no disponible: no se puede confirmar el uso comercial sin contactar con el autor.
- Idiomas soportados no documentados; el entrenamiento y los ejemplos están en inglés.
- Contexto de 512 tokens: en turnos anteriores el HTML se sustituye por un marcador `[sent file: ...]` para no exceder la ventana, lo que limita la edición de archivos largos en conversaciones extensas.
- Riesgo de alucinación en datos de guitarras no verificado; la model card no reporta evaluación específica de factualidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarpowerTechnology/WVY-Guitarist-Demo
- Demo Space en el navegador: https://huggingface.co/spaces/StarpowerTechnology/WVY-Guitarist-Demo
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
