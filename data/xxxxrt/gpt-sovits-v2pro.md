# XXXXRT/GPT-SoVITS-v2Pro

## Resumen

GPT-SoVITS-v2Pro es un modelo de síntesis de voz (text-to-speech) con capacidad de clonación de voz zero-shot, publicado por el usuario XXXXRT como conversión de los pesos preentrenados de GPT-SoVITS (lj1995/GPT-SoVITS) para su uso en el runtime SGLang-Omni. El modelo sintetiza voz en chino, inglés o mezcla de ambos a partir de una grabación de referencia de 3 a 10 segundos junto con su transcripción, sin necesidad de fine-tuning adicional por voz.

Técnicamente combina una etapa de texto a semántica (componente GPT-SoVITS-s1v3) con un decodificador VITS que emplea embeddings de hablante ERes2NetV2 y genera audio a 32 kHz. El repositorio, de 0,3 GB, almacena únicamente los pesos V2 Pro y la configuración, y fija por commit seis componentes auxiliares (BERT, HuBERT, G2PW, frontend y verificación de hablante) que el loader ensambla desde la caché de Hugging Face.

Su relevancia radica en que ofrece un pipeline de clonación de voz reproducible y con versiones fijadas (pinning por SHA de commit), orientado a despliegue en GPU NVIDIA mediante SGLang-Omni, con pesos en safetensors y licencia MIT para los pesos SoVITS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline GPT-SoVITS: etapa texto-a-semántica (s1v3) + decodificador VITS con embedding de hablante ERes2NetV2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (referencia de audio de 3-10 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), inglés (en) y mezcla zh-en |
| Licencia | MIT (pesos SoVITS); cada componente enlazado mantiene su propia licencia |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 32 kHz |
| Tamano del repositorio | 0,3 GB |
| Runtime | SGLang-Omni (con soporte de split-checkpoint, PR #5263) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-SoVITS en su variante V2 Pro. La generación se divide en dos etapas: primero, un componente de texto a semántica (XXXXRT/GPT-SoVITS-s1v3, fijado en el commit `deb8ff41a0be`) convierte el texto de entrada en representaciones semánticas; después, un decodificador VITS (pesos `s2Gv2Pro.pth`, SHA-256 `0f8ead815234365edf045c6d86370ed6e4f440e8195be77ff0ea72684ad406a5`) genera la forma de onda a 32 kHz condicionada por un embedding de hablante extraído con ERes2NetV2 a partir del audio de referencia.

El pipeline se apoya en seis componentes auxiliares fijados por commit: el modelo de texto-a-semántica, BERT chino (chinese-roberta-wwm-ext-large), HuBERT chino (chinese-hubert-base), G2PW para conversión grafema-fonema en chino, un módulo frontend y el verificador de hablante ERes2NetV2. Los pesos se obtuvieron convirtiendo la release oficial de GPT-SoVITS: la conversión pliega la normalización de pesos y elimina parámetros de entrenamiento no usados. No se incluye fine-tuning ni voz de referencia en el repositorio; la clonación se realiza en inferencia a partir del audio de referencia aportado por el usuario.

## Capacidades

- Síntesis de voz (text-to-speech) en chino, inglés y texto mixto zh-en.
- Clonación de voz zero-shot a partir de una grabación de referencia de 3 a 10 segundos y su transcripción.
- Generación de audio a 32 kHz mediante decodificador VITS.
- Condicionamiento por embedding de hablante ERes2NetV2 para preservar el timbre de la voz de referencia.
- Conversión grafema-fonema para chino mediante G2PW.
- Servicio HTTP compatible con el endpoint `/v1/audio/speech` de SGLang-Omni.
- Verificación de hablante integrada como componente del pipeline.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada más allá del audio de referencia.

## Casos de uso

- Doblaje y localización de contenido: el modelo permite generar locuciones en chino o inglés clonando la voz de un actor a partir de 3-10 segundos de referencia, lo que facilita producir versiones localizadas sin regrabar al intérprete original.
- Audiolibros y narración automatizada: con una muestra corta de la voz del narrador se pueden sintetizar capítulos completos a 32 kHz, manteniendo consistencia de timbre gracias al embedding ERes2NetV2.
- Asistentes de voz y agentes conversacionales: el endpoint `/v1/audio/speech` de SGLang-Omni permite integrar la síntesis en un servidor HTTP desplegado en GPU NVIDIA, sirviendo respuestas habladas a aplicaciones de atención al cliente o interfaces de voz.
- Accesibilidad y lectura de contenido: conversión de texto a voz para personas con discapacidad visual o para leer documentos y noticias en chino e inglés con una voz personalizada.
- Prototipado de personajes y videojuegos: generación rápida de voces de personajes a partir de muestras de referencia, útil en fases de preproducción donde no se dispone de grabaciones definitivas.
- Investigación en clonación de voz: el repositorio fija cada dependencia a un commit concreto y publica checksums (SHA256SUMS), lo que facilita la reproducibilidad de experimentos y comparativas entre variantes (V2 ProPlus, V5turbo, V5dev).
- Generación de contenido multilingüe mixto: escenarios donde una misma frase combina chino e inglés (por ejemplo, términos técnicos en inglés dentro de una locución china) se resuelven en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria según la model card (el comando de servicio indica ejecutar en una GPU NVIDIA).
- VRAM estimada: no disponible. El repositorio pesa 0,3 GB, pero el pipeline carga además seis componentes auxiliares (BERT, HuBERT, G2PW, frontend, s1v3 y ERes2NetV2), por lo que el consumo real de VRAM no se puede derivar solo del tamaño del repo.
- GPU recomendadas: no disponible de forma explícita; el runtime SGLang-Omni está orientado a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: SGLang-Omni con extra `.[gpt-sovits]` y el comando `sgl-omni serve --model-path XXXXRT/GPT-SoVITS-v2Pro --port 8000`. Requiere un checkout de SGLang-Omni que incluya el soporte de split-checkpoint del PR #5263.
- Latencia y throughput: no disponible.
- Almacenamiento: se recomienda conservar la caché de Hugging Face entre lanzamientos para reutilizar los ficheros compartidos de los seis componentes fijados.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GPT-SoVITS-v2Pro (este) | TTS con clonación zero-shot | zh, en | MIT (pesos SoVITS) | Hugging Face, runtime SGLang-Omni | Pesos convertidos, sin fine-tuning; 32 kHz |
| GPT-SoVITS-v2ProPlus (XXXXRT) | TTS con clonación | no disponible | no disponible | Hugging Face | Variante del mismo runtime |
| GPT-SoVITS-v5turbo (XXXXRT) | TTS con clonación | no disponible | no disponible | Hugging Face | Variante del mismo runtime |
| GPT-SoVITS-v5dev (XXXXRT) | TTS con clonación | no disponible | no disponible | Hugging Face | Variante del mismo runtime |
| GPT-SoVITS original (lj1995) | TTS con clonación | zh, en, ja, ko, yue (según release) | MIT | Hugging Face | Modelo base del que deriva esta conversión |

No se dispone de datos de benchmarks ni de parámetros para establecer comparativas cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- Solo soporta chino e inglés (incluida mezcla zh-en); otros idiomas no están cubiertos.
- Requiere una grabación de referencia de 3 a 10 segundos y su transcripción exacta; transcripciones incorrectas degradan la calidad de la síntesis.
- No incluye voz de referencia ni fine-tuning: la calidad depende de la muestra aportada por el usuario.
- Riesgo de uso indebido para suplantación de voz: la model card exige usar únicamente voces sobre las que se tenga permiso de síntesis.
- La licencia MIT aplica a los pesos SoVITS de este repositorio; cada componente enlazado (BERT, HuBERT, G2PW, frontend, ERes2NetV2, s1v3) conserva su propia licencia y atribución, que debe revisarse antes de uso comercial.
- Dependencia estricta de SGLang-Omni con el PR #5263: no funciona con versiones anteriores del runtime.
- No se han publicado métricas objetivas de calidad (MOS, similitud de hablante, WER) en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta planificar despliegues en producción sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XXXXRT/GPT-SoVITS-v2Pro
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS
- Release concreta del modelo base: https://huggingface.co/lj1995/GPT-SoVITS/tree/8f8857563c040d542de108a2c18b0425abd6c9c5
- Pesos V2 Pro originales: https://huggingface.co/lj1995/GPT-SoVITS/blob/8f8857563c040d542de108a2c18b0425abd6c9c5/v2Pro/s2Gv2Pro.pth
- Componente texto-a-semántica: https://huggingface.co/XXXXRT/GPT-SoVITS-s1v3
- Componente BERT: https://huggingface.co/XXXXRT/GPT-SoVITS-chinese-roberta-wwm-ext-large
- Componente HuBERT: https://huggingface.co/XXXXRT/GPT-SoVITS-chinese-hubert-base
- Componente G2PW: https://huggingface.co/XXXXRT/GPT-SoVITS-G2PW
- Componente frontend: https://huggingface.co/XXXXRT/GPT-SoVITS-frontend
- Componente de verificación de hablante: https://huggingface.co/XXXXRT/GPT-SoVITS-ERes2NetV2
- Variante V2 ProPlus: https://huggingface.co/XXXXRT/GPT-SoVITS-v2ProPlus
- Variante V5turbo: https://huggingface.co/XXXXRT/GPT-SoVITS-v5turbo
- Variante V5dev: https://huggingface.co/XXXXRT/GPT-SoVITS-v5dev
- PR de SGLang-Omni con soporte de split-checkpoint: https://github.com/sgl-project/sglang-omni/pull/5263
