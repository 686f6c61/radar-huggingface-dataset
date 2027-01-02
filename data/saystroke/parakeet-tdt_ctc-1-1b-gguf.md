# Saystroke/parakeet-tdt_ctc-1.1b-gguf

## Resumen
Parakeet TDT-CTC 1.1B es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado originalmente por NVIDIA, aquí redistribuido por Saystroke en formato GGUF cuantizado. Su propósito es transcribir audio grabado a texto con marcas de tiempo, funcionando de forma completamente local. El modelo emplea una arquitectura híbrida TDT (Token-and-Duration Transducer) más CTC, con aproximadamente 1.070 millones de parámetros y una única variante de cuantización Q8_0.

Esta publicación es relevante porque facilita la ejecución de un modelo ASR de la familia NVIDIA Parakeet en entornos de escritorio mediante el runtime transcribe.cpp, sin necesidad de GPU dedicada ni de servicios en la nube. La cuantización Q8_0 reduce el peso en disco a unos 1,27 GB manteniendo una tasa de error de palabra (WER) de 1,87% en LibriSpeech test-clean según las mediciones upstream citadas.

Se trata de una redistribución sin cambios del GGUF convertido por handy-computer a partir de nvidia/parakeet-tdt_ctc-1.1b. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida TDT (Token-and-Duration Transducer) + CTC |
| Parametros totales | 1.070.516.870 (1,07 B según metadatos del Hub; 1,1 B según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; la ventana de audio no se especifica) |
| Tipos de cuantizacion | GGUF Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento
El modelo base NVIDIA Parakeet TDT-CTC 1.1B utiliza una arquitectura híbrida que combina un decodificador TDT (Token-and-Duration Transducer), que predice tanto tokens como su duración, con una cabeza CTC. Esta combinación permite generar transcripciones con marcas de tiempo de forma eficiente. El modelo cuenta con unos 1,07 mil millones de parámetros en pesos completos.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card de esta redistribución no documenta innovaciones técnicas adicionales más allá del formato GGUF y el runtime transcribe.cpp. La conversión fue realizada por handy-computer y redistribuida sin cambios por Saystroke.

## Capacidades
- Reconocimiento automático del habla en inglés a partir de audio grabado (transcripción después de la grabación).
- Generación de marcas de tiempo (timestamps) junto con el texto transcrito.
- Inferencia local en el equipo del usuario mediante el runtime transcribe.cpp.
- Integración con la aplicación Saystroke (selección y descarga del modelo desde la interfaz).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.
- No se documenta modo de razonamiento ni capacidades multilingües (solo inglés).

## Casos de uso
- Transcripción de reuniones y notas de voz: el modelo convierte grabaciones en inglés a texto con marcas de tiempo, ejecutándose localmente sin enviar audio a servicios externos.
- Subtitulado y accesibilidad: los timestamps permiten alinear el texto transcrito con el audio para generar subtítulos en vídeos y contenido hablado en inglés.
- Dictado de documentos: integrado en la aplicación Saystroke, el usuario graba y obtiene la transcripción al detener la grabación, útil para redactar correos o apuntes.
- Archivado y búsqueda de audio: transcribir grabaciones históricas en inglés para indexarlas y hacerlas buscables por texto.
- Desarrollo de aplicaciones de escritorio ASR: gracias al formato GGUF y al runtime transcribe.cpp, se puede integrar en pipelines locales sin dependencia de nube.
- Prototipado e investigación en ASR: sirve como referencia cuantizada para comparar calidad (WER) y coste computacional frente a otras alternativas en inglés.

## Benchmarks y rendimiento

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,87% |

Estas mediciones son las publicadas upstream para esta cuantización; Saystroke indica que no las ha reproducido de forma independiente. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el archivo Q8_0 ocupa unos 1,27 GB en disco; debe preverse memoria adicional para el motor (transcribe.cpp) y los búferes de audio.
- GPU recomendadas: no disponibles en la información proporcionada. Al ser un modelo de 1,07 B en Q8_0, es plausible su ejecución en CPU y en GPU de consumo, aunque no se confirman modelos concretos.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño de pesos (1,27 GB) sugiere compatibilidad con GPU de consumo, pero no se documenta.
- Opciones de despliegue: transcribe.cpp y la aplicación Saystroke (inferencia local en el ordenador del usuario).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto, rendimiento y licencia para contrastar.

## Limitaciones y advertencias
- Solo soporta inglés (código de idioma en); no es apto para transcripción multilingüe.
- La calidad se ha medido únicamente en LibriSpeech test-clean (1,87% WER); el rendimiento en audio ruidoso, acentos no nativos o dominios específicos no está documentado.
- Riesgo de errores de transcripción (alucinaciones en ASR) en audio de baja calidad o con solapamiento de voces; no se documentan mecanismos de mitigación.
- La model card advierte de que el modelo tiene su propia licencia (CC-BY-4.0), separada de la licencia MIT de la aplicación Saystroke; el uso comercial debe respetar la atribución de CC-BY-4.0.
- Las métricas de calidad son mediciones upstream no reproducidas por Saystroke, por lo que deben validarse en el caso de uso concreto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria.
- No se documentan sesgos conocidos ni restricciones adicionales más allá de las indicadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Saystroke/parakeet-tdt_ctc-1.1b-gguf
- Descarga del GGUF: https://huggingface.co/Saystroke/parakeet-tdt_ctc-1.1b-gguf/resolve/main/parakeet-tdt_ctc-1.1b-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/parakeet-tdt_ctc-1.1b-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/parakeet-tdt_ctc-1.1b-gguf/blob/main/NOTICE
- Perfil de Saystroke: https://huggingface.co/Saystroke
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt_ctc-1.1b
- Conversión GGUF de handy-computer: https://huggingface.co/handy-computer/parakeet-tdt_ctc-1.1b-gguf/blob/f1ea20171bfb7a1741e8b695d02e0a9bb2855996/README.md
