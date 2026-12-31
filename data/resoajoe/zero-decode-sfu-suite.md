# resoajoe/zero-decode-sfu-suite

## Resumen

`resoajoe/zero-decode-sfu-suite` es un conjunto de cinco cabezales de inferencia en ONNX (54.253 parametros, 216,2 KB) publicado por el usuario resoajoe bajo licencia MIT. Su proposito es actuar como cortafuegos forense sobre video comprimido: analiza directamente los coeficientes DCT 8x8 cuantizados de los bloques de fotogramas I (`[Y, Cb, Cr]`) sin decodificar a pixeles RGB, lo que permite inspeccionar el flujo dentro de un SFU o relay sin coste de decodificacion.

El autor lo presenta como "Cloudflare WAF for compressed video" y reporta 6.230 fotogramas por segundo en una sola CPU con ONNX (0,161 ms/fotograma), frente a 0,717 ms para decodificar JPEG a RGB. Cubre cinco tareas: deteccion de generacion sintetica, deteccion de reescalado falso, deteccion de macrobloques de codec, deteccion de recompresion en relay y deteccion de fallos de privacidad por desenfoque.

Es relevante porque propone una via de inspeccion de bajo coste para deteccion de deepfakes y control de calidad en pipelines de video en tiempo real, aunque el repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB, por lo que no hay evidencia publica de despliegue ni de pesos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera exportada a ONNX (5 cabezales); arquitectura interna no disponible |
| Parametros totales | 54.253 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre bloques DCT 8x8 de fotogramas I, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible; el modelo opera sobre coeficientes DCT 8x8 cuantizados del bitstream |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | ONNX (tamano 216,2 KB; diferencia maxima PyTorch-ONNX reportada de 7,63e-06) |

## Arquitectura y entrenamiento

Se trata de un suite de cinco cabezales que consumen coeficientes DCT 8x8 cuantizados de bloques de fotograma I en los planos Y, Cb y Cr, sin decodificacion a RGB. El artefacto distribuido es un unico fichero ONNX de 216,2 KB con 54.253 parametros; no se detalla la topologia interna (capas, atencion, convoluciones) ni el numero de capas. El autor indica que la exportacion mantiene una discrepancia maxima de 7,63e-06 respecto al modelo en PyTorch.

Los datos de entrenamiento no se describen en detalle. La model card indica que el cabezal `synthetic_gen` se entreno con `SD-Turbo` y `LCM-Dreamshaper-v7` y se evaluo en modo zero-shot sobre `SDXL-Turbo` y caras de CelebA no vistas. No hay informacion sobre volumen de datos, numero de pasos, composicion del dataset, ni sobre uso de RLHF, DPO o ajuste por preferencias. Tampoco se documenta ninguna innovacion tecnica adicional aparte del propio enfoque de inspeccion directa sobre el bitstream (zero-decode).

Los resultados declarados de la evaluacion held-out de cinco cabezales son los siguientes:

| Cabezal | ROC-AUC | AP | EER | AUC escalar DCT barato | Margen vs escalar |
|---|---:|---:|---:|---:|---:|
| `synthetic_gen` | 0,9765 | 0,9769 | 7,09% | 0,5249 | +0,4516 |
| `fake_upscale` | 0,8367 | 0,7377 | 24,84% | 0,6017 | +0,2350 |
| `codec_macroblock` | 0,9938 | 0,9630 | 0,63% | 0,6068 | +0,3870 |
| `recompressed_relay` | 0,9614 | 0,8902 | 10,02% | 0,5874 | +0,3740 |
| `blur_privacy_fault` | 0,9705 | 0,9058 | 7,82% | 0,5994 | +0,3711 |
| Media macro de 5 cabezales | 0,9478 | 0,8947 | no disponible | 0,5840 | +0,3637 |

## Capacidades

- Inspeccion forense de video comprimido sin decodificacion a pixeles RGB, trabajando sobre coeficientes DCT 8x8 cuantizados de fotogramas I.
- Deteccion de generacion sintetica (`synthetic_gen`) con ROC-AUC de 0,9765 en evaluacion zero-shot sobre modelos de difusion no vistos.
- Deteccion de reescalado artificial de imagen (`fake_upscale`) con ROC-AUC de 0,8367.
- Deteccion de artefactos de macrobloque de codec (`codec_macroblock`) con ROC-AUC de 0,9938 y EER del 0,63%.
- Deteccion de recompresion en cadena de relay (`recompressed_relay`) con ROC-AUC de 0,9614.
- Deteccion de fallos de privacidad por desenfoque (`blur_privacy_fault`) con ROC-AUC de 0,9705.
- Inferencia en CPU mononucleo a 6.230 fotogramas por segundo (0,161 ms/fotograma) con ONNX Runtime.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues.

## Casos de uso

