# sulabhkatiyar/indic-tiny-tts-bengali

## Resumen

Indic Tiny TTS: Bengali es un modelo de síntesis de voz (text-to-speech) de tamano muy reducido, desarrollado por el autor independiente sulabhkatiyar, especializado en la lectura de texto en escritura bengalí. Con 8.932.745 parámetros reales en pesos safetensors (la model card cita 22,5 millones como cifra de referencia del modelo completo), ofrece dos voces, femenina y masculina, y está disenado para ejecutarse en CPU sin necesidad de GPU, lo que lo situa en la categoría de modelos "on-device" para dispositivos con recursos limitados.

El modelo forma parte de la colección Indic Tiny TTS Models, compuesta por 12 modelos pequenos, uno por idioma, que cubren 11 lenguas indias y el inglés indio. Resuelve un problema concreto: la sintesis de voz en bengalí de calidad aceptable con un coste computacional mínimo. Según la model card, en frases de noticias de FLORES-200 obtiene un 2,1 % de tasa de error de caracteres (CER), inferior a la de otros cinco modelos abiertos de bengalí y comparable a la de modelos hasta 42 veces más grandes.

Su relevancia actual radica en la combinación de tres factores: licencia permisiva CC-BY-4.0, disponibilidad en formato ONNX y safetensors, y velocidad de inferencia muy superior al tiempo real en hardware modesto (38 veces más rápido que el tiempo real en un solo hilo de CPU Apple M1 y 7 veces en un hilo de CPU x86). Esto lo hace adecuado para aplicaciones de accesibilidad, lectura de contenido y asistentes de voz en entornos sin aceleración por hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS; no se detalla en la model card) |
| Parametros totales | 8.932.745 (safetensors); 22,5 M citados en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en safetensors y ONNX |
| Idiomas soportados | Bengalí (bn) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (no se indica si es VITS, FastSpeech, un transformer acústico u otra familia). Se trata de un modelo TTS de dos voces (femenina y masculina) que genera audio a 24 kHz a partir de texto en escritura bengalí. El repositorio ocupa 0,2 GB e incluye pesos en safetensors y ONNX, lo que sugiere una orientación clara a inferencia ligera y despliegue en producción.

El entrenamiento se realizó sobre el dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina de bengalí de AI4Bharat Rasa a 24 kHz, derivadas del dataset completo sulabhkatiyar/indic-tts-multilingual-prepared. También se referencia el dataset ai4bharat/Rasa. No se detallan en la información disponible el número de tokens, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO; para un modelo TTS estos datos no son habituales, pero no se confirman. No se documentan innovaciones técnicas específicas más allá de la optimización para CPU y la exportación a ONNX.

## Capacidades

- Síntesis de voz a partir de texto en escritura bengalí, con salida de audio a 24 kHz.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina.
- Inferencia en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Ejecución en un solo hilo de CPU, lo que permite despliegue en dispositivos de bajos recursos.
- No se documenta soporte de tool calling ni de function calling (no aplica a un modelo TTS).
- No se documenta soporte de agentes ni de razonamiento multi-paso (no aplica).
- Capacidad multilingüe limitada al bengalí; no se indican otros idiomas.
- No se documentan modos especiales como thinking mode, visión o audio de entrada.

## Casos de uso

- Lectura de noticias y contenido web en bengalí: el modelo convierte artículos y páginas en audio inteligible con una CER del 2,1 % en frases de noticias de FLORES-200, adecuado para servicios de lectura por voz.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla y aplicaciones de asistencia que necesiten sintetizar texto bengalí en tiempo real sin depender de la nube, gracias a su velocidad de 38 veces el tiempo real en CPU M1.
- Asistentes de voz en dispositivos empotrados: su tamano reducido (repositorio de 0,2 GB) y su funcionamiento en un solo hilo de CPU permiten desplegarlo en raspberry pi, routers o terminales de bajo coste.
- Audiolibros y contenido educativo: generación por lotes de narraciones en bengalí con dos voces para alternar narrador y personajes, usando la inferencia en GPU T4 (62 veces el tiempo real) para procesar grandes volúmenes.
- Sistemas de anuncios y avisos públicos: síntesis de mensajes cortos en entornos con hardware limitado, donde la latencia y el coste de GPU son críticos.
- Pruebas de integración en pipelines de CI/CD: el formato ONNX y la licencia CC-BY-4.0 facilitan su inclusión en pruebas automatizadas de calidad de voz y en prototipos de productos de voz para el mercado bengalí.

## Benchmarks y rendimiento

Resultados de CER (menor es mejor) en frases de noticias de FLORES-200 (100 frases):

