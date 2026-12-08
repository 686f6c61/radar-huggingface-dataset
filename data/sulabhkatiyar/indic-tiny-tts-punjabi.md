# sulabhkatiyar/indic-tiny-tts-punjabi

## Resumen

Indic Tiny TTS: Punjabi es un modelo de síntesis de voz (text-to-speech) desarrollado por sulabhkatiyar, diseñado específicamente para el idioma punjabi en escritura Gurmukhi. Forma parte de la colección Indic Tiny TTS Models, compuesta por 12 modelos pequeños, uno por idioma, que cubren 11 lenguas indias y el inglés indio. El modelo convierte texto en audio con dos voces disponibles (femenina y masculina) a 24 kHz, y su principal propuesta de valor es la eficiencia: funciona en CPU sin necesidad de GPU.

Con 8.933.001 parámetros en los pesos safetensors (la model card menciona 22,5 millones de parámetros, discrepancia que conviene verificar), el modelo está pensado para despliegue en dispositivos y entornos con recursos limitados. Según el autor, supera en precisión (menor tasa de error de caracteres, CER) a cinco modelos abiertos de punjabi en frases de noticias de FLORES-200, con un 2,13 % de CER, y ofrece una velocidad de 38 veces tiempo real en un solo hilo de CPU Apple M1.

La relevancia actual radica en la escasez de modelos TTS abiertos y ligeros para lenguas indias de bajos recursos, y en la posibilidad de integrar síntesis de voz punjabi en aplicaciones locales, asistentes embebidos o pipelines de accesibilidad sin infraestructura GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; se desconoce si es VITS, FastSpeech u otra) |
| Parámetros totales | 8.933.001 (safetensors); la model card indica 22,5 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | punjabi (pa), escritura Gurmukhi |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (no se especifica si emplea VITS, FastSpeech 2, un transformer acústico u otra familia). Se sabe que es un modelo TTS ligero con soporte de inferencia tanto en PyTorch como en ONNX Runtime, lo que sugiere una arquitectura optimizada para despliegue en CPU. El modelo produce audio a 24 kHz.

El entrenamiento se realizó sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina de punjabi de AI4Bharat Rasa a 24 kHz, derivadas del corpus completo sulabhkatiyar/indic-tts-multilingual-prepared. También se referencia el dataset ai4bharat/Rasa. No se especifican en la información proporcionada el número de horas de audio, el número de pasos de entrenamiento ni si se aplicaron técnicas de alineamiento o regularización concretas. No hay mención a RLHF ni a optimización por preferencias, algo esperable en un modelo TTS.

## Capacidades

- Síntesis de voz a partir de texto en punjabi (Gurmukhi) con dos voces: femenina (`voice="female"`) y masculina.
- Generación de audio a 24 kHz.
- Inferencia en CPU sin GPU, con soporte de PyTorch y ONNX Runtime.
- Ejecución en un solo hilo de CPU con alto factor de tiempo real (38× en Apple M1, 7× en x86).
- No se documentan capacidades de clonación de voz, control de prosodia, emoción ni multilingüismo.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Accesibilidad para lectores de pantalla: el modelo puede convertir texto punjabi en voz sintética comprensible en tiempo real en un portátil sin GPU, gracias a su factor de tiempo real de 38× en CPU M1.
- Asistentes de voz embebidos: integración en dispositivos de bajo consumo (Raspberry Pi, móviles) mediante ONNX Runtime, al no requerir acelerador gráfico.
- Locución automática de noticias o boletines: el modelo obtiene un CER del 2,13 % en frases de noticias de FLORES-200, lo que lo hace adecuado para lectura de titulares y párrafos informativos.
- Sistemas de anuncios públicos o transporte: generación de avisos pregrabados o dinámicos en punjabi para estaciones, aeropuertos o comercios, con dos voces para alternar mensajes.
- Educación y aprendizaje de idiomas: producción de audio de apoyo para materiales didácticos de punjabi, con pronunciación medida objetivamente mediante CER en conjuntos de prueba controlados.
- Atención al cliente automatizada por voz: síntesis de respuestas en punjabi en sistemas IVR o chatbots telefónicos, donde la latencia baja y la ejecución en CPU reducen costes de infraestructura.
- Prototipado rápido de aplicaciones de voz: al ser un modelo pequeño (repo de 0,2 GB) y con licencia CC-BY-4.0, permite iterar en entornos de desarrollo sin aprovisionar GPU.

