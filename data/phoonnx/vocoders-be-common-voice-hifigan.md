# Phoonnx/vocoders-be-common-voice-hifigan

## Resumen

Vocoder HiFi-GAN para el bielorruso (`be-BY`), empaquetado por Phoonnx en formato ONNX a partir del modelo original publicado por Coqui dentro de su librería TTS (release v0.16.6). No es un modelo de texto a voz completo: es el componente final de un pipeline TTS que convierte espectrogramas mel en forma de onda de audio. Se usa en combinación con el modelo acústico `glowtts-be_by-common-graphemes`, que genera los espectrogramas que este vocoder transforma en señal audible.

El modelo procede del ecosistema Coqui TTS, entrenado sobre el corpus Common Voice en bielorruso. Phoonnx lo redistribuye como artefacto ONNX ligero (0,1 GB de repositorio) para su librería de TTS en Python y para el asistente OVOS, lo que facilita su despliegue en entornos sin PyTorch y en dispositivos con recursos limitados.

Su relevancia es acotada pero práctica: cubre una lengua de bajos recursos (bielorruso) dentro de un stack TTS open source y ofrece una ruta de inferencia portable vía ONNX. La información pública disponible sobre arquitectura interna, datos de entrenamiento y métricas es mínima; esta ficha refleja únicamente lo declarado por el autor y el upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HiFi-GAN (vocoder generativo adversarial, familia Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de espectrograma mel, no texto) |
| Tipos de cuantizacion | no disponible (distribucion principal en ONNX; el upstream Coqui usa fp32) |
| Idiomas soportados | bielorruso (`be-BY`) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx); upstream en formato Coqui TTS |

## Arquitectura y entrenamiento

HiFi-GAN es un vocoder neuronal que emplea un generador convolucional con varios discriminadores (multi-period y multi-scale) durante el entrenamiento adversarial, y sintetiza audio a partir de espectrogramas mel. La versión empaquetada aquí corresponde al checkpoint `vocoder_models--be--common-voice--hifigan` de Coqui TTS v0.16.6, entrenado sobre el corpus Common Voice en bielorruso. No se dispone de detalles publicados sobre número de tokens, horas de audio, hiperparámetros ni proceso de ajuste fino en la información proporcionada.

La innovación práctica de esta ficha no está en el modelo en sí, sino en el empaquetado: Phoonnx convierte el checkpoint original a ONNX para permitir inferencia sin dependencia de PyTorch, integrándolo en su índice de voces y en su pipeline de TTS. No se documentan técnicas adicionales como decodificación especulativa ni atención lineal, que no aplican a un vocoder de este tipo.

## Capacidades

- Conversión de espectrogramas mel a forma de onda de audio (síntesis de voz).
- Soporte específico para bielorruso (`be-BY`) como idioma de las voces que lo utilizan.
- Integración con el modelo acústico `glowtts-be_by-common-graphemes` en el pipeline de Phoonnx.
- Ejecución vía ONNX Runtime, sin necesidad de PyTorch en producción.
- Uso en Python y en el asistente OVOS a través de la librería phoonnx.
- No realiza generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en bielorruso para asistentes por voz: combinado con GlowTTS `be_by`, permite generar respuestas habladas en OVOS o en un asistente propio en Python, cubriendo una lengua con pocos recursos TTS.
- Lectura de contenidos en voz alta: integrado en un pipeline de TTS, convierte texto bielorruso en audio para aplicaciones de accesibilidad, audiolibros o locución automatizada.
- Despliegue en dispositivos de borde: al estar en ONNX y ocupar 0,1 GB, puede ejecutarse en entornos con CPU y memoria limitadas, sin GPU dedicada, dentro de aplicaciones embebidas.
- Servicios de TTS autoalojados: al no depender de APIs comerciales, encaja en infraestructuras que requieren control de datos y cumplimiento normativo, siempre respetando la licencia CC-BY-SA 4.0.
- Investigación en TTS para lenguas de bajos recursos: sirve como componente de referencia para comparar vocoders HiFi-GAN en bielorruso y para experimentos de evaluación subjetiva (MOS) con hablantes nativos.
- Prototipado rápido de pipelines TTS: al descargarse automáticamente con cada voz de Phoonnx, permite montar demos de texto a voz en bielorruso sin configurar manualmente el vocoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) se espera un consumo bajo, del orden de cientos de MB en fp32.
- GPU recomendadas: no se especifican; un vocoder HiFi-GAN de este tamaño suele ejecutarse en GPU consumer (GTX 1060, RTX 3060, RTX 4090) sin problema.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM; también en CPU.
- Opciones de despliegue: ONNX Runtime a través de phoonnx (Python y OVOS); el upstream Coqui TTS también permite ejecución con PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Contexto/entrada | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx vocoders-be-common-voice-hifigan | Vocoder HiFi-GAN | Bielorruso | ONNX | CC-BY-SA 4.0 | Espectrograma mel | Hugging Face (Phoonnx) |
| Coqui TTS vocoder be common-voice hifigan (upstream) | Vocoder HiFi-GAN | Bielorruso | Coqui TTS (PyTorch) | CC-BY-SA 4.0 | Espectrograma mel | GitHub Coqui TTS releases |
| Phoonnx vocoders (otros idiomas) | Vocoder HiFi-GAN | Varios | ONNX | Según cada modelo | Espectrograma mel | Colección Vocoders en Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, RTF) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de texto a voz autónomo: requiere un modelo acústico (GlowTTS `be_by`) que genere los espectrogramas de entrada.
- Cobertura limitada a bielorruso (`be-BY`); no se declaran otros idiomas.
- Sin datos publicados sobre sesgos, calidad subjetiva (MOS) ni robustez ante dominios alejados del corpus Common Voice.
- Riesgo de artefactos y alucinaciones acústicas inherente a los vocoders generativos, especialmente con espectrogramas fuera de distribución.
- Licencia CC-BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir obras derivadas bajo la misma licencia; conviene revisar implicaciones en productos propietarios.
- El modelo se distribuye como artefacto ONNX empaquetado; cambios en la librería phoonnx o en el runtime ONNX pueden afectar a la compatibilidad.
- No se documentan garantías de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vocoders-be-common-voice-hifigan
- Upstream Coqui TTS (release v0.16.6): https://github.com/coqui-ai/TTS/releases/download/v0.16.6/vocoder_models--be--common-voice--hifigan.zip
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv (normalización y fonemizadores): https://github.com/TigreGotico/scriptconv
- Colección Vocoders de Phoonnx: https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9
- Modelo acústico asociado: https://huggingface.co/Phoonnx/glowtts-be_by-common-graphemes
