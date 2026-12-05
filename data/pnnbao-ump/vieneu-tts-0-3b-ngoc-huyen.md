# pnnbao-ump/VieNeu-TTS-0.3B-ngoc-huyen

## Resumen

VieNeu-TTS-0.3B-ngoc-huyen es la variante de voz predefinida "ngoc-huyen" del modelo VieNeu-TTS-0.3B, un sistema de síntesis de voz (text-to-speech) en vietnamita desarrollado por Phạm Nguyễn Ngọc Bảo (usuario pnnbao-ump). Se trata de un modelo entrenado desde cero sobre el corpus VieNeu-TTS-1000h, optimizado para inferencia ultrarrápida en dispositivo y con capacidad de clonación de voz instantánea a partir de 3-5 segundos de audio de referencia. La arquitectura se etiqueta como qwen3 en Hugging Face, con 244.131.584 parámetros reales según los pesos safetensors, lo que justifica la denominación comercial de "0.3B".

El modelo resuelve el problema de generar voz vietnamita de calidad con latencia baja y huella reducida, permitiendo su despliegue en CPU mediante cuantizaciones GGUF (Q4 y Q8) además de la versión PyTorch completa. Es relevante porque combina clonación de voz zero-shot, empaquetado ligero y una licencia permisiva Apache 2.0, lo que facilita su integración en aplicaciones de lectura, asistentes y chatbots en tiempo real.

No obstante, la model card marca explícitamente esta versión como obsoleta y redirige a VieNeu-TTS v3 Turbo, que ofrece audio a 48 kHz y clonación de voz instantánea en tiempo real sobre CPU. Por tanto, esta ficha describe un modelo histórico cuyo uso en producción debería evaluarse frente a su sucesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etiquetada como qwen3 en Hugging Face; TTS neuronal con clonación de voz zero-shot (detalle interno no disponible) |
| Parametros totales | 244.131.584 (≈0,24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PyTorch (safetensors), GGUF Q8, GGUF Q4 |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF (Q4 y Q8 en repos separados) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta qwen3 asociada al repositorio y de su naturaleza como modelo de texto a voz. El modelo se entrenó desde cero sobre el dataset VieNeu-TTS-1000h (1000 horas de audio), a diferencia de la versión original de 0.5B, y el autor menciona también el dataset VieNeu-TTS-140h como fuente secundaria. El objetivo declarado del rediseño es duplicar la velocidad de inferencia manteniendo la calidad de la voz.

La capacidad de clonación de voz es instantánea y zero-shot, funcionando con 3-5 segundos de audio de referencia, e incluye variantes GGUF que conservan esta funcionalidad. No se especifican en la información proporcionada el número exacto de tokens de entrenamiento, la composición detallada del corpus, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en vietnamita a partir de texto, con calidad orientada a lectura y conversación.
- Clonación de voz zero-shot con 3-5 segundos de audio de referencia, disponible también en las variantes GGUF.
- Voces predefinidas seleccionables mediante el SDK (la variante ngoc-huyen es una de ellas).
- Inferencia en CPU mediante cuantización Q4 GGUF, y en GPU mediante la versión PyTorch o servidor LMDeploy.
- SDK de Python (`vieneu`) con API para listar voces, sintetizar, clonar y guardar audio.
- Interfaz web (`vieneu-web`) para pruebas y demostración.
- Modo remoto contra un servidor Docker con LMDeploy para máxima velocidad.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Lectura de libros y artículos en vietnamita: el modelo convierte texto largo en audio con una voz natural, adecuado para audiolibros y accesibilidad, gracias a su bajo coste de inferencia y despliegue en CPU.
- Asistentes de voz y chatbots en tiempo real: la inferencia ultrarrápida y el empaquetado GGUF permiten generar respuestas habladas con latencia baja en entornos sin GPU.
- Clonación de voz para doblaje y locución: con 3-5 segundos de referencia se puede replicar la voz de un locutor para generar múltiples tomas de un guion sin regrabar.
- Sistemas de megafonía y avisos automatizados: la licencia Apache 2.0 y el despliegue ligero facilitan integrar avisos hablados en aplicaciones de transporte, comercio o administración pública vietnamita.
- Prototipado de productos de voz en investigación: el SDK `vieneu` y la interfaz web permiten evaluar calidad y latencia antes de invertir en modelos mayores.
- Generación de contenido educativo: narración de materiales didácticos en vietnamita con voces consistentes mediante las voces predefinidas del SDK.
- Integración en pipelines de servidor: el despliegue con LMDeploy y Docker permite servir síntesis a escala para aplicaciones web o móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 244M de parámetros, la versión PyTorch en fp16 requiere del orden de 0,5 GB de pesos, más memoria para el vocoder y buffers de audio (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; cualquier GPU con suficiente memoria para el modelo completo debería bastar, aunque el autor no publica una lista.
- Compatibilidad con GPU de consumo: probable en tarjetas con 4-8 GB de VRAM para la versión PyTorch, y en CPU para las variantes GGUF Q4/Q8 (no confirmado con cifras oficiales).
- Opciones de despliegue: SDK `vieneu` (por defecto Q4 GGUF en CPU), interfaz web `vieneu-web`, servidor Docker con LMDeploy (`pnnbao/vieneu-tts:serve`), y variantes GGUF para llama.cpp.
- Latencia y throughput: el autor afirma que es 2 veces más rápido que la versión de 0.5B, pero no se publican cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| VieNeu-TTS-0.3B-ngoc-huyen | 244M | No disponible | Vietnamita | Apache 2.0 | Obsoleto, sustituido por v3 Turbo |
| VieNeu-TTS-0.3B (base) | 244M | No disponible | Vietnamita | Apache 2.0 | Variante del mismo modelo |
| VieNeu-TTS-0.5B | No disponible | No disponible | Vietnamita | Apache 2.0 | Versión anterior, más lenta |
| VieNeu-TTS v3 Turbo | No disponible | No disponible | Vietnamita | No disponible | Sucesor recomendado, audio 48 kHz |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo entre estas variantes.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el propio autor; se recomienda migrar a VieNeu-TTS v3 Turbo para nuevos proyectos.
- Soporte exclusivo de vietnamita; no se documentan otros idiomas.
- Riesgo de alucinación y artefactos en la prosodia no cuantificado; no hay benchmarks publicados que permitan evaluar la fidelidad.
- La clonación de voz plantea riesgos éticos y legales (suplantación, uso no consentido de la voz); la licencia Apache 2.0 no exime de cumplir la normativa aplicable.
- No se detallan sesgos de género, dialecto o registro en la voz entrenada.
- Longitud de contexto y límites de texto por inferencia no documentados.
- Aunque la licencia es permisiva para uso comercial, el estado de mantenimiento y la falta de soporte del autor deben considerarse antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pnnbao-ump/VieNeu-TTS-0.3B-ngoc-huyen
- Variante base 0.3B (PyTorch): https://huggingface.co/pnnbao-ump/VieNeu-TTS-0.3B
- Variante Q8 GGUF: https://huggingface.co/pnnbao-ump/VieNeu-TTS-0.3B-q8-gguf
- Variante Q4 GGUF: https://huggingface.co/pnnbao-ump/VieNeu-TTS-0.3B-q4-gguf
- Sucesor recomendado (v3 Turbo): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Repositorio GitHub: https://github.com/pnnbao97/VieNeu-TTS
- Dataset VieNeu-TTS-1000h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-1000h
- Dataset VieNeu-TTS-140h: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-140h
- Servidor Discord: https://discord.gg/yJt8kzjzWZ
