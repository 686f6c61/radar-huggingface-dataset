# subthx/haas-ja-v1.5-onnx

## Resumen

Haas JA v1.5 ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla `third-intelligence/Haas-ja-v1.5`, realizada por el usuario subthx para su uso en el proyecto SubThx. El modelo base es un FastConformer de 600 millones de parámetros con decodificación TDT (Token-and-Duration Transducer) y atención KDA, entrenado específicamente para japonés. Esta versión ONNX añade grafos con batch dinámico en precisión FP16 (para CUDA y DirectML) e INT8 (para CPU), lo que facilita el despliegue en producción sin depender de PyTorch ni de NeMo.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue, no de un modelo nuevo: no hay entrenamiento adicional, solo conversión de formato. El repositorio ocupa 1,9 GB e incluye el tokenizador SentencePiece, el banco de filtros mel de 128 bins de NeMo y un manifiesto con checksums SHA-256 para verificar descargas. La licencia Apache-2.0 del modelo base se mantiene.

Al ser una exportación ONNX con decodificador TDT, el modelo está pensado para transcripción de voz en tiempo real o por lotes en entornos donde se prefiera ONNX Runtime frente a frameworks más pesados, con soporte tanto de aceleración GPU como de inferencia en CPU cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) y atención KDA |
| Parametros totales | 600M (según la model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (encoder + decoder_joint) e INT8 dinámico (`int8dyn_mm`) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos FP16 e INT8), tokenizador SentencePiece, filtros mel `.npy` |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de 600 millones de parámetros con decodificador TDT, una variante de transducer que predice conjuntamente tokens y duraciones, lo que permite emisiones no monótonas y reduce el coste de decodificación frente a transducers clásicos. La atención KDA (kernelized/dynamic attention, según la nomenclatura del autor) es la innovación arquitectónica destacada en la model card del modelo base. El entrenamiento y los pesos originales pertenecen a Third Intelligence bajo licencia Apache-2.0.

Esta versión concreta no incluye entrenamiento nuevo: es una exportación a ONNX con batch dinámico convertida a partir de los grafos FP32/INT8 de `basyauma-tech/Haas-ja-v1.5-onnx`. Se ofrecen dos variantes: FP16 para CUDA y DirectML, e INT8 dinámico para CPU. El repositorio incluye además el tokenizador SentencePiece (`tokenizer.model`), el banco de filtros mel de 128 bins de NeMo (`nemo128_fbanks.npy`) y un `manifest.json` con tamaños y checksums SHA-256. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino o RLHF.

## Capacidades

- Reconocimiento automático del habla en japonés (pipeline `automatic-speech-recognition`).
- Decodificación TDT con predicción conjunta de tokens y duraciones.
- Inferencia con batch dinámico, adecuada para servir múltiples audios en paralelo.
- Ejecución en GPU (CUDA, DirectML) mediante grafos FP16.
- Ejecución en CPU mediante grafos INT8 dinámicos.
- Integración con ONNX Runtime sin dependencia de PyTorch ni de NeMo en tiempo de inferencia.
- Verificación de integridad de descargas mediante SHA-256 en `manifest.json`.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento.

## Casos de uso

- Transcripción de audio en tiempo real en aplicaciones de escritorio: los grafos FP16 con batch dinámico permiten alimentar el encoder con fragmentos de audio sucesivos en CUDA o DirectML, integrándose en el proyecto SubThx para subtitulado o dictado.
- Subtitulado automático de vídeo en japonés: el modelo TDT emite tokens con duraciones, lo que facilita la alineación temporal de subtítulos sin un paso separado de forced alignment.
- Servicio de transcripción por lotes en CPU: la variante INT8 dinámica permite desplegar el modelo en servidores sin GPU para procesar colas de audios en japonés con un coste de memoria reducido.
- Integración en pipelines ONNX Runtime: al no requerir PyTorch, el modelo se puede incrustar en aplicaciones C++, C# o Python con ONNX Runtime, útil en entornos con restricciones de dependencias.
- Transcripción de llamadas o reuniones en japonés: el batch dinámico permite procesar varias pistas de audio simultáneamente en un mismo proceso de inferencia.
- Verificación de integridad en despliegues: el `manifest.json` con SHA-256 permite validar los pesos descargados en pipelines de CI/CD antes de servir el modelo.
- Prototipado de ASR japonés en entornos DirectML (Windows): la variante FP16 está pensada para DirectML, lo que habilita inferencia acelerada en GPUs de consumo en Windows sin CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 600M de parámetros, la variante FP16 requiere del orden de 1,2 GB para pesos más memoria de activaciones, y la INT8 alrededor de 600 MB para pesos, aunque estos valores son estimaciones y no datos publicados.
- GPU recomendadas: no disponibles; la model card indica compatibilidad con CUDA y DirectML para los grafos FP16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM para FP16, y en CPU para la variante INT8; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (CUDA, DirectML, CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| subthx/haas-ja-v1.5-onnx | 600M | No disponible | Japonés | Apache-2.0 | ONNX (FP16, INT8) | Hugging Face |
| third-intelligence/Haas-ja-v1.5 | 600M | No disponible | Japonés | Apache-2.0 | Pesos originales (no especificado) | Hugging Face |
| basyauma-tech/Haas-ja-v1.5-onnx | 600M | No disponible | Japonés | Apache-2.0 | ONNX (FP32, INT8) | Hugging Face |

Los tres modelos comparten arquitectura y pesos base; las diferencias están en el formato de exportación y en las precisiones disponibles. No se dispone de datos de rendimiento comparativo entre ellos ni frente a otros modelos ASR japoneses.

## Limitaciones y advertencias

- Solo soporta japonés; no está entrenado ni validado para otros idiomas.
- No se han publicado benchmarks ni métricas de error (WER/CER) en la información disponible, por lo que el rendimiento real es desconocido.
- Al ser una exportación ONNX de un modelo base, cualquier sesgo o limitación del modelo original se hereda sin cambios.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto plausible en segmentos de silencio o ruido; no se documentan mecanismos de mitigación.
- La licencia Apache-2.0 permite uso comercial, pero los derechos de los pesos y del entrenamiento pertenecen a Third Intelligence; conviene conservar los avisos de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan requisitos mínimos de ONNX Runtime ni versiones compatibles; la integración puede requerir pruebas adicionales.
- El modelo no incluye detección de actividad de voz ni puntuación; esas funciones deben aportarse externamente si se necesitan.

## Enlaces

- Hugging Face: https://huggingface.co/subthx/haas-ja-v1.5-onnx
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Exportación ONNX de referencia: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-onnx
- Proyecto SubThx: https://github.com/Kellenok/SubThx
