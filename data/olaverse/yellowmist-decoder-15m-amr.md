# olaverse/YellowMIST-Decoder-15M-AMR

## Resumen

YellowMIST-Decoder-15M-AMR es un modelo de lenguaje base de tipo decoder-only, extremadamente compacto (15,1 millones de parámetros), desarrollado por Olaverse. Forma parte de la familia YellowMIST Decoder, un conjunto de modelos minúsculos pensados para ajuste fino (fine-tuning) en tareas de generación en dispositivo (on-device): traducción, autocompletado, sugerencia de siguiente palabra y reescritura de textos cortos. Esta variante concreta cubre el grupo regional de las Américas en escritura latina, con 42 idiomas, muchos de ellos de bajos recursos.

El modelo emplea una arquitectura híbrida denominada Dew (preset `dew-1-hybrid`), que combina capas de Gated DeltaNet (un mecanismo de memoria de tamaño fijo que procesa el texto de izquierda a derecha) con capas de atención convencional, intercaladas con bloques feed-forward SwiGLU densos. El contexto de entrenamiento es de 512 tokens y el tokenizador BPE dispone de 16.384 tokens, con una etiqueta de idioma al inicio de cada texto.

Su relevancia radica en su tamaño reducido (61 MB en fp32, 0,1 GB de repositorio), que lo hace apto para despliegue en dispositivos con recursos limitados, y en su enfoque multilingüe sobre lenguas amerindias y criollas habitualmente desatendidas. No es un modelo de chat ni de instrucciones: es una base para ajustar. La licencia Apache-2.0 facilita su uso comercial tras el fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew (`dew-1-hybrid`): decoder-only híbrido con 4 capas Gated DeltaNet y 2 capas de atención, patrón `GGAGGA`, feed-forward SwiGLU denso |
| Parametros totales | 15.147.112 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo publica pesos en safetensors; el modelo card menciona fp32) |
| Idiomas soportados | 42 idiomas del grupo Américas (latín): agu, arn, atj, avk, ayr, cak, cni, ctu, dak, djk, emp, eng, gcf, gcr, gub, guc, gug, guh, gui, gym, hat, ikt, jam, jbo, kal, lfn, nah, nav, pap, qub, quc, qup, quy, quz, srm, srn, tlh, tok, tzh, tzo, yua, zap |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers; incluye paquete `dew` en el repo) |

## Arquitectura y entrenamiento

El modelo sigue el preset `dew-1-hybrid` de la librería Dew: 6 capas en patrón `GGAGGA`, es decir, cuatro capas causales de Gated DeltaNet y dos capas de atención. Cada capa incorpora un bloque feed-forward SwiGLU denso. El tamaño oculto es de 320 dimensiones. La capa Gated DeltaNet procede del trabajo de Yang, Kautz y Hatamizadeh, «Gated Delta Networks: Improving Mamba2 with Delta Rule» (2024), y el entrenamiento utiliza los kernels de flash-linear-attention sobre GPU. El tokenizador es un BPE de 16.384 tokens entrenado sobre el texto del grupo, con una etiqueta por idioma (`<|lang:xxx_Xxxx|>`) que se coloca como primer token de cada texto.

El objetivo de entrenamiento es next-token prediction puro. Se entrenó con 2.000 millones de tokens de texto web y de chat del corpus YellowMIST, con cribado de licencias, en 31.190 pasos de 128 × 512 tokens. Las lenguas pequeñas se repiten como máximo cuatro veces y el inglés está limitado a un cuarto del texto de entrenamiento. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo base. La innovación técnica destacable es la mezcla de memoria lineal (Gated DeltaNet) con atención, que reduce el coste computacional manteniendo capacidad de modelado secuencial.

## Capacidades

