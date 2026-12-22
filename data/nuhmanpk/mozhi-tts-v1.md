# nuhmanpk/mozhi-tts-v1

## Resumen

Mozhi TTS v1 es un modelo de síntesis de voz (text-to-speech) en malabar (malayalam) desarrollado por nuhmanpk, obtenido mediante ajuste fino del modelo base hexgrad/Kokoro-82M. Su objetivo es ofrecer una voz sintética natural y expresiva en malabar, un idioma con recursos limitados en el ecosistema TTS, con capacidad de ejecución en dispositivo (on-device), sin conexión y en tiempo real sobre CPU.

El modelo se distribuye en formatos ONNX y safetensors, lo que permite su despliegue tanto en entornos de servidor como en aplicaciones locales y embebidas. Incluye soporte para manglish (malabar escrito con alfabeto latino), una variante muy habitual en la comunicación digital de hablantes de malabar. El acceso está restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones de uso antes de la descarga.

Su relevancia actual radica en la combinación de un modelo base compacto (Kokoro-82M), licencia abierta CC-BY-SA-4.0 y capacidad de inferencia offline en CPU, lo que facilita la integración en aplicaciones de accesibilidad, doblaje y asistentes de voz para comunidades malabar parlantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: hexgrad/Kokoro-82M) |
| Parametros totales | No disponible (el nombre del modelo base sugiere 82M, dato no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Malabar (ml); soporte de manglish segun los tags |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El modelo es un ajuste fino (finetune) del modelo base hexgrad/Kokoro-82M, un sistema TTS de codigo abierto orientado a inferencia ligera. Los tags indican que el modelo se ha entrenado o ajustado utilizando los datasets nuhmanpk/mozhi-malayalam-speech y ai4bharat/Rasa, ambos orientados a voz en malabar.

No se especifican en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La presencia de formatos ONNX junto a safetensors sugiere que el proyecto prioriza la portabilidad y la ejecucion en CPU.

## Capacidades

- Sintesis de voz (text-to-speech) en malabar (ml).
- Soporte de manglish (malabar romanizado) segun los tags del modelo.
- Ejecucion on-device y offline, sin necesidad de conexion a red.
- Inferencia en tiempo real sobre CPU.
- Voz expresiva (tag "expressive").
- Generacion de voice-over para contenido audiovisual.
- No se dispone de informacion sobre clonacion de voz, control de emociones, tool calling ni capacidades multimodales adicionales.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: el modelo puede leer en voz alta contenido en malabar desde aplicaciones moviles o de escritorio, funcionando offline en CPU sin depender de servicios en la nube.
- Voice-over para videos y contenido divulgativo: permite generar narraciones en malabar para YouTube, cursos o documentales con un coste marginal nulo, gracias a su licencia abierta y ejecucion local.
- Asistentes de voz embebidos: al ejecutarse en ONNX sobre CPU, puede integrarse en dispositivos con recursos limitados (Raspberry Pi, moviles) para dar respuestas habladas en malabar.
- Traduccion y doblaje de contenido educativo: combinado con un sistema de traduccion, permite doblar materiales didacticos al malabar para escuelas y plataformas de aprendizaje.
- Aplicaciones de lectura de noticias y articulos: integrado en un lector RSS o agregador, puede convertir articulos en malabar o manglish en audio para consumo en movilidad.
- Sistemas de atencion al cliente en malabar: puede generar respuestas habladas en flujos IVR o chatbots de voz para usuarios que se comunican en malabar o manglish.
- Generacion de audiolibros: permite producir audiolibros en malabar de forma automatizada y local, sin costes por caracter ni limites de cuota.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base Kokoro-82M y los formatos ONNX/CPU indican que la inferencia puede ejecutarse sin GPU dedicada.
- GPU recomendadas: no disponible. El modelo esta disenado para ejecucion en CPU.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU consumer, aunque no se especifican requisitos concretos.
- Opciones de despliegue: ONNX Runtime (formato ONNX incluido), transformers (libreria declarada), y potencialmente otros runners compatibles con ONNX. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el tag "real-time" sugiere inferencia en tiempo real en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos TTS alternativos en malabar. Como referencia estructural, el modelo base hexgrad/Kokoro-82M es un TTS abierto de 82M de parametros orientado a inferencia ligera, pero no se dispone de resultados comparativos publicados en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mozhi TTS v1 | No disponible | No disponible | CC-BY-SA-4.0 | Gated en Hugging Face |
| hexgrad/Kokoro-82M (base) | ~82M (segun nombre) | No disponible | No disponible | Publico |
| Alternativas TTS en malabar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos del modelo.
- Riesgo de alucinacion: en TTS, el riesgo se traduce en pronunciacion incorrecta o prosodia anomala; no se aportan datos especificos.
- Limitaciones de contexto o idioma: el modelo esta orientado exclusivamente al malabar (y manglish); no se confirma soporte multilingue adicional.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribucion y compartir derivados bajo la misma licencia; es importante revisar las implicaciones para uso comercial y productos derivados.
- Acceso restringido: el modelo es gated en Hugging Face, por lo que requiere aceptar condiciones antes de la descarga.
- Advertencia de parametros: el recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- No se dispone de informacion sobre latencia, calidad subjetiva (MOS) ni evaluaciones formales en la informacion proporcionada.
- Para produccion, conviene validar la calidad de la voz en el dominio de aplicacion concreto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/nuhmanpk/mozhi-tts-v1
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset nuhmanpk/mozhi-malayalam-speech: https://huggingface.co/datasets/nuhmanpk/mozhi-malayalam-speech
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
