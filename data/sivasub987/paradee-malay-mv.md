# sivasub987/paradee-malay-mv

## Resumen

Paradee Malay MV es un modelo de síntesis de voz (text-to-speech) en malayo (bahasa Malaysia) publicado por el usuario de Hugging Face sivasub987. Se trata de un trabajo comunitario no oficial que combina y destila 14 voces procedentes de dos familias de modelos de Suarify (Kucing TTS y Kecil TTS), empaquetadas en dos variantes ONNX: una versión fusionada exacta de 78,27 MB con las 14 cabezas de voz originales y controles de tono, y una versión compacta destilada de 7,88 millones de parámetros que ocupa 8,49 MB en int8 y 34,81 MB en fp32.

El modelo resuelve el problema de disponer de TTS malayo multi-voz en dispositivos con recursos limitados, con una API compatible con Paradee y una huella de memoria muy reducida. Es relevante porque el malayo es un idioma de bajos recursos en el ecosistema TTS y porque la variante int8 permite inferencia en CPU a velocidades muy superiores al tiempo real (aproximadamente 27× en 1 hilo y 54× en 4 hilos), lo que facilita su despliegue en entornos on-device.

La salida es audio mono a 24 kHz y las entradas son texto malayo, incluyendo números, fechas, moneda y code-switching común con inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basado en Paradee (estilo Kokoro), con tablas de estilo por voz; variante fusionada con 14 cabezas de texto/decoder específicas por voz |
| Parametros totales | 7,88 M compartidos + tablas de estilo de 14 filas (4,23 M texto + 3,65 M decoder/head) en la variante compacta; no disponible para la fusionada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | int8 y fp32 (variante compacta); ONNX fp32 (variante fusionada) |
| Idiomas soportados | malayo (ms), con code-switching común a inglés |
| Licencia | cc-by-4.0 (campo license: other con license_name cc-by-4.0) |
| Formato de pesos | ONNX |
| Frecuencia de muestreo | 24 kHz mono |
| Voces | 14 (Elena, Omar, Gary, Eda, Gita, Danial, Arif, Seri, Michael, Yati, Yati v0.5, Nicole, Firdaus, Sean) |
| Entradas (fusionada) | input_ids, speed, voice, f0_scale, energy |
| Entradas (compacta) | input_ids, speed, voice |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

La variante fusionada se construye mediante ensamblaje a nivel de pesos de 14 modelos publicados por Suarify (8 voces de Kucing TTS y 6 de Kecil TTS), conservando las cabezas específicas por voz y los presets de tono originales (f0_scale y energy). La variante compacta se entrena por destilación a partir de la fusión, con inicialización desde Paradee-8M-v1.3, y comparte un único cuerpo de 7,88 millones de parámetros más tablas de estilo de 14 filas.

Ambas variantes comparten el mismo G2P malayo y el mismo orden de voces. La compacta elimina los controles de tono (f0_scale y energy) para reducir el tamaño y mantener la forma de API de Paradee. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en malayo a 24 kHz mono con 14 voces diferenciadas.
- Normalización de texto malayo: números, fechas, moneda y code-switching común con inglés.
- Control de velocidad de habla mediante el parámetro speed.
- Selección de voz mediante el parámetro voice (14 opciones en orden fijo).
- Controles de tono en la variante fusionada: f0_scale y energy (presets de Kucing).
- Inferencia on-device en CPU con ONNX Runtime, incluyendo cuantización int8.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).

## Casos de uso

