# songLucasXXX/tiny-voca-zh

## Resumen

tiny-voca-zh es un modelo de síntesis de voz (text-to-speech) en mandarín de 4,53 millones de parámetros, desarrollado por el usuario songLucasXXX como port de la arquitectura tiny-voca al chino. No es un lanzamiento oficial del proyecto tiny-voca original, sino una adaptación comunitaria entrenada desde cero. Convierte texto chino en audio mono a 24 kHz sin necesidad de un vocoder neuronal independiente.

La relevancia del modelo radica en su tamaño extremadamente reducido (18,2 MB en float32) y en su arquitectura de tipo FastSpeech2 con sintetizador de forma de onda source-filter integrado, lo que permite inferencia en CPU o en GPU de gama muy baja. Incorpora dos voces fijas (femenina `F` y masculina `M`) y un front end específico para mandarín con un inventario de 45 símbolos. La versión v2, publicada en diciembre de 2026, mejora el CER en el conjunto de evaluación de 2,16 % a 1,94 % respecto a la v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 con sintetizador de forma de onda source-filter integrado (sin vocoder neuronal) |
| Parametros totales | 4.531.915 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | chino mandarín (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt, float32, 18,2 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca: un modelo acústico de estilo FastSpeech2 acoplado a un sintetizador de forma de onda source-filter que genera audio a 24 kHz directamente desde texto, sin vocoder neuronal separado. El front end utiliza un inventario de 45 símbolos construido sobre cn2an, jieba y pypinyin, con rasgos de tono y acento y manejo basado en reglas de polífonos (`zh_text.py`, `zh_tn.py`).

El entrenamiento se realizó desde cero (sin pesos preentrenados) durante 104.000 pasos siguiendo la receta de tiny-voca (`train.py`). Los datos consisten en 21.390 clips sintetizados por el modelo profesor `Qwen3-TTS-12Hz-1.7B` (Apache-2.0), en audio mono a 24 kHz con dos voces F/M, anotados con alineamiento CTC y trayectorias de F0 por hablante, y filtrados por calidad. La receta incluye discriminadores de forma de onda (GAN) desde el paso 8.000 y teacher forcing de prosodia grabada que se desactiva durante los primeros 10.000 pasos. No se contienen pesos del modelo profesor en el modelo publicado.

## Capacidades

- Síntesis de voz en mandarín a partir de texto chino, con salida mono a 24 kHz.
- Dos voces fijas seleccionables: `F` (femenina) y `M` (masculina).
- Control de velocidad de habla (`--speed`), desplazamiento de tono (`--pitch-shift`, donde 0,058 equivale aproximadamente a un semitono) y rango de tono (`--pitch-range`).
- Front end integrado con normalización de texto, conversión de números (cn2an), segmentación (jieba), transcripción fonética (pypinyin) y manejo de polífonos basado en reglas.
- Inferencia en CPU o GPU mediante Python o CLI, con soporte de `--text-file` para entradas largas.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Audiolibros y narración en mandarín: el modelo puede leer textos largos mediante `--text-file` y ajustar velocidad y tono para adaptar la locución, con un coste computacional mínimo gracias a sus 4,5 M de parámetros.
- Sistemas de aviso y megafonía en dispositivos embebidos: al ocupar 18,2 MB en float32 y poder ejecutarse en CPU, es viable en hardware con recursos muy limitados (Raspberry Pi, routers, electrodomésticos) para mensajes pregrabados dinámicamente.
- Prototipado de asistentes de voz en mandarín: permite iterar rápidamente en pipelines de TTS sin depender de servicios en la nube, con dos voces para alternar turnos de conversación.
- Accesibilidad y lectura de pantalla: síntesis local de notificaciones, menús o contenido web en chino para usuarios con discapacidad visual, sin enviar datos a terceros.
- Generación de datos sintéticos de voz para entrenamiento: al ser un modelo pequeño y de licencia Apache-2.0, puede usarse para aumentar corpus de audio en mandarín en tareas de ASR o detección de voz.
- Pruebas de integración en CI/CD de sistemas de voz: su reducido tamaño y la ausencia de vocoder neuronal permiten incluirlo en tests automatizados de regresión de calidad de audio (CER, envolvente espectral) con tiempos de ejecución bajos.
- Demostraciones educativas de arquitecturas TTS: el repositorio incluye el código completo de entrenamiento, inferencia y exportación, lo que lo hace adecuado para enseñar el funcionamiento de FastSpeech2 y sintetizadores source-filter.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación fijo de 64 frases (2 × 32 frases, ambas voces), medidos con ASR Paraformer y Character Error Rate (CER). Los valores no están verificados de forma independiente (`verified: false`).

| Modelo | CER |
|---|---:|
| Student (`F`+`M`) | 1,94 % |
| Student voz `F` | 2,07 % |
| Student voz `M` | 1,80 % |
| Teacher (`Qwen3-TTS-12Hz-1.7B`) | 1,40 % |

Además, la model card indica que la v2 mejora el CER en held-out de 2,16 % a 1,94 % y reduce el L1 de mel de validación de 0,571 a 0,496 respecto a la v1. El detalle por frase está en `eval/cer_result.json`.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 (pesos de 18,2 MB más buffers de inferencia); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU con CUDA (incluso GTX 1050 o superior) acelera la inferencia.
- Cabe en GPU consumer: sí, en cualquier tarjeta actual y en muchas integradas.
- Opciones de despliegue: inferencia nativa en PyTorch mediante el código incluido (`src/tiny_voca/`), por Python (`tiny_voca.infer`) o CLI (`python -m tiny_voca.infer`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-zh | 4,53 M | no aplica (TTS) | 1,94 % (F+M) | Apache-2.0 | Hugging Face |
| tiny-voca (upstream, n4ze3m) | no disponible en la informacion | no aplica (TTS) | no disponible | no disponible en la informacion | Hugging Face |
| Qwen3-TTS-12Hz-1.7B (teacher) | 1,7 B | no aplica (TTS) | 1,40 % | Apache-2.0 | ModelScope |

El modelo se posiciona como una alternativa ultraligera al profesor Qwen3-TTS-12Hz-1.7B: pierde 0,54 puntos de CER pero reduce el tamaño en más de dos órdenes de magnitud (4,53 M frente a 1,7 B). No se dispone de datos de otros modelos TTS en chino en la información proporcionada.

## Limitaciones y advertencias

- El sintetizador source-filter produce un timbre característico fino y ligeramente metálico o zumbante que el entrenamiento prolongado reduce pero no elimina; es una propiedad de la arquitectura al carecer de vocoder neuronal.
- La voz masculina (`M`) es más áspera que la femenina: el seguimiento de F0 en tonos graves y el apilamiento armónico más denso hacen el zumbido más audible.
- Las letras latinas y las palabras en inglés se leen letra a letra mediante el front end basado en reglas; solo se soporta chino mandarín.
- La model card menciona que el front end evita varias debilidades de contexto de diccionario, pero el texto está truncado en la información disponible.
- Riesgo de errores de pronunciación en polífonos y nombres propios no cubiertos por las reglas del front end.
- Los resultados de CER son declarados por el autor y no están verificados de forma independiente.
- Licencia Apache-2.0: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- Es un modelo comunitario, no un lanzamiento oficial de tiny-voca; puede no recibir mantenimiento ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/songLucasXXX/tiny-voca-zh
- Proyecto base tiny-voca: https://github.com/n4ze3m/tiny-voca
- Modelo upstream tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- Modelo profesor Qwen3-TTS-12Hz-1.7B: obtenido vía ModelScope (enlace directo no disponible en la información proporcionada)
