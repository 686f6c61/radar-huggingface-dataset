# Zkshazly/hunafa-quran-ctc

## Resumen

Hunafa Quran CTC es una copia en dispositivo (on-device) del modelo NVIDIA FastConformer híbrido en árabe, exportada a ONNX y cuantizada a int8 para su uso con sherpa-onnx. Lo publica el usuario Zkshazly dentro del proyecto de la aplicación Hunafa, que lo emplea para comprobar la memorización de versos del Corán por parte de un estudiante directamente en el teléfono, sin conexión.

El modelo deriva de `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0`, pero solo conserva la cabeza CTC: la cabeza Transducer (RNN-T) no se incluye. Los pesos no se reentrenaron ni se ajustaron, únicamente se exportaron a ONNX con NeMo y se cuantizaron los pesos MatMul a int8 mediante la cuantización dinámica de ONNX Runtime. Por su tamaño reducido (un fichero de aproximadamente 134 MB) y su licencia permisiva CC-BY-4.0, resulta relevante como opción de reconocimiento de voz árabe offline en Android, iOS o dispositivos embebidos.

Es importante señalar que el modelo no está especializado en el Corán: es una cuantización del modelo base de NVIDIA que el autor reutiliza en el contexto de la aplicación. El repositorio no incluye datos sobre entrenamiento adicional ni evaluación específica de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido, solo cabeza CTC (Transducer omitido) |
| Parametros totales | No disponible (modelo base grande de NVIDIA; tamaño del fichero ONNX: 133.815.042 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (cuantización dinámica de ONNX Runtime sobre pesos MatMul) |
| Idiomas soportados | Árabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`quran-ctc.int8.onnx`) y fichero de tokens (`quran-ctc-tokens.txt`, 1024 tokens, con el token blank al final) |

## Arquitectura y entrenamiento

Se trata de una variante del modelo `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0` de NVIDIA, basado en la arquitectura FastConformer híbrida, que originalmente dispone de cabezas CTC y Transducer (RNN-T). En esta copia se ha eliminado la cabeza RNN-T y se ha mantenido únicamente la cabeza CTC, exportada a ONNX con NeMo junto con los metadatos que espera sherpa-onnx. Posteriormente, los pesos de las operaciones MatMul se cuantizaron a int8 con la cuantización dinámica de ONNX Runtime.

No se ha realizado reentrenamiento ni ajuste fino sobre los pesos. El texto de la model card no detalla datos de entrenamiento (número de tokens, composición del dataset, idiomas adicionales ni fases de RLHF o DPO), por lo que esa información no está disponible en el repositorio. La entrada esperada es audio mono a 16 kHz.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe a partir de audio mono de 16 kHz.
- Decodificación mediante cabeza CTC, apta para transcripción offline y en dispositivo.
- Integración nativa con sherpa-onnx a través de `OfflineRecognizer.from_nemo_ctc`.
- Cuantización int8 que reduce la huella de memoria y permite ejecución en entornos con recursos limitados (móviles, embebidos).
- Uso en el contexto de comprobación de memorización de versos coránicos dentro de la aplicación Hunafa.
- No se documentan capacidades de tool calling, agentes, traducción, visión ni audio más allá de ASR.
- No se documenta soporte multilingüe: el modelo declara únicamente árabe.

## Casos de uso

- Comprobación de memorización del Corán en móvil: la aplicación Hunafa graba al estudiante y ejecuta `quran-ctc.int8.onnx` en el propio dispositivo para obtener una transcripción y compararla con el texto esperado. Es adecuado porque el modelo pesa unos 134 MB y funciona offline sin enviar audio a servidores.
- Transcripción de audio coránico en dispositivos sin conectividad: al estar cuantizado a int8 y empaquetado para sherpa-onnx, puede ejecutarse en dispositivos móviles y embebidos en entornos con red intermitente.
- Aplicaciones de educación religiosa: integración punteada de lectura de versos en apps de aprendizaje para señalar errores o discrepancias respecto al texto memorizado.
- Prototipado de ASR árabe en entornos Python: llamada directa mediante `sherpa_onnx.OfflineRecognizer.from_nemo_ctc` para evaluar el reconocimiento en árabe sin infraestructura GPU.
- Reducción de tamaño de modelos ASR árabes: uso como referencia de cómo cuantizar a int8 el modelo base de NVIDIA para desplegarlo en producción con menor consumo de memoria.
- Pipelines de audio offline en servidores de bajo coste: transcripción de grabaciones de lectura en árabe donde no se requiera salida en tiempo real ni head RNN-T.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de WER, CER ni comparaciones frente al modelo base `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0`.

## Requisitos de hardware

- El fichero cuantizado int8 ocupa aproximadamente 133.815.042 bytes (unos 128 MB), por lo que la huella de memoria en inferencia es reducida frente al modelo base grande sin cuantizar.
- Cabe en GPU de consumo y, en particular, en CPU y dispositivos móviles mediante sherpa-onnx; no se especifican modelos de GPU recomendados en el repositorio.
- No se dispone de datos de VRAM mínima, latencia ni throughput para este repositorio.
- Opciones de despliegue: sherpa-onnx (librería declarada), mediante ONNX Runtime; el modelo está exportado para funcionar con `OfflineRecognizer.from_nemo_ctc` y requiere el fichero `quran-ctc-tokens.txt`.
- El número de hilos se configura en la llamada (`num_threads=4` en el ejemplo de la model card), lo que permite ajustar el uso de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hunafa Quran CTC (este modelo) | No disponible (ONNX int8 ~128 MB) | No disponible | No disponible | CC-BY-4.0 | Hugging Face |
| nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0 | No disponible en la informacion | No disponible | No disponible | CC-BY-4.0 | Hugging Face |
| Otras cuantizaciones ONNX de ASR árabe | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

Como referencia directa, la única alternativa comparable documentada es el modelo base de NVIDIA del que deriva; este conserva tanto la cabeza CTC como la Transducer (RNN-T) y no está cuantizado. No se dispone de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; al derivar del modelo base de NVIDIA, hereda cualquier sesgo de su entrenamiento y de los datos utilizados por el fabricante.
- Alucinación: como todo sistema de ASR con CTC, puede producir transcripciones erróneas o hipótesis incorrectas, especialmente con audio ruidoso o pronunciación no nativa.
- Dominio: el nombre del repositorio sugiere uso coránico, pero el modelo no fue ajustado al dominio; la precisión sobre recitación coránica concreta no está verificada en el repositorio.
- Idioma y contexto: solo se declara árabe; no hay datos sobre longitud máxima de audio ni rendimiento con vocabulario fuera del dominio.
- Licencia: CC-BY-4.0 permite uso comercial y modificación con atribución; es obligatorio atribuir a NVIDIA el modelo base y conservar la licencia.
- Producción: no se han publicado métricas de calidad; debe evaluarse con un conjunto propio antes de desplegar y no usar la salida del modelo como única fuente para decisiones críticas.
- Repositorio con 0 descargas y 0 me gusta en la fecha consultada, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zkshazly/hunafa-quran-ctc
- Modelo base: https://huggingface.co/nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
