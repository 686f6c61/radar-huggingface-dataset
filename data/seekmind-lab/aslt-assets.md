# seekmind-lab/aslt-assets

## Resumen

`seekmind-lab/aslt-assets` no es un modelo de lenguaje, sino un repositorio de activos de tiempo de ejecución (runtime assets) compartidos por el toolkit ASLT (Advanced Sequential Learning Toolkit) de Seekmind Lab. Contiene tokenizadores multilingües en formato BPE y de carácter, un frontend ONNX de verificación de hablante (CAM++), un modelo ONNX de calidad de voz no intrusiva (DNSMOS P.835) y pesos de calibración perceptiva (LPIPS y DISTS) empleados en pipelines de audio y habla.

El repositorio está pensado para que ASLT resuelva estos ficheros automáticamente mediante `aslt.resolve_asset()` y los cachee localmente con `huggingface_hub`, respetando las variables de entorno `ASLT_ASSET_DIR` y `HF_HUB_OFFLINE`. Los checkpoints de modelos preentrenados de mayor tamaño se alojan en repositorios dedicados (por ejemplo, `seekmind-lab/BiSAT`), mientras que los checkpoints de terceros (CosyVoice 3 HiFT, Whisper, Paraformer, WavLM) se descargan desde sus repositorios oficiales.

Es relevante porque actúa como capa de dependencias ligeras y versionadas para un stack de ASR, TTS y evaluación perceptual, con atribución explícita de cada componente a su fuente upstream y su licencia. El tamaño total del repositorio es de 0,0 GB (los ficheros individuales más grandes rondan los 27 MB), y no incluye pesos de un transformer generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de activos: tokenizadores BPE/carácter, modelos ONNX y pesos de calibración perceptiva) |
| Parámetros totales | No disponible (no es un modelo único; los componentes son tokenizadores y modelos auxiliares ligeros) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantización | No disponible (los componentes ONNX se distribuyen en precisión nativa; no se documentan variantes cuantizadas) |
| Idiomas soportados | Multilingüe (tokenizadores BPE multilingües balanceados); CAM++ cubre chino e inglés; resto de componentes independientes del idioma |
| Licencia | Apache-2.0 (con componentes de terceros bajo CC-BY-4.0, BSD-2-Clause y MIT) |
| Formato de pesos | ONNX, PyTorch `.pth`/`.pt` y JSON (tokenizadores) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio de extremo a extremo, sino que agrupa artefactos de distinta naturaleza. Los tokenizadores incluyen variantes BPE de 4k, 16k y 32k (esta última *cased balanced*, con fichero `vocab_sweep.json`), un tokenizador BPE autorregresivo de 2k para TTS y un tokenizador de carácter, todos ellos con corpus de entrenamiento documentados en los ficheros `training_corpus.json` que acompañan a cada tokenizador.

Los componentes de inferencia son modelos auxiliares: CAM++ (`campplus_cn_en_common.onnx`, 192 dimensiones de embedding para verificación de hablante en chino e inglés, procedente de Alibaba DAMO Academy 3D-Speaker), DNSMOS P.835 (`sig_bak_ovr.onnx`, calidad de voz no intrusiva, de Microsoft DNS-Challenge) y pesos lineales de calibración perceptiva LPIPS (AlexNet, SqueezeNet y VGG16) y DISTS. No se documentan detalles de entrenamiento (número de tokens, composición del corpus, RLHF/DPO) más allá de los corpus de tokenización incluidos.

## Capacidades

- Tokenización multilingüe de texto con vocabularios BPE de 4k, 16k y 32k, además de un tokenizador de carácter.
- Tokenización específica para TTS autorregresivo (BPE de 2k).
- Verificación de hablante (speaker verification) mediante embeddings de 192 dimensiones en chino e inglés con CAM++.
- Estimación de calidad de voz no intrusiva (DNSMOS P.835: señal, fondo y overall).
- Cálculo de métricas perceptivas LPIPS y DISTS para evaluación de audio o imágenes generadas.
- Resolución y caché automática de activos vía `aslt.resolve_asset()`, con soporte de modo offline (`HF_HUB_OFFLINE`) y directorio configurable (`ASLT_ASSET_DIR`).
- No incluye generación de texto, razonamiento, código, tool calling, agentes ni visión.

