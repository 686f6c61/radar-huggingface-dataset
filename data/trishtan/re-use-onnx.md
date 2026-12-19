# trishtan/re-use-onnx

## Resumen

RE-USE ONNX es una exportación no oficial a formato ONNX del modelo NVIDIA NemotronLabs RE-USE, un sistema de mejora de voz (speech enhancement) de 9,6 millones de parámetros basado en la arquitectura SEMamba (state-space models / Mamba). Lo publica el usuario trishtan en Hugging Face y su propósito es permitir la ejecución del modelo bajo ONNX Runtime sin necesidad de las extensiones `mamba_ssm` de PyTorch, manteniendo los pesos originales de NVIDIA sin modificar.

El modelo resuelve la restauración de audio degradado: elimina ruido, reverberación, clipping, limitaciones de ancho de banda y artefactos de códecs. La exportación incluye dos variantes: `reuse.onnx` (la versión inicial, con el scan Mamba implementado mediante duplicación recursiva en operadores estándar) y `reuse_la.onnx` (la versión por defecto actual, que usa el operador fusionado `com.microsoft::LinearAttention` de ONNX Runtime 1.25 o superior, logrando un rendimiento aproximadamente 36 veces mayor en CUDA y 7 veces mayor en CPU con la misma salida numérica).

Es relevante porque demuestra que un modelo basado en Mamba puede ejecutarse de forma eficiente en ONNX Runtime mediante operadores fusionados, lo que facilita su despliegue en entornos de producción sin dependencias de kernels CUDA personalizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SEMamba (state-space model basado en Mamba-1), con scans selectivos por canal |
| Parámetros totales | 9,6 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa fragmentos fijos de 5 s a 16 kHz) |
| Tipos de cuantización | no disponible (exportación en FP32) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | OpenMDW-1.1 (con avisos de terceros incluidos en LICENSE) |
| Formato de pesos | ONNX (opset 17 + `com.microsoft` opset 1 y 7) |

## Arquitectura y entrenamiento

El modelo original de NVIDIA es un SEMamba de 9,6 M de parámetros: una red de mejora de voz que opera sobre espectrogramas STFT y utiliza 120 scans selectivos Mamba por fragmento de 5 segundos. La exportación a ONNX sustituye los kernels fusionados de `mamba_ssm` por operadores estándar de ONNX (en `reuse.onnx`, mediante duplicación recursiva) o por el operador fusionado `com.microsoft::LinearAttention` (en `reuse_la.onnx`), cuya regla de actualización con compuerta `S_t = exp(g_t) ⊙ S_{t-1} + k_t v_tᵀ` y `o_t = q_tᵀ S_t` coincide exactamente con el scan selectivo de Mamba-1 con una cabeza por canal, sin aproximaciones ni cambios en los pesos.

Los datos de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada; la model card remite a la ficha original de NVIDIA para esos detalles. La innovación técnica destacable de esta exportación es el uso de `com.microsoft::LinearAttention` para reducir el grafo de 50.500 nodos a 7.891 y pasar de 47 MiB a 38 MiB, manteniendo una diferencia máxima de PESQ de 0,0007 por clip frente a la implementación en PyTorch.

## Capacidades

- Mejora de voz (speech enhancement) en audio de entrada: restauración frente a ruido, reverberación, clipping, limitaciones de ancho de banda y artefactos de códecs.
- Procesamiento de audio de cualquier duración mediante chunking con solapamiento del 50 % y overlap-add.
- Entrada y salida de audio a 16 kHz en fragmentos fijos de 5 segundos.
- Ejecución en ONNX Runtime con proveedores CPU y CUDA.
- Corrección de frames silenciosos (silent-frame fix) incluida en el driver de referencia.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agentes; es un modelo exclusivamente audio-a-audio.
- Capacidades multilingües: no aplica (procesamiento de señal de audio independiente del idioma).

## Casos de uso

- Limpieza de grabaciones de voz para transcripción automática (ASR): el modelo restaura audio ruidoso o reverberante antes de pasarlo a un sistema de reconocimiento, mejorando la precisión en entornos con ruido de fondo o salas con eco.
- Preprocesado en pipelines de atención al cliente: llamadas telefónicas o grabaciones de soporte con ancho de banda limitado (8 kHz) o artefactos de códec se mejoran antes de almacenarse o analizarse, usando el driver con chunking para audio de cualquier duración.
- Restauración de archivos de audio históricos: grabaciones antiguas con clipping, ruido de cinta o limitaciones de frecuencia pueden procesarse por lotes con `reuse_la.onnx` en CPU (RTF 7,0 por fragmento de 5 s) sin necesidad de GPU.
- Despliegue en dispositivos o entornos sin CUDA: al ejecutarse en ONNX Runtime, el modelo puede integrarse en aplicaciones de escritorio, servidores sin GPU o contenedores ligeros usando el proveedor CPU, con un tamaño de grafo de 38 MiB.
- Mejora de voz en tiempo casi real en GPU: con `reuse_la.onnx` en CUDA el RTF es 0,47 por fragmento de 5 s (2,37 s de proceso), lo que permite procesar audio en modo cuasi-streaming con solapamiento del 50 %.
- Integración en herramientas de edición o comunicación (VoIP, podcasting): como paso de postprocesado que limpia pistas de voz antes de la mezcla final, usando el driver de numpy incluido que solo requiere `numpy` y `onnxruntime`.

