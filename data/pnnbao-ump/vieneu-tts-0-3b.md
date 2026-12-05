# pnnbao-ump/VieNeu-TTS-0.3B

## Resumen

VieNeu-TTS-0.3B es un modelo de síntesis de voz (text-to-speech) en vietnamita desarrollado por Phạm Nguyễn Ngọc Bảo (usuario pnnbao-ump), diseñado para inferencia ultrarrápida en dispositivo con clonación de voz instantánea. A diferencia de la versión original de 0.5B, este modelo de 0.3B se entrenó desde cero sobre el conjunto de datos VieNeu-TTS-1000h, lo que le permite ofrecer una inferencia aproximadamente 2 veces más rápida manteniendo una calidad de habla alta. El modelo está construido sobre una base Qwen3 según los tags del repositorio y cuenta con 244.131.584 parámetros reales (según safetensors), lo que lo sitúa en la categoría de modelos ligeros aptos para despliegue en CPU.

La relevancia del modelo radica en su enfoque en eficiencia extrema y clonación de voz zero-shot con solo 3-5 segundos de audio de referencia, una capacidad que tradicionalmente requiere modelos mucho más grandes. Además, dispone de variantes cuantizadas GGUF (Q8 y Q4) que facilitan su ejecución en hardware de consumo y en entornos sin GPU. El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Es importante señalar que, según la propia model card, este modelo está marcado como obsoleto (deprecated) y ya no se mantiene. El autor recomienda migrar a VieNeu-TTS v3 Turbo, que ofrece audio a 48 kHz, clonación de voz instantánea y ejecución en tiempo real sobre CPU. Por tanto, esta ficha documenta el modelo por su valor histórico y por su disponibilidad actual, pero no debe considerarse la opción recomendada para nuevos proyectos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (tag del repositorio); no se detalla la arquitectura interna exacta en la información disponible |
| Parámetros totales | 244.131.584 (0.3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q8 y Q4 (variantes publicadas como repositorios separados); pesos originales en safetensors |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y GGUF (Q8, Q4) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se apoya en una arquitectura basada en Qwen3, aunque la model card no detalla la estructura interna (número de capas, dimensiones ocultas, mecanismo de atención o componentes específicos de TTS como el vocoder o el codificador de referencia). Se trata de un modelo de 0.3B parámetros entrenado desde cero, no derivado del modelo de 0.5B original, sobre el conjunto de datos VieNeu-TTS-1000h (1000 horas de audio en vietnamita). También se menciona el dataset VieNeu-TTS-140h, presumiblemente utilizado en alguna fase del entrenamiento o como subconjunto.

En cuanto a innovaciones técnicas, la model card destaca la clonación de voz instantánea con solo 3-5 segundos de audio de referencia, soportada en todas las variantes incluidas las GGUF. No se especifica si hubo fases de RLHF, DPO ni el número exacto de tokens de entrenamiento. Tampoco se detalla la composición del dataset más allá del número de horas. La optimización principal es la eficiencia: inferencia 2 veces más rápida que la versión de 0.5B manteniendo calidad, lo que sugiere decisiones de arquitectura orientadas a reducir cómputo (posiblemente menor profundidad o anchura, o un vocoder más ligero).

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita con calidad alta.
- Clonación de voz zero-shot instantánea a partir de 3-5 segundos de audio de referencia.
- Soporte de voces predefinidas (preset voices) gestionables mediante el SDK `vieneu`.
- Inferencia en CPU mediante variantes GGUF Q4 y Q8, y en GPU mediante pesos PyTorch.
- Despliegue en servidor remoto mediante LMDeploy para máxima velocidad.
- Interfaz web integrada (`vieneu-web`) para pruebas y generación interactiva.
- SDK de Python (`vieneu`) con API para síntesis estándar, clonación y guardado de audio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento multimodal más allá del audio de referencia.

## Casos de uso

- Lectura de libros y artículos en vietnamita: el modelo puede convertir texto largo en audio con una voz natural, adecuado para aplicaciones de accesibilidad o consumo de contenido, gracias a su bajo coste computacional en CPU.
- Chatbots de voz en tiempo real: su inferencia ultrarrápida (2x más rápida que la versión 0.5B) y su ligereza permiten integrarlo en pipelines conversacionales con latencia baja, ejecutándose en el mismo dispositivo.
- Clonación de voz para personalización: con solo 3-5 segundos de referencia, se puede generar una voz sintética personalizada para asistentes, audiolibros o avatares, sin necesidad de entrenamiento adicional.
- Generación de audio para vídeos y podcasts: el SDK permite sintetizar guiones completos y guardarlos como WAV, integrándose en flujos de producción automatizados.
- Pruebas de concepto y prototipado en investigación TTS: al ser un modelo pequeño (0.3B) y con licencia Apache 2.0, es adecuado para experimentación académica y desarrollo de aplicaciones en vietnamita sin costes de licencia.
- Despliegue en dispositivos sin GPU: las variantes GGUF Q4/Q8 permiten ejecutar el modelo en portátiles o servidores sin acelerador, útil para aplicaciones de campo o entornos con recursos limitados.
- Servicio de TTS remoto: mediante LMDeploy en Docker, se puede desplegar un servidor de síntesis de voz centralizado y consumirlo desde clientes ligeros, adecuado para arquitecturas de microservicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 0.3B, la inferencia en FP16 requeriría aproximadamente 0.5 GB de VRAM solo para pesos, más overhead de activaciones y vocoder; las variantes GGUF Q4 reducirían esto a unos 0.2-0.3 GB.
- GPU recomendadas: no especificadas en la model card. Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente; se menciona despliegue con LMDeploy y `--gpus all` en Docker, lo que sugiere compatibilidad con GPUs NVIDIA.
- ¿Cabe en GPU de consumo? Sí, por su tamaño (0.3B) es apto para GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU mediante GGUF.
- Opciones de despliegue: SDK `vieneu` (Python), interfaz web `vieneu-web`, servidor Docker con LMDeploy (`pnnbao/vieneu-tts:serve`), y variantes GGUF para llama.cpp (el SDK usa llama-cpp-python en Windows).
- Latencia y throughput: la model card indica inferencia 2 veces más rápida que la versión de 0.5B, pero no se proporcionan cifras concretas de latencia ni throughput. No disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Clonación de voz | Disponibilidad |
|---|---|---|---|---|---|---|
| VieNeu-TTS-0.3B | 244M | No disponible | Vietnamita | Apache 2.0 | Sí (3-5 s) | Hugging Face, GGUF, SDK |
| VieNeu-TTS-0.5B (versión original) | ~500M (no confirmado) | No disponible | Vietnamita | Apache 2.0 (presumible) | Sí | Hugging Face |
| VieNeu-TTS v3 Turbo | No disponible | No disponible | Vietnamita | No disponible | Sí (instantánea) | Hugging Face, `pip install vieneu` |

No se dispone de datos de benchmarks para comparar rendimiento objetivamente. La comparativa se limita a parámetros, licencia y capacidades declaradas.

## Limitaciones y advertencias

- Modelo marcado como obsoleto (deprecated) por el autor; no recibe mantenimiento ni actualizaciones. Se recomienda migrar a VieNeu-TTS v3 Turbo para nuevos proyectos.
- Soporte exclusivo del idioma vietnamita; no se ha entrenado para otros idiomas, por lo que su uso en castellano u otras lenguas no es fiable.
- Riesgo de alucinación en la pronunciación o entonación en textos complejos, aunque no se documentan métricas específicas.
- Sesgos potenciales derivados del dataset de entrenamiento (1000 horas de audio vietnamita), cuya composición demográfica y de dominio no se detalla; podría reflejar sesgos de género, acento o estilo.
- La clonación de voz conlleva riesgos éticos y legales (suplantación de identidad, deepfakes); el usuario debe garantizar consentimiento y cumplimiento normativo.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo obsoleto, no hay garantías de soporte ni corrección de errores.
- No se especifican limitaciones de contexto (longitud máxima de texto de entrada) en la información disponible.
- El despliegue en Windows requiere un índice extra para llama-cpp-python, lo que puede complicar la instalación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pnnbao-ump/VieNeu-TTS-0.3B
- Variante Q8 GGUF: https://huggingface.co/pnnbao-ump/VieNeu-TTS-0.3B-q8-gguf
- Variante Q4 GGUF: https://huggingface.co/pnnbao-ump/VieNeu-TTS-0.3B-q4-gguf
- Modelo recomendado (v3 Turbo): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Repositorio GitHub: https://github.com/pnnbao97/VieNeu-TTS
- Dataset VieNeu-TTS-1000h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-1000h
- Dataset VieNeu-TTS-140h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-140h
- Discord: https://discord.gg/yJt8kzjzWZ
- Apoyo al autor (Buy Me a Coffee): https://buymeacoffee.com/pnnbao
