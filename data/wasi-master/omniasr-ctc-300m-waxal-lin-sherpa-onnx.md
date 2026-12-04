# wasi-master/omniasr-ctc-300m-waxal-lin-sherpa-onnx

## Resumen

omniasr-ctc-300m-waxal-lin-sherpa-onnx es una exportación del modelo de reconocimiento automático del habla (ASR) waxal-benchmarking/omniasr-ctc-300m-waxal-lin, publicada por el usuario wasi-master. El modelo original lo desarrolla el equipo waxal-benchmarking y se describe en el paper arXiv:2606.02375. Se trata de un sistema ASR de tipo CTC (Connectionist Temporal Classification) de aproximadamente 300 millones de parámetros, pensado para transcripción de voz a texto en un contexto multilingüe de bajos recursos.

La relevancia de esta versión concreta radica en su formato: no es el checkpoint original de PyTorch, sino una exportación a ONNX cuantizada a int8 siguiendo el esquema de exportación de sherpa-onnx para Omnilingual ASR (forma de onda en bruto como entrada, logits CTC como salida). Esto permite ejecutar el modelo de forma local y eficiente en CPU mediante la librería sherpa-onnx, sin necesidad de GPU, lo que lo hace adecuado para aplicaciones de teclado o dictado offline.

El modelo forma parte del ecosistema Omnilingual ASR y está orientado a la transcripción de lenguas con pocos recursos, en particular el lin (probablemente una variedad lingüística africana, dado el nombre del modelo base). El repositorio ocupa 0,4 GB, lo que es coherente con un modelo de 300M de parámetros cuantizado a int8. La licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC (Omnilingual ASR, exportado a ONNX) |
| Parametros totales | ~300M (según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible (modelo orientado a lin según el nombre) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de tipo CTC construido sobre la familia Omnilingual ASR, según indica la model card al describir el proceso de exportación ("the way sherpa-onnx exports Omnilingual ASR"). La arquitectura concreta del backbone (transformer, conformer u otra) no se detalla en la información proporcionada. El modelo procesa la forma de onda de audio en bruto como entrada y produce logits CTC como salida, lo que permite decodificación sin necesidad de un modelo de lenguaje externo en el pipeline básico.

El entrenamiento fue realizado íntegramente por waxal-benchmarking, según se indica en la model card, y se documenta en el paper arXiv:2606.02375. No se dispone en la información proporcionada de detalles sobre el número de tokens de audio, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF/DPO (poco habitual en ASR). La versión publicada por wasi-master no reentrena el modelo: solo lo exporta a ONNX y lo cuantiza a int8 para su uso con sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla (ASR) de voz a texto mediante decodificación CTC.
- Entrada de audio en forma de onda en bruto (raw waveform), sin necesidad de extracción manual de características.
- Ejecución local y offline mediante sherpa-onnx, orientada a dispositivos sin GPU.
- Cuantización int8 que reduce el tamaño y acelera la inferencia en CPU.
- Orientación a lenguas de bajos recursos (el nombre del modelo sugiere la lengua lin).
- No se documentan en la información disponible capacidades de traducción, diarización, detección de idioma, tool calling ni agentes.

## Casos de uso

- Dictado por voz en teclados móviles offline: el modelo está pensado explícitamente para "WM Keyboard's Offline Omnilingual", por lo que se integraría en un teclado que transcribe voz a texto sin conexión, usando sherpa-onnx en el dispositivo.
- Transcripción local en escritorio: ejecutar el modelo ONNX con sherpa-onnx en un portátil para transcribir reuniones o notas de voz sin enviar audio a la nube, gracias a su reducido tamaño (0,4 GB) y cuantización int8.
- Aplicaciones de accesibilidad: subtitulado en tiempo real de conversaciones presenciales en dispositivos de bajo consumo, al poder correr en CPU.
- Investigación en lenguas de bajos recursos: servir como punto de partida o referencia para evaluar ASR en lin y comparar con otros sistemas del ecosistema Omnilingual.
- Prototipado rápido de pipelines ASR: al estar en formato ONNX y sherpa-onnx, permite integrar transcripción en aplicaciones Python/C++ sin dependencias pesadas de PyTorch.
- Despliegue en dispositivos embebidos o de borde: la cuantización int8 y el formato ONNX facilitan su ejecución en hardware limitado donde no cabe un modelo de mayor tamaño.
- Evaluación comparativa de cuantización: útil para medir la pérdida de precisión de int8 frente al checkpoint original en tareas de transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de ejecución en CPU; en GPU, el modelo int8 de ~300M de parámetros ocuparía del orden de 0,3-0,4 GB de memoria, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en CPU mediante sherpa-onnx.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 GB en int8), aunque la librería objetivo es sherpa-onnx en CPU.
- Opciones de despliegue: sherpa-onnx (formato nativo del repositorio); al ser ONNX, podría ejecutarse con ONNX Runtime, aunque no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a ASR CTC).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| omniasr-ctc-300m-waxal-lin-sherpa-onnx | ~300M | no disponible | ONNX int8 | CC-BY-4.0 | Exportación para sherpa-onnx, orientada a CPU |
| waxal-benchmarking/omniasr-ctc-300m-waxal-lin | ~300M | no disponible | PyTorch (presumiblemente) | no disponible | Modelo base original del que deriva esta versión |
| Whisper (variantes small/base) | 74M-244M | 30 s de audio | PyTorch, ONNX, GGML | MIT | ASR multilingüe ampliamente usado; no comparable directamente en idioma objetivo |

No se dispone de información sobre otros modelos ASR específicos para lin que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card original del modelo base indica explícitamente que describe "what the model is and is not meant for"; conviene consultarla antes de usarlo en producción.
- No se documentan los idiomas soportados ni el rendimiento por idioma; el nombre sugiere lin, pero no hay confirmación oficial en la información disponible.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas CTC, especialmente en audio ruidoso o con acentos no representados en el entrenamiento.
- Posible pérdida de precisión por la cuantización int8 respecto al checkpoint original; no se han publicado métricas que la cuantifiquen.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero deben revisarse los términos del modelo base y del paper para posibles restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validación externa.
- No se documentan sesgos conocidos; al ser un modelo para lenguas de bajos recursos, la cobertura y calidad pueden ser desiguales.
- Formato ONNX específico de sherpa-onnx: no es directamente cargable en frameworks de PyTorch sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-lin-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-lin
- Paper: https://arxiv.org/abs/2606.02375
