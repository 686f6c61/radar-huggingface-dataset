# Younicorn/voice-isolator-ONNX

## Resumen

voice-isolator-ONNX es la exportación a formato ONNX del modelo inworld/voice-isolator, publicada por el usuario Younicorn. Se trata de un modelo de aislamiento de voz (voice isolation o speech separation) cuyo objetivo es separar la señal de voz humana del ruido de fondo o de otras fuentes sonoras en una grabación. El repositorio contiene el grafo en precisión float32, con pesos externos en ficheros `*.onnx_data`, listo para cargarse directamente desde cualquier runtime de ONNX Runtime.

La relevancia de esta publicación es fundamentalmente de empaquetado y portabilidad: convierte un modelo originalmente distribuido en otro formato en un artefacto ONNX consumible desde Python, C++, C# o transformers.js, lo que facilita su integración en aplicaciones nativas y en el navegador. El autor documenta explícitamente que solo se publica la variante float32 porque las demás precisiones evaluadas perdían calidad y fueron descartadas.

El tamaño del repositorio es de aproximadamente 0,3 GB y la licencia es Apache 2.0, heredada del modelo base. No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | solo float32 (fp32); el autor indica que otras precisiones perdieron calidad y fueron eliminadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafo `onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base inworld/voice-isolator en la documentación proporcionada. La model card únicamente describe el proceso de exportación: un grafo ONNX por componente y precisión, con los pesos almacenados en ficheros externos adyacentes (`*.onnx_data`). No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO.

La única innovación técnica documentada es la estrategia de empaquetado: se publica exclusivamente la precisión float32 tras comprobar que las variantes de menor precisión degradaban la calidad de la tarea. El autor menciona métricas propias de la tarea (WER y MASE, donde menor es mejor; otras métricas donde mayor es mejor) y una medida de fidelidad al float32 basada en similitud coseno, aunque en la tabla publicada solo aparece la fila de fp32 sin valores numéricos de calidad, velocidad ni VRAM.

## Capacidades

- Aislamiento de voz: separación de la señal de voz respecto al ruido de fondo u otras fuentes sonoras.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en CPU, GPU y WebGPU según la model card.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, lo que es coherente con un modelo de procesamiento de audio.
- Capacidades multilingües: no disponibles (la tarea es de procesamiento de señal, no dependiente de idioma en la documentación aportada).
- No se menciona modo thinking ni otras capacidades especiales.

## Casos de uso

- Limpieza de audio en llamadas y videoconferencias: el modelo puede aplicarse en tiempo de ejecución sobre el flujo de audio del micrófono para atenuar ruido ambiental antes de enviarlo, integrándose vía ONNX Runtime en clientes de escritorio o web (WebGPU).
- Preprocesado en pipelines de reconocimiento automático del habla: al aislar la voz antes de la transcripción se reduce el WER del sistema ASR aguas abajo, especialmente en grabaciones con ruido de fondo.
- Postproducción de pódcasts y vídeo: separar la voz del ruido de sala o de fuentes musicales para obtener pistas limpias antes de la mezcla.
- Procesamiento por lotes en servidores: al ejecutarse en CPU o GPU mediante ONNX Runtime, permite limpiar archivos de audio en pipelines de ingesta sin depender de frameworks de deep learning específicos.
- Aplicaciones nativas de escritorio: al disponer de grafos ONNX, puede embeberse en software en C++ o C# sin requerir Python en producción.
- Herramientas en el navegador: la compatibilidad con WebGPU permite ejecutar el aislamiento de voz en el cliente, evitando enviar audio a servidores y reduciendo requisitos de privacidad y latencia.
- Transcripción de reuniones y actas: combinado con un modelo ASR, mejora la calidad de entrada en grabaciones de sala con múltiples hablantes y ruido.

## Benchmarks y rendimiento

La model card menciona que las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, y define métricas de calidad (WER, MASE, fidelidad por similitud coseno), pero la tabla publicada solo contiene la fila de fp32 sin valores numéricos de calidad, velocidad ni VRAM. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica; la model card cita una RTX 4070 Ti (12 GB) como plataforma de medición, pero no indica el consumo real.
- Tamaño del artefacto: 257 MB para el grafo fp32, más los ficheros de pesos externos `*.onnx_data`; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no disponibles; el autor solo documenta pruebas en RTX 4070 Ti.
- Compatibilidad con GPU de consumo: probable según la plataforma de medición citada, aunque no se confirma con cifras de VRAM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; ejecución en CPU, GPU y WebGPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio autor referencia inworld/voice-isolator como modelo base, del que esta publicación es una exportación ONNX en float32. No se han publicado datos que permitan comparar parámetros, contexto, rendimiento ni licencia con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo se publica la precisión float32; el autor indica que las variantes de menor precisión perdían calidad y fueron eliminadas, por lo que no hay opciones cuantizadas para reducir memoria o aumentar velocidad.
- No se documentan sesgos conocidos, pero al ser un modelo de audio, su rendimiento puede degradarse en condiciones acústicas distintas a las del entrenamiento (ruido extremo, reverberación, códecs agresivos).
- Riesgo de artefactos o distorsión en la voz aislada, especialmente en pasajes con solapamiento de hablantes o ruido no estacionario; no se aportan métricas de calidad que permitan cuantificarlo.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones originales de inworld/voice-isolator.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día, lo que sugiere que no ha sido validado por la comunidad.
- No se especifican requisitos de preprocesado (frecuencia de muestreo, formato de entrada), lo que exige consultar el modelo base para una integración correcta.
- No hay información sobre idiomas ni sobre el comportamiento del modelo con voces no presentes en el entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/voice-isolator-ONNX
- Modelo base: https://huggingface.co/inworld/voice-isolator
