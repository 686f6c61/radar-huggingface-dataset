# Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.1

## Resumen

Kuih TTS Yogeshan Rojak Tamil 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify y publicado en Hugging Face con fecha del 24 de diciembre de 2026. Se trata de una variante optimizada del modelo base `Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.1`, distribuida en formato ONNX con un único grafo de 987.449 bytes (aproximadamente 1 MB) que sintetiza audio mono a 24 kHz.

El modelo está orientado a texto mixto y multilingüe del sudeste asiático: inglés, malayo, mandarín, singlish y manglish, con tamil en estado experimental mediante romanización con reglas de pronunciación malaya. Su relevancia radica en el tamaño extremadamente reducido del grafo principal (por debajo de 1 MB), lo que permite despliegues en entornos con recursos muy limitados, si bien el runtime y los recursos de pronunciación requieren almacenamiento adicional.

La versión "Fast 0.1" no cambia los pesos del hablante, sino que optimiza el grafo: sustituye el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (característica clave: banco armónico sustituido por suma en forma cerrada; grafo ONNX) |
| Parametros totales | No disponible como conteo numérico; el grafo ONNX ocupa 987.449 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefacto ONNX ya compactado) |
| Idiomas soportados | en, ms, zh, ta (tamil experimental, por romanización con reglas de pronunciación malaya); incluye singlish y manglish |
| Licencia | Apache-2.0 (con excepciones de licencias upstream en la sección "Licences and sources") |
| Formato de pesos | ONNX (archivo `kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo es una variante del TTS compacto Kuih TTS. La versión Fast 0.1 mantiene intactos los pesos del hablante respecto al modelo base (`kuih-tts-yogeshan-rojak-tamil-1mb-v0.1`) y aplica tres cambios de grafo: reemplaza el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. La model card indica explícitamente que el número de la versión Fast es independiente de la versión de entrenamiento.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona recursos de pronunciación y léxicos con licencias upstream distintas (CC BY-SA 4.0 para Wiktionary o léxicos hokkien, CC BY 4.0 para fuentes cantonés), lo que sugiere que el pipeline de síntesis depende además de esos recursos lingüísticos, no solo del grafo ONNX.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, malayo y mandarín, con soporte para texto mixto.
- Soporte de variantes singlish y manglish.
- Tamil experimental, únicamente mediante romanización con reglas de pronunciación malaya.
- Control de prosodia: el script `synth.py` expone `--pitch` (en semitonos), `--range` (escala del movimiento de tono) y `--speed` (velocidad de lectura).
- Generación de audio a 24 kHz mono.
- Despliegue en navegador con manejo separado de streaming, según la model card.

## Casos de uso

- Locución ligera en aplicaciones web: con un grafo ONNX inferior a 1 MB y síntesis de 24 kHz mono, es adecuado para demos de navegador que requieren descarga mínima y streaming separado.
- Generación de avisos y mensajes cortos en malayo e inglés: el soporte de texto mixto y manglish permite generar notificaciones o mensajes informales en productos de consumo del sudeste asiático.
- Prototipado rápido de interfaces de voz: el tamaño extremadamente pequeño facilita integrar el modelo en aplicaciones de escritorio o scripts Python con `onnx` y `requirements.txt` mínimos.
- Investigación sobre TTS eficiente: las optimizaciones del grafo (suma en forma cerrada del banco armónico, normalización precalculada) son un punto de partida reproducible para estudiar reducción de coste de inferencia en TTS.
- Educadores y creadores de contenido multilingüe: puede narrar textos sencillos en malayo, inglés o mandarín con control de tono y velocidad.
- Pruebas de pronunciación y romanización de tamil: útil como banco de pruebas para la romanización tamil con reglas malayas, aunque experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta validación cualitativa/técnica: 60 comprobaciones de síntesis con salida finita, no silenciosa y por debajo de escala completa, y coincidencia de longitudes de demo con el modelo base. La propia card advierte que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptual ni velocidad específica de dispositivo.

## Requisitos de hardware

- El grafo ONNX ocupa 987.449 bytes; el runtime y los recursos de pronunciación requieren almacenamiento adicional (no cuantificado en la información disponible).
- VRAM estimada: no disponible; el modelo base es de 1 MB, por lo que la inferencia debería ser viable en CPU, aunque no se han publicado cifras.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU consumer: no documentada; el tamaño del grafo sugiere que es innecesaria una GPU.
- Despliegue: la model card indica ejecución local con Python (`pip install -r requirements.txt`, `python -m spacy download en_core_web_sm`, `python synth.py <texto> output.wav ...`) y demo en navegador. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; la card aclara que las comprobaciones no establecen velocidad específica de dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| Kuih TTS Yogeshan Rojak Tamil 1MB Fast 0.1 | Grafo ONNX de 987.449 bytes | No disponible | en, ms, zh, ta | Apache-2.0 (con excepciones upstream) |
| Kuih TTS Yogeshan Rojak Tamil 1MB v0.1 (base) | Mismo modelo base, sin optimizaciones Fast | No disponible | en, ms, zh, ta | Apache-2.0 |
| Otros TTS multilingües del sudeste asiático | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información disponible modelos comparables externos con datos cuantitativos.

## Limitaciones y advertencias

- El tamil es experimental y solo se procesa mediante romanización con reglas de pronunciación malaya, no mediante un sistema de escritura o gramática tamil nativo.
- Los 60 checks de validación no establecen precisión de pronunciación ni equivalencia perceptual; no hay datos de benchmarks objetivos.
- El modelo no incluye por sí solo el runtime ni los recursos de pronunciación; requiere descargar el repositorio completo y las dependencias de Python.
- Licencia Apache-2.0, pero con posibles restricciones upstream (CC BY-SA 4.0, CC BY 4.0) para componentes concretos como léxicos de pronunciación; conviene revisar `LICENSE` y `NOTICE` en el repositorio GitHub antes de uso comercial.
- No disponible: sesgos conocidos, riesgo específico de alucinación y limitaciones de longitud de entrada; al ser TTS, la calidad depende del texto de entrada y de la cobertura de los recursos de pronunciación.
- La card indica que el manejo de streaming del navegador es separado del modelo, por lo que los despliegues propios deben implementarlo aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.1/tree/3bf1c0cfa320c30040f143f3084d9a6ebc3f6bc2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Artefacto ONNX: `kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.1.onnx` (en el repositorio)
- Muestras de audio: `samples/preview.wav` y `samples/comparison.wav` (en el repositorio)
- Validación: `validation.json` (en el repositorio)
