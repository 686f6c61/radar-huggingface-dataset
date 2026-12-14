# XXXXRT/GPT-SoVITS-v2ProPlus

## Resumen

GPT-SoVITS-v2ProPlus es un paquete de pesos convertidos para inferencia del sistema de síntesis de voz (TTS) con clonación de voz GPT-SoVITS, publicado por el usuario XXXXRT y preparado específicamente para ejecutarse en el runtime SGLang-Omni. El modelo sintetiza voz en chino, inglés o mezcla de ambos a partir de una grabación de referencia de 3 a 10 segundos y su transcripción, generando audio a 32 kHz mediante un decodificador VITS que emplea un embedding de hablante ERes2NetV2.

El repositorio no contiene pesos entrenados desde cero, sino una conversión de los pesos preentrenados de la release original de GPT-SoVITS (autor lj1995): el proceso de conversión pliega la normalización de pesos y elimina parámetros de entrenamiento no utilizados. No incluye fine-tuning ni voces de referencia. Junto con los pesos SoVITS en `sovits/`, el `config.json` raíz fija seis componentes auxiliares (modelo de texto a semántica, BERT, HuBERT, G2PW, frontend y verificación de hablante) a commits concretos del Hub.

Su relevancia es de infraestructura: permite desplegar un pipeline TTS con clonación de voz listo para producción sobre SGLang-Omni con pesos en safetensors y dependencias versionadas de forma reproducible, algo poco habitual en el ecosistema GPT-SoVITS, donde los pesos suelen distribuirse en formato `.pth`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline GPT-SoVITS (modelo de texto a semántica tipo GPT + decodificador VITS con embedding de hablante ERes2NetV2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la entrada es texto más audio de referencia de 3-10 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | chino (zh), inglés (en) y mezcla zh-en |
| Licencia | MIT para los pesos SoVITS; cada componente enlazado mantiene su propia licencia |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El pipeline sigue la arquitectura GPT-SoVITS: un modelo de texto a semántica (identificado en el config como `XXXXRT/GPT-SoVITS-s1v3`) convierte el texto de entrada en tokens semánticos, y un decodificador VITS (pesos `s2Gv2ProPlus` en `sovits/`) transforma esos tokens en audio a 32 kHz condicionado por un embedding de hablante extraído con ERes2NetV2. El frontend incluye BERT (`chinese-roberta-wwm-ext-large`), HuBERT (`chinese-hubert-base`) y G2PW para el procesamiento de texto chino.

Los pesos proceden de la release original de `lj1995/GPT-SoVITS` (commit `8f8857563c04`), concretamente de `v2Pro/s2Gv2ProPlus.pth` (SHA-256 `d42a22bb...`). La conversión para inferencia pliega la normalización de pesos y descarta parámetros de entrenamiento no usados. No se ha realizado fine-tuning adicional y no se incluye ninguna voz de referencia. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en chino, inglés y texto mixto zh-en.
- Clonación de voz zero-shot a partir de una grabación de referencia de 3 a 10 segundos con su transcripción.
- Generación de audio a 32 kHz mediante decodificador VITS.
- Condicionamiento de identidad de hablante mediante embedding ERes2NetV2.
- Procesamiento de texto chino con G2PW (grafema a fonema) y BERT.
- Servido como API HTTP compatible con el endpoint `/v1/audio/speech` de SGLang-Omni.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Doblaje y localización de contenido: sintetizar voces en chino o inglés clonando un locutor con permiso a partir de 3-10 segundos de referencia, útil para doblar vídeos o audiolibros manteniendo la identidad vocal.
- Asistentes de voz en producción: integrar el endpoint `/v1/audio/speech` de SGLang-Omni en un backend de atención al cliente para generar respuestas habladas con una voz corporativa fija.
- Audiolibros y narración automatizada: convertir texto largo en audio a 32 kHz con una voz consistente definida por una única referencia.
- Contenido educativo y accesibilidad: generar locuciones en chino e inglés para cursos, tutoriales o lectura de textos para personas con discapacidad visual.
- Prototipado de personajes y videojuegos: crear voces de personajes sin entrenamiento dedicado, usando distintas grabaciones de referencia para cada personaje.
- Investigación en clonación de voz: disponer de un pipeline reproducible con dependencias fijadas por commit para experimentos comparables de TTS y clonación.
- Generación de avisos y locuciones dinámicas: sintetizar mensajes variables (notificaciones, anuncios) en tiempo de ejecución mediante la API HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB, pero el pipeline carga además seis componentes auxiliares (BERT large, HuBERT, ERes2NetV2, etc.), por lo que el consumo real es mayor.
- GPU recomendadas: el autor indica ejecutar sobre una GPU NVIDIA; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible (no se indica VRAM mínima).
- Opciones de despliegue: SGLang-Omni con soporte de split-checkpoint (PR #5263), instalando el extra `.[gpt-sovits]` y sirviendo con `sgl-omni serve --model-path XXXXRT/GPT-SoVITS-v2ProPlus --port 8000`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-SoVITS-v2ProPlus (este) | no disponible | no disponible | zh, en | MIT (SoVITS) | Hugging Face, runtime SGLang-Omni |
| GPT-SoVITS-v2Pro | no disponible | no disponible | zh, en | MIT | Hugging Face (mismo runtime) |
| GPT-SoVITS-v5turbo | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo runtime) |
| GPT-SoVITS-v5dev | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo runtime) |

