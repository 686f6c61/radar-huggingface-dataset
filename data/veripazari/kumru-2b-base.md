# veripazari/Kumru-2B-Base

## Resumen

Kumru-2B-Base es un modelo de lenguaje de 2.375 millones de parámetros desarrollado originalmente por VNGRS (Meliksah Turker, Erdi Ari y Aydin Han) y archivado en Hugging Face por el usuario veripazari bajo el identificador `veripazari/Kumru-2B-Base`. Se trata de la versión base —solo preentrenada, sin ajuste por instrucciones— de la familia Kumru, una línea de modelos diseñada específicamente para el turco desde cero, no como un derivado multilingüe adaptado. El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors, con un tamaño de repositorio de 4,8 GB.

La relevancia del modelo reside en su enfoque monolingüe: emplea un tokenizer BPE nativo de turco con un vocabulario de 50.176 tokens y una regex de pre-tokenización adaptada a la morfología aglutinante del idioma. Según la model card, esto reduce entre un 38 % y un 98 % el número de tokens necesarios frente a otros modelos open source con vocabularios mayores, lo que se traduce en menor coste y mayor velocidad por unidad de texto procesado. El contexto nativo es de 8.192 tokens.

El modelo fue preentrenado con 300.000 millones de tokens sobre un corpus limpio y deduplicado de 500 GB (dataset `vngrs-ai/vngrs-web-corpus`) y posteriormente sometido a un ajuste supervisado de 1 millón de ejemplos, aunque esta variante Base no incorpora el ajuste por instrucciones, que se publica por separado. Está pensado como punto de partida para fine-tuning y para tareas de completado de texto en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral, segun tag `mistral`) |
| Parametros totales | 2.375.138.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario del tokenizer | 50.176 tokens (BPE) |
| Tamano del repositorio | 4,8 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Mistral, según la etiqueta del repositorio, con 2.375 millones de parámetros. El modelo se preentrenó desde cero para turco sobre un corpus de 500 GB depurado y deduplicado (dataset `vngrs-ai/vngrs-web-corpus`) durante 300.000 millones de tokens. Posteriormente recibió un ajuste supervisado (SFT) sobre 1 millón de ejemplos; no obstante, esta variante Base no incorpora el ajuste por instrucciones, que se distribuye en un repositorio aparte (`vngrs-ai/Kumru-2B`). La model card no detalla si hubo RLHF, DPO u otras fases de alineación adicionales.

La innovación técnica más destacada es el tokenizer: un BPE moderno con vocabulario de 50.176 tokens, regex de pre-tokenización propia y plantilla de chat, diseñado para la morfología del turco. La model card afirma que otros modelos open source consumen entre un 38 % y un 98 % más tokens para representar el mismo texto, y estima que el contexto efectivo de Kumru equivale a entre 1.128 y 1.618 tokens de esos modelos multilingües. No se especifican detalles sobre atención, positional encoding ni técnicas de decodificación especulativa.

## Capacidades

- Generación y completado de texto en turco, orientado a continuación de prompts.
- Soporte declarado de plantillas de código, matemáticas y chat en el tokenizer, aunque al ser la versión Base no está alineado para seguir instrucciones.
- Capacidades multilingües limitadas: el modelo está entrenado y etiquetado exclusivamente para turco.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Base para fine-tuning supervisado y ajuste por instrucciones en turco.

## Casos de uso

- Completado de texto en turco: el modelo puede continuar fragmentos de texto con `model.generate`, como muestra el ejemplo de la model card con "Efes antik kenti", gracias a su preentrenamiento monolingüe.
- Punto de partida para fine-tuning: al ser una versión Base con licencia Apache 2.0, es adecuado para SFT o DPO sobre dominios específicos (legal, médico, atención al cliente) en turco.
- Generación de datos sintéticos en turco: puede emplearse para producir corpus de entrenamiento o aumentación de datos con un tokenizer eficiente que reduce el coste por token.
- Corrección gramatical y estilística (tras fine-tuning): la model card destaca el rendimiento de la familia Kumru en tareas que requieren matices del turco, como corrección lingüística y resumen de texto.
- Resumen de documentos turcos: con 8.192 tokens de contexto nativo y un tokenizer que representa más texto por token, es viable para resumir artículos y documentos de extensión media.
- Investigación en tokenizers monolingües: sirve para estudiar el impacto de vocabularios nativos en eficiencia y coste frente a modelos multilingües.
- Prototipado de asistentes conversacionales en turco: aunque la versión alineada es la instruct, la Base permite experimentar con plantillas de chat antes de pasar a producción.

## Benchmarks y rendimiento

La model card menciona que tanto Kumru-7B como Kumru-2B fueron evaluados sobre el conjunto de referencia Cetvel y que superan a modelos mucho mayores como LLaMA-3.3-70B, Gemma-3-27B, Qwen-2-72B y Aya-32B en tareas de turco. Sin embargo, los resultados numéricos se presentan únicamente como imágenes en la model card y no se incluyen cifras textuales en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 6-8 GB para contextos moderados.
- En cuantización de 8 bits: en torno a 2,5-3 GB de pesos; en 4 bits, alrededor de 1,3-1,5 GB.
- GPU recomendadas: A100 o H100 para despliegue a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con comodidad.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas de 4-6 GB con cuantización 4/8 bits (siempre que se generen pesos GGUF o AWQ, no incluidos en el repo).
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kumru-2B-Base | 2,375 B | 8.192 | Turco | Apache 2.0 | Hugging Face |
| Kumru-2B (instruct) | 2,375 B | 8.192 | Turco | Apache 2.0 | Hugging Face (`vngrs-ai/Kumru-2B`) |
| Kumru-7B | 7 B (aprox.) | no disponible | Turco | no disponible en la informacion | Hugging Face / demo en kumru.ai |
| LLaMA-3.3-70B | 70 B | no disponible | Multilingue | licencia comunitaria | Hugging Face |

La comparativa con modelos de la misma categoría (2B monolingües en turco) no está disponible en la información proporcionada. La model card compara cualitativamente con LLaMA-3.3-70B, Gemma-3-27B, Qwen-2-72B y Aya-32B, pero sin cifras textuales.

## Limitaciones y advertencias

- Es una versión Base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y puede generar continuaciones incoherentes si se usa como asistente.
- Entrenado exclusivamente en turco: el rendimiento en otros idiomas, incluido el castellano, no está garantizado ni documentado.
- Riesgo de alucinación inherente a un modelo preentrenado de 2B parámetros; no debe usarse en producción sin validación humana.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad en la información disponible.
- Contexto nativo de 8.192 tokens; la model card estima un contexto efectivo equivalente a 1.128-1.618 tokens de modelos multilingües, lo que conviene tener en cuenta al planificar prompts largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor original es VNGRS y este repositorio es un archivo de la comunidad (VeriPazarı); conviene verificar el repositorio original para la versión mantenida.
- Los benchmarks se presentan solo como imágenes, sin cifras verificables en texto.
- No se incluyen pesos cuantizados en el repositorio; habría que generarlos.

## Enlaces

- Repositorio archivado: https://huggingface.co/veripazari/Kumru-2B-Base
- Repositorio original: https://huggingface.co/vngrs/Kumru-2B-Base
- Versión instruct: https://huggingface.co/vngrs-ai/Kumru-2B
- Demo de Kumru-7B: https://kumru.ai/
- Dataset de entrenamiento: https://huggingface.co/datasets/vngrs-ai/vngrs-web-corpus
- Plataforma de archivo: https://veripazari.com.tr
