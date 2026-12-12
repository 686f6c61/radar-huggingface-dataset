# symphonics/cohere-transcribe-2.0-nano-CoreML

## Resumen

Symphonics/cohere-transcribe-2.0-nano-CoreML es un repositorio de Hugging Face publicado por el usuario symphonics bajo licencia Apache 2.0. Por el identificador se deduce que se trata de una conversión al formato CoreML de un modelo de transcripción de audio (speech-to-text) denominado "cohere-transcribe-2.0-nano", presumiblemente derivado de la familia de modelos de transcripción de Cohere. La conversión a CoreML sugiere que el objetivo es la inferencia optimizada en el ecosistema Apple (macOS, iOS, iPadOS), aprovechando el Neural Engine y las GPU integradas de los chips de la serie M y A.

No obstante, la model card publicada es prácticamente vacía: solo contiene el campo de licencia, sin descripción, especificaciones, datos de entrenamiento ni instrucciones de uso. El repositorio no registra descargas ni interacciones en el momento de la consulta, y no se ha publicado información adicional en los resultados de búsqueda web (los enlaces encontrados corresponden a entidades homónimas sin relación con el modelo). Por tanto, la mayor parte de los datos técnicos debe considerarse no disponible.

Esta ficha se redacta con la información estrictamente verificable y marca explícitamente como no disponible todo aquello que no puede confirmarse. Se recomienda precaución antes de usar el modelo en producción, dado el vacío documental y la ausencia de validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer orientado a transcripción de audio, según el identificador) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato CoreML, habitualmente con cuantización a FP16 o INT8 en la conversión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML (según el identificador del repositorio) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. El identificador "cohere-transcribe-2.0-nano-CoreML" indica que se trata de una conversión a CoreML de un modelo de transcripción de audio de la familia Cohere, con el sufijo "nano" sugiriendo una variante de tamaño reducido orientada a eficiencia. La conversión a CoreML implica normalmente la aplicación de herramientas como coremltools para transformar los pesos originales (probablemente en safetensors o PyTorch) a un paquete `.mlpackage` o `.mlmodel`, con posibles optimizaciones de cuantización para el Neural Engine.

No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. Toda esta sección debe considerarse no disponible.

## Capacidades

- Transcripción de audio a texto: es la capacidad inferida del identificador del modelo; no confirmada por documentación.
- Procesamiento en el ecosistema Apple: al estar en formato CoreML, está diseñado para ejecutarse en dispositivos con chips de la serie M o A mediante Core ML.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidades especiales (thinking mode, visión, audio): el audio es la modalidad presumible; el resto no disponible.

## Casos de uso

- Transcripción local en macOS: el formato CoreML permite integrar el modelo en aplicaciones nativas de macOS para transcribir reuniones o notas de voz sin enviar audio a la nube, aprovechando el Neural Engine de los chips Apple Silicon.
- Subtitulado automático en iOS/iPadOS: al ser un modelo "nano", podría integrarse en apps móviles para generar subtítulos en tiempo real de contenido grabado, con bajo consumo energético.
- Procesamiento de audio en el borde (edge computing): su tamaño reducido y formato CoreML lo hacen candidato para dispositivos con recursos limitados donde no es viable ejecutar modelos de transcripción grandes.
- Integración en pipelines de accesibilidad: transcripción de audio para personas con discapacidad auditiva en aplicaciones Apple, siempre que se valide su calidad.
- Prototipado rápido en Swift: desarrolladores que trabajan con Core ML pueden cargar el modelo directamente en proyectos Xcode para experimentar con transcripción sin depender de servicios externos.
- Investigación sobre eficiencia de modelos de audio: útil como referencia para estudiar el rendimiento de conversiones CoreML de modelos de transcripción en hardware Apple.

Advertencia: al no haber documentación ni benchmarks, estos casos son hipotéticos y requieren validación empírica antes de su adopción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (al ser CoreML, el modelo se ejecuta en memoria unificada de los chips Apple, no en VRAM dedicada).
- GPU recomendadas: no disponible; por el formato, está orientado a Apple Silicon (M1/M2/M3/M4) y chips A-series con Neural Engine.
- Compatibilidad con GPU de consumo (NVIDIA/AMD): no aplicable directamente, ya que CoreML no se ejecuta en GPU NVIDIA/AMD de forma nativa.
- Opciones de despliegue: Core ML (Xcode, coremltools), potencialmente conversión a otros formatos no documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables en la misma categoría (transcripción de audio en formato CoreML) ni de datos de rendimiento del modelo analizado que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Documentación inexistente: la model card no describe el modelo, su entrenamiento ni su uso; esto impide evaluar su idoneidad.
- Sin validación independiente: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso o validación por parte de la comunidad.
- Riesgo de alucinación y errores de transcripción: inherente a todo modelo de speech-to-text, pero no cuantificado para este modelo.
- Idiomas no especificados: se desconoce si soporta castellano u otros idiomas; no debe asumirse multilingüismo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; verificar la procedencia del modelo base "cohere-transcribe-2.0-nano" y sus posibles restricciones adicionales.
- Dependencia del ecosistema Apple: el formato CoreML limita su uso a plataformas Apple, salvo conversión adicional no documentada.
- Posible desactualización o abandono: repositorio creado y actualizado en la misma fecha, sin actividad posterior conocida.

## Enlaces

- Hugging Face: https://huggingface.co/symphonics/cohere-transcribe-2.0-nano-CoreML
- No se han encontrado enlaces adicionales relevantes (papers, blogs, repos, demos) en la búsqueda web.
