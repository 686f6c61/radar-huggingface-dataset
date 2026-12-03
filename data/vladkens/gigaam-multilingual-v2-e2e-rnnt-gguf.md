# vladkens/gigaam-multilingual-v2-e2e-rnnt-gguf

## Resumen

gigaam-multilingual-v2-e2e-rnnt-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla ai-sage/GigaAM-Multilingual-v2, desarrollado por el equipo GigaAM de Sber. Se trata de un modelo de tipo Zapformer de 771 millones de parámetros con una cabeza RNN-T de extremo a extremo y condicionamiento por idioma, capaz de transcribir voz en 21 lenguas, entre ellas el ruso, el inglés, el español, el francés, el alemán o el kazajo. La conversión la firma el usuario vladkens y está pensada para ejecutarse con la herramienta wavo.

El modelo resuelve el problema de la transcripción de voz multilingüe con un único modelo y un único paso de decodificación, generando texto con puntuación, mayúsculas y números en dígitos. Frente a los pipelines clásicos de ASR que encadenan un modelo acústico y un modelo de lenguaje separados, aquí la cabeza RNN-T integra la decodificación, y el condicionamiento por idioma permite seleccionar o autodetectar la lengua sin cambiar de pesos.

La relevancia de esta ficha concreta es práctica: el modelo original en safetensors se distribuye en 0,8 GB y esta versión lo empaqueta en un único GGUF Q8_0 de 828 MB, lo que facilita el despliegue en entornos con recursos limitados. Cabe señalar que la librería transcribe.cpp todavía no ejecuta este modelo, por lo que el uso previsto es a través de wavo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder) con cabeza RNN-T end-to-end y condicionamiento por idioma (FiLM y late fusion) |
| Parametros totales | 776.083.099 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero `gigaam-multilingual-v2-e2e-rnnt-Q8_0.gguf`, 828 MB); origen en safetensors |

## Arquitectura y entrenamiento

El modelo base es un Zapformer de Sber con 771 millones de parámetros y una cabeza RNN-T de extremo a extremo. La conversión a GGUF añade, respecto al formato de GigaAM-v4, la activación Swish en el encoder (`stt.gigaam.encoder.activation`) y las claves de condicionamiento por idioma (`stt.gigaam.language.*`), que incluyen el embedding de idioma, las capas FiLM y la fusión tardía. El tokenizador asociado es `e2e_tokenizer.model`.

La conversión se realizó con el script `scripts/convert-zapformer.py` de wavo (PR wavo#123), que lee los safetensors con numpy y cuantiza a Q8_0 siguiendo el procedimiento de `transcribe-quantize`. El modelo original se tomó de la rama `main` (revisión `rnnt`) en el commit c9d7aee. No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, su composición ni si hubo etapas de ajuste fino con RLHF o DPO; la model card remite al modelo original para esos datos.

## Capacidades

- Transcripción de voz a texto (ASR) con salida que incluye puntuación, mayúsculas y números escritos en dígitos.
- Soporte multilingüe para 21 idiomas, con condicionamiento explícito por idioma.
- Detección automática de idioma mediante el slot `auto` que emplea wavo, sin necesidad de indicar la lengua.
- Decodificación de extremo a extremo con cabeza RNN-T, sin pipeline externo de lenguaje.
- Acepta cualquier formato de audio y cualquier frecuencia de muestreo a través de wavo.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz multilingües: el modelo puede procesar audio en cualquiera de sus 21 idiomas y producir texto con puntuación y mayúsculas listo para pegar en un acta, sin postprocesado adicional.
- Subtitulado automático de vídeo: al generar números en dígitos y puntuación correcta, el texto resultante se puede volcar directamente a un fichero de subtítulos sin una etapa de normalización.
- Atención al cliente con voz: integrado en un pipeline de telefonía, permite transcribir llamadas en ruso, inglés o español con un único modelo y derivar el texto a un sistema de análisis o a un agente.
- Archivado y búsqueda de grabaciones: la transcripción de audio histórico en varios idiomas permite indexar y buscar por texto en archivos de audio que antes eran inaccesibles.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo casi real para usuarios con dificultades de escritura, con la ventaja de un modelo de menos de 1 GB que cabe en equipos modestos.
- Procesamiento por lotes en servidores sin GPU dedicada: al tratarse de un GGUF Q8_0 de 828 MB, se puede ejecutar en CPU en tareas de transcripción masiva donde la latencia no es crítica.
- Investigación en ASR multilingüe: sirve como referencia ligera para comparar el rendimiento de un modelo RNN-T end-to-end frente a pipelines clásicos en las 21 lenguas cubiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al modelo original ai-sage/GigaAM-Multilingual-v2 para consultar su precisión y datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada: al ser un GGUF Q8_0 de 828 MB, la inferencia requiere aproximadamente 1 GB de memoria, con margen adicional para el estado del decodificador y los buffers de audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 4090 o una A100 están sobradamente capacitadas, aunque el modelo no aprovecha su potencia por su reducido tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: wavo es la herramienta indicada por el autor (`wavo pull` y `wavo run`). transcribe.cpp aún no ejecuta este modelo. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| gigaam-multilingual-v2-e2e-rnnt-gguf | 776 M | no disponible | 21 | MIT | GGUF Q8_0 |
| ai-sage/GigaAM-Multilingual-v2 (original) | 771 M | no disponible | 21 | MIT | safetensors |
| Whisper large-v3 | no disponible en la informacion | no disponible | multilingue | MIT | safetensors, GGUF |
| Whisper small | no disponible en la informacion | no disponible | multilingue | MIT | safetensors, GGUF |

La comparación con Whisper se ofrece como referencia de categoría (ASR multilingüe de pesos abiertos), pero no se dispone en la información proporcionada de sus parámetros exactos, contexto ni resultados comparativos de precisión. El modelo original de Sber y esta conversión comparten arquitectura y pesos; la diferencia es el formato y la cuantización.

## Limitaciones y advertencias

- La librería transcribe.cpp todavía no ejecuta este modelo; el único runtime documentado es wavo.
- Solo se publica una cuantización Q8_0; no hay variantes Q4, Q5 ni de menor precisión para entornos aún más restringidos.
- No se dispone de datos sobre sesgos del modelo, riesgo de alucinación en la transcripción ni comportamiento en audio con ruido o acentos no cubiertos.
- El modelo está entrenado para 21 idiomas concretos; lenguas fuera de esa lista no están soportadas.
- No se documentan límites de duración de audio ni de contexto, por lo que conviene validar el comportamiento con grabaciones largas antes de usarlo en producción.
- La licencia es MIT, lo que permite uso comercial, pero se recomienda revisar la licencia del modelo original y los términos de los datos de entrenamiento subyacentes.
- Al ser una conversión de la comunidad (vladkens) y no del equipo original de Sber, la responsabilidad del empaquetado y de la cuantización recae en el autor de la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vladkens/gigaam-multilingual-v2-e2e-rnnt-gguf
- Modelo original: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Revisión concreta del modelo original: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2/tree/c9d7aee4afe99fcc50064ac3ebab35d7db6fbc36
- Repositorio wavo: https://github.com/vladkens/wavo
- Script de conversión: https://github.com/vladkens/wavo/blob/main/scripts/convert-zapformer.py
- Pull request de conversión: https://github.com/vladkens/wavo/pull/123
- Issue de transcribe.cpp sobre el formato GGUF de GigaAM-v4: https://github.com/handy-computer/transcribe.cpp/issues/279
- Repositorio del equipo GigaAM de Sber: https://github.com/salute-developers/GigaAM
