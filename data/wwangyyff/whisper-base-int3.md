# wwangyyff/whisper-base-int3

## Resumen

Whisper Base INT3 es una cuantización post-entrenamiento de terceros del modelo de reconocimiento automático del habla (ASR) OpenAI Whisper Base, desarrollada por el usuario wwangyyff dentro del proyecto Extreme Quantize Anything. El modelo reduce los pesos lineales del encoder y el decoder a 3 bits (INT3) con agrupación de 16 o 64 pesos por grupo, manteniendo convoluciones y codificaciones posicionales en INT8, y sesgos y normalizaciones en punto flotante.

La relevancia de esta ficha radica en el tamaño resultante: el checkpoint original ocupa 145,263 MB y las variantes cuantizadas 35,174 MB (G16) y 30,624 MB (G64), es decir, reducciones de aproximadamente 4,1x y 4,7x respectivamente. La degradación en WER es moderada: en LibriSpeech test-clean se pasa de 4,992 % a 5,576 % (G16) y 5,646 % (G64); en test-other, de 11,847 % a 12,335 % y 13,265 %.

El modelo se distribuye en formato NPZ con un cargador propio basado en el paquete oficial de OpenAI Whisper, no es compatible con `from_pretrained` de Transformers y no se ha validado aceleración real en inferencia de baja precisión: el cargador de referencia expande los pesos a punto flotante. Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base original), cuantizado en INT3 para mapas lineales |
| Parametros totales | No disponible de forma explícita; el modelo base Whisper Base tiene 74 M de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | INT3 (grupos de 16 o 64 pesos) en lineales del encoder/decoder, atención cruzada y vocabulario; INT8 en convoluciones y pesos posicionales; punto flotante en sesgos y normalizaciones |
| Idiomas soportados | No disponibles en la información proporcionada (el modelo base es multilingüe; los resultados reportados son solo en inglés) |
| Licencia | MIT |
| Formato de pesos | NPZ (archivo propietario cargado con el script incluido); no compatible con GGUF ni safetensors; no compatible con `from_pretrained` de Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer encoder-decoder de Whisper Base (OpenAI, referencia arXiv:2212.04356), con encoder convolucional seguido de bloques de atención y decoder autorregresivo con atención cruzada sobre el encoder. La innovación de esta versión es la metodología de cuantización post-entrenamiento de Extreme Quantize Anything (referencia arXiv:2505.11695): calibración sobre 512 enunciados no etiquetados de LibriSpeech dev-clean usando prefijos generados por el modelo profesor, empaquetado de los mapas lineales del encoder, decoder, atención cruzada y vocabulario atado a INT3 con 16 o 64 pesos por grupo, corrección de errores residuales, retención de la media del vocabulario y ajuste del último LayerNorm del decoder frente a diferencias de logits candidatas.

No hubo RLHF ni DPO: se trata de una cuantización post-entrenamiento sobre el checkpoint original `base.pt` de OpenAI. El repo incluye `source.json` con la identidad del checkpoint fuente y `SHA256SUMS` para verificar los archivos empaquetados. El cargador de referencia expande los pesos a flotante, por lo que no tiene por sí mismo ventajas de velocidad, solo de almacenamiento; no se ha validado aceleración de inferencia en baja precisión.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés, según los resultados reportados.
- Decodificación greedy sin timestamps con el cargador incluido.
- Entrada de audio a 16 kHz en formato WAV o FLAC.
- Capacidad multilingüe heredada del modelo base OpenAI Whisper Base, aunque no se ha verificado en otros idiomas.
- Integración con el paquete oficial de Python `openai-whisper` y acceso programático mediante `packasr.load_pack`.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio multimodal adicionales.

## Casos de uso

- Transcripción de voz en dispositivos con almacenamiento y memoria limitados: con 30-35 MB de pesos, el modelo cabe en sistemas embebidos o contenedores muy reducidos donde el checkpoint original de 145 MB es inviable, a cambio de 0,6-1,4 puntos porcentuales de WER en LibriSpeech.
- Servidores de transcripción a gran escala con almacenamiento restringido: alojar la versión G64 reduce el tamaño del despliegue y permite servir múltiples instancias por GPU o nodo sin la huella de disco y memoria del original.
- Integración en pipelines de ASR en Python existentes: el cargador usa el paquete `openai-whisper` como base, por lo que puede sustituir al modelo original en flujos ya construidos sobre Whisper, siempre que se use el script incluido y audio a 16 kHz.
- Prototipos y demos offline: el pequeño tamaño permite empaquetar el modelo dentro de aplicaciones de demostración sin depender de la descarga del checkpoint original.
- Investigación en cuantización extrema: sirve como referencia reproducible para experimentos de comparación entre INT3 con grupos G16 y G64 y como base para evaluar métodos de recuperación de precisión post-cuantización.
- Transcripción de conjuntos de evaluación LibriSpeech o audio limpio en inglés: los resultados reportados cubren test-clean y test-other completos (2.620 y 2.939 enunciados), por lo que es adecuado para reproducir esas métricas.
- Despliegue en CPU sin CUDA: el cargador incluido permite ejecutar en CPU con `--device cpu`.

