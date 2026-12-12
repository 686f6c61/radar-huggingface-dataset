# thepatch/Magenta-RealTime-3-GGUF

## Resumen

Magenta RealTime 3 GGUF es una conversión al formato GGUF del modelo Magenta RealTime 3 de Google DeepMind, publicada por el usuario thepatch. Se trata de un modelo de audio-a-audio especializado en la generación de acompañamiento musical: recibe audio de entrada, un rol de acompañamiento y, opcionalmente, indicaciones de estilo en texto, y produce acompañamiento instrumental coherente con la señal original. El paquete incluye tanto el transformer principal como el códec SpectroStream necesario para decodificar el audio.

El modelo base cuenta con aproximadamente 2.300 millones de parámetros (2.306.516.694 según los pesos en safetensors) y está pensado para ejecutarse en tiempo real mediante el runtime mrt.cpp, una implementación en C++ orientada a inferencia local eficiente. La conversión GGUF facilita el despliegue en hardware de consumo, algo inviable con el checkpoint original en safetensors.

Esta ficha describe la versión cuantizada publicada por thepatch, no el modelo original de Google. La licencia CC BY 4.0 permite uso comercial con atribución, lo que hace atractiva esta variante para proyectos de producción musical asistida por IA que necesiten ejecución local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/magenta-realtime-3) con codec de audio SpectroStream |
| Parametros totales | 2.306.516.694 (aprox. 2,3 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (transformer); F32 (codec SpectroStream) |
| Idiomas soportados | no disponible (modelo de audio; el prompting textual usa MusicCoCa) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de Google DeepMind diseñado para generación de acompañamiento musical condicionada. La canalización completa consta de dos componentes: el transformer, que genera representaciones latentes de audio condicionadas por la señal de entrada, el rol de acompañamiento y, opcionalmente, un prompt de estilo; y el códec SpectroStream, que convierte esas representaciones en audio estéreo a 48 kHz. En esta conversión GGUF, las proyecciones del transformer se cuantizan con GGML mientras que el codec se mantiene en F32 para preservar la calidad de decodificación.

El condicionamiento textual se realiza mediante los recursos MusicCoCa de Google (spm.model, text_encoder.tflite, mapper.tflite y pretrained_vector_quantizer.tflite), que traducen el prompt de estilo a un espacio de embeddings musicales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión parte del checkpoint mrt3_base.safetensors en la revisión d432ee581d834114ee99e1b11cca1b1d91f5b61b, con SHA-256 7cf961f6b16a21e51ed10832051a9a7f7147e0d869d54d16d040edb411ab1b96.

## Capacidades

- Generación de acompañamiento musical condicionado por audio de entrada (audio-to-audio).
- Control del rol de acompañamiento (por ejemplo, bajo, batería u otros instrumentos según el modelo base).
- Condicionamiento opcional mediante prompts de estilo en texto a través de MusicCoCa.
- Salida de audio estéreo a 48 kHz gracias al codec SpectroStream.
- Inferencia en tiempo real mediante el runtime mrt.cpp.
- Ejecución local en hardware de consumo gracias a la cuantización GGUF.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso; es un modelo estrictamente de audio.
- Capacidades multilingües: no disponible (el condicionamiento textual depende de los embeddings musicales de MusicCoCa, no de un modelo de lenguaje general).

## Casos de uso

- Producción musical asistida en estudio: el modelo genera una pista de acompañamiento alineada con una grabación existente, permitiendo al músico iterar sobre arreglos sin grabar cada instrumento por separado.
- Jam sessions en tiempo real: gracias al runtime mrt.cpp y a la cuantización Q4_K_M, se puede integrar en un flujo de audio en vivo donde el modelo responde a la interpretación del usuario con acompañamiento instrumental.
- Prototipado rápido de ideas musicales: compositores que necesitan maquetas con banda completa pueden generar acompañamiento a partir de una línea melódica o rítmica de referencia.
- Herramientas educativas de armonía y arreglos: el modelo permite a estudiantes escuchar cómo distintos roles de acompañamiento encajan sobre una progresión dada, con control de estilo mediante texto.
- Aplicaciones de creación musical para usuarios sin formación técnica: interfaces sencillas que graban una idea y devuelven un acompañamiento completo, ejecutándose localmente sin costes de API.
- Investigación en generación musical: la disponibilidad en GGUF y la licencia CC BY 4.0 facilitan la experimentación y la reproducibilidad en entornos académicos con GPUs de consumo.
- Integración en DAWs o plugins: el formato GGUF y el runtime C++ permiten embeber el modelo en herramientas de escritorio con requisitos de latencia estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,7 GB en total, incluyendo transformer Q4_K_M, transformer Q8_0 y codec F32. La variante Q4_K_M ronda los 1,3-1,5 GB; la Q8_0, aproximadamente 2,5 GB; el codec F32 añade alrededor de 1 GB. El uso simultáneo de transformer y codec requiere en torno a 3-4 GB de VRAM en Q4_K_M y 4-5 GB en Q8_0.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría esperar buen rendimiento en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100, pero son estimaciones basadas en el tamaño del modelo, no datos publicados.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM para la variante Q4_K_M, aunque no se confirma oficialmente.
- Opciones de despliegue: runtime mrt.cpp (requerido para esta conversión). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de audio con arquitectura específica.
- Latencia y throughput: no disponibles. El modelo está diseñado para operación en tiempo real, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Magenta RealTime 3 GGUF (thepatch) | ~2,3 mil millones | no disponible | Acompañamiento musical audio-to-audio | CC BY 4.0 | GGUF |
| google/magenta-realtime-3 (original) | ~2,3 mil millones | no disponible | Acompañamiento musical audio-to-audio | CC BY 4.0 | safetensors |
| Otras alternativas de generación musical | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer comparaciones cuantitativas con otros modelos de generación musical. La alternativa más directa es el checkpoint original de Google en safetensors, que ofrece la misma funcionalidad pero requiere más recursos y no está optimizado para inferencia local en tiempo real.

## Limitaciones y advertencias

- Esta ficha describe una conversión de terceros (thepatch), no el modelo oficial de Google. La calidad y fidelidad de la cuantización no están avaladas por el desarrollador original.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al checkpoint original; para máxima calidad debe usarse Q8_0 o el modelo base en safetensors.
- El modelo está especializado exclusivamente en acompañamiento musical; no sirve para generación de texto, código, visión ni otras tareas.
- No se documentan sesgos específicos, pero los modelos generativos de audio pueden reproducir estilos, instrumentaciones o patrones presentes en sus datos de entrenamiento, con riesgo de sesgo estilístico y cultural.
- Riesgo de alucinación en sentido musical: el modelo puede generar acompañamientos incoherentes con la armonía o el tempo de la entrada, especialmente con señales de audio atípicas o ruidosas.
- El condicionamiento textual depende de recursos externos de MusicCoCa que deben descargarse por separado; sin ellos, el prompting de estilo no funciona.
- La licencia CC BY 4.0 exige atribución a Google LLC como titular de los pesos originales; debe revisarse la tarjeta del modelo original para los términos de uso completos.
- No se especifican limitaciones de longitud de contexto ni de duración máxima de audio procesable.
- El runtime mrt.cpp es un proyecto de terceros; su madurez, soporte y estabilidad en producción no están garantizados por Google.

## Enlaces

- Repositorio GGUF: https://huggingface.co/thepatch/Magenta-RealTime-3-GGUF
- Modelo base original: https://huggingface.co/google/magenta-realtime-3
- Términos de uso del modelo original: https://huggingface.co/google/magenta-realtime-3#terms-of-use
- Recursos MusicCoCa (revisión fijada): https://huggingface.co/google/magenta-realtime-3/tree/d432ee581d834114ee99e1b11cca1b1d91f5b61b/resources/musiccoca
- Checkpoint original: https://huggingface.co/google/magenta-realtime-3/blob/d432ee581d834114ee99e1b11cca1b1d91f5b61b/checkpoints/mrt3_base.safetensors
- Runtime mrt.cpp: https://github.com/betweentwomidnights/mrt.cpp
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
