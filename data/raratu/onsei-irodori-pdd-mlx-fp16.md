# raratu/Onsei-Irodori-PDD-MLX-FP16

## Resumen

Onsei-Irodori-PDD-MLX-FP16 es una conversión no oficial a MLX en precisión FP16 de los modelos de síntesis de voz en japonés de DeNA, Irodori-TTS v4.1 y v5 en variantes Small-PDD de 2 y 4 pasos, junto con el decodificador destilado Semantic-DACVAE-Japanese-32dim. El paquete lo publica el usuario raratu y está diseñado específicamente para el runtime NagiVoice sobre Apple Silicon (macOS e iOS), no para pipelines estándar de Transformers.

El modelo resuelve la generación de voz japonesa a partir de texto plano y descripciones de voz (voice descriptions), con opciones de decodificador w384 o w768 a 24 kHz o 48 kHz. Su relevancia radica en que permite ejecutar TTS japonés de calidad en hardware Apple sin GPU dedicada, mediante matrices almacenadas en float16 y un formato de pesos propio (ficheros `.f16.bin`) que requiere un runtime Swift MLX compatible.

El repositorio ocupa 4,5 GB y se distribuye bajo licencias MIT y Apache-2.0, heredadas de los modelos originales de Aratako, SB Intuitions y DeNA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en denoiser de difusión/flow con decodificador DACVAE (semantic VAE); encoder de texto basado en ModernBERT-ja |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (float16 little-endian en ficheros `.f16.bin`) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT y Apache-2.0 |
| Formato de pesos | `.f16.bin` (tablas float16 de 768 columnas) + `manifest.json` con rutas y SHA-256 |

## Arquitectura y entrenamiento

El paquete agrupa checkpoints destilados de Irodori-TTS (v4.1 y v5, Small-PDD en 2 y 4 pasos) y el decodificador Semantic-DACVAE-Japanese-32dim-Distilled. La conversión a MLX FP16 almacena las matrices grandes en float16, pliega el schedule fijo y la modulación dentro de cada denoiser, empaqueta las proyecciones de atención y MLP, comparte encoders entre los distintos números de pasos y guarda las filas de embeddings por separado. También cambia el layout de convoluciones y sustituye la convolución transpuesta por proyección y overlap-add.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en los modelos originales. La conversión omite audio de referencia, pesos separados de estilo y prefijo, y no soporta etiquetas de entrada, clonación de voz ni continuación. El resultado puede diferir de los modelos FP32 originales y no ofrece garantía de marca de agua en el audio.

## Capacidades

- Síntesis de voz en japonés a partir de texto plano.
- Soporte de descripciones de voz (voice descriptions) mediante pesos de caption y la tabla de caption de v5 cuando aplica.
- Selección de decodificador entre w384 y w768 a 24 kHz o 48 kHz.
- Checkpoints de 2 y 4 pasos con pesos distintos según el número de pasos.
- Verificación de integridad mediante SHA-256 de los ficheros descargados.
- No soporta clonación de voz, continuación de audio ni etiquetas de entrada.
- No es compatible con pipelines genéricos de Transformers; requiere runtime Swift MLX.

## Casos de uso

- Aplicaciones iOS de lectura en voz alta: el modelo puede integrarse en apps nativas de Apple Silicon para narrar texto japonés en tiempo real, aprovechando la conversión FP16 y la opción de decodificador w384-24k para reducir el tamaño de instalación.
- Asistentes de voz en macOS: un asistente local puede generar respuestas habladas en japonés sin depender de servicios en la nube, usando el runtime NagiVoice y seleccionando v5 2 pasos como configuración inicial.
- Audiolibros y contenido accesible: generación de narraciones japonesas con descripciones de voz para ajustar el timbre, útil en producción de contenido accesible sin GPU dedicada.
- Prototipado de TTS en investigación: evaluación de modelos destilados de 2 y 4 pasos en entornos Apple para comparar latencia y calidad frente a los modelos FP32 originales.
- Integración en pipelines de accesibilidad web: conversión de texto japonés a audio para lectores de pantalla o sistemas de asistencia en dispositivos Apple.
- Demos y pruebas de concepto en iOS: validación de la viabilidad de TTS japonés embebido en aplicaciones móviles antes de optar por despliegues en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 4,5 GB en disco y la inferencia se ejecuta en memoria unificada de Apple Silicon.
- GPU recomendadas: chips Apple Silicon (serie M) con runtime Swift MLX; no se especifican modelos concretos.
- Compatibilidad con GPU consumer: diseñado para Apple Silicon, no para GPU NVIDIA o AMD.
- Opciones de despliegue: runtime Swift MLX (NagiVoice); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onsei-Irodori-PDD-MLX-FP16 | no disponible | no disponible | no disponible | MIT / Apache-2.0 | Hugging Face, runtime Swift MLX |
| Irodori-TTS v4.1 Small (Aratako) | no disponible | no disponible | no disponible | MIT | Hugging Face, FP32 |
| Irodori-TTS v5 Small (Aratako) | no disponible | no disponible | no disponible | MIT | Hugging Face, FP32 |
| Semantic-DACVAE-Japanese-32dim-Distilled-Decoder (DeNA) | no disponible | no disponible | no disponible | Apache-2.0 (con avisos DACVAE) | Hugging Face |

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües.
- No soporta clonación de voz, continuación ni etiquetas de entrada.
- El resultado puede diferir de los modelos FP32 originales por la conversión a FP16 y los cambios de layout.
- No ofrece garantía de marca de agua en el audio generado.
- Requiere un runtime Swift MLX compatible; no funciona con pipelines estándar de Transformers.
- Restricciones éticas: no clonar ni suplantar voces sin consentimiento explícito; prohibido el uso para deepfakes, engaño o desinformación.
- Licencias heredadas: MIT para los pesos TTS y ModernBERT, Apache-2.0 para el decodificador, con avisos adicionales de DACVAE (Meta Platforms) y Descript Audio Codec; revisar `LICENSE.txt` para los términos completos.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/raratu/Onsei-Irodori-PDD-MLX-FP16
- Colección Irodori TTS Distill (DeNA): https://huggingface.co/collections/dena-ai/irodori-tts-distill
- Irodori-TTS v4.1 Small (Aratako): https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Irodori-TTS v5 Small (Aratako): https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- ModernBERT-ja (SB Intuitions): https://huggingface.co/sbintuitions/modernbert-ja-310m
- Semantic-DACVAE-Japanese-32dim-Distilled-Decoder (DeNA): https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Semantic-DACVAE-Japanese-32dim (Aratako): https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- facebook/dacvae-watermarked: https://huggingface.co/facebook/dacvae-watermarked
