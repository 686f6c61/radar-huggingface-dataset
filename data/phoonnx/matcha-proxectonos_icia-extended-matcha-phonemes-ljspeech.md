# Phoonnx/matcha-proxectonos_icia-extended-matcha-phonemes-ljspeech

## Resumen

Este repositorio contiene un modelo de síntesis de voz (text-to-speech) basado en la arquitectura Matcha-TTS, desarrollado originalmente por Proxecto Nós y empaquetado por Phoonnx para su uso con la librería ONNX `phoonnx`. El modelo está especializado en gallego (`gl-ES`) y toma como entrada fonemas en el alfabeto Cotovia, lo que lo hace adecuado para pipelines de TTS que requieren una representación fonética explícita en lugar de texto crudo.

La relevancia de este modelo radica en su formato de distribución: los pesos se han convertido a ONNX y se han empaquetado dentro del ecosistema `phoonnx`, lo que facilita su despliegue en entornos Python y en asistentes de voz basados en OVOS sin necesidad de infraestructura de entrenamiento. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto orientado a inferencia en CPU o GPU de gama baja.

Se trata de un modelo de nicho, con 110 descargas y sin likes en el momento de la consulta, pensado para la comunidad gallegohablante y para desarrolladores que ya trabajan con el stack de Phoonnx/OVOS. No se dispone de información pública sobre el número de parámetros ni sobre los datos exactos de entrenamiento más allá de la referencia al modelo upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acústico de TTS basado en flow matching) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | gallego (`gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetado para `phoonnx`) |

## Arquitectura y entrenamiento

Matcha-TTS es una arquitectura de síntesis de voz que combina un modelo acústico basado en flow matching con un vocoder neuronal (típicamente HiFi-GAN o similar) para generar waveform a partir de fonemas. El modelo upstream procede de `proxectonos/Nos_TTS-icia-extended-matcha-phonemes-ljspeech`, un entrenamiento de Proxecto Nós sobre el corpus LJSpeech adaptado al gallego y con un conjunto extendido de fonemas. La entrada no es texto crudo, sino fonemas en el alfabeto Cotovia, generados por el fonemizador `CotoviaPhonemizer` de la librería `scriptconv`.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). La innovación principal de este repositorio no está en el entrenamiento, sino en el empaquetado: la conversión a ONNX y la integración con `phoonnx` y `scriptconv` para normalización de texto y fonemización en gallego. El modelo upstream se distribuye bajo licencia Apache 2.0 según la model card de Proxecto Nós.

## Capacidades

- Síntesis de voz en gallego (`gl-ES`) a partir de fonemas Cotovia.
- Generación de audio WAV mediante la API `voice.synthesize_wav()` de `phoonnx`.
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Normalización de texto y conversión a fonemas delegada a `scriptconv` con el extra `scriptconv[gl]`.
- Ejecución en Python mediante `TTSModelManager` con carga y mezcla de voces por defecto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente de TTS).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada al gallego; no se documentan otros idiomas.

## Casos de uso

- Lectura de contenido web en gallego: el modelo puede sintetizar artículos o noticias en `gl-ES` a partir de texto normalizado por `scriptconv`, integrado en un pipeline de scraping y TTS para medios digitales gallegos.
- Asistentes de voz domésticos con OVOS: mediante el plugin `ovos-tts-plugin-phoonnx` y la configuración en `mycroft.conf`, se puede seleccionar esta voz para respuestas habladas en gallego en un asistente local.
- Accesibilidad para personas con discapacidad visual: convertir texto en gallego a audio de forma local y sin dependencia de servicios en la nube, gracias al formato ONNX y al tamaño reducido del repositorio (0,1 GB).
- Generación de audiolibros o pódcast en gallego: sintetizar capítulos completos por lotes usando la API de Python, con control sobre la fonemización mediante Cotovia para mejorar la pronunciación de topónimos y nombres propios.
- Señalización y anuncios en transporte público: generar avisos pregrabados en gallego para estaciones o aeropuertos, donde la latencia no es crítica y se prioriza la inteligibilidad y la cobertura dialectal.
- Pruebas de regresión en pipelines de TTS: usar el modelo como referencia fija en tests automatizados de `phoonnx` y `scriptconv`, verificando que la fonemización Cotovia y la síntesis producen audio válido tras cambios en las librerías.
- Investigación en fonética gallega: emplear el modelo para generar estímulos auditivos controlados a partir de transcripciones fonémicas, facilitando experimentos de percepción del habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere que el modelo cabe holgadamente en memoria de cualquier GPU consumer, pero no se documenta el consumo exacto.
- GPU recomendadas: no disponible; por el tamaño, cualquier GPU con soporte ONNX Runtime (RTX 3060, RTX 4090, A100, H100) debería ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/matcha-proxectonos_icia-extended-matcha-phonemes-ljspeech | Matcha-TTS (ONNX) | gallego | no disponible | Apache 2.0 | Hugging Face, vía `phoonnx` |
| proxectonos/Nos_TTS-icia-extended-matcha-phonemes-ljspeech | Matcha-TTS (upstream) | gallego | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos Matcha-TTS de la colección Phoonnx | Matcha-TTS (ONNX) | varios | no disponible | Apache 2.0 (según cada modelo) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo sintetiza gallego (`gl-ES`); no se documentan otros idiomas ni variantes dialectales.
- Requiere entrada en fonemas Cotovia, no texto crudo; sin el fonemizador `scriptconv[gl]` el modelo no puede usarse directamente.
- Riesgo de errores de pronunciación en palabras fuera del vocabulario de entrenamiento o en préstamos lingüísticos no cubiertos por Cotovia.
- No se dispone de información sobre sesgos de género, edad o acento en las voces generadas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la model card del modelo upstream de Proxecto Nós para confirmar condiciones adicionales.
- El repositorio tiene muy poca tracción (110 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la comunidad y el soporte son limitados.
- No hay datos públicos sobre calidad perceptual (MOS) ni sobre robustez ante texto ruidoso o mal normalizado.
- El formato ONNX limita las opciones de cuantización y de ajuste fino respecto a los pesos originales en PyTorch.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoonnx/matcha-proxectonos_icia-extended-matcha-phonemes-ljspeech
- Modelo upstream: https://huggingface.co/proxectonos/Nos_TTS-icia-extended-matcha-phonemes-ljspeech
- Librería `phoonnx`: https://github.com/TigreGotico/phoonnx
- Librería `scriptconv`: https://github.com/TigreGotico/scriptconv
- Colección Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
