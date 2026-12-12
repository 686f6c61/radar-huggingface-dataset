# onemira/community-1-diarization-onnx

## Resumen

Community-1 diarization ONNX es un paquete de artefactos ONNX y NumPy que implementa la etapa de diarización de hablantes (speaker diarization) del pipeline de OneMira, una aplicación de grabación y transcripción local. No se trata de un modelo de lenguaje ni de un modelo entrenado por el autor del repositorio: es un espejo ("mirror") que preserva byte a byte los pesos exportados a ONNX del modelo original Community-1 de pyannote, junto con los tensores de proyección auxiliares necesarios para ejecutarlo.

El repositorio lo mantiene onemira y su función es servir como dependencia fija y verificable del worker local `mira-diarize --backend community`, que corre sobre ONNX Runtime en macOS y Windows. La diarización permite separar y etiquetar automáticamente quién habla en cada momento de una grabación, una capacidad crítica en reuniones, entrevistas y llamadas.

La relevancia del artefacto es de tipo operativo y de reproducibilidad: fija un commit concreto de los exportadores originales, registra tamaños y hashes SHA-256 de cada fichero en `SOURCE.json` y adjunta la atribución y el texto de la licencia en `NOTICE.txt`. El modelo subyacente es propiedad de pyannote y se distribuye bajo CC BY 4.0; este repositorio solo empaqueta los binarios para su uso offline dentro del ecosistema OneMira.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de diarizacion de hablantes (segmentacion neuronal tipo ResNet + encoder de embeddings) exportado a ONNX. Arquitectura interna exacta: no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio, no texto) |
| Tipos de cuantizacion | no disponible (los artefactos son ONNX y tensores .npy sin cuantizar declarada) |
| Idiomas soportados | no disponible a nivel de modelo; la aplicacion OneMira declara separacion de hablantes en 99 idiomas |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`segmentation-community-1.onnx`, `embedding_encoder.onnx`) y NumPy (`.npy` para pesos y sesgos de la capa ResNet) |

## Arquitectura y entrenamiento

El paquete reproduce el pipeline de diarizacion de pyannote en dos etapas: un modelo de segmentacion (`segmentation-community-1.onnx`) que detecta regiones de voz y asigna etiquetas de hablante local, y un encoder de embeddings (`embedding_encoder.onnx`) que proyecta cada segmento a un espacio vectorial para agrupar y consolidar hablantes globales. Los ficheros `resnet_seg_1_weight.npy` y `resnet_seg_1_bias.npy` contienen los parametros de la capa ResNet de segmentacion en formato NumPy, probablemente para sustitucion o ajuste en el runtime.

No hay informacion sobre el entrenamiento del modelo original en los datos proporcionados: no se especifican numero de horas de audio, composicion del dataset, ni si hubo fine-tuning o ajuste especifico. La innovacion tecnica de este repositorio no esta en el modelo, sino en el empaquetado: exportacion a ONNX para inferencia multiplataforma sin dependencia de PyTorch, fijado por commit (`e2e09da94...` para segmentacion, `cde44c2db9...` para el encoder y tensores), y verificacion criptografica mediante SHA-256 de cada artefacto.

## Capacidades

- Diarizacion de hablantes: separacion y etiquetado automatico de multiples hablantes en una grabacion de audio.
- Segmentacion de voz: deteccion de regiones con actividad vocal frente a silencio o ruido.
- Generacion de embeddings de hablante: representaciones vectoriales para agrupar segmentos de la misma persona.
- Inferencia offline: ejecucion local sobre ONNX Runtime en macOS y Windows sin subida obligatoria a la nube.
- Integracion en pipeline de transcripcion: se combina con el motor de speech-to-text de OneMira para alinear texto y hablante.
- No soporta generacion de texto, razonamiento, codigo ni tool calling: no es un modelo de lenguaje.
- Capacidades multilingues: no dependen del modelo de diarizacion sino del motor de transcripcion asociado; OneMira declara 99 idiomas a nivel de producto.

## Casos de uso