## Benchmarks y rendimiento

Resultados de CER (character error rate, menor es mejor) publicados por el autor:

| Modelo | Tamaño | CER en FLORES-200 (%) | CER en test retenido (%) |
|---|---:|---:|---:|
| **Este modelo** | 22,5 M | **2,13** | **6,94** |
| ai4bharat/IndicF5 | 350,6 M | 1,90 | 5,67 (en 40 frases) |
| ai4bharat/vits_rasa_13 | 31,3 M | 2,66 | 6,64 |
| AI4Bharat/Indic-TTS (pa.zip) | 65,6 M | 3,01 | 12,34 |
| facebook/mms-tts-pan | 29,1 M | 3,16 | 13,57 |
| ai4bharat/indic-parler-tts | 937,8 M | 3,33 | 22,79 (en 40 frases) |
| multilingual-tts/VITS-OpenBible-Punjabi | 29,1 M | 5,39 | 25,93 |

Velocidad medida por el autor:

| Hardware | Configuración | Factor de tiempo real | Veces más rápido que tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 0,136 | 7× |
| CPU Apple M1 | PyTorch, 1 hilo | 0,026 | 38× |
| GPU NVIDIA T4 | PyTorch | 0,016 | 62× |

El autor indica además que el modelo es unas 125× más rápido que ai4bharat/indic-parler-tts en T4, y que iguala la tasa de error de ai4bharat/IndicF5 con 1/16 de su tamaño y unas 142× más rápido en T4.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está diseñado para ejecutarse en CPU, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no necesarias; el autor reporta ejecución en NVIDIA T4 como referencia de velocidad, pero el objetivo es CPU.
- Cabe en GPU consumer: sí, con margen amplio (pesos de ~9 M de parámetros en safetensors; repo de 0,2 GB), aunque no es su escenario principal.
- Opciones de despliegue: PyTorch y ONNX Runtime (según la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a TTS).
- Latencia y throughput: factor de tiempo real de 0,136 en un hilo x86 y 0,026 en un hilo Apple M1; 62× tiempo real en T4.

## Comparativa con modelos similares

| Modelo | Parámetros | CER FLORES-200 (%) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| **Indic Tiny TTS: Punjabi** | 22,5 M (card) / 8,9 M (safetensors) | 2,13 | CC-BY-4.0 | Hugging Face |
| ai4bharat/IndicF5 | 350,6 M | 1,90 | no disponible en la información | Hugging Face |
| ai4bharat/vits_rasa_13 | 31,3 M | 2,66 | no disponible en la información | Hugging Face |
| facebook/mms-tts-pan | 29,1 M | 3,16 | no disponible en la información | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | 3,33 | no disponible en la información | Hugging Face |

El modelo destaca por ofrecer una precisión comparable a modelos mucho mayores con un tamaño muy reducido y ejecución en CPU, a costa de un CER ligeramente superior al de IndicF5 en FLORES-200 (2,13 frente a 1,90) y de un rendimiento inferior a vits_rasa_13 en el conjunto de test retenido (6,94 frente a 6,64, diferencia no significativa según el intervalo de confianza reportado).

## Limitaciones y advertencias

- Solo soporta punjabi en escritura Gurmukhi; no se documentan otros idiomas ni transliteraciones.
- El CER en el conjunto de test retenido (6,94 %) es notablemente superior al de FLORES-200 (2,13 %), lo que sugiere degradación en dominios distintos al de noticias.
- Existe una discrepancia entre los parámetros indicados en la model card (22,5 M) y los pesos safetensors (8.933.001); conviene verificar antes de dimensionar despliegues.
- No se documentan sesgos de género, acento o prosodia; las dos voces proceden de un corpus concreto (AI4Bharat Rasa), lo que puede limitar la variedad de estilos.
- Riesgo de alucinación no aplica en el sentido habitual de LLM, pero sí puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento o en nombres propios.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia.
- No se especifican limitaciones de longitud de entrada; textos muy largos podrían requerir segmentación manual.
- No se documentan pruebas de robustez ante ruido, siglas, números o puntuación compleja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-punjabi
- Colección Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset preparado multilingüe: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo comparado IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo comparado vits_rasa_13: https://huggingface.co/ai4bharat/vits_rasa_13
- Modelo comparado indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo comparado mms-tts-pan: https://huggingface.co/facebook/mms-tts-pan
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
