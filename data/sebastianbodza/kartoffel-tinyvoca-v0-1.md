# SebastianBodza/Kartoffel-TinyVoca-v0.1

## Resumen

Kartoffel-TinyVoca-v0.1 es un modelo de sintesis de voz (text-to-speech) en aleman desarrollado por SebastianBodza, disenado para funcionar en CPU con un consumo de recursos minimo. Con 6,84 millones de parametros, se posiciona como una alternativa ultraligera frente a soluciones TTS de mayor tamano, manteniendo una tasa de generacion de aproximadamente 15 veces el tiempo real en un solo hilo de CPU. El modelo forma parte de la familia Kartoffel-TinyVoca, que incluye versiones posteriores (v0.2, v0.3, v0.3.1 y v0.3.2) con mejoras incrementales en calidad, datos de entrenamiento y control de emociones.

La version v0.1 representa la iteracion inicial de esta familia, construida sobre una arquitectura NSF-iSTFTNet con un generador de voz anti-metalico y un modulo G2P (grafema a fonema) nativo para aleman denominado `dizione`, lo que elimina la dependencia de `espeak-ng` en tiempo de ejecucion. El modelo soporta 74 voces predefinidas y esta orientado a aplicaciones donde los recursos computacionales son limitados, como dispositivos embebidos, entornos sin GPU o servicios de sintesis de voz a gran escala que requieren baja latencia.

La relevancia de este modelo radica en su capacidad de ofrecer sintesis de voz en aleman de calidad aceptable con un coste computacional extremadamente bajo, lo que lo hace adecuado para despliegues en produccion donde el hardware es una restriccion. Su licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NSF-iSTFTNet (generador de voz anti-metalico) con G2P nativo `dizione` |
| Parametros totales | 6.840.488 (aproximadamente 6,84 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en safetensors y ONNX; no se especifican cuantizaciones adicionales) |
| Idiomas soportados | Aleman (`de`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

Kartoffel-TinyVoca-v0.1 emplea una arquitectura NSF-iSTFTNet (Neural Source-Filter iSTFTNet) con un generador de voz disenado para evitar artefactos metalicos en la sintesis. El modelo integra un modulo G2P nativo para aleman llamado `dizione` (licencia Apache-2.0), que convierte texto en representaciones foneticas sin necesidad de dependencias externas como `espeak-ng`. El vocoder se distribuye en formato ONNX con un tamano de 7,83 MB.

Los datos de entrenamiento especificos para v0.1 no estan detallados en la informacion proporcionada. La model card indica que las versiones posteriores (v0.2, v0.3, v0.3.1 y v0.3.2) incorporaron mejoras incrementales: v0.2 anadio 5.415 enunciados de aleman moderno tecnico y anglicismos; v0.3 introdujo supervision perceptual y de timbre del hablante mediante WavLM-base-plus multi-capa, contexto largo de 128 frames (1,37 s) con prosodia predicha end-to-end, optimizacion diferenciable de SpeechMOS anclada (DiffRO) y perdida de fase anti-wrapping; v0.3.1 anadio 483.000 clips sinteticos adicionales de aleman y entreno el lado de texto (encoder de texto, predictor de duracion y embeddings de hablante); v0.3.2 anadio control de emociones (neutral, angry, happy, sad) mediante offsets aprendidos de aproximadamente 41.000 parametros adicionales.

## Capacidades

- Sintesis de voz (text-to-speech) en aleman con 74 voces predefinidas.
- Generacion de audio a aproximadamente 15 veces el tiempo real en un solo hilo de CPU.
- Soporte de emociones en versiones posteriores (v0.3.2): neutral, angry, happy, sad, con fuerza ajustable. La version v0.1 no incluye control de emociones.
- G2P nativo para aleman (`dizione`), sin dependencia de `espeak-ng`.
- Ejecucion en CPU sin necesidad de GPU.
- Formato ONNX para el vocoder, facilitando despliegue en entornos de produccion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un modelo de lenguaje).
- No soporta vision ni audio de entrada.
- Capacidades multilingues limitadas al aleman.

## Casos de uso