- Actas de reunion con atribucion de hablante: el pipeline segmenta el audio y asigna cada intervencion a un hablante, lo que permite generar resumenes y actas donde cada conclusion queda vinculada a su autor.
- Entrevistas y periodismo: separacion entrevistador/entrevistado en grabaciones largas para facilitar la transcripcion y el corte posterior, ejecutandose en local para preservar la confidencialidad de las fuentes.
- Investigacion cualitativa: procesamiento por lotes de horas de entrevistas en un equipo de escritorio sin coste por minuto ni envio de audio a terceros, gracias al backend ONNX local.
- Grabadoras de voz dedicadas: el modelo se integra en el dispositivo OneMira C1 para etiquetar hablantes durante la grabacion, con almacenamiento local y sin chip Wi-Fi.
- Reuniones clinicas o legales: diarizacion offline en macOS/Windows para entornos con requisitos de privacidad que impiden usar APIs en la nube.
- Aplicaciones de terceros con ONNX Runtime: cualquier desarrollador puede reutilizar los artefactos para construir su propio pipeline de diarizacion, siempre que respete la licencia CC BY 4.0 y la atribucion a pyannote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio aparece como 0.0 GB en los metadatos, lo que sugiere que los pesos no estan incluidos en el snapshot o que el dato es erroneo; no se puede calcular la huella real).
- GPU recomendadas: no disponible. Al ser un pipeline de diarizacion basado en ResNet y encoder de embeddings, es habitual que quepa en GPUs de consumo, pero no hay datos concretos en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor.
- Opciones de despliegue: ONNX Runtime (macOS y Windows) es el runtime declarado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Contexto / audio | Disponibilidad |
|---|---|---|---|---|---|
| Community-1 diarization ONNX (este repo) | Diarizacion (segmentacion + embeddings) | CC BY 4.0 | ONNX + NumPy | no disponible | Hugging Face (mirror) |
| pyannote/speaker-diarization-community-1 | Diarizacion (original) | CC BY 4.0 | PyTorch | no disponible | Hugging Face |
| altunenes/speaker-diarization-community-1-onnx | Exportacion ONNX de segmentacion | no disponible | ONNX | no disponible | Hugging Face |
| welcomyou/pyannote-community-1-onnx-split | Exportacion ONNX dividida (encoder + tensores) | no disponible | ONNX + NumPy | no disponible | Hugging Face |

Las tres alternativas son, en realidad, las fuentes upstream de este repositorio: no son modelos competidores sino los artefactos originales que se empaquetan aqui. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo original: es un espejo de artefactos de terceros; cualquier fallo o sesgo proviene del modelo pyannote subyacente.
- Sin benchmarks ni metricas de error de diarizacion (DER) publicadas en la informacion disponible.
- El tamano del repositorio figura como 0.0 GB, lo que impide verificar que los pesos esten realmente alojados o calcular requisitos de disco y memoria.
- No hay informacion sobre sesgos por idioma, acento, genero o solapamiento de voces.
- Riesgo de confusion en conversaciones con hablantes que se interrumpen o con audio ruidoso: comportamiento no documentado.
- Licencia CC BY 4.0: permite uso comercial con atribucion obligatoria a pyannote y a los exportadores originales; es imprescindible conservar `NOTICE.txt`.
- La model card incluye contenido promocional del ecosistema OneMira (productos, enlaces de afiliado de Amazon, resenas) que no constituye documentacion tecnica del modelo.
- Dependencia de ONNX Runtime y de la version concreta de los artefactos fijados por commit; actualizar sin verificar los hashes de `SOURCE.json` rompe la garantia de reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onemira/community-1-diarization-onnx
- Modelo original pyannote: https://huggingface.co/pyannote/speaker-diarization-community-1
- Exportacion ONNX de segmentacion: https://huggingface.co/altunenes/speaker-diarization-community-1-onnx
- Exportacion ONNX dividida: https://huggingface.co/welcomyou/pyannote-community-1-onnx-split
- Producto OneMira C1: https://onemira.com/products/c1
- Comparativa de grabadoras: https://onemira.com/compare
- Dataset TCO de grabadoras: https://huggingface.co/datasets/onemira/ai-voice-recorder-without-subscription-2026
- Servidor MCP OKF Wiki: https://github.com/onemira-space/okf-wiki-mcp
- Validador OKF Markdown: https://www.npmjs.com/package/okf-markdown
