# overpolish/unipase-onnx

## Resumen

UniPASE in ONNX es la conversión a ONNX Runtime del modelo UniPASE (Xiaobin Rong et al., IEEE TASLP), un sistema de mejora de voz (speech enhancement) orientado a restauración de audio degradado. El modelo original lo desarrolla Xiaobin Rong y colaboradores; esta versión ONNX la publica el usuario overpolish para su uso en el producto Screenwide (funcionalidad "Restore voice"). No se han reentrenado pesos: se parte del checkpoint de `Xiaobin-Rong/unipase` en la revisión `f0b4d4c4411fe08fc2dddbf2d9f33260c27ac4a0`.

La conversión separa el pipeline en dos grafos ONNX complementarios: un grafo de restauración (encoder DeWavLM-Omni, adaptador y vocoder) que opera a 16 kHz, y un grafo de ensanchamiento de banda (PostNet) que eleva la señal restaurada a 48 kHz. Ambos son opset 17, aceptan longitud variable y están pensados para ejecutarse en distintos proveedores de ejecución (el de restauración en GPU vía WebGPU o DirectML; el de ensanchamiento en CPU, por el mal rendimiento de sus LSTM en GPU).

Es relevante porque ofrece un pipeline de restauración de voz listo para producción en formato ONNX, con licencia Apache 2.0, sin dependencia de PyTorch en inferencia y con trucos de ingeniería (pesos en float16 con cast a float32, STFT como convoluciones con bases DFT fijas) que evitan caídas al CPU a mitad de grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DeWavLM-Omni + adaptador + vocoder (restore); PostNet con LSTM (widen) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de longitud arbitraria (`samples % 320 == 80` en restore) |
| Tipos de cuantizacion | Pesos >= 4096 valores almacenados en float16 con cast a float32 en restore; widen en float32; sin cuantizacion int8 publicada |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) con ficheros `.data` externos |

## Arquitectura y entrenamiento

El pipeline consta de dos grafos. El grafo `unipase-restore.onnx` integra el encoder DeWavLM-Omni, un adaptador y el vocoder `Vocoder_DWO-L1.pt`; recibe `speech` float32 `[1, samples]` a 16 kHz y devuelve `restored` float32 `[1, samples]` a 16 kHz. El grafo `unipase-widen.onnx` implementa el PostNet, que recibe la señal restaurada a 16 kHz y produce `widened` a 48 kHz en saltos STFT completos de 768 muestras (puede quedar hasta 767 muestras por debajo del triple de la entrada).

No se ha reentrenado nada: los pesos son los del modelo original. La innovación está en la exportación: las STFT e ISTFT se escriben como convoluciones con bases DFT fijas para que ninguna operación caiga al CPU a mitad de grafo; en el grafo de restauración, las convoluciones transpuestas de la ISTFT se reescriben como producto matricial más overlap-add, y cada producto con entrada tridimensional la aplana primero (DirectML ejecuta muy lentamente la convolución transpuesta larga y rechaza los productos del encoder más allá de 1024 frames). Se conserva el enmascaramiento de pérdida de paquetes de WavLM: paquetes de 320 muestras completamente a cero se enmascaran como perdidos. Los grafos se generan desde el repositorio de UniPASE en el commit `857b60a` con el parche `scripts/tfgrid_cws_res.patch` y PyTorch 2.15. La combinación restore+widen reproduce la salida del modelo PyTorch con 51 a 60 dB de SNR en voz de test.

## Capacidades

- Restauración de voz degradada a 16 kHz (eliminación de ruido y artefactos propios de la señal de entrada).
- Ensanchamiento de banda de 16 kHz a 48 kHz mediante el PostNet.
- Procesamiento de audio de longitud arbitraria (los grafos aceptan cualquier número de muestras, con la restricción de alineación indicada).
- Manejo de pérdida de paquetes: enmascaramiento de paquetes de 320 muestras totalmente nulos.
- Ejecución en ONNX Runtime con proveedores GPU (WebGPU, DirectML) y CPU.
- No soporta tool calling, agentes, texto, visión ni capacidades multilingües: es un modelo puramente de audio-a-audio.

## Casos de uso

- Restauración de grabaciones de voz en productos de comunicación: integrar `unipase-restore.onnx` en el pipeline de audio de una aplicación de llamadas o notas de voz para limpiar señal ruidosa antes de la codificación, aprovechando su ejecución en GPU vía WebGPU o DirectML.
- Mejora de audio en el navegador: el grafo de restauración puede ejecutarse con WebGPU en cliente y el de ensanchamiento en CPU, lo que permite ofrecer restauración de voz sin backend dedicado.
- Postproducción de pódcasts y entrevistas: aplicar restore seguido de widen para recuperar inteligibilidad y ancho de banda en grabaciones telefónicas o de baja calidad (16 kHz a 48 kHz).
- Preprocesado para ASR: limpiar audio ruidoso antes de alimentar un sistema de reconocimiento de voz, reduciendo la tasa de error en entornos adversos.
- Restauración de archivos históricos de audio: procesar material digitalizado con ruido de fondo y banda limitada, elevándolo a 48 kHz para su conservación o difusión.
- Telefonía y VoIP: recuperar señal en llamadas con pérdida de paquetes, apoyándose en el enmascaramiento de paquetes nulos heredado de WavLM.
- Integración en pipelines de producción con ONNX Runtime: desplegar ambos grafos en servidores con GPU para procesamiento por lotes de audio, sin dependencia de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la fidelidad de la conversión: los grafos restore y widen juntos igualan la salida del modelo PyTorch con 51 a 60 dB de SNR en voz de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,1 GB y el grafo de restauración almacena los pesos grandes en float16 (descarga a mitad de tamano) aunque computa en float32.
- GPU recomendadas: no disponibles; el autor menciona WebGPU y DirectML como proveedores de ejecución para el grafo de restauración.
- Cabe en GPU de consumo: probablemente sí, dado el tamano del repositorio, pero no hay datos oficiales de VRAM.
- Opciones de despliegue: ONNX Runtime (WebGPU, DirectML, CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de restauración de voz en formato ONNX con datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de audio, no de texto: no admite prompts, tool calling ni razonamiento; cualquier uso fuera de speech enhancement no está soportado.
- Restricción de entrada en restore: `samples % 320 == 80`; hay que ajustar la longitud de la señal antes de inferir.
- El grafo widen puede devolver hasta 767 muestras menos que el triple de la entrada, por el redondeo a saltos STFT de 768 muestras.
- Los LSTM del PostNet rinden mal en proveedores GPU; el autor recomienda ejecutar widen en CPU.
- DirectML presenta limitaciones: rechaza los productos del encoder más allá de 1024 frames y ejecuta muy lentamente la convolución transpuesta larga (hasta provocar reinicio de GPU en Windows).
- Riesgo de artefactos o sobre-suavizado en señales muy degradadas; no hay evaluación publicada de sesgos ni de robustez fuera del conjunto de test del autor.
- Licencia Apache 2.0 para estos ficheros; el código de UniPASE es MIT y las licencias de los trabajos subyacentes están en la carpeta `licenses` del repositorio original. Verificar compatibilidad antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/overpolish/unipase-onnx
- Modelo base: https://huggingface.co/Xiaobin-Rong/unipase
- Repositorio de UniPASE: https://github.com/Xiaobin-Rong/unipase
- Paper: https://arxiv.org/abs/2604.14606
- Producto del autor de la conversión: https://getscreenwide.com
