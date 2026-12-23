# rasmusjs/nordlyd-asr-qwen1.7b-litert

## Resumen

Nordlyd Qwen 1.7b es un modelo de reconocimiento automático del habla (ASR) desarrollado por la Biblioteca Nacional de Noruega (NbAiLab), diseñado para transcribir audio en noruego (bokmål y nynorsk) e inglés, así como para traducir voz en noruego a texto en inglés. Esta ficha corresponde a una conversión no oficial a LiteRT, publicada por el usuario rasmusjs, que empaqueta el codificador de audio y el modelo de lenguaje cuantizados en un único bundle `.litertlm` para inferencia en dispositivo (on-device) mediante LiteRT-LM.

El modelo base es la versión preview de diciembre de 2026, entrenada con GRPO, y se distribuye bajo licencia Apache 2.0. La conversión LiteRT está pensada exclusivamente para transcripción en local y no incluye funcionalidades del modelo original como palabras clave contextuales, marcas de tiempo por palabra o preservación de idioma mediante etiquetas notranslate.

La relevancia de esta conversión radica en que permite ejecutar un modelo ASR de 1.7B parámetros en dispositivos sin necesidad de infraestructura en la nube, lo que facilita aplicaciones de transcripción privadas y de baja latencia en entornos de escritorio y móviles compatibles con LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 ASR (codificador de audio + modelo de lenguaje transformer) |
| Parametros totales | 1.7B (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizado (tipo exacto no disponible); bundle `.litertlm` |
| Idiomas soportados | nb (bokmål), nn (nynorsk), en |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM bundle (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 ASR, que combina un codificador de audio con un modelo de lenguaje transformer de 1.7B parámetros. La versión base fue entrenada por la Biblioteca Nacional de Noruega con GRPO (Group Relative Policy Optimization), una técnica de optimización por refuerzo, y corresponde a la preview de diciembre de 2026. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles adicionales del proceso de alineación.

La conversión LiteRT empaqueta el codificador de audio y el modelo de lenguaje cuantizados en un único archivo `.litertlm`, optimizado para inferencia en dispositivo con LiteRT-LM. Esta versión no incluye las capacidades completas del modelo original: carece de palabras clave contextuales, marcas de tiempo por palabra, estilo verbatim y preservación de idioma mediante etiquetas notranslate. El bundle solo realiza transcripción y requiere una pista de idioma (`--target-lang`) para funcionar.

## Capacidades

- Reconocimiento automático del habla en bokmål, nynorsk e inglés.
- Traducción de voz en noruego a texto en inglés mediante la opción `--target-lang eng`.
- Selección del estándar escrito de salida (bokmål por defecto, nynorsk o inglés).
- Procesamiento de audio de 16 kHz mono PCM; el script de inferencia convierte automáticamente otras frecuencias de muestreo y canales.
- Salida en formato JSON con los campos `text`, `target_lang`, `style` y `duration_seconds`.
- Ejecución en dispositivo mediante LiteRT-LM, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No soporta visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el bundle permite transcribir audio en noruego o inglés directamente en el dispositivo, manteniendo la privacidad de las grabaciones al no enviar datos a la nube.
- Subtitulado de contenido audiovisual en noruego: con la opción `--target-lang nob` o `nno`, se puede generar texto para vídeos y podcasts en el estándar escrito deseado.
- Traducción de voz noruega a inglés: mediante `--target-lang eng`, el modelo produce texto en inglés a partir de habla en noruego, útil para documentación bilingüe o comunicación con audiencias internacionales.
- Aplicaciones de accesibilidad en dispositivos móviles: la inferencia on-device con LiteRT permite integrar transcripción en tiempo real en apps sin conexión a internet.
- Archivado y catalogación de material oral: la Biblioteca Nacional de Noruega y archivos similares pueden usar el modelo para transcribir grabaciones históricas en bokmål y nynorsk.
- Prototipado de asistentes de voz para entornos con requisitos de privacidad: al ejecutarse localmente, el modelo es adecuado para aplicaciones sanitarias o legales donde el audio no puede salir del dispositivo.
- Evaluación de pipelines ASR en dispositivos edge: el bundle permite medir latencia y consumo de recursos en hardware compatible con LiteRT antes de desplegar soluciones en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el bundle `.litertlm` ocupa parte del repositorio de 2.7 GB, pero no se especifica el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible; LiteRT está orientado a ejecución en dispositivo (CPU, GPU integrada o NPU según el hardware compatible con LiteRT-LM).
- Compatibilidad con GPU de consumo: no disponible; al ser una conversión on-device, no se indica soporte para RTX 4090, A100, H100 ni GPUs de centro de datos.
- Opciones de despliegue: LiteRT-LM mediante el paquete `litert-lm` y el script `infer_litert.py`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| rasmusjs/nordlyd-asr-qwen1.7b-litert | 1.7B | no disponible | nb, nn, en | Apache 2.0 | LiteRT-LM (`.litertlm`) | Hugging Face |
| NbAiLab/nordlyd-asr-qwen1.7b-dec26preview | 1.7B | no disponible | nb, nn, en | Apache 2.0 | Transformers (checkpoint original) | Hugging Face |
| Otros modelos ASR de ~1.7B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos ASR de tamaño similar no está disponible en la información proporcionada. La diferencia principal frente al modelo original es el formato y el conjunto de funcionalidades: la conversión LiteRT prioriza la ejecución on-device y omite características avanzadas del checkpoint original.

## Limitaciones y advertencias

- Modelo en preview: puede repetir, omitir o sustituir palabras, incluidos nombres propios; se recomienda revisar las transcripciones cuando la precisión sea crítica.
- No apto para uso en producción según la propia model card.
- Solo expone el estilo optimizado para lectura; no incluye el estilo verbatim.
- Carece de palabras clave contextuales, marcas de tiempo por palabra y preservación de idioma mediante etiquetas notranslate, funcionalidades disponibles en el repositorio original con transformers o vLLM.
- Requiere una pista de idioma (`--target-lang`) para transcribir; no detecta el idioma automáticamente.
- Entrada de audio restringida a 16 kHz mono PCM (el script de inferencia convierte otros formatos, pero el bundle espera ese formato).
- Conversión no oficial: no está afiliada a la Biblioteca Nacional de Noruega ni a NbAiLab; los pesos y la marca Nordlyd pertenecen a sus autores originales.
- Licencia Apache 2.0: permite uso comercial, pero se debe mantener la atribución y el aviso de licencia correspondiente.
- Riesgo de alucinación en pasajes de audio con ruido, solapamiento de voces o acentos no representados en el entrenamiento; no se dispone de datos de evaluación para cuantificar este riesgo.

## Enlaces

- Repositorio de la conversión LiteRT: https://huggingface.co/rasmusjs/nordlyd-asr-qwen1.7b-litert
- Modelo original (NbAiLab): https://huggingface.co/NbAiLab/nordlyd-asr-qwen1.7b-dec26preview
- LiteRT: https://ai.google.dev/edge/litert
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
