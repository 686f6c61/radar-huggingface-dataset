# zerochocobo/MOSS-TTS-Nano_ONNX_INT8

## Resumen

MOSS-TTS-Nano ONNX (INT8) es una adaptación no oficial del modelo de síntesis de voz MOSS-TTS-Nano 100M de OpenMOSS, junto con su tokenizador de audio MOSS-Audio-Tokenizer-Nano, convertida a formato ONNX con cuantización INT8 para su ejecución con ONNX Runtime en dispositivos de recursos limitados. La publicación corre a cargo del usuario zerochocobo y mantiene la licencia Apache 2.0 del proyecto original.

El modelo resuelve la necesidad de disponer de un sistema de text-to-speech compacto y portable que no requiera GPUs de gran tamaño ni frameworks de inferencia pesados, algo relevante para aplicaciones de escritorio, embebidos o entornos con restricciones de memoria. Incluye 12 voces predefinidas y un codificador de referencia para clonación de voz a partir de una grabación.

El repositorio ocupa aproximadamente 0,2 GB y se distribuye en dos archivos comprimidos: uno con el modelo de habla y las voces predefinidas, y otro con el codificador de referencia necesario para añadir voces nuevas. No se especifica la longitud de contexto ni los idiomas soportados más allá de la etiqueta de pipeline text-to-speech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz MOSS-TTS-Nano (arquitectura interna no detallada) con tokenizador de audio MOSS-Audio-Tokenizer-Nano |
| Parametros totales | 100M (según el nombre del modelo original MOSS-TTS-Nano 100M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (grafos ONNX adaptados para programa nativo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetados en archivos ZIP con partes de 32 MiB) |

## Arquitectura y entrenamiento

El modelo original es MOSS-TTS-Nano 100M, desarrollado por OpenMOSS, acompañado de MOSS-Audio-Tokenizer-Nano como tokenizador de audio. La adaptación de zerochocobo convierte los pesos del modelo de habla a INT8 y adapta los grafos ONNX para su uso desde un programa nativo. No se proporciona información sobre la arquitectura interna (transformer, difusión, codec neural, etc.), los datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card indica que se conservaron 12 de las voces predefinidas publicadas por el proyecto original, identificadas como códigos de prompt, sin incluir grabaciones originales. El segundo archivo, `moss-clone`, contiene el codificador de referencia, necesario únicamente para añadir una voz nueva a partir de una grabación. Los archivos de más de 32 MiB dentro de cada archivo ZIP se almacenan en partes (`name.part000`, `name.part001`, ...) que deben unirse en orden antes de su uso.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) mediante ONNX Runtime.
- Ejecución en dispositivos con recursos limitados gracias a la cuantización INT8 y al formato ONNX.
- Uso de 12 voces predefinidas incluidas en el paquete `moss-narration`.
- Clonación de voz a partir de una grabación mediante el codificador de referencia incluido en `moss-clone`.
- Integración en programas nativos gracias a la adaptación de los grafos ONNX.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni otros modos especiales.

## Casos de uso

- **Lectura de textos en aplicaciones de escritorio**: el formato ONNX con INT8 permite integrar la síntesis de voz en aplicaciones nativas sin depender de un framework de inferencia completo, reduciendo el tamaño de despliegue a unos 0,2 GB.
- **Sistemas embebidos y dispositivos de poca memoria**: la cuantización INT8 y el tamaño reducido del modelo (100M de parámetros) lo hacen adecuado para dispositivos con RAM y almacenamiento limitados donde no caben modelos TTS mayores.
- **Narración de contenido con voces predefinidas**: mediante el paquete `moss-narration` y sus 12 voces, se puede generar audio para lectores de noticias, accesibilidad o contenidos de audio bajo demanda sin necesidad de grabaciones adicionales.
- **Personalización de voces con grabaciones propias**: el encodificador de referencia de `moss-clone` permite crear una voz a partir de una grabación en escenarios como asistentes personales o locuciones de marca, siempre que se cuente con los derechos de la voz original.
- **Generación de audio en entornos offline**: al ejecutarse con ONNX Runtime, el modelo puede desplegarse en sistemas sin conexión a servicios en la nube, útil en aplicaciones de accesibilidad o dispositivos industriales.
- **Prototipado rápido de funciones TTS**: el tamaño pequeño y la licencia Apache 2.0 reducen la fricción para evaluar la calidad de la síntesis antes de adoptar un modelo mayor en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de voz (MOS, WER, etc.) ni comparativas de latencia o rendimiento con el modelo original en FP32.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no se proporciona una cifra explícita; el repositorio ocupa 0,2 GB y el modelo tiene 100M de parámetros, por lo que el consumo de memoria es reducido, aunque el valor exacto no está disponible.
- GPU recomendadas: no disponibles; el modelo está orientado a ONNX Runtime en dispositivos pequeños, lo que sugiere uso en CPU, aunque no se descartan GPUs.
- Compatibilidad con GPU de consumo: no se especifica un modelo concreto, pero por tamaño de parámetros es esperable que quepa en GPUs de consumo modestas.
- Opciones de despliegue: ONNX Runtime; la model card indica que los grafos fueron adaptados para un programa nativo, pero no detalla integración con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos TTS comparables (parámetros, contexto, rendimiento o licencia) con los que contrastar esta adaptación.

## Limitaciones y advertencias

- Adaptación no oficial: no es una publicación de OpenMOSS y puede divergir del comportamiento del modelo original.
- Derechos sobre las voces predefinidas: las voces son códigos de prompt publicados por el proyecto original y no se incluyen grabaciones originales; la licencia Apache 2.0 no confirma por separado los derechos sobre las grabaciones que sirvieron para crearlas.
- Clonación de voz: solo debe clonarse voces con permiso del titular; existe riesgo de uso indebido.
- Idiomas soportados: no disponibles, por lo que no puede garantizarse el rendimiento en castellano u otros idiomas.
- Longitud de contexto: no disponible, lo que impide planificar textos largos sin pruebas previas.
- Riesgo de alucinación: no documentado; en TTS esto puede manifestarse como artefactos o pronunciación incorrecta, pero no hay datos al respecto.
- Empaquetado: los archivos de más de 32 MiB están divididos en partes que deben unirse en orden antes de utilizarse.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse el archivo LICENSE incluido por las condiciones del upstream.

## Enlaces

- Hugging Face: https://huggingface.co/zerochocobo/MOSS-TTS-Nano_ONNX_INT8
- Repositorio original OpenMOSS MOSS-TTS-Nano: https://github.com/OpenMOSS/MOSS-TTS-Nano (revisión `8b7bcc9341b3b4ef3a3a58ba1338a7d85ff133eb`)
- Modelo original onnx: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX (revisión `f52645cb467506d8e18e746ddd59482685b74e58`)
- Tokenizador de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX (revisión `ceff0d0749bfb3fa2d61149794ec6feef0d1e1ae`)
