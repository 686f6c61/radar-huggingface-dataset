# sulabhkatiyar/indic-tiny-tts-assamese

## Resumen

Indic Tiny TTS: Assamese es un modelo de síntesis de voz (text-to-speech) desarrollado por sulabhkatiyar, diseñado específicamente para el idioma asamés (assamese, código `as`). Forma parte de la colección INDIC TINY TTS MODELS, compuesta por 12 modelos ligeros, uno por idioma, que cubren 11 lenguas indias y el inglés indio. El modelo convierte texto en escritura asamés en audio de 24 kHz con dos voces disponibles (femenina y masculina), y está pensado para ejecutarse en CPU sin necesidad de GPU.

La propuesta de valor del modelo es su relación entre tamaño y calidad: con solo 8,9 millones de parámetros en pesos (22,5 M según la model card), logra una tasa de error de caracteres (CER) de 3,07 % en frases de noticias de FLORES-200, superando a cuatro modelos abiertos de asamés de mayor tamaño y empatando con uno más grande. Además, su velocidad de inferencia es notable: 38× más rápido que tiempo real en un solo hilo de CPU Apple M1 y 7× en un hilo de CPU x86, lo que lo hace viable para despliegue en dispositivos.

El modelo es relevante ahora porque demuestra que es posible obtener calidad competitiva en TTS para lenguas de bajos recursos con arquitecturas minúsculas y entrenadas con datasets abiertos (Rasa de AI4Bharat), facilitando la inclusión de voces asamés en aplicaciones de accesibilidad, lectura de contenido y asistentes locales sin infraestructura de GPU. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS; se infiere que es una arquitectura neuronal ligera, probablemente VITS o similar, pero no se especifica en la información) |
| Parámetros totales | 8.933.641 (según safetensors); 22,5 M según la model card (posible discrepancia por inclusión de otros componentes) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no procesa contexto textual largo) |
| Tipos de cuantización | No disponible (se menciona ONNX y safetensors, pero no cuantizaciones específicas) |
| Idiomas soportados | Asamés (`as`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors, ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se trata de un modelo de síntesis de voz de tipo text-to-speech, entrenado para generar audio de 24 kHz a partir de texto en escritura asamés. El tamaño indicado en la model card es de 22,5 millones de parámetros, aunque el recuento de safetensors arroja 8,9 millones, lo que podría deberse a que la cifra de la model card incluya componentes adicionales (como el vocoder o el codificador de texto) no reflejados en el archivo de pesos principal. El modelo está disponible en formato ONNX, lo que facilita su despliegue con ONNX Runtime.

El entrenamiento se realizó sobre el dataset `sulabhkatiyar/indic-tts-mini-24k`, que contiene las voces femenina y masculina de asamés de AI4Bharat Rasa a 24 kHz, derivado del dataset completo `sulabhkatiyar/indic-tts-multilingual-prepared`. También se menciona el dataset `ai4bharat/Rasa` como fuente. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en escritura asamés.
- Dos voces seleccionables: femenina (`voice="female"`) y masculina.
- Generación de audio a 24 kHz.
- Ejecución en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Inferencia en dispositivos de bajos recursos (on-device), gracias a su tamaño reducido.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento multilingüe más allá del asamés.
- No se indica soporte de visión, audio de entrada ni modo de pensamiento (thinking).

## Casos de uso

- Lectura de noticias y contenido web en asamés: el modelo puede convertir artículos o textos de sitios web a audio con una CER baja (3,07 % en FLORES-200), adecuado para aplicaciones de lectura por voz en asamés.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones de asistencia que necesiten sintetizar texto asamés en tiempo real en dispositivos sin GPU, gracias a su velocidad (38× tiempo real en M1).
- Asistentes de voz locales para lenguas indias: despliegue en altavoces inteligentes o dispositivos IoT que requieran TTS en asamés sin conexión a la nube, usando ONNX Runtime en CPU.
- Audiolibros y contenido educativo: generación de audio a partir de textos educativos o literarios en asamés con dos voces disponibles para narración.
- Sistemas de anuncios públicos o información ciudadana: síntesis de mensajes en asamés para aplicaciones de transporte, salud o administración pública, con licencia CC-BY-4.0 que permite uso comercial.
- Pruebas de concepto y prototipos de TTS multilingüe: al formar parte de una colección de 12 modelos, se puede integrar en pipelines que necesiten cambiar entre lenguas indias con modelos ligeros y homogéneos.
- Investigación en TTS para lenguas de bajos recursos: como baseline reproducible y abierto para comparar con otros modelos asamés, dado que la model card publica benchmarks detallados y metodología.

## Benchmarks y rendimiento

La model card proporciona resultados de CER (character error rate, menor es mejor) en dos conjuntos de evaluación.

**FLORES-200, 100 frases de noticias:**

| Modelo | Tamaño | CER (%) | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 3,07 | — |
| `ai4bharat/IndicF5` | 350,6 M | 2,28 | Mejor el suyo |
| `ai4bharat/indic-parler-tts` | 937,8 M | 3,82 | Igual |
| `ai4bharat/vits_rasa_13` | 31,3 M | 4,15 | Mejor el nuestro |
| `facebook/mms-tts-asm` | 29,1 M | 5,65 | Mejor el nuestro |
| `github.com/AI4Bharat/Indic-TTS` (as.zip) | 65,6 M | 6,71 | Mejor el nuestro |
| `multilingual-tts/VITS-OpenBible-Assamese` | 29,1 M | 6,89 | Mejor el nuestro |

**Frases de test reservadas (296):**

| Modelo | Tamaño | CER (%) | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 5,93 | — |
| `github.com/AI4Bharat/Indic-TTS` (as.zip) | 65,6 M | 10,46 | Mejor el nuestro |
| `facebook/mms-tts-asm` | 29,1 M | 15,16 | Mejor el nuestro |
| `ai4bharat/vits_rasa_13` | 31,3 M | 6,69 | Igual |

**Comparación con modelos grandes en las mismas frases reservadas:**

| Modelo | Tamaño | Frases | CER (%) | Este modelo en las mismas frases (%) | Resultado |
|---|---:|---:|---:|---:|---|
| `ai4bharat/IndicF5` | 350,6 M | 40 | 5,06 | 6,14 | Mejor el suyo |
| `ai4bharat/indic-parler-tts` | 937,8 M | 40 | 6,24 | 6,14 | Igual |

**Velocidad:**

| Hardware | Configuración | Veces más rápido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7× | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38× | 0,026 |
| NVIDIA T4 GPU | PyTorch | 62× | 0,016 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el modelo es muy ligero (repo de 0,2 GB, pesos de ~9 M de parámetros). En GPU, el uso de memoria es mínimo (probablemente <1 GB), aunque no se especifica.
- GPU recomendadas: no es necesario GPU; funciona en CPU. En GPU, una NVIDIA T4 es suficiente y ofrece 62× tiempo real.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU de portátiles y dispositivos embebidos.
- Opciones de despliegue: PyTorch y ONNX Runtime (mencionados explícitamente). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS de este tipo).
- Latencia y throughput: factor de tiempo real de 0,136 en CPU x86 de 1 hilo (7× tiempo real), 0,026 en Apple M1 (38×) y 0,016 en T4 (62×).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (FLORES-200) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 8,9 M / 22,5 M | No aplica | 3,07 % | CC-BY-4.0 | Hugging Face |
| `ai4bharat/IndicF5` | 350,6 M | No aplica | 2,28 % | No disponible en la información | Hugging Face |
| `ai4bharat/indic-parler-tts` | 937,8 M | No aplica | 3,82 % | No disponible en la información | Hugging Face |
| `facebook/mms-tts-asm` | 29,1 M | No aplica | 5,65 % | No disponible en la información | Hugging Face |
| `ai4bharat/vits_rasa_13` | 31,3 M | No aplica | 4,15 % | No disponible en la información | Hugging Face |