## Benchmarks y rendimiento

La model card proporciona datos de validación frente a la implementación en PyTorch y frente a la exportación anterior, medidos sobre 20 clips de test de VoiceBank+DEMAND:

| Métrica | PyTorch (referencia) | `reuse.onnx` | `reuse_la.onnx` |
|---|---|---|---|
| PESQ medio (20 clips) | 2,7334 | no disponible | 2,7334 |
| Diferencia máxima de PESQ por clip | — | no disponible | 0,0007 |
| Diferencia máxima de waveform | — | no disponible | 1,1e-4 |
| RTF CUDA (por 5 s) | — | 17 (85,7 s) | 0,47 (2,37 s) |
| RTF CPU (por 5 s) | — | 51 (255 s) | 7,0 (35,2 s) |
| Memoria GPU (CUDA) | — | 11,2 GB | 7,2 GB |
| Nodos del grafo | — | 50.500 | 7.891 |
| Tamaño del archivo | — | 47 MiB | 38 MiB |

Frente a `reuse.onnx` en un fragmento de 5 s: diferencia máxima absoluta de magnitud 7,3e-4 (valores hasta 3,7) y diferencia media absoluta de fase 2,8e-4 rad. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,2 GB en CUDA con `reuse_la.onnx` (fragmento de 5 s); 11,2 GB con `reuse.onnx`.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para `reuse_la.onnx` en CUDA; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, `reuse_la.onnx` requiere 7,2 GB, por lo que es compatible con tarjetas de 8 GB o más; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (proveedores CPU y CUDA), versión mínima 1.25 para `reuse_la.onnx` (1.32 recomendada) y cualquier versión reciente para `reuse.onnx`. Incluye `reuse_driver.py`, un driver de numpy con STFT, iSTFT y overlap-add que solo requiere `numpy` y `onnxruntime`.
- Latencia y throughput: RTF 0,47 en CUDA (2,37 s por fragmento de 5 s) y RTF 7,0 en CPU (35,2 s por fragmento de 5 s) con `reuse_la.onnx`; con solapamiento del 50 %, cada segundo de audio cuesta aproximadamente 0,4 fragmentos (una grabación de 10 minutos equivale a unos 240 fragmentos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / procesamiento | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trishtan/re-use-onnx (`reuse_la.onnx`) | 9,6 M | fragmentos de 5 s a 16 kHz | PESQ 2,7334; RTF 0,47 CUDA / 7,0 CPU | OpenMDW-1.1 | Hugging Face, ONNX |
| nvidia/NVIDIA-NemotronLabs-RE-USE | 9,6 M | fragmentos de 5 s a 16 kHz | PESQ 2,7334 (referencia) | OpenMDW-1.1 | Hugging Face, PyTorch |
| trishtan/re-use-mamba2-onnx | no disponible (versión Mamba-2 convertida) | fragmentos de 5 s a 16 kHz | mismo PESQ; 3 % más rápido en CUDA, 20 % en CPU, 4,2 GB GPU | no disponible | Hugging Face, ONNX |

No se dispone de datos de otros modelos comparables de mejora de voz en la información proporcionada.

## Limitaciones y advertencias

- Exportación no oficial: NVIDIA no ha realizado ni respalda esta exportación; para el modelo en sí debe consultarse la ficha original.
- `reuse_la.onnx` requiere ONNX Runtime 1.25 o superior; en versiones 1.24 o anteriores falla al crear la sesión con el error `com.microsoft:LinearAttention(-1) is not a registered function/op`. El helper `reuse_driver.pick_model()` selecciona automáticamente el archivo adecuado.
- Procesa fragmentos fijos de 5 s a 16 kHz; el audio de otra duración o frecuencia de muestreo debe adaptarse mediante chunking y remuestreo en el driver.
- El rendimiento en CPU es lento (RTF 7,0): una grabación de 10 minutos requiere aproximadamente 240 fragmentos, lo que supone un coste computacional elevado en CPU.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada (el modelo opera sobre señal de audio, no genera texto).
- Restricciones de licencia: OpenMDW-1.1 con avisos de terceros; deben revisarse los términos del archivo LICENSE antes de uso comercial.
- La model card original de NVIDIA es la referencia para limitaciones del modelo base (ruido, reverberación, clipping, ancho de banda y artefactos de códec), no detalladas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/trishtan/re-use-onnx
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Versión Mamba-2 en ONNX: https://huggingface.co/trishtan/re-use-mamba2-onnx
- Papers referenciados en los tags: arxiv:2603.02641 y arxiv:2606.25621 (no se dispone de URL directa en la información proporcionada)