- Narración de contenidos en malayo en aplicaciones móviles: la variante int8 de 8,49 MB puede integrarse en apps Android o iOS mediante ONNX Runtime y generar voz a velocidad muy superior al tiempo real en CPU, sin depender de la nube.
- Atención al cliente automatizada en malayo: las 14 voces permiten asignar timbres distintos a flujos o departamentos, y el control de speed ajusta la cadencia en mensajes IVR.
- Accesibilidad y lectura de pantalla: la huella reducida y la inferencia en CPU permiten leer notificaciones y textos de interfaz en dispositivos de gama baja.
- Generación de audiolibros y pódcast en malayo: la variante fusionada conserva la fidelidad exacta de las voces publicadas y los controles de tono para ajustar expresividad.
- Doblaje y locución publicitaria: el control de f0_scale y energy de la variante fusionada permite variar la entonación entre tomas sin cambiar de voz.
- Sistemas de anuncios y megafonía en comercios o transporte: la velocidad de inferencia (aproximadamente 54× tiempo real en 4 hilos) permite generar avisos dinámicos bajo demanda.
- Prototipado de asistentes de voz en malayo: la API compatible con Paradee facilita sustituir el modelo en pipelines existentes sin reescribir la integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de velocidad de inferencia:

| Metrica | Fusionada (78,27 MB) | Compacta int8 (8,49 MB) |
|---|---|---|
| Velocidad, 1 hilo CPU | ≈12–14× tiempo real | ≈27× tiempo real |
| Velocidad, 4 hilos CPU | ≈18–23× tiempo real | ≈54× tiempo real |
| Tamano | 78,27 MB | 8,49 MB (int8) / 34,81 MB (fp32) |
| Controles de tono | sí (f0_scale, energy) | no |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes; la compacta int8 cabe en menos de 100 MB de memoria de trabajo.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM, y también en CPU de gama baja.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración en apps móviles, y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 27× tiempo real en 1 hilo CPU y 54× en 4 hilos para la compacta int8; 12–14× y 18–23× respectivamente para la fusionada, según las mediciones del autor en su host.

## Comparativa con modelos similares

| Modelo | Parametros | Voces | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Paradee Malay MV (fusionada) | no disponible | 14 | 78,27 MB | cc-by-4.0 | Fusión exacta de Kucing y Kecil TTS |
| Paradee Malay MV (compacta) | 7,88 M | 14 | 8,49 MB int8 | cc-by-4.0 | Destilada, sin controles de tono |
| Paradee-8M-v1.3 (sahilmahendrakar) | ~8 M | no disponible | no disponible | no disponible | Modelo base de inicialización de la compacta |
| Kucing TTS / Kecil TTS (Suarify) | no disponible | 8 y 6 respectivamente | no disponible | no disponible | Modelos originales fusionados en este release |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Trabajo comunitario no oficial: no está afiliado, patrocinado ni respaldado por Suarify.
- Solo soporta malayo; el code-switching con inglés es limitado a expresiones comunes y no hay soporte declarado para otros idiomas.
- La variante compacta pierde los controles de tono (f0_scale y energy) presentes en la fusionada.
- La licencia se declara como cc-by-4.0 en el campo license_name, pero el campo license aparece como "other"; conviene verificar los términos antes de uso comercial.
- Es un modelo TTS puro: no realiza razonamiento, tool calling ni procesamiento de audio de entrada.
- Riesgo de artefactos y errores de pronunciación en textos fuera del dominio malayo o con siglas y nombres propios no cubiertos por el G2P.
- Las muestras de audio son sintéticas y la model card recomienda divulgar esa circunstancia a los oyentes.
- No se han publicado evaluaciones formales de calidad (MOS, WER) ni benchmarks comparativos.

## Enlaces

- Hugging Face: https://huggingface.co/sivasub987/paradee-malay-mv
- Perfil del autor en Hugging Face: https://huggingface.co/sivasub987
- GitHub del proyecto: https://github.com/siva-sub/paradee-malay-mv
- GitHub del autor: https://github.com/siva-sub
- Comparativa A/B fusionada vs parent: https://siva-sub.github.io/paradee-malay-mv/samples/compare/
- Comparativa A/B compacta vs parent: https://siva-sub.github.io/paradee-malay-mv/compact/compare/
- Muestras de la fusionada: https://siva-sub.github.io/paradee-malay-mv/samples/
- Muestras de la compacta: https://siva-sub.github.io/paradee-malay-mv/samples/compact/
- Índice de audio: SAMPLES.md (en el repositorio)
- Modelo base Paradee-8M-v1.3: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