| Modelo | Tamano | CER, % | Errores extra vs este modelo (IC 95 %) | Resultado |
|---|---:|---:|---:|---|
| Este modelo | 22,5 M | 2,10 | | |
| ai4bharat/IndicF5 | 350,6 M | 1,70 | -0,40 [-0,79, -0,01] | mejor el suyo |
| ai4bharat/indic-parler-tts | 937,8 M | 2,27 | +0,17 [-0,26, +0,59] | igual |
| ai4bharat/vits_rasa_13 | 31,3 M | 3,18 | +1,08 [+0,52, +1,68] | mejor el nuestro |
| SYSPIN/vits_Bengali_Female + Male | 29,1 M | 3,50 | +1,39 [+0,04, +3,69] | mejor el nuestro |
| facebook/mms-tts-ben | 29,1 M | 4,86 | +2,76 [+1,99, +3,57] | mejor el nuestro |
| rhasspy/piper-voices (bn_BD-google-medium) | 15,8 M | 5,48 | +3,37 [+2,63, +4,24] | mejor el nuestro |
| github.com/AI4Bharat/Indic-TTS (bn.zip) | 65,6 M | 5,52 | +3,42 [+2,64, +4,20] | mejor el nuestro |

Resultados en 300 frases de test reservadas:

| Modelo | Tamano | CER, % | Errores extra vs este modelo (IC 95 %) | Resultado |
|---|---:|---:|---:|---|
| Este modelo | 22,5 M | 3,58 | | |
| rhasspy/piper-voices (bn_BD-google-medium) | 15,8 M | 7,13 | +3,54 [+2,79, +4,29] | mejor el nuestro |
| github.com/AI4Bharat/Indic-TTS (bn.zip) | 65,6 M | 7,99 | +4,41 [+3,71, +5,17] | mejor el nuestro |
| SYSPIN/vits_Bengali_Female + Male | 29,1 M | 8,49 | +4,91 [+2,87, +7,15] | mejor el nuestro |
| facebook/mms-tts-ben | 29,1 M | 9,01 | +5,42 [+4,37, +6,51] | mejor el nuestro |
| ai4bharat/vits_rasa_13 | 31,3 M | 5,00 | +1,42 [+0,39, +2,59] | mejor el nuestro |

Comparación con modelos mayores en las mismas frases reservadas:

| Modelo | Tamano | Frases | CER, % | Este modelo, mismas frases, % | Errores extra vs este modelo (IC 95 %) | Resultado |
|---|---:|---:|---:|---:|---:|---|
| ai4bharat/IndicF5 | 350,6 M | 40 | 3,78 | 4,08 | -0,30 [-2,96, +2,95] | igual |
| ai4bharat/indic-parler-tts | 937,8 M | 40 | 7,05 | 4,08 | +2,96 [-1,28, +9,28] | igual |

Velocidad de síntesis:

| Hardware | Configuración | Veces más rápido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7× | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38× | 0,026 |
| NVIDIA T4 | PyTorch | 62× | 0,016 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo es muy pequeno (repositorio de 0,2 GB), por lo que la VRAM necesaria es mínima (inferior a 1 GB en la mayoría de configuraciones).
- GPU recomendadas: NVIDIA T4 es suficiente y alcanza 62 veces el tiempo real; no se requieren A100 ni H100.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y también en CPU sin aceleración.
- Opciones de despliegue: PyTorch y ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo TTS).
- Latencia y throughput: factor de tiempo real de 0,136 en un hilo de CPU x86, 0,026 en CPU Apple M1 y 0,016 en GPU T4, medidos sobre 30 frases reservadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (FLORES-200) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 22,5 M | No aplica | 2,10 % | CC-BY-4.0 | Hugging Face, safetensors y ONNX |
| ai4bharat/IndicF5 | 350,6 M | No aplica | 1,70 % | No disponible en la información | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | No aplica | 2,27 % | No disponible en la información | Hugging Face |
| facebook/mms-tts-ben | 29,1 M | No aplica | 4,86 % | No disponible en la información | Hugging Face |
| rhasspy/piper-voices (bn_BD-google-medium) | 15,8 M | No aplica | 5,48 % | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse con voces de AI4Bharat Rasa, puede heredar sesgos de registro y prosodia de ese corpus.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento o en nombres propios.
- Limitaciones de contexto o idioma: solo soporta bengalí (bn); no se documentan otros idiomas ni mezcla de lenguas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia.
- Caveats para producción: la model card no detalla la arquitectura ni los datos exactos de entrenamiento, lo que dificulta la auditoría; no se documentan pruebas de robustez ante ruido, números o símbolos; la evaluación se limita a CER sobre frases de noticias y test reservados, sin métricas de naturalidad (MOS).
- El número de parámetros difiere entre la model card (22,5 M) y los pesos safetensors (8,93 M); conviene verificar cuál corresponde al modelo completo antes de dimensionar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-bengali
- Colección Indic Tiny TTS Models: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset indic-tts-mini-24k: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset indic-tts-multilingual-prepared: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Gráfico de benchmarks FLORES-200: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-bengali/resolve/main/assets/bench_flores.png
- Gráfico de benchmarks en test reservado: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-bengali/resolve/main/assets/bench_rasa.png
- Gráfico comparativo con modelos mayores: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-bengali/resolve/main/assets/bench_big.png
- Muestras de audio (voz femenina): https://huggingface.co/sulabhkatiyar/indic-tiny-tts-bengali/resolve/main/samples/female_1.wav
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