La comparativa se limita a los modelos incluidos en los benchmarks de la model card; no se dispone de datos de otros modelos TTS en asamés fuera de esa lista.

## Limitaciones y advertencias

- El modelo solo soporta asamés (`as`); no es multilingüe.
- La CER de 3,07 % en FLORES-200 y 5,93 % en frases reservadas indica que aún puede cometer errores de pronunciación o reconocimiento, especialmente en frases fuera del dominio de entrenamiento.
- No se documentan sesgos específicos, pero al entrenarse con voces de un dataset concreto (Rasa), puede reflejar sesgos de género, edad o registro de esas grabaciones.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede producir audio ininteligible o incorrecto en textos con caracteres no vistos, números, siglas o puntuación atípica.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se especifican restricciones adicionales sobre las voces o los datos de entrenamiento (Rasa) que podrían afectar a la redistribución.
- El recuento de parámetros difiere entre la model card (22,5 M) y safetensors (8,9 M); conviene verificar el tamaño real antes de planificar recursos.
- No se dispone de información sobre el contexto máximo de texto de entrada; para textos largos habrá que segmentar.
- `inference: false` en los metadatos de Hugging Face indica que el modelo no está disponible para inferencia directa en la plataforma; es necesario descargarlo y ejecutarlo localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-assamese
- Colección INDIC TINY TTS MODELS: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset preparado multilingüe: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo comparado IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo comparado indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo comparado vits_rasa_13: https://huggingface.co/ai4bharat/vits_rasa_13
- Modelo comparado mms-tts-asm: https://huggingface.co/facebook/mms-tts-asm
- Repositorio AI4Bharat Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
- Modelo comparado VITS-OpenBible-Assamese: https://huggingface.co/multilingual-tts/VITS-OpenBible-Assamese