## Benchmarks y rendimiento

| Modelo | MB | test-clean WER (%) | test-other WER (%) |
|---|---:|---:|---:|
| Original (referencia) | 145,263 | 4,992 | 11,847 |
| whisper-base-int3-g16.npz | 35,174 | 5,576 | 12,335 |
| whisper-base-int3-g64.npz | 30,624 | 5,646 | 13,265 |

Resultados sobre los conjuntos completos LibriSpeech test-clean (2.620 enunciados) y test-other (2.939 enunciados), decodificación greedy en inglés sin timestamps y transcripciones normalizadas antes de puntuar. No se reportan benchmarks en otros idiomas ni con audio ruidoso o grabaciones largas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El peso en disco es de 35 MB (G16) o 31 MB (G64); al expandirse a punto flotante en el cargador de referencia la huella en memoria será la del modelo Whisper Base en precisión estándar (ligeramente por encima de 74 M de parámetros), no la del archivo INT3.
- GPU: no se recomiendan modelos concretos en la información disponible; el cargador permite `--device cpu` y CUDA es opcional.
- GPU consumer: el tamaño reducido de los pesos sugiere compatibilidad con GPU de consumo, aunque no se aportan cifras de VRAM ni pruebas específicas.
- Despliegue: scripts propios (`transcribe_one.py`, `packasr.load_pack`) sobre Python 3.12 y el paquete `openai-whisper`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se ha validado aceleración de inferencia en baja precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Tamaño en disco | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| openai/whisper-base (original) | ~74 M | 145,263 MB | MIT | `.pt` + paquete Whisper | WER test-clean 4,992 %, test-other 11,847 % |
| wwangyyff/whisper-base-int3 G16 | ~74 M (cuantizado a INT3) | 35,174 MB | MIT | NPZ | WER 5,576 % / 12,335 % |
| wwangyyff/whisper-base-int3 G64 | ~74 M (cuantizado a INT3) | 30,624 MB | MIT | NPZ | WER 5,646 % / 13,265 % |

No se dispone de comparación con otras alternativas cuantizadas de Whisper (GGUF, CTranslate2, etc.) en la información proporcionada.

## Limitaciones y advertencias

- El modelo no se puede pasar directamente a `from_pretrained` de Transformers; requiere el cargador NPZ incluido en el repo.
- El cargador de referencia expande los pesos a punto flotante, por lo que el ahorro es solo de almacenamiento; no está validada la aceleración en inferencia INT3.
- Los resultados solo se reportan para inglés (LibriSpeech). El rendimiento en otros idiomas, en audio ruidoso en vivo y en grabaciones largas no se ha establecido.
- La cuantización INT3 degrada el WER respecto al original: +0,58 puntos en test-clean y +0,49 en test-other para G16; +0,65 y +1,42 para G64.
- No hay datos de sesgos, riesgos de alucinación ni restricciones de licencia más allá de la licencia MIT del proyecto OpenAI Whisper; el uso comercial está permitido bajo MIT.
- Modelo de terceros con 0 descargas y 0 likes en el momento de la ficha; el mantenimiento y las actualizaciones no están garantizados.
- Los archivos de audio de entrada deben estar a 16 kHz en WAV o FLAC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwangyyff/whisper-base-int3
- Modelo base: https://huggingface.co/openai/whisper-base
- Repositorio Extreme Quantize Anything: https://github.com/WWangyyff/Extreme-Quantize-Anything
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
- Paper Whisper: https://arxiv.org/abs/2212.04356
- Paper Qronos / Extreme Quantize Anything: https://arxiv.org/abs/2505.11695
- Dataset LibriSpeech: https://www.openslr.org/12/
- Archivos `source.json`, `SHA256SUMS`, `LICENSE`, `LICENSE-CODE` y `requirements.txt` en el repositorio del modelo en Hugging Face.
