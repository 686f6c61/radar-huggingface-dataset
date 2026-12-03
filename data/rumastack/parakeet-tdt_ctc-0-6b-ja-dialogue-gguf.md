# RumaStack/parakeet-tdt_ctc-0.6b-ja-dialogue-GGUF

## Resumen

RumaStack/parakeet-tdt_ctc-0.6b-ja-dialogue-GGUF es una conversión de formato y cuantización del modelo de reconocimiento automático del habla (ASR) en japonés dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue, desarrollado originalmente por DeNA y NVIDIA. No se trata de un entrenamiento nuevo ni de una publicación oficial de los autores originales: el trabajo de RumaStack consiste en convertir el checkpoint NeMo original a formato GGUF para el motor speech.cpp y generar tres variantes de precisión (F16, Q8_0 y Q4_K). El modelo base deriva de nvidia/parakeet-tdt_ctc-0.6b-ja, un modelo de la familia Parakeet especializado en diálogo en japonés.

El modelo resuelve la transcripción de voz en japonés, con especial énfasis en escenarios de diálogo (conversación espontánea, múltiples hablantes, habla coloquial), un dominio donde los ASR genéricos suelen degradarse. Con 619 millones de parámetros, un tamaño manejable, y una licencia permisiva CC-BY-4.0, resulta relevante para quienes necesitan desplegar ASR japonés en entornos con recursos limitados, incluyendo CPU, sin depender de infraestructura GPU dedicada.

La relevancia de esta ficha radica en que ofrece una vía práctica de despliegue: el formato GGUF y el soporte de speech.cpp permiten ejecutar el modelo en local con cuantizaciones que van desde los 357 MB (Q4_K) hasta los 1,24 GB (F16), lo que facilita su integración en aplicaciones de transcripción sin necesidad de frameworks de deep learning pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT-CTC (híbrido Transducer-CTC), convertir a layout 4 de speech.cpp |
| Parametros totales | 619.285.606 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K (y F32 intermedio no distribuido) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Parakeet de NVIDIA con arquitectura híbrida TDT (Transducer con decodificación por token) y CTC, de 0,6 mil millones de parámetros. La variante "ja-dialogue" fue adaptada por DeNA y NVIDIA para el reconocimiento de diálogo en japonés, partiendo de nvidia/parakeet-tdt_ctc-0.6b-ja. La combinación TDT-CTC permite aprovechar las ventajas del Transducer (alineamiento y decodificación en streaming) junto con la simplicidad y robustez del CTC, lo que resulta útil en transcripción de conversaciones con solapamientos y habla espontánea.

Sobre el entrenamiento del modelo original no se proporcionan en la información disponible detalles sobre número de tokens, composición del dataset ni si hubo etapas de RLHF o ajuste fino supervisado específico. La conversión realizada por RumaStack partió del checkpoint NeMo original, lo transformó a un GGUF F32 en layout 4 de speech.cpp y, desde esos pesos, generó de forma independiente las variantes F16, Q8_0 y Q4_K. Se usó speech.cpp 0.10.1 con un commit fijado y una sustitución de nombre y pin de fuente. No se introdujo ningún cambio en los pesos más allá de la cuantización.

## Capacidades

- Reconocimiento automático del habla (ASR) en japonés, orientado a diálogo y conversación espontánea.
- Transcripción de audio mono a 16 kHz (formato validado en la conversión).
- Salida de texto sin puntuación garantizada ni marcas de hablante (no se documenta diarización).
- Ejecución en CPU mediante speech.cpp, sin requerir GPU.
- Tres niveles de precisión para equilibrar memoria y fidelidad: F16, Q8_0 y Q4_K.
- No se documentan capacidades de traducción, resumen, tool calling, agentes ni multilingüismo más allá del japonés.

## Casos de uso

