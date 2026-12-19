# trishtan/re-use-mamba2-onnx

## Resumen

RE-USE Mamba-2 es una versión no oficial del modelo de mejora del habla (speech enhancement) NemotronLabs RE-USE de NVIDIA, un modelo universal de 9,6 millones de parámetros basado en la arquitectura SEMamba. El autor, trishtan, ha convertido las 120 operaciones de escaneo selectivo Mamba-1 del modelo original a cabezas de estilo Mamba-2 y lo ha exportado a ONNX, lo que permite ejecutarlo con el kernel `LinearAttention` de ONNX Runtime.

La conversión se realizó mediante reducción de polos, fusión de canales y una destilación breve contra el modelo original. El resultado mantiene prácticamente la misma calidad que el modelo de NVIDIA en el conjunto de test VoiceBank+DEMAND (824 clips), con PESQ 3,110 frente a 3,109 y DNSMOS OVRL 3,298 frente a 3,296, aunque con un coste de 0,06 dB en SI-SDR. La versión 2, destilada con audio reverberante, reduce la brecha en conjuntos con reverberación.

Es relevante porque permite desplegar un modelo de mejora del habla en formato ONNX multiplataforma con menor consumo de memoria GPU (4,2 GB frente a 7,2 GB en una RTX 4070) y mayor velocidad en CPU (28,1 s frente a 35,2 s por fragmento de 5 segundos en un Ryzen 9 3900X).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEMamba con cabezas Mamba-2 (SSD), conversión desde Mamba-1 |
| Parametros totales | 9,6 M (según el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio por fragmentos de 5 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (procesamiento de audio independiente del idioma) |
| Licencia | openmdw-1.1 (etiquetada como "other") |
| Formato de pesos | ONNX (`reuse_mamba2.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA NemotronLabs RE-USE, un modelo de mejora del habla basado en SEMamba con 9,6 millones de parámetros. La modificación principal consiste en convertir cada uno de los 120 escaneos selectivos Mamba-1 originales (256 canales × 16 estados, con una decaimiento por canal y estado, 4.096 decaimientos por paso) a cabezas de estilo Mamba-2 (128 cabezas × 8 filas × 4 estados, con un decaimiento escalar por cabeza, 128 por paso), manteniendo el mismo tamaño total de estado.

La conversión se realizó mediante reducción de polos, fusión de canales y destilación contra el modelo original. La versión 2 se destiló con audio de entrenamiento reverberante: clips de VoiceBank+DEMAND, el 75 % convolucionados con una respuesta al impulso de sala (RIR), mitad reales (AIR y REVERB-2014, 104 RIR) y mitad simuladas (OpenSLR-26, 3.000 RIR). La selección del checkpoint se hizo sobre un conjunto de validación reverberante construido solo con datos del split de entrenamiento (290 clips de VoiceBank+DEMAND, 189 RIR de otras salas), puntuando por acuerdo con el modelo de NVIDIA. El bloque circundante conserva las proyecciones propias de RE-USE, por lo que no es un checkpoint intercambiable con un módulo Mamba-2 estándar.

## Capacidades

- Mejora del habla (speech enhancement): eliminación de ruido aditivo y reducción de reverberación en audio.
- Procesamiento de audio a audio mediante pipeline `audio-to-audio`.
- Ejecución en ONNX Runtime ≥ 1.25 usando el operador `com.microsoft::LinearAttention`.
- Cada escaneo es un escaneo SSD estándar de Mamba-2 con un decaimiento escalar por cabeza.
- Procesamiento por fragmentos de 5 segundos.
- No dispone de generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Limpieza de grabaciones de voz en producción: el modelo puede procesar fragmentos de 5 segundos para eliminar ruido de fondo en llamadas, podcasts o grabaciones de reuniones antes de pasarlas a un sistema de transcripción.
- Preprocesado para pipelines de ASR: al mejorar la relación señal-ruido antes de la transcripción automática, reduce errores de reconocimiento en entornos ruidosos.
- Reducción de reverberación en audio de sala: la versión 2 está destilada específicamente con audio reverberante, lo que la hace adecuada para grabar en salas con eco antes de su publicación.
- Despliegue en dispositivos sin GPU: al ejecutarse en ONNX Runtime con 28,1 s por fragmento de 5 s en CPU (Ryzen 9 3900X), puede integrarse en servidores sin acelerador o en equipos de escritorio.
- Integración en aplicaciones de videoconferencia: el modelo puede aplicarse en tiempo casi real sobre el audio entrante para mejorar la calidad percibida por los participantes.
- Procesado por lotes de archivos de audio: al ser un grafo ONNX, puede ejecutarse en pipelines de procesamiento masivo con ONNX Runtime en múltiples plataformas.

## Benchmarks y rendimiento

Resultados en VoiceBank+DEMAND test (824 clips), comparando con el modelo original de NVIDIA:

| Metrica | NVIDIA RE-USE | RE-USE Mamba-2 (v2) |
|---|---|---|
| PESQ-WB | 3,109 | 3,110 |
| SI-SDR | 19,29 dB | 19,23 dB |
| DNSMOS OVRL | 3,296 | 3,298 |

Diferencias de DNSMOS OVRL frente al original por conjunto de test (media pareada ± 1,96 errores estándar):

| Conjunto de test | Clips | Version 1 | Version 2 |
|---|---:|---:|---:|
| DNS Challenge 2020, con reverb | 150 | −0,028 ± 0,012 | −0,010 ± 0,009 |
| DNS Challenge 2020, sin reverb | 150 | −0,001 ± 0,005 | −0,001 ± 0,004 |
| URGENT 2024 validation | 200 | −0,014 ± 0,006 | −0,008 ± 0,007 |
| VoiceBank+DEMAND test | 824 | +0,003 ± 0,002 | +0,002 ± 0,002 |

Otras diferencias de la versión 2 frente al original: PESQ −0,015 en URGENT 2024, PESQ −0,018 en DNS 2020 sin reverb, PESQ +0,001 en VoiceBank+DEMAND y SI-SDR −0,062 dB en VoiceBank+DEMAND.

Rendimiento por fragmento de 5 segundos:

| Entorno | NVIDIA RE-USE | RE-USE Mamba-2 |
|---|---|---|
| CUDA (RTX 4070) | 2,37 s, 7,2 GB | 2,29 s, 4,2 GB |
| CPU (Ryzen 9 3900X) | 35,2 s | 28,1 s |

## Requisitos de hardware

- VRAM estimada: 4,2 GB en GPU durante la inferencia por fragmento de 5 s (medido en RTX 4070).
- GPU recomendadas: RTX 4070 o superior; el modelo cabe en GPU de consumo con al menos 4,2 GB de VRAM libre.
- Cabe en GPU de consumo: sí, con 4,2 GB de memoria GPU.
- CPU: 28,1 s por fragmento de 5 s en Ryzen 9 3900X.
- Opciones de despliegue: ONNX Runtime ≥ 1.25 (requiere el operador `com.microsoft::LinearAttention`).
- Latencia y throughput: 2,29 s por fragmento de 5 s en CUDA (RTX 4070); 28,1 s por fragmento de 5 s en CPU (Ryzen 9 3900X).

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA RE-USE (original) | 9,6 M | SEMamba (Mamba-1) | openmdw-1.1 | ONNX (`reuse_la.onnx`) | Pesos originales de NVIDIA; 7,2 GB GPU, 2,37 s por fragmento en RTX 4070 |
| RE-USE Mamba-2 (este) | 9,6 M | SEMamba con cabezas Mamba-2 | openmdw-1.1 | ONNX (`reuse_mamba2.onnx`) | Pesos convertidos y destilados; 4,2 GB GPU, 2,29 s por fragmento en RTX 4070 |
| trishtan/re-use-onnx | 9,6 M | SEMamba (Mamba-1) | openmdw-1.1 | ONNX | Misma interfaz y driver que este modelo, con pesos originales de NVIDIA |

## Limitaciones y advertencias

- Es una versión no oficial: NVIDIA no ha creado este modelo ni lo respalda o soporta.
- Los pesos derivan de los de NVIDIA, pero no son los pesos originales de NVIDIA.
- No es un checkpoint intercambiable con un módulo Mamba-2 estándar, porque el bloque circundante conserva las proyecciones propias de RE-USE.
- En los dos conjuntos reverberantes (DNS 2020 con reverb y URGENT 2024) persiste una pequeña brecha de aproximadamente −0,01 DNSMOS OVRL frente al original, con intervalos de confianza del 95 % que excluyen el cero.
- PESQ ligeramente inferior al original en URGENT 2024 (−0,015) y en DNS 2020 sin reverb (−0,018).
- SI-SDR 0,06 dB inferior al original en VoiceBank+DEMAND.
- Bajo ONNX Runtime actual, la mejora de velocidad es modesta (3 % en CUDA, 20 % en CPU), porque el kernel CUDA genérico `LinearAttention` de ONNX Runtime es el mayor coste en ambos grafos (62 % del tiempo en GPU).
- Licencia openmdw-1.1: revisar los términos completos antes de uso comercial.
- Idiomas soportados no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trishtan/re-use-mamba2-onnx
- Versión con pesos originales de NVIDIA: https://huggingface.co/trishtan/re-use-onnx
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Tag de la versión 1: https://huggingface.co/trishtan/re-use-mamba2-onnx/tree/v1-vbd-only
- Paper de referencia (arxiv:2603.02641): https://arxiv.org/abs/2603.02641
- Paper de referencia (arxiv:2606.25621): https://arxiv.org/abs/2606.25621