## Casos de uso

- Pipeline de ASR con tokenizador multilingüe: usar los tokenizadores BPE de 16k o 32k para preprocesar texto de referencia y calcular métricas como WER/CER en sistemas de reconocimiento de voz.
- Sistema de TTS autorregresivo: emplear el tokenizador `bisat_tts_ar_bpe_2k` para codificar texto de entrada en modelos de síntesis de voz del stack BiSAT.
- Verificación de hablante en aplicaciones de autenticación: integrar `campplus_cn_en_common.onnx` para obtener embeddings de 192 dimensiones y comparar locutores en chino e inglés.
- Control de calidad de audio en producción: usar DNSMOS P.835 para filtrar grabaciones con ruido de fondo o señal degradada antes de enviarlas a un motor de ASR.
- Evaluación perceptual de audio generado: aplicar LPIPS y DISTS como métricas de calibración en la comparación de muestras sintéticas frente a referencias.
- Despliegue offline en entornos aislados: cachear los activos con `HF_HUB_OFFLINE` y `ASLT_ASSET_DIR` para pipelines que no pueden acceder a Hugging Face en tiempo de ejecución.
- Reproducibilidad de experimentos: fijar versiones de tokenizadores y pesos auxiliares mediante los SHA-256 documentados en el inventario de ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los componentes más pesados son CAM++ (aproximadamente 27 MB en ONNX) y DNSMOS (aproximadamente 1,1 MB), por lo que caben en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 en adelante) acelera la inferencia.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: ONNX Runtime para los modelos `.onnx`; PyTorch para los pesos `.pth`/`.pt`; los tokenizadores se cargan con librerías compatibles con el formato `tokenizer.json` (Hugging Face `tokenizers`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | seekmind-lab/aslt-assets | seekmind-lab/BiSAT | Repositorios de assets de terceros (p. ej. 3D-Speaker, DNS-Challenge) |
|---|---|---|---|
| Tipo | Repositorio de activos runtime | Checkpoint de modelo preentrenado | Repositorios de modelos auxiliares |
| Contenido | Tokenizadores, CAM++, DNSMOS, LPIPS, DISTS | Pesos del modelo BiSAT | Componentes individuales |
| Licencia | Apache-2.0 (con componentes CC-BY-4.0, BSD-2-Clause, MIT) | No disponible | Apache-2.0 / CC-BY-4.0 según componente |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | Hugging Face | Hugging Face y repositorios oficiales |
| Uso previsto | Resolución automática dentro de ASLT | Entrenamiento e inferencia de BiSAT | Uso directo de cada componente |

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, razonamiento, código ni visión.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en la misma marca temporal (2026-12-04), lo que sugiere un artefacto recién publicado y sin validación comunitaria.
- Los componentes de terceros tienen licencias distintas de Apache-2.0: DNSMOS está bajo CC-BY-4.0, LPIPS bajo BSD-2-Clause y DISTS bajo MIT; es necesario respetar la atribución en uso comercial.
- CAM++ está entrenado para chino e inglés; su rendimiento en otros idiomas no está documentado.
- Los tokenizadores no incluyen información sobre cobertura lingüística detallada más allá de la etiqueta "multilingual balanced".
- Dependencia del ecosistema ASLT: los nombres de activos y rutas relativas están acoplados a la API `aslt.resolve_asset()`.
- No se documentan procesos de evaluación, sesgos ni métricas de robustez para ninguno de los componentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/seekmind-lab/aslt-assets
- Toolkit ASLT: https://github.com/seekmind-lab/aslt
- Checkpoint BiSAT: https://huggingface.co/seekmind-lab/BiSAT
- 3D-Speaker (Alibaba DAMO Academy): https://github.com/modelscope/3D-Speaker
- Microsoft DNS-Challenge: https://github.com/microsoft/DNS-Challenge
- PerceptualSimilarity (LPIPS): https://github.com/richzhang/PerceptualSimilarity
- DISTS: https://github.com/dingkeyan93/DISTS
