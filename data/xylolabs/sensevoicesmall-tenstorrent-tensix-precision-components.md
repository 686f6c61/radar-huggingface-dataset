# Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components

## Resumen

SenseVoiceSmall for Tenstorrent Tensix es una exportación de componentes de pesos del modelo de reconocimiento automático del habla FunAudioLLM/SenseVoiceSmall, preparada por Xylolabs para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). No se trata de un modelo nuevo: es una redistribución cuantizada de las proyecciones del encoder y de la cabeza CTC en formatos de precisión reducida propietarios de la plataforma (BFP4, BFP8 y BF16), empaquetados como safetensors y organizados en carpetas por perfil de precisión.

El objetivo es permitir la ejecución de SenseVoiceSmall sobre aceleradores Tenstorrent, que trabajan con bloques de coma flotante de precisión configurable (block floating point). El repositorio ocupa 1,9 GB e incluye dos carpetas: una con 280 proyecciones de encoder en BFP4, 281 operandos BFP8 y 281 alternativas BF16, y otra con 70 capas SAN-M y la cabeza CTC en BFP8/BF16.

Es relevante para desarrolladores que quieran desplegar ASR en hardware Tenstorrent sin partir del checkpoint original, aunque exige integrar la arquitectura, el preprocesado y la decodificación de tokens por separado: el repositorio solo aporta operandos de proyección y cabeza, no un pipeline ejecutable de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder SAN-M (SenseVoiceSmall) con cabeza CTC; exportación de componentes para NPU Tensix |
| Parametros totales | No disponible (el repositorio solo contiene subconjuntos de pesos: 280 proyecciones BFP4, 281 operandos BFP8, 281 alternativas BF16, 70 capas SAN-M y cabeza CTC) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4, BFP8, BF16 (block floating point de Tenstorrent) |
| Idiomas soportados | Coreano (ko) según metadatos del repositorio; el modelo base SenseVoiceSmall cubre más idiomas, no detallados aquí |
| Licencia | FunASR Model Open Source License Agreement v1.1 (funasr-model-license-1.1); el loader de Xylolabs usa Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base FunAudioLLM/SenseVoiceSmall es un sistema de reconocimiento de voz con encoder SAN-M (Self-Supervised Audio encoder con atención) y cabeza CTC, orientado a transcripción multilingüe. Esta exportación no reentrena el modelo: toma las proyecciones del encoder y la cabeza de clasificación y las convierte a los formatos nativos de Tenstorrent Tensix, donde las operaciones se ejecutan con bloques de coma flotante de precisión reducida (BFP4 y BFP8) y alternativas en BF16.

La carpeta `encoder-bfp4-bfp8-bf16/` agrupa 280 proyecciones de encoder en BFP4, 281 operandos BFP8 para proyecciones y cabeza CTC, y 281 alternativas BF16, con un total de 1,37 GB. La carpeta `encoder-bfp8/` contiene 70 capas SAN-M y la cabeza CTC en BFP8/BF16, con 0,52 GB. Según la model card, para conservar el perfil BFP4 guardado debe usarse la cabeza CTC en BFP8 incluida en el repositorio. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que el modelo base no se ha reentrenado en este release.

## Capacidades

- Reconocimiento automático del habla (ASR) mediante el encoder SAN-M y la cabeza CTC del modelo base SenseVoiceSmall.
- Exportación optimizada para NPU Tenstorrent Tensix (Wormhole y Blackhole) con precisión configurable BFP4/BFP8/BF16.
- Carga de componentes individuales mediante el script `load_components.py` incluido en cada carpeta.
- Selección de perfil de precisión: BFP4 para máxima reducción de memoria, BFP8 como intermedio y BF16 como referencia.
- Integración con el runner de Xylolabs (`XylolabsInc/tensix-runner`) y su Model Zoo.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción de audio en dispositivos con NPU Tenstorrent: ejecutar el encoder SAN-M y la cabeza CTC sobre Wormhole o Blackhole usando los operandos BFP8/BFP4, reduciendo el consumo de memoria frente a BF16.
- Prototipado de ASR en hardware alternativo a GPU: validar el pipeline de reconocimiento de voz en aceleradores Tensix antes de llevarlo a producción.
- Investigación en cuantización block floating point: usar las tres variantes (BFP4, BFP8, BF16) para medir el impacto de la precisión en la tasa de error de transcripción.
- Integración en el Model Zoo de Xylolabs: desplegar el modelo siguiendo la guía de ejecución del Model Zoo para flujos de inferencia reproducibles.
- Evaluación comparativa de precisión: cargar componentes con `load_components.py` y comparar la salida CTC entre perfiles BFP4, BFP8 y BF16 frente al checkpoint original.
- Desarrollo de pipelines ASR personalizados: combinar los operandos de proyección y cabeza con una implementación propia del preprocesado y la decodificación de tokens para casos de uso específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole). No se documenta soporte para GPU convencional en este release.
- VRAM estimada: no disponible. El tamaño del repositorio es de 1,9 GB (1,37 GB en `encoder-bfp4-bfp8-bf16/` y 0,52 GB en `encoder-bfp8/`), pero la memoria de trabajo en inferencia depende de la integración de la arquitectura.
- GPU recomendadas: no aplica; el release está orientado a NPU Tensix.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `XylolabsInc/tensix-runner`, el Model Zoo de Xylolabs (`modelzoo.xylolabs.com/m/sensevoicesmall-tenstorrent-tensix/`) y carga directa de safetensors con PyTorch mediante `load_components.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs SenseVoiceSmall-Tenstorrent-Tensix | No disponible (subconjunto de componentes) | No disponible | Sin benchmarks publicados | FunASR Model License 1.1 | Hugging Face |
| FunAudioLLM/SenseVoiceSmall (base) | No disponible en esta ficha | No disponible | No disponible | FunASR Model License 1.1 | Hugging Face |
| csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17 | No disponible en esta ficha | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de parámetros para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo operandos de proyección y cabeza; no es un modelo ejecutable de extremo a extremo. Requiere integración de la arquitectura, preprocesado de audio y decodificación de tokens.
- Los formatos BFP4 y BFP8 son específicos de Tenstorrent Tensix; no son directamente utilizables en GPU o CPU sin conversión.
- Los metadatos declaran únicamente coreano (ko) como idioma, aunque el modelo base SenseVoiceSmall cubre más idiomas; verificar el soporte real para otros idiomas.
- La licencia FunASR Model Open Source License Agreement v1.1 impone obligaciones de atribución de autoría y conservación del nombre del modelo; revisar los términos antes de uso comercial.
- El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent Inc.
- No hay benchmarks publicados que permitan estimar la pérdida de precisión introducida por la cuantización BFP4/BFP8.
- El número de descargas (19) y likes (0) indica una adopción muy baja; el soporte de la comunidad es limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/SenseVoiceSmall-Tenstorrent-Tensix-Precision-Components
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Exportación sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/sensevoicesmall-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
