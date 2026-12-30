# ttsfree/wolof-pocket-tts-onnx

## Resumen

Wolof Pocket TTS ONNX es un paquete de exportación a ONNX del modelo de síntesis de voz `abdazizsall/wolof-pocket-tts`, preparado por el proyecto TTSFree4U para ejecutar voces en wolof directamente en un navegador web. El modelo original es un ajuste fino del modelo Kyutai Pocket TTS (francés) sobre corpus de voz en wolof, y esta variante convierte los pesos a formato ONNX con cuantización int8 dinámica para reducir el tamaño y permitir inferencia en entornos con recursos limitados.

El paquete incluye el transformer del flow LM, la cabeza de flow-matching de un paso, el decodificador de audio Mimi y el condicionador de texto, junto con el tokenizador unigram original de 3000 piezas y dos voces predefinidas (femenina y masculina). Deliberadamente no incluye codificador de voz ni capacidad de clonación, siguiendo los términos de Kyutai Pocket TTS. Es relevante porque ofrece una vía práctica para dotar de voz a aplicaciones web en wolof, un idioma con recursos limitados en el ecosistema TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow LM transformer con cabeza de flow-matching de 1 paso y decodificador de audio Mimi |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 posiciones (KV cache) |
| Tipos de cuantizacion | int8 dinamico (per-channel) en flow LM y Mimi; weight-only int8 en text conditioner |
| Idiomas soportados | wolof (wo) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Kyutai Pocket TTS: un flow LM transformer que genera representaciones latentes de audio condicionadas por texto, una cabeza de flow-matching de un solo paso que produce el latente de audio, y un decodificador Mimi que convierte ese latente en forma de onda. El text conditioner realiza la búsqueda de embeddings de tokens con un tokenizador unigram de 3000 piezas, sin modificar respecto al original.

El modelo original fue ajustado a partir de Kyutai Pocket TTS (francés) y Mimi (Kyutai, CC BY 4.0) sobre datos de voz en wolof: galsenai Wolof TTS (Baamtu Datamation / GalsenAI, AI4D, CC BY 4.0), ALFFA (MIT, Gauthier et al., LREC 2016), Waxal (CC BY-SA 4.0), Kallaama (CC BY 4.0) y WolBanking77 (CC BY 4.0). Esta exportación ONNX aplica cuantización int8 dinámica per-channel a los pesos del flow LM y del decodificador Mimi, y cuantización weight-only int8 al condicionador de texto. El paquete incluye un vector de condicionamiento de voz de inicio de secuencia y dos embeddings de voz predefinidos extraídos de los hablantes de estudio del corpus galsenai/wolof_tts.

## Capacidades

- Síntesis de voz (text-to-speech) en wolof a partir de texto.
- Dos voces predefinidas: femenina ("Awa") y masculina ("Modou"), ambas derivadas de hablantes nativos del corpus galsenai/wolof_tts.
- Ejecución en navegador web mediante ONNX Runtime (el paquete está diseñado para un runtime web).
- Tokenizador unigram de 3000 piezas incluido para el procesamiento de texto en wolof.
- Normalizador de texto en wolof (`wolof_text`) portado desde el repositorio del modelo original.
- No soporta clonación de voz ni codificador de voz por diseño.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (es un modelo exclusivamente TTS).

## Casos de uso

- Síntesis de voz en aplicaciones web en wolof: el paquete está pensado para ejecutarse en el navegador con ONNX Runtime, lo que permite integrar lectura en voz alta de contenido en wolof sin depender de servicios en la nube.
- Accesibilidad para hablantes de wolof: convertir texto de interfaces, documentos o noticias a audio para usuarios con discapacidad visual o dificultades de lectura, usando las dos voces predefinidas.
- Aprendizaje de idiomas: generar audio de pronunciación de frases en wolof para materiales didácticos, aprovechando el tokenizador y el normalizador incluidos.
- Contenido educativo y divulgativo: producir locuciones en wolof para vídeos, cursos o pódcasts con las voces "Awa" y "Modou", sin necesidad de grabación humana.
- Sistemas de información pública: leer en voz alta avisos, noticias o comunicados en wolof en puntos de información o aplicaciones móviles, con inferencia local y sin coste de API.
- Prototipado de asistentes de voz en wolof: usar el modelo como componente TTS en un pipeline mayor de reconocimiento y generación de texto, aprovechando su tamaño reducido (repo de 0,1 GB) para despliegues ligeros.
- Investigación en TTS de bajos recursos: servir como base reproducible para experimentos de síntesis en wolof, dado que la licencia CC BY-SA 4.0 permite adaptaciones con atribución y share-alike.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB y los pesos están cuantizados a int8, por lo que la huella de memoria es reducida y compatible con entornos de pocos cientos de MB.
- GPU recomendadas: no disponible; el paquete está orientado a ejecución en navegador con ONNX Runtime, por lo que puede funcionar en CPU y en GPU de consumo mediante WebGPU/WebGL según el runtime.
- Cabe en GPU de consumo: sí, por el tamaño reducido del bundle (0,1 GB) y la cuantización int8; no se especifican modelos concretos de GPU.
- Opciones de despliegue: ONNX Runtime en navegador (objetivo principal del bundle); también puede ejecutarse con ONNX Runtime en servidor o en local, aunque no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS ONNX).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ttsfree/wolof-pocket-tts-onnx | no disponible | 384 posiciones (KV cache) | wolof | CC BY-SA 4.0 | ONNX (int8) |
| abdazizsall/wolof-pocket-tts | no disponible | no disponible | wolof | CC BY-SA 4.0 | no disponible (modelo original) |
| Kyutai Pocket TTS (francés) | no disponible | no disponible | frances | CC BY 4.0 (Mimi) / MIT (codigo) | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite dos voces predefinidas; no hay clonación de voz ni codificador de voz, por lo que no se pueden sintetizar voces nuevas.
- Los términos heredados de Kyutai Pocket TTS prohíben la clonación de voz y la suplantación de identidad sin consentimiento legal explícito, así como la generación de contenido engañoso o dañino.
- La licencia CC BY-SA 4.0 exige atribución y share-alike: cualquier obra derivada debe distribuirse bajo la misma licencia.
- El modelo está limitado al idioma wolof; no se documenta soporte multilingüe.
- El contexto del KV cache es de 384 posiciones, lo que limita la longitud de las secuencias de texto procesables.
- No se han publicado benchmarks ni métricas de calidad (MOS, WER, latencia), por lo que no hay evidencia cuantitativa de rendimiento en la informacion disponible.
- Riesgo de alucinación y sesgos: no documentado en la informacion disponible; al ser un modelo TTS, los riesgos se centran en la calidad de la pronunciación y en el uso indebido de las voces.
- El proyecto TTSFree4U asigna nombres comerciales ("Awa", "Modou") a hablantes que no están nombrados en el dataset original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ttsfree/wolof-pocket-tts-onnx
- Modelo original: https://huggingface.co/abdazizsall/wolof-pocket-tts
- Proyecto TTSFree4U: https://ttsfree4u.vercel.app
- Dataset de voces: https://huggingface.co/datasets/galsenai/wolof_tts
- TTSFree: https://ttsfree.com/
- TTSFree (net): https://ttsfree.net/en
- TTSFree India: https://ttsfree.in/