No se dispone de datos de rendimiento ni de parámetros para comparar cuantitativamente con alternativas de la misma categoría (por ejemplo, otros sistemas TTS con clonación de voz).

## Limitaciones y advertencias

- Solo soporta chino e inglés (incluida mezcla); otros idiomas no están cubiertos.
- Requiere una grabación de referencia de 3 a 10 segundos y su transcripción exacta; la calidad depende de la referencia.
- No incluye voces de referencia ni fine-tuning; el usuario debe aportar su propia voz con permiso de síntesis.
- Riesgo de uso indebido en suplantación de voz: el autor advierte explícitamente de usar solo voces con permiso.
- Licencia MIT para los pesos SoVITS, pero cada componente enlazado (BERT, HuBERT, G2PW, frontend, ERes2NetV2, s1v3) conserva su propia licencia y atribución, lo que debe revisarse antes de uso comercial.
- Depende de una versión concreta de SGLang-Omni con soporte de split-checkpoint (PR #5263); sin ella el modelo no carga.
- No hay datos publicados de calidad, latencia ni benchmarks; la evaluación en producción queda a cargo del usuario.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/XXXXRT/GPT-SoVITS-v2ProPlus
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS
- Release original (commit): https://huggingface.co/lj1995/GPT-SoVITS/tree/8f8857563c040d542de108a2c18b0425abd6c9c5
- Pesos originales s2Gv2ProPlus.pth: https://huggingface.co/lj1995/GPT-SoVITS/blob/8f8857563c040d542de108a2c18b0425abd6c9c5/v2Pro/s2Gv2ProPlus.pth
- PR de SGLang-Omni con soporte de split-checkpoint: https://github.com/sgl-project/sglang-omni/pull/5263
- Componente texto a semántica: https://huggingface.co/XXXXRT/GPT-SoVITS-s1v3
- Componente BERT: https://huggingface.co/XXXXRT/GPT-SoVITS-chinese-roberta-wwm-ext-large
- Componente HuBERT: https://huggingface.co/XXXXRT/GPT-SoVITS-chinese-hubert-base
- Componente G2PW: https://huggingface.co/XXXXRT/GPT-SoVITS-G2PW
- Componente frontend: https://huggingface.co/XXXXRT/GPT-SoVITS-frontend
- Componente ERes2NetV2: https://huggingface.co/XXXXRT/GPT-SoVITS-ERes2NetV2
- Variante V2 Pro: https://huggingface.co/XXXXRT/GPT-SoVITS-v2Pro
- Variante V5turbo: https://huggingface.co/XXXXRT/GPT-SoVITS-v5turbo
- Variante V5dev: https://huggingface.co/XXXXRT/GPT-SoVITS-v5dev