- Generación de texto autoregresiva (predicción del siguiente token) como modelo base.
- Modelado de 42 idiomas de las Américas en escritura latina, con etiqueta de idioma explícita.
- Sugerencia de siguiente palabra y autocompletado (la model card reporta la métrica de «keystrokes saved»).
- Base para ajuste fino en traducción, finalización de texto y reescritura de textos cortos.
- Procesamiento de secuencias de hasta 512 tokens.
- No incluye tool calling, function calling ni capacidades de agente de forma nativa.
- No es un modelo de chat ni de instrucciones; no incorpora modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Autocompletado y sugerencia de siguiente palabra en teclados móviles: con 15,1 M de parámetros y 61 MB en fp32, el modelo cabe en el almacenamiento de un teléfono y puede ejecutarse en local para sugerir la siguiente palabra en lenguas amerindias y criollas, tal como mide la métrica de «keystrokes saved» de la model card.
- Traducción de textos cortos tras fine-tuning: se entrena con ejemplos de frase origen, separador y traducción, calculando la pérdida solo sobre la salida; el contexto de 512 tokens es suficiente para frases y párrafos breves.
- Corrección y reescritura de textos cortos en lenguas de bajos recursos: útil para normalizar ortografía o reformular mensajes en idiomas como náhuatl, quechua o guaraní, donde los modelos grandes tienen cobertura escasa.
- Generación asistida en aplicaciones sin conexión: al ser un modelo on-device, permite completar formularios o mensajes en entornos con conectividad limitada o requisitos de privacidad.
- Investigación lingüística y creación de recursos: sirve como base para experimentos de modelado de lenguas con pocos datos, aprovechando la etiqueta de idioma y el tokenizador compartido.
- Prototipado rápido de tareas de generación: su tamaño permite iterar fine-tunings en una sola GPU consumer y desplegar variantes especializadas por idioma o tarea.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Reporta métricas propias de modelado de lenguaje y de una tarea de sugerencia de palabra:

| Metrica | Valor |
|---|---|
| Bits por carácter (mediana, 16 idiomas) | 1,677 |
| Bits por carácter, eng_Latn | 1,160 |
| Bits por carácter, pap_Latn | 1,257 |
| Bits por carácter, kal_Latn | 1,213 |
| Bits por carácter, tok_Latn | 1,209 |
| Bits por carácter, hat_Latn | 1,524 |
| Bits por carácter, gcf_Latn | 2,330 |
| Bits por carácter, arn_Latn | 2,227 |
| Bits por carácter, srn_Latn | 2,657 |
| Keystrokes saved, eng_Latn | 16,2 % |
| Keystrokes saved, yua_Latn | 6,3 % |
| Keystrokes saved, kal_Latn | 5,8 % |
| Keystrokes saved, lfn_Latn | 4,7 % |
| Keystrokes saved, pap_Latn | 4,1 % |

Los bits por carácter se calculan sobre documentos retenidos de hosts web no vistos en entrenamiento; la model card advierte que la métrica compara modelos dentro de un mismo idioma, no entre idiomas. Las lenguas con pocos tokens de entrenamiento (varias con 0–1 M) no tienen medición o presentan valores muy altos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (61 MB de pesos más activaciones); en fp16 o cuantización de 8 bits, decenas de MB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo está pensado para CPU y dispositivos móviles. Para fine-tuning, una RTX 3060 o superior es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en CPU y en hardware embebido.
- Opciones de despliegue: transformers con el paquete `dew` (incluido en el repo o vía `pip install dew-lm`); el uso de vLLM, llama.cpp u Ollama no está documentado en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| YellowMIST-Decoder-15M-AMR | 15,1 M | 512 | 42 (Américas) | Apache-2.0 | Híbrido Gated DeltaNet + atención; base para fine-tuning on-device |
| YellowMIST Decoder (otras variantes de la familia) | ~15 M | 512 | otros grupos regionales | Apache-2.0 | Misma arquitectura Dew, distinto grupo de idiomas |
| Modelos decoder pequeños tipo GPT-2 small | 124 M | 1.024 | principalmente inglés | MIT | Mayor tamaño y contexto, pero sin cobertura de lenguas amerindias |
| Modelos multilingües pequeños (p. ej. variantes de menos de 100 M) | variable | variable | variable | variable | No disponibles en la información proporcionada para comparación directa |

La información proporcionada no incluye resultados de benchmarks comparativos con otros modelos; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo base, no una herramienta final: requiere fine-tuning para cualquier tarea concreta.
- Con 15 M de parámetros compartidos entre 42 idiomas, el rendimiento es muy desigual: las lenguas con mucho texto (inglés, con 1.136 M de tokens) funcionan mucho mejor que las de bajos recursos (varias con 0–1 M de tokens).
- Riesgo alto de alucinación y de generación incoherente en lenguas con pocos datos de entrenamiento.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- No soporta tool calling, agentes ni modo de razonamiento; no es un modelo de chat.
- La model card no documenta sesgos específicos; al entrenarse con texto web, es previsible que herede sesgos de esas fuentes.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre la calidad del modelo ajustado.
- No se han publicado datos de latencia, throughput ni cuantizaciones probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Decoder-15M-AMR
- Repositorio de la arquitectura Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