- Inspeccion en tiempo real en un SFU o relay de video: el modelo procesa los coeficientes DCT de los fotogramas I conforme llegan al servidor, a 6.230 fotogramas por segundo en una sola CPU, sin anadir una etapa de decodificacion completa al pipeline. Es adecuado porque el coste de 0,161 ms por fotograma es inferior al de decodificar JPEG a RGB (0,717 ms).
- Moderacion de contenido generado por IA en plataformas de video: el cabezal `synthetic_gen` puede marcar fotogramas I sospechosos de sintesis por difusion (ROC-AUC 0,9765 en zero-shot) antes de que el contenido se almacene o se reenvie a otros usuarios.
- Control de calidad de transcodificacion: el cabezal `codec_macroblock` detecta artefactos de macrobloque con EER del 0,63%, lo que permite alertar de configuraciones de bitrate o perfil de codec defectuosas en pipelines de transcodificacion masiva.
- Deteccion de recompresion no autorizada en cadenas de relay: el cabezal `recompressed_relay` (ROC-AUC 0,9614) identifica flujos que han pasado por una recodificacion intermedia, util para auditar redistribuidores de senal o detectar manipulacion de origen.
- Verificacion de privacidad en difusion de video: el cabezal `blur_privacy_fault` (ROC-AUC 0,9705) comprueba si las zonas supuestamente desenfocadas mantienen la proteccion o si el desenfoque se ha perdido tras el procesado.
- Analisis forense de archivos almacenados: al operar sobre el bitstream, el suite puede ejecutarse sobre grandes volumenes de video archivado sin la penalizacion de decodificar todos los fotogramas a resolucion completa, filtrando primero los fotogramas I candidatos.
- Deteccion de upscaling fraudulento en contenido subido por usuarios: el cabezal `fake_upscale` (ROC-AUC 0,8367) sirve como primera senal para revisar material que declara una resolucion que no corresponde a su origen real.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion held-out de los cinco cabezales, ya recogidos en la seccion de arquitectura y entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) porque el modelo no es un modelo de lenguaje.

| Metrica de sistema | Valor reportado |
|---|---|
| Throughput en CPU mononucleo | 6.230 fotogramas/s |
| Latencia por fotograma (ONNX CPU) | 0,161 ms |
| Referencia de decodificacion JPEG a RGB | 0,717 ms/fotograma (4,47x mas lento) |
| Diferencia maxima PyTorch-ONNX | 7,63e-06 |
| Tamano del artefacto ONNX | 216,2 KB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 54.253 parametros y 216,2 KB de pesos, el modelo cabe en memoria de CPU sin necesidad de GPU.
- GPU recomendadas: no se especifican; el autor reporta el rendimiento en CPU mononucleo, por lo que no hay datos de aceleracion en A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU de consumo: si, por tamano del artefacto (216,2 KB), aunque no hay mediciones publicadas en ese escenario.
- Opciones de despliegue: ONNX Runtime en CPU (unico runtime documentado). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: 0,161 ms por fotograma y 6.230 fotogramas/s en CPU mononucleo con ONNX; no hay datos de latencia en GPU ni de consumo energetico.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de deteccion forense sobre coeficientes DCT en formato ONNX. La model card solo compara el suite con un clasificador escalar barato sobre DCT (`Cheap DCT Scalar AUC`), que obtiene una media macro de ROC-AUC de 0,5840 frente a 0,9478 del suite, una diferencia de +0,3637.

| Modelo | Parametros | Contexto | ROC-AUC medio (5 cabezales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resoajoe/zero-decode-sfu-suite` | 54.253 | no disponible | 0,9478 | MIT | Hugging Face (repo de 0,0 GB, 0 descargas) |
| Clasificador escalar DCT de referencia | no disponible | no disponible | 0,5840 | no disponible | Referencia interna de la model card |
| Alternativas de deteccion de deepfake en video | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El cabezal `synthetic_gen` se entreno con `SD-Turbo` y `LCM-Dreamshaper-v7` y se evaluo zero-shot sobre `SDXL-Turbo`; el propio autor advierte de que los face-swaps de pixeles reales basados en Poisson, sin sintesis por difusion, requieren una verificacion de liveness fisica con Challenge-Response (enlaza a `resoajoe/verifyme-pq-live`).
- El modelo opera sobre fotogramas I con coeficientes DCT 8x8 cuantizados; los fotogramas P y B con prediccion inter deben inspeccionarse en fotogramas I periodicos (el autor sugiere una cadencia de keyframe de 1 Hz en un SFU).
- El cabezal `fake_upscale` es el mas debil: ROC-AUC de 0,8367 y EER del 24,84%, insuficiente para decision automatica sin revision humana.
- No hay informacion sobre sesgos, idiomas ni dominio de aplicacion fuera de video comprimido; el modelo no procesa texto.
- Riesgo de alucinacion no aplicable en el sentido de modelos generativos, pero si hay riesgo de falsos positivos y falsos negativos en los cinco clasificadores, que deben calibrarse con datos propios antes de uso en produccion.
- Restricciones de licencia: MIT permite uso comercial con atribucion y sin garantia; no obstante, el repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB, por lo que no hay evidencia publica de que los pesos esten efectivamente disponibles ni de que los resultados reportados sean reproducibles por terceros.
- La model card no documenta versionado de pesos, ficha de datos de entrenamiento ni evaluacion independiente; debe tratarse como material experimental.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/zero-decode-sfu-suite
- Space relacionado citado en la model card: https://huggingface.co/spaces/resoajoe/verifyme-pq-live
- Paper, blog, repositorio de codigo o demo adicionales: no disponibles en la informacion proporcionada.
