# trishtan/re-use-mamba2-onnx

## Resumen

RE-USE Mamba-2 en ONNX es una versión no oficial, modificada y exportada a ONNX del modelo NemotronLabs RE-USE de NVIDIA, un modelo universal de mejora de voz (speech enhancement) de 9,6 millones de parámetros basado en la arquitectura SEMamba. El modelo original transforma audio ruidoso en audio limpio y este port convierte las 120 exploraciones selectivas (selective scans) de Mamba-1 del original en cabezas de estilo Mamba-2, con un único decaimiento escalar por cabeza en lugar de uno por canal y estado.

El cambio busca reducir el coste computacional del scan y permitir la ejecución sobre kernels estándar de Mamba-2, en concreto la operación `LinearAttention` de ONNX Runtime. Los pesos no son los de NVIDIA: se derivan de los originales mediante conversión y posterior destilación contra el modelo original, con una segunda iteración (v2, 2026-12-13) que añade audio reverberante al entrenamiento para cerrar la brecha en conjuntos con reverb.

Es relevante porque demuestra que es posible reexpresar un modelo de mejora de voz basado en SSM selectivo en una forma Mamba-2 exportable a ONNX sin pérdida apreciable de calidad (PESQ 3,110 frente a 3,109; DNSMOS OVRL 3,298 frente a 3,296 en VoiceBank+DEMAND), con menor consumo de memoria en GPU (4,2 GB frente a 7,2 GB en una RTX 4070) y una ejecución en CPU un 20 % más rápida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM selectivo híbrido: bloques SEMamba con scans convertidos a forma Mamba-2 (SSD), 128 cabezas x 8 filas x 4 estados |
| Parametros totales | 9,6 M (heredados del modelo base NVIDIA NemotronLabs RE-USE) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por fragmentos; en los ejemplos de rendimiento se usan trozos de 5 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | openmdw-1.1 (etiqueta `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | ONNX (`reuse_mamba2.onnx`) |
| Libreria | onnx |
| Pipeline | audio-to-audio |
| Tamano del repo | 0,1 GB |
| Modelo base | nvidia/NVIDIA-NemotronLabs-RE-USE |
| Runtime requerido | ONNX Runtime >= 1.25 (`com.microsoft::LinearAttention`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura SEMamba del RE-USE de NVIDIA: un bloque de mejora de voz con proyecciones propias y 120 scans selectivos de Mamba-1, cada uno con 256 canales y 16 estados (4.096 decaimientos por paso). En esta versión cada scan se reexpresa como una cabeza Mamba-2 con 128 cabezas x 8 filas x 4 estados, el mismo tamaño total de estado, pero con un único decaimiento escalar por cabeza (128 por paso en lugar de 4.096). Las proyecciones del bloque circundante se mantienen, por lo que no es un checkpoint intercambiable con un módulo Mamba-2 estándar.

El proceso de obtención de pesos fue: conversión desde los pesos Mamba-1 de NVIDIA y posterior destilación contra el modelo original. La versión 1 (2026-12-12) se destiló solo con audio de ruido aditivo; la versión 2 (2026-12-13) repitió la destilación añadiendo audio reverberante: clips de entrenamiento de VoiceBank+DEMAND, el 75 % convolucionados con una respuesta al impulso de sala (RIR), mitad RIR reales (AIR y REVERB-2014, 104 RIR) y mitad simuladas (OpenSLR-26, 3.000 RIR). Las salas de validación quedaron excluidas del entrenamiento. La selección de checkpoint se hizo sobre un conjunto de validación reverberante construido solo con datos del split de entrenamiento (290 clips de VoiceBank+DEMAND retirados del entrenamiento, convolucionados con 189 RIR de otras salas), puntuando por acuerdo con el modelo de NVIDIA; no se usó ningún conjunto de test para seleccionar el checkpoint.

## Capacidades

- Mejora de voz (speech enhancement) audio-a-audio: elimina ruido aditivo y reduce reverberación de sala.
- Procesamiento por fragmentos de audio, con ejemplos de rendimiento medidos sobre trozos de 5 s.
- Ejecución en ONNX Runtime >= 1.25 mediante la operación `LinearAttention`, compatible con kernels de Mamba-2 SSD.
- Ejecución tanto en GPU CUDA como en CPU.
- No es un modelo de texto: no genera lenguaje, no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible (el modelo opera sobre señal de audio, no sobre texto).

## Casos de uso

- Limpieza de grabaciones de voz en pipelines de transcripción: el modelo actúa como etapa previa a un ASR y reduce ruido y reverberación; su tamaño de 9,6 M y su formato ONNX permiten integrarlo en un servicio de inferencia ligero sin GPU dedicada.
- Preprocesado en tiempo casi real de audio de videollamadas o VoIP: con 28,1 s por fragmento de 5 s en CPU (Ryzen 9 3900X) y 2,29 s en CUDA (RTX 4070), es viable para procesado por lotes o semirreal en servidores sin acelerador.
- Sistemas de captura de voz en entornos domésticos u oficinas con reverberación: la versión 2 se entrenó específicamente con RIR reales y simuladas para reducir la reverberación, lo que la hace adecuada para micrófonos lejanos.
- Evaluación comparativa de arquitecturas SSM en producción: permite medir el impacto de pasar de Mamba-1 a Mamba-2 en un modelo de mejora de voz real, con puntos de referencia de PESQ, SI-SDR y DNSMOS ya publicados.
- Despliegue en dispositivos o entornos con memoria limitada: el grafo ONNX consume 4,2 GB de memoria GPU frente a 7,2 GB del original en una RTX 4070, lo que facilita su ejecución junto a otros modelos en la misma GPU.
- Investigación en destilación de modelos SSM: el repositorio documenta el procedimiento de conversión, destilación con audio reverberante y selección de checkpoint, y sirve como referencia reproducible para trabajos similares.

## Benchmarks y rendimiento

Calidad en VoiceBank+DEMAND test (824 clips), versión 2 frente al original de NVIDIA:

| Metrica | NVIDIA RE-USE (`reuse_la.onnx`) | Este modelo (`reuse_mamba2.onnx`) |
|---|---|---|
| PESQ-WB | 3,109 | 3,110 |
| SI-SDR | 19,29 dB | 19,23 dB |
| DNSMOS OVRL | 3,296 | 3,298 |

Diferencia de DNSMOS OVRL frente al original de NVIDIA por conjunto de test (media pareada por clip ± 1,96 errores estándar):

| Conjunto de test | Clips | Version 1 (2026-12-12) | Version 2 (2026-12-13) |
|---|---:|---:|---:|
| DNS Challenge 2020, con reverb | 150 | −0,028 ± 0,012 | −0,010 ± 0,009 |
| DNS Challenge 2020, sin reverb | 150 | −0,001 ± 0,005 | −0,001 ± 0,004 |
| URGENT 2024 validación (1 de cada 5 clips) | 200 | −0,014 ± 0,006 | −0,008 ± 0,007 |
| VoiceBank+DEMAND test | 824 | +0,003 ± 0,002 | +0,002 ± 0,002 |

Otras diferencias de la versión 2 frente al original: PESQ en URGENT 2024 −0,015 ± 0,010; PESQ en DNS 2020 sin reverb −0,018 ± 0,007; PESQ en VoiceBank+DEMAND +0,001 ± 0,005; SI-SDR en VoiceBank+DEMAND −0,062 ± 0,007 dB.

Rendimiento medido:

| Plataforma | NVIDIA RE-USE | Este modelo |
|---|---|---|
| CUDA, por fragmento de 5 s (RTX 4070) | 2,37 s, 7,2 GB de memoria GPU | 2,29 s, 4,2 GB de memoria GPU |
| CPU, por fragmento de 5 s (Ryzen 9 3900X) | 35,2 s | 28,1 s |

## Requisitos de hardware

- Memoria GPU: 4,2 GB medidos en una RTX 4070 para fragmentos de 5 s con el grafo ONNX; el original requiere 7,2 GB en la misma configuración.
- GPU recomendadas: RTX 4070 o superior para ejecución CUDA; no se han publicado mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en una RTX 4070 (4,2 GB) y, por huella de memoria, en tarjetas consumer con 6 GB o más; no hay datos publicados para modelos concretos inferiores.
- CPU: ejecutable en CPU con ONNX Runtime (28,1 s por fragmento de 5 s en un Ryzen 9 3900X), apto para procesado por lotes pero no para tiempo real en ese hardware.
- Opciones de despliegue: ONNX Runtime >= 1.25, que debe soportar la operación `com.microsoft::LinearAttention`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,29 s por fragmento de 5 s en CUDA (RTX 4070) y 28,1 s en CPU (Ryzen 9 3900X). El kernel genérico `LinearAttention` de ONNX Runtime en CUDA supone el 38 % del tiempo de GPU en este modelo (62 % en el original), lo que limita la mejora de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | PESQ-WB (VBD test) | SI-SDR (VBD test) | DNSMOS OVRL (VBD test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| NVIDIA NemotronLabs RE-USE (`trishtan/re-use-onnx`) | 9,6 M | ONNX | 3,109 | 19,29 dB | 3,296 | openmdw-1.1 | Hugging Face (trishtan/re-use-onnx) |
| Este modelo (`trishtan/re-use-mamba2-onnx`) | 9,6 M | ONNX | 3,110 | 19,23 dB | 3,298 | openmdw-1.1 | Hugging Face (trishtan/re-use-mamba2-onnx) |
| `nvidia/NVIDIA-NemotronLabs-RE-USE` | 9,6 M | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Modelo no oficial: NVIDIA no lo ha creado, no lo respalda y no le da soporte. Los pesos no son los originales de NVIDIA, sino derivados por conversión y destilación.
- Persiste una brecha pequeña frente al original en conjuntos reverberantes: alrededor de −0,01 DNSMOS OVRl en DNS 2020 con reverb y en URGENT 2024, con intervalos de confianza del 95 % que excluyen el cero.
- Costes adicionales de calidad: PESQ −0,015 en URGENT 2024, PESQ −0,018 en DNS 2020 sin reverb y SI-SDR −0,06 dB en VoiceBank+DEMAND.
- No es un checkpoint intercambiable con un módulo Mamba-2 estándar: el bloque circundante mantiene las proyecciones propias de RE-USE.
- Requiere ONNX Runtime >= 1.25 con soporte de `com.microsoft::LinearAttention`; versiones anteriores o runtimes alternativos no están documentados.
- La mejora de velocidad en CUDA es modesta (3 %) porque el kernel genérico `LinearAttention` domina el tiempo de ejecución; no se debe esperar el rendimiento de un kernel Mamba-2 optimizado.
- Licencia openmdw-1.1: antes de un uso comercial es necesario revisar el archivo LICENSE del repositorio para confirmar las condiciones aplicables, incluida la atribución a NVIDIA como origen de los pesos.
- No se han documentado sesgos, cobertura lingüística ni comportamiento fuera de los dominios de audio evaluados (VoiceBank+DEMAND, DNS Challenge 2020, URGENT 2024).
- Riesgo de artefactos de audio en condiciones de ruido o reverberación distintas a las de entrenamiento; el modelo no informa de métricas de distorsión perceptual más allá de PESQ, SI-SDR y DNSMOS.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/trishtan/re-use-mamba2-onnx
- Versión 1 (tag `v1-vbd-only`): https://huggingface.co/trishtan/re-use-mamba2-onnx/tree/v1-vbd-only
- Port fiel del modelo original a ONNX: https://huggingface.co/trishtan/re-use-onnx
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Paper referenciado (arXiv 2603.02641): https://arxiv.org/abs/2603.02641
- Paper referenciado (arXiv 2606.25621): https://arxiv.org/abs/2606.25621