- **Sintesis de voz en dispositivos embebidos**: el modelo puede ejecutarse en CPU con un solo hilo a aproximadamente 15 veces el tiempo real, lo que lo hace adecuado para dispositivos con recursos limitados como Raspberry Pi, sistemas de domotica o terminales de punto de venta que necesitan generar anuncios de voz en aleman sin GPU.
- **Atencion al cliente automatizada en aleman**: con 74 voces predefinidas, el modelo puede generar respuestas de voz para sistemas de IVR (respuesta de voz interactiva) o asistentes telefonicos automatizados, donde la baja latencia en CPU permite manejar multiples llamadas concurrentes sin infraestructura GPU.
- **Generacion de audiolibros y contenido educativo**: el modelo puede sintetizar texto largo en aleman con voces consistentes, siendo adecuado para la produccion de audiolibros, cursos online o material de e-learning donde se requiere una voz clara y natural sin costes elevados de computo.
- **Accesibilidad web y aplicaciones moviles**: integracion en aplicaciones que necesitan leer contenido en voz alta para usuarios con discapacidad visual, aprovechando el formato ONNX del vocoder para despliegue en navegadores o dispositivos moviles sin servidor dedicado.
- **Sistemas de navegacion y anuncios publicos**: generacion de avisos de voz en tiempo real para sistemas de transporte, aeropuertos o comercios, donde la capacidad de sintetizar frases cortas en aleman con baja latencia y sin GPU es critica.
- **Prototipado rapido de interfaces de voz**: investigadores y desarrolladores pueden integrar el modelo en prototipos de asistentes de voz o chatbots con salida de audio en aleman, gracias a su baja huella de memoria (aproximadamente 0,2 GB en el repositorio) y su facilidad de despliegue en CPU.
- **Generacion de datos sinteticos de voz**: el modelo puede utilizarse para crear datasets de audio en aleman con voces controladas, utiles para entrenar otros modelos de reconocimiento de voz o sistemas de deteccion de emociones, aunque la calidad de la version v0.1 es inferior a las versiones posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para la version v0.1 en la informacion disponible. La model card proporciona datos de versiones posteriores que pueden servir como referencia del rendimiento de la familia:

| Metrica | v0.3 | v0.3.1 | v0.3.2 |
|---|---|---|---|
| UTMOS promedio | 4,403 | 4,437 | 4,295 (neutral) |
| WER (Word Error Rate) | No disponible | 3,08 % | No disponible |
| Similitud de hablante (ECAPA) | No disponible | 0,776 | 110 % (neutral), 75 % (angry), 92 % (happy), 93 % (sad) |
| CER (Whisper) | No disponible | No disponible | 0,0 % (todas las emociones) |

La version baseline (4,56 M de parametros) reporta un UTMOS bajo de 3,602. La version v0.1 no tiene metricas publicadas en la informacion proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no requiere GPU; el modelo esta disenado para ejecutarse en CPU. En caso de usar GPU, el consumo de memoria es minimo (inferior a 1 GB) dado el tamano de 6,84 M de parametros.
- **GPU recomendadas**: no se requieren GPU. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) puede ejecutar el modelo, pero no es necesario.
- **CPU**: el modelo funciona en un solo hilo de CPU a aproximadamente 15 veces el tiempo real. Cualquier CPU moderna es suficiente.
- **Opciones de despliegue**: PyTorch, ONNX Runtime (el vocoder se distribuye en ONNX), y potencialmente integracion en frameworks como Hugging Face Spaces (se menciona un Space oficial). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a modelos TTS.
- **Latencia y throughput**: aproximadamente 15 veces el tiempo real en un solo hilo de CPU, lo que implica una latencia muy baja para frases cortas. El throughput depende del hardware, pero es adecuado para aplicaciones en tiempo real.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card menciona un hermano mayor de la misma familia, Kartoffel-TinyVoca-Small (13 M de parametros, versiones v0.4-v0.6 con emociones), pero no se proporcionan datos de benchmarks comparativos con otros modelos TTS como VITS, FastSpeech 2 o Piper. No disponible.

## Limitaciones y advertencias

- **Idioma unico**: el modelo solo soporta aleman; no es adecuado para otros idiomas.
- **Calidad de la version v0.1**: segun la model card, la version v0.1 es la iteracion inicial y tiene un rendimiento inferior a las versiones posteriores (v0.2, v0.3, v0.3.1, v0.3.2). Para produccion se recomienda evaluar versiones mas recientes.
- **Sin control de emociones en v0.1**: la capacidad de emociones se introdujo en v0.3.2; v0.1 no la incluye.
- **Riesgo de artefactos metalicos**: aunque la arquitectura NSF-iSTFTNet esta disenada para evitarlos, la model card de v0.3.2 menciona que el habla emocional puede sonar ligeramente metalica, especialmente en angry. No se especifica si esto aplica a v0.1.
- **Licencia CC-BY-4.0**: permite uso comercial con atribucion. Es necesario incluir la atribucion al autor (SebastianBodza) en cualquier uso comercial o redistribucion.
- **Dependencia de G2P nativo**: el modelo incluye `dizione` (Apache-2.0), pero no se detallan limitaciones especificas de este modulo para v0.1.
- **Sesgos**: no se documentan sesgos conocidos en la informacion proporcionada.
- **Alucinacion**: no aplica de la misma forma que en modelos de lenguaje, pero la sintesis puede producir errores de pronunciacion o prosodia en textos complejos; no se proporcionan datos especificos para v0.1.
- **Contexto**: al ser un modelo TTS, no tiene ventana de contexto en el sentido de modelos de lenguaje; la longitud de las frases sintetizadas puede estar limitada por la arquitectura, pero no se especifica el maximo.

## Enlaces

- Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.1
- Space oficial: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Modelo hermano (Small): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small
- Repositorio de versiones (branches): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.1 (la model card referencia el repositorio Nano, aunque el ID proporcionado es v0.1; se incluye el enlace a la rama v0.1 del repositorio Nano como referencia)
- No se proporcionan enlaces a papers, blogs o repositorios adicionales en la informacion disponible.
