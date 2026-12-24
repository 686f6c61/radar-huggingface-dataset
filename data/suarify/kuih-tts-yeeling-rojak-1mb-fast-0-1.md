# Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.1

## Resumen

Kuih TTS Yeeling Rojak 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify. Su objetivo es generar audio de voz de 24 kHz mono a partir de texto escrito en una mezcla de inglis, malayo, mandarín y variedades mixtas como singlish y manglish, con un grafo extremadamente compacto de apenas 987.449 bytes.

El modelo deriva de Suarify/kuih-tts-yeeling-rojak-1mb-v0.1, que a su vez destila la base Yeeling v0.3 en una familia compacta. La variante Fast sustituye un banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador, manteniendo los pesos del hablante.

Es relevante por su tamaño reducido y su enfoque en variedades lingüísticas del sudeste asiático poco cubiertas por los sistemas TTS comerciales, aunque no cuenta con datos publicados de benchmarks ni de licencia explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX compacto con pesos de hablante y banco armónico reemplazado por suma en forma cerrada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz, no generativo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ms, zh (inglés, malayo, mandarín; con singlish, manglish y texto mezclado) |
| Licencia | no disponible |
| Formato de pesos | ONNX (fichero `kuih-tts-yeeling-rojak-1mb-fast-0.1.onnx`, 987.449 bytes) |

## Arquitectura y entrenamiento

La information disponible indica que el modelo es un grafo ONNX de 987.449 bytes que produce audio mono a 24 kHz. La variante Fast mantiene los pesos del hablante del modelo base rojak v0.1, sustituye el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. No se detalla el tipo de red neuronal subyacente ni la composición arquitectónica completa.

Respecto al entrenamiento, el modelo deriva de Suarify/kuih-tts-yeeling-rojak-1mb-v0.1, que destila la fuente Yeeling v0.3 en la familia compacta. No se ha facilitado información sobre el volumen de datos, la composición del dataset, el uso de RLHF/DPO ni otras innovaciones de entrenamiento. La validación mencionada consta de 60 comprobaciones de síntesis que produjeron salida finita y no silenciosa por debajo del fondo de escala, sin que esto establezca precisión de pronunciación ni equivalencia perceptual.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, malayo y mandarín.
- Soporte de texto mixto: singlish, manglish y mezclas de idiomas.
- Control de tono mediante parámetro de pitch en semitonos.
- Control de rango de movimiento de tono.
- Control de velocidad de lectura (un mayor speed acorta la locución).
- Salida de audio mono a 24 kHz.
- Ejecución local mediante script `synth.py` en Python con dependencias (`requirements.txt` y `en_core_web_sm` de spaCy).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Prototipado rápido de asistentes de voz en inglés, malayo o mandarín: el modelo permite generar audio localmente con un grafo ONNX muy pequeño, adecuado para pruebas de integración sin infraestructura GPU.
- Doblaje o locución de contenidos para mercados de Malasia y Singapur: el soporte de singlish y manglish permite reproducir habla coloquial mezclada que los motores TTS genéricos suelen leer con acento incorrecto.
- Sistemas embebidos o de recursos limitados: al ocupar menos de 1 MB para el grafo principal (más los activos de runtime y pronunciación), encaja en dispositivos con restricciones de memoria o almacenamiento.
- Aplicaciones de accesibilidad con lectura en voz alta de texto multilingüe: permite convertir textos que mezclan inglés, malayo y carácter chino manteniendo coherencia de voz.
- Generación de contenido educativo o podcasts de prueba: los controles de pitch, rango y velocidad permiten ajustar la entonación y el ritmo en función del material.
- Integración en pipelines de datos con ONNX Runtime: el formato ONNX permite desplegar el modelo en entornos de inferencia estandarizados sin dependencias de entrenamiento.
- Pruebas de calidad y validación automática: los scripts de validación incluidos facilitan comprobar que la síntesis produce audio finito y no silencioso en entornos de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el grafo ONNX ocupa 987.449 bytes, por lo que el consumo principal dependerá de los activos de runtime y pronunciación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible; dado el tamaño del grafo, es previsible que pueda ejecutarse en CPU, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (formato nativo), script local `synth.py` sobre Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput: no disponibles; la model card advierte explícitamente de que las comprobaciones realizadas no establecen la velocidad específica por dispositivo.
- La model card indica que los activos de runtime y pronunciación requieren almacenamiento adicional al del fichero ONNX.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos equivalentes en la información proporcionada. Los datos disponibles solo permiten situarlo como un modelo TTS ONNX de 1 MB enfocado en inglés, malayo, mandarín, singlish y manglish, sin cifras de rendimiento comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yeeling Rojak 1MB Fast 0.1 | no disponible (ONNX de 987.449 bytes) | no aplica (TTS) | sin benchmarks publicados | no disponible | Hugging Face (Suarify) |
| Alternativas TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se ha especificado licencia: el uso comercial queda sin autorización explícita hasta que el autor la defina.
- La validación realizada (60 comprobaciones de síntesis) no establece precisión de pronunciación ni equivalencia perceptual.
- No se garantizan tiempos de ejecución ni velocidad en dispositivos concretos.
- El modelo está orientado a inglés, malayo y mandarín con variantes coloquiales; no se documenta cobertura para otros idiomas.
- Al ser un TTS, puede generar lecturas incorrectas de términos fuera de su dominio o de pronunciaciones no cubiertas en sus activos de pronunciación.
- El tamaño de 1 MB corresponde al grafo ONNX; el despliegue completo requiere activos adicionales de runtime y pronunciación.
- No se documentan sesgos conocidos ni riesgos de alucinación (en el sentido de contenido inventado), ya que el modelo solo transforma texto en audio.
- No se documentan mecanismos de clonación de voz ni control de hablante más allá del control de pitch, rango y velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.1/tree/7a5a11c3d56989e8aca3ce723d319623411c0901
- Fichero ONNX: `kuih-tts-yeeling-rojak-1mb-fast-0.1.onnx` (en el repositorio)
- Muestras de audio: `samples/preview.wav` y `samples/comparison.wav` (en el repositorio)
- Validación: `validation.json` (en el repositorio)
