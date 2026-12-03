# sivasub987/nekospeak-phonon-offline

## Resumen

NekoSpeak · offline Phonon assets es un repositorio de distribución de los modelos de síntesis de voz Phonon de Gradium, empaquetados para su uso sin conexión. No se trata de un modelo nuevo ni de un entrenamiento propio: el autor, sivasub987, publica copias sin modificar y con checksum fijado de los modelos Phonon English y Phonon Multilingual, junto con las voces predefinidas públicas de Gradium. El objetivo es facilitar la descarga e integración local de un motor TTS ligero en inglés, francés, alemán, español y portugués.

El componente principal es Phonon 40M, un modelo text-to-speech de aproximadamente 50,5 millones de parámetros (según los safetensors del repo), disponible en formato ONNX y GGUF para inferencia offline. Su tamaño reducido (repo de 0,4 GB) permite desplegarlo en entornos con recursos limitados, desde portátiles hasta dispositivos embebidos, sin depender de servicios en la nube.

La relevancia actual reside en la combinación de licencia permisiva para las voces (Apache-2.0) con una licencia no comercial para los pesos del modelo (CC BY-NC 4.0), lo que lo hace útil para prototipos, investigación y aplicaciones personales, pero no para productos comerciales sin licencia adicional de Gradium.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS Phonon de Gradium; pesos en ONNX y GGUF) |
| Parametros totales | 50.539.363 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (representación inglesa publicada por ldenoue); ONNX de precisión no especificada |
| Idiomas soportados | en, fr, de, es, pt |
| Licencia | phonon-cc-by-nc-4.0-and-apache-2.0-voices (pesos CC BY-NC 4.0; voces Apache-2.0) |
| Formato de pesos | ONNX, GGUF, safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna de Phonon 40M en la documentación proporcionada. Por el nombre y el pipeline (text-to-speech) se trata de un modelo acústico neuronal de Gradium orientado a síntesis de voz, con variantes English y Multilingual. El repositorio distribuye los archivos sin modificar desde las fuentes fijadas: el modelo inglés procede del mirror público Q8 de ldenoue y el multilingüe de la conversión ONNX de melser, ambos derivados de los pesos originales de Gradium.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla si emplea decodificación especulativa, atención lineal u otras innovaciones. El autor indica explícitamente que no incluye grabaciones, credenciales ni voces clonadas personales, y que no es un release oficial de Gradium.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, francés, alemán, español y portugués.
- Generación de audio a partir de texto con voces predefinidas públicas incluidas en el paquete.
- Inferencia completamente offline una vez descargados los archivos; solo se requiere internet para la descarga inicial.
- Compatibilidad con formatos ONNX y GGUF, lo que permite ejecución en runtimes ligeros y en CPU.
- No incluye clonación de voz, encoder de hablante ni grabaciones personales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Lectura por voz de documentos y artículos: el modelo puede convertir texto en audio en cinco idiomas europeos, adecuado para aplicaciones de accesibilidad y lectores de pantalla que requieran funcionar sin conexión.
- Asistentes de voz embebidos: su tamaño reducido (50M de parámetros, repo de 0,4 GB) permite integrarlo en dispositivos con recursos limitados, como Raspberry Pi o sistemas empotrados, usando ONNX Runtime.
- Prototipado de interfaces conversacionales: útil en fase de desarrollo para generar respuestas habladas en aplicaciones de chat o IVR sin coste de API, siempre que el uso sea no comercial.
- Generación de audiolibros y contenido educativo: la licencia CC BY-NC 4.0 permite su uso en proyectos educativos y personales con atribución a Gradium.
- Localización de contenido multimedia: la variante multilingüe facilita doblar o narrar material en francés, alemán, español y portugués desde un mismo motor.
- Investigación en TTS: sirve como línea base reproducible para experimentos de síntesis de voz, gracias a los checksums fijados y a la disponibilidad de formatos ONNX y GGUF.
- Pruebas de integración en pipelines de CI: al no requerir autenticación de Hugging Face, puede descargarse en entornos automatizados para tests de regresión de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 50,5M de parámetros, la inferencia en FP32 requiere aproximadamente 0,2 GB de memoria, y en Q8 alrededor de 0,05 GB, sin contar buffers de audio.
- GPU recomendadas: no es necesario GPU dedicada; funciona en CPU. Cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (formato ONNX), llama.cpp u otros runtimes compatibles con GGUF, y scripts propios de Python.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|
| NekoSpeak Phonon offline (este repo) | 50,5M | en, fr, de, es, pt | CC BY-NC 4.0 (pesos) + Apache-2.0 (voces) | ONNX, GGUF, safetensors | Hugging Face, sin login |
| Gradium Phonon 40M English (original) | ~40M | en | CC BY-NC 4.0 | no disponible | Hugging Face |
| Gradium Phonon 40M Multilingual (original) | ~40M | multilingüe | CC BY-NC 4.0 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no comercial: los pesos están bajo CC BY-NC 4.0, por lo que no se permite su uso comercial sin autorización de Gradium. Las voces, en cambio, son Apache-2.0.
- El repositorio no es un release oficial de Gradium ni un modelo nuevo; es una redistribución de archivos de terceros con checksums fijados.
- No incluye clonación de voz ni encoder de hablante; solo voces predefinidas públicas.
- Solo se deben usar voces propias o con permiso explícito, según indica el autor.
- No hay datos publicados sobre sesgos, tasa de alucinación o calidad de síntesis por idioma.
- El rendimiento en español, francés, alemán y portugués depende de la variante multilingüe; no se detalla la cobertura por idioma.
- Al ser una distribución no oficial, la disponibilidad futura de los archivos depende del autor del repositorio y de las fuentes originales.
- No se documentan limitaciones de longitud de contexto ni de texto de entrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sivasub987/nekospeak-phonon-offline
- Modelo original Phonon English: https://huggingface.co/gradium/phonon-40m-en
- Modelo original Phonon Multilingual: https://huggingface.co/gradium/phonon-40m-multilingual
- Mirror Q8 inglés de ldenoue: https://huggingface.co/ldenoue/phonon-40m-en/tree/d6bddbc82c1674cc3fdf81f164fd239687f0e54d
- Conversión ONNX multilingüe de melser: https://huggingface.co/melser/phonon-40m-multilingual-onnx/tree/9375004a11378f4631b8df4b0f2f6dad79b2981b
- Voces Phonon de Gradium: https://huggingface.co/gradium/phonon-voices/tree/0ee17205f254b5abc43b266c8a0f215565c352f7
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
