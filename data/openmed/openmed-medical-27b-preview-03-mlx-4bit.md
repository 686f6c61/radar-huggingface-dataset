# OpenMed/OpenMed-Medical-27B-Preview-03-MLX-4bit

## Resumen
OpenMed-Medical-27B-Preview-03-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo OpenMed-Medical-27B-Preview-03, una adaptación médica experimental de Qwen3.8-27B (27.000 millones de parámetros, licencia Apache-2.0). El modelo lo publica OpenMed, un proyecto que mantiene más de 2.300 modelos abiertos orientados a texto clínico y biomédico ejecutable en hardware propio, junto con el SDK OpenMed (Apache-2.0) para desidentificación, NER clínico y herramientas FHIR/HL7.

La variante cuantizada pesa 16,1 GB repartidos en tres ficheros, frente a unos 55,6 GB del checkpoint FP16, y está pensada para su uso con la librería `mlx-vlm` en Apple Silicon. El pipeline declarado es image-text-to-text, aunque la propia model card aclara que los componentes de visión heredados del modelo base están incluidos pero no se probaron en esta preview. El soporte de idioma declarado es únicamente inglés, y el modelo responde a preguntas médicas abiertas en lenguaje natural.

Su relevancia actual es doble: demuestra que un modelo médico de 27B puede ejecutarse en memoria unificada de equipo de consumo gracias a la cuantización 4-bit, y sirve como caso realista de los límites de la generación clínica, ya que los autores documentan explícitamente errores fármacos-fisiológicos en la única respuesta que transcriben.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; etiqueta `qwen3_5`, derivada de Qwen3.8-27B (transformer, familia Qwen3) |
| Parámetros totales | 27B (indicado en el nombre del modelo y en la model card) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card recomienda `--max-tokens 8192` como margen para el bloque de razonamiento) |
| Tipos de cuantización | 4-bit MLX (generado con `mlx_vlm.convert -q --q-bits 4`) |
| Idiomas soportados | Inglés (único idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX 4-bit, safetensors, 3 ficheros, 16,1 GB |

Otros datos: librería `mlx`, pipeline `image-text-to-text`, modelo base OpenMed/OpenMed-Medical-27B-Preview-03 (revisión `b7677d9b`), repositorio de 16,1 GB, 4 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento
El modelo es una cuantización a 4 bits del checkpoint OpenMed-Medical-27B-Preview-03, que a su vez es un fine-tune médico experimental de Qwen3.8-27B del equipo Qwen. No se documentan en la ficha los detalles del ajuste (número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO) ni la arquitectura interna más allá de la etiqueta `qwen3_5`. Tampoco se detalla la técnica de cuantización más allá de la invocación a `mlx_vlm.convert --q-bits 4` con `mlx-vlm` 0.8.4.

La conversión se verificó contra el checkpoint FP16 antes de la publicación, según la model card. Los pesos son una cuantización directa del modelo base sin destilación ni fusión adicional: el propio autor indica que es "el mismo fine-tune médico experimental" con pesos de 4 bits. La inferencia produce primero un bloque de razonamiento (etiquetas think) y después la respuesta; en las 8 ejecuciones que los autores hicieron para la ficha el modelo fue directo a la respuesta en todas ellas.

## Capacidades
- Generación de texto médico en inglés: responde a preguntas clínicas abiertas en párrafos coherentes, como el caso de sobredosis de metotrexato documentado en la model card.
- Razonamiento clínico de varios pasos: la salida incluye bloques de razonamiento (etiquetas think) antes de la respuesta, con un límite práctico de 8.192 tokens según la configuración recomendada.
- Cálculo de dosis y detección de errores de pauta: el ejemplo publicado detecta correctamente un error de dosificación (15 mg/día durante 6 días en lugar de semanal) y calcula la dosis acumulada (90 mg).
- Resumen estructurado: produce listas de acciones inmediatas al final de la respuesta clínica.
- Componentes de visión heredados del modelo base incluidos en el checkpoint, aunque no probados en esta preview.
- Soporte de tool calling, function calling y capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no; el único idioma declarado es inglés.

## Casos de uso
- Respuesta a consultas clínicas de baja complejidad: un clínico o estudiante introduce un caso en inglés y el modelo devuelve una explicación en párrafos con valoración, manejo inicial y lista de acciones. El ejemplo de metotrexato de la model card muestra el formato esperado.
- Detección de errores de pauta y cálculo de dosis acumulada: el modelo identifica correctamente una pauta errónea y calcula la exposición total; útil como segunda comprobación en revisiones de recetas antes de prescribir.
- Apoyo a la formación médica: generación de explicaciones con vocabulario técnico y estructura de historia clínica, revisadas siempre por un docente, dado que la model card documenta errores conceptuales en la respuesta.
- Prototipado clínico en Apple Silicon: con `mlx-vlm` y 16,1 GB de pesos, un equipo con 32 GB de memoria unificada puede ejecutar inferencias locales sin depender de la nube, lo que permite evaluar flujos antes de decidir un despliegue productivo.
- Investigación sobre alucinación en modelos médicos: el propio autor proporciona en la ficha una respuesta real con dos errores farmacológicos identificados (llamar "antifolate" a la leucovorina y atribuir la mucositis a mielosupresión); es una base útil para estudios de evaluación de errores clínicos.
- Generación de documentación clínica de referencia en inglés: resúmenes de casos, guías de manejo o notas explicativas para personal sanitario que lea inglés, con revisión humana obligatoria.
- Integración con herramientas de OpenMed para tener un pipeline local completo: el SDK `openmed` cubre desidentificación y NER clínico (Apache-2.0) y puede combinarse con este modelo para flujos FHIR/HL7 en la misma máquina.
- Base para nuevos fine-tunes: al ser un checkpoint experimental Apache-2.0 en MLX, sirve como punto de partida para experimentos de cuantización o ajuste médico en Apple Silicon.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones médicas como MedQA o USMLE. La única evidencia de rendimiento es cualitativa: en las 8 ejecuciones realizadas por el autor para la ficha, el modelo fue directo a la respuesta sin usar el bloque de razonamiento, y la respuesta de ejemplo resolvió correctamente las acciones (suspender el fármaco, urgencias, leucovorina, hemograma, pruebas renales y hepáticas) pero cometió dos errores conceptuales concretos.

## Requisitos de hardware
- VRAM: los pesos 4-bit ocupan 16,1 GB en tres ficheros; con overhead de MLX y caché KV durante generación, un presupuesto realista es de aproximadamente 20-24 GB de memoria unificada.
- Apple Silicon: formato MLX y librería `mlx-vlm`, es decir, exclusivo de equipos con memoria unificada de Apple (por ejemplo, Mac con 32 GB o más); no es ejecutable en GPUs NVIDIA o AMD en este formato.
- Consumo frente a FP16: la cuantización reduce el checkpoint de unos 55,6 GB a 16,1 GB, lo que permite pasarlo de máquinas con 64-80 GB a equipos de consumo con 32 GB.
- Opciones de despliegue: `mlx-vlm` (comando recomendado: `python -m mlx_vlm.generate --model OpenMed/OpenMed-Medical-27B-Preview-03-MLX-4bit --max-tokens 8192 --temperature 1.0`); no se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Nota: el tamaño del recuento de parámetros no está verificado y no debe usarse por sí solo para inferir VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OpenMed-Medical-27B-Preview-03-MLX-4bit | 27B | No disponible | Inglés | Apache-2.0 | MLX 4-bit (16,1 GB) | Preview experimental; solo Apple Silicon |
| OpenMed-Medical-27B-Preview-03 (FP16) | 27B | No disponible | Inglés | Apache-2.0 | Safetensors FP16 (~55,6 GB) | Modelo fuente; requiere hardware de mayor memoria |
| Qwen3.8-27B (modelo base) | 27B | No disponible | No disponible | Apache-2.0 | No disponible | Base generalista de la que deriva el fine-tune médico |
| Otros modelos médicos open del mismo tamaño | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa cuantitativa de rendimiento no puede establecerse porque no hay benchmarks publicados para este checkpoint ni datos comparativos de alternativas en la información consultada.

## Limitaciones y advertencias
- Estado experimental: la propia model card lo marca como "experimental preview, shared for feedback"; no apto para producción clínica sin validación independiente.
- Errores conceptuales verificados: en la respuesta publicada el modelo llama "antifolate" a la leucovorina (es un folato, no un antifolato) y atribuye la mucositis a mielosupresión en lugar de a daño de la mucosa oral. La model card concluye que un clínico debe revisar cada respuesta.
- Riesgo de alucinación: no hay benchmarks que cuantifiquen la tasa de alucinación; en dominios médicos, los errores de dosis o de fisiología tienen consecuencias graves.
- Sesgos: no se documentan; el entrenamiento y el único idioma soportado son inglés, con lo que los sesgos de idioma y población de los datos de origen no se han caracterizado.
- Limitación de idioma: no se ha validado el español; la model card solo declara inglés, por lo que su uso en castellano no está respaldado.
- Limitación de modalidad: el pipeline se declara image-text-to-text y el checkpoint incluye componentes de visión, pero no se probaron en esta preview; no debe asumirse soporte de imagen.
- Contexto no especificado: la ventana de contexto real no se declara; los 8.192 tokens recomendados son un límite de generación, no de contexto de entrada.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el estado experimental y las limitaciones clínicas descritas hacen inviable su uso comercial en sanidad sin validación adicional.
- Hardware restringido: el formato MLX solo funciona en Apple Silicon; no hay guías documentadas para servidores GPU convencionales.
- El recuento de parámetros no está verificado y no debe usarse como medida de tamaño de pesos o de VRAM.

## Enlaces
- Hugging Face: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03-MLX-4bit
- Modelo base FP16: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Organización OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Cuenta de OpenMed en X: https://x.com/OpenMed_AI