- Transcripción de reuniones y llamadas en japonés: el modelo está ajustado para diálogo, por lo que maneja mejor que un ASR genérico las pausas, solapamientos y registro coloquial de conversaciones reales, con un consumo de memoria de 357 MB en Q4_K.
- Subtitulado de contenido audiovisual japonés: la variante Q8_0 (661 MB) ofrece un equilibrio entre calidad y tamaño adecuado para generar subtítulos en lotes sobre CPU.
- Atención al cliente y análisis de calidad: transcripción de grabaciones de call centers japoneses para su posterior análisis de sentimiento o cumplimiento, ejecutable en servidores sin GPU.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real en dispositivos de gama baja gracias a la cuantización Q4_K y al soporte de speech.cpp en CPU.
- Investigación en ASR japonés: la variante F16 sirve como referencia de precisión para comparar el impacto de la cuantización en la tasa de error de palabras.
- Despliegue en entornos con privacidad estricta: al ejecutarse en local sin dependencias de la nube, permite transcribir audio sensible sin enviarlo a servicios externos.
- Prototipado rápido: integración en pipelines de speech.cpp para validar flujos de transcripción antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han ejecutado pruebas de precisión de reconocimiento sobre estas variantes y que los resultados del modelo original no establecen el rendimiento de los archivos convertidos. La única validación realizada fue una inferencia sobre un segundo de silencio sintético a 16 kHz, que produjo salida vacía, junto con comprobaciones de layout, fuente y tipo de pesos mediante `speech info --json`.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso de ejecución en CPU; en GPU, el modelo cabe holgadamente en cualquier tarjeta con más de 2 GB (Q4_K ~357 MB, Q8_0 ~661 MB, F16 ~1,24 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también A100/H100 si se busca máximo throughput en lotes.
- Cabe en GPU consumer: sí, en todas las tarjetas actuales, e incluso en CPU sin GPU.
- Opciones de despliegue: speech.cpp (versión 0.10.1 o superior, commit fijado en la conversión); no se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| RumaStack/parakeet-tdt_ctc-0.6b-ja-dialogue-GGUF | 619 M | no disponible | ja | CC-BY-4.0 | GGUF | Conversión comunitaria, sin benchmarks |
| dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue | 619 M | no disponible | ja | CC-BY-4.0 | NeMo/safetensors | Modelo original, requiere NeMo |
| nvidia/parakeet-tdt_ctc-0.6b-ja | 619 M | no disponible | ja | no disponible en la información | NeMo | Base del anterior, ASR japonés general |
| Whisper large-v3 | ~1.550 M | 30 s de audio | multilingüe | MIT | múltiples | Referencia ASR multilingüe, mayor tamaño |

La comparación con Whisper es orientativa: este modelo está especializado en diálogo japonés y es mucho más pequeño, pero no se dispone de datos de precisión comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no es multilingüe.
- No se han ejecutado benchmarks de precisión sobre estas variantes; el rendimiento real en transcripción es desconocido y podría diferir del modelo original.
- La cuantización Q4_K puede degradar la precisión respecto a F16; se recomienda Q8_0 como opción por defecto según el autor.
- Las transcripciones pueden contener errores y deben revisarse por una persona en contextos de alto riesgo.
- No se documenta diarización de hablantes ni puntuación automática.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero obliga a citar a los autores originales (DeNA, NVIDIA y RumaStack por la conversión).
- El modelo no es una publicación oficial de los autores originales; el soporte y las garantías son limitados.
- Requiere speech.cpp en una versión concreta (0.10.1, commit fijado); otras versiones pueden no ser compatibles.
- No se dispone de información sobre sesgos específicos del modelo.

## Enlaces

- Hugging Face (conversión GGUF): https://huggingface.co/RumaStack/parakeet-tdt_ctc-0.6b-ja-dialogue-GGUF
- Modelo base (DeNA): https://huggingface.co/dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue/tree/839ce2508439c6865394a18f0e0899eec925fe3d
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- speech.cpp (commit fijado): https://github.com/nyosegawa/speech.cpp/tree/03555100287c118b41d1b475044e5ab1e07baa8c
