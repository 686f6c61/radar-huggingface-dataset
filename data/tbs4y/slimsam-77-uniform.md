# Tbs4y/SlimSAM-77-uniform

## Resumen

SlimSAM-77 uniform es una version destilada de Segment Anything (SAM) que reduce el modelo original a un tamaño manejable para inferencia en navegador. El desarrollo original corresponde a Chen, Fang, Ma y Wang, y esta ficha corresponde a un empaquetado ONNX del repositorio de Tbs4y sobre los pesos publicados por nielsr y la exportacion ONNX de Xenova. El modelo resuelve segmentacion de imagenes guiada por prompts (puntos positivos y negativos) y genera mascaras e IoU scores a partir de una imagen de entrada.

La relevancia de este empaquetado concreto reside en su tama\u00f1o: el encoder ocupa 7,3 MB comprimido y el decoder 3,9 MB, lo que permite ejecutar el pipeline completo en el navegador mediante ONNX Runtime Web. El modelo base `slimsam-77-uniform` emplea un backbone ViT de 77 millones de parametros y una ventana de entrada fija de 1024 x 1024.

Se trata de un artefacto derivado con licencia Apache 2.0, orientado a aplicaciones interactivas de segmentacion en cliente y a entornos con memoria muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision (ViT) para segmentacion por prompts, heredada de SAM (encoder de imagen, prompt encoder y mask decoder) |
| Parametros totales | 77 millones en el modelo base `slimsam-77-uniform` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (vision); entrada fija de 1024 x 1024 p\u00edxeles |
| Tipos de cuantizacion | int8 simetrico en bloques de 64 con escalas bfloat16, comprimido con Zstandard (formato `.lpq.zst`); pesos originales en float32 en los ONNX sin empaquetar |
| Idiomas soportados | no disponible (modelo de vision, sin interfaz textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (float32 en `original/`) y ONNX cuantizado empaquetado en `.lpq.zst` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de SAM en su variante destilada SlimSAM: un encoder de imagen basado en ViT que produce `image_embeddings` y `image_positional_embeddings`, seguido de un prompt encoder y un mask decoder que aceptan coordenadas de puntos (`input_points`) y etiquetas (`input_labels`) para devolver logits de mascara (`pred_masks`) y puntuaciones de confianza (`iou_scores`). La destilacion de SlimSAM reduce el tamaño del SAM original manteniendo la estructura de tres componentes.

El empaquetado de este repositorio introduce cambios exclusivamente en el grafo del encoder: plegado de la aritmetica de formas para la entrada fija 1024 x 1024 y procesamiento de las cuatro capas de atencion global en 4 de las 64 filas a la vez, lo que reduce el pico de memoria de aproximadamente 1,9 GB a 0,6 GB. El grafo del decoder no se modifica. Los pesos MatMul, Gemm y Conv se almacenan como enteros simetricos de 8 bits en bloques de 64 con escalas bfloat16 y se comprimen con Zstandard; en tiempo de ejecucion se reconstruyen a float32. Segun el autor, las salidas del encoder empaquetado difieren menos de 0,000001 respecto al original. No se detallan datos de entrenamiento, numero de tokens de imagen ni si hubo etapas de RLHF o DPO. La evaluacion proporcionada menciona que, en 18 puntos seleccionados sobre 9 fotos, el area segmentada coincide con IoU medio de 0,98 y peor caso de 0,90 respecto al modelo original.

## Capacidades

- Segmentacion de imagenes guiada por prompts: recibe puntos positivos (dentro) y negativos (fuera) y genera hasta tres candidatos de mascara con sus IoU scores.
- Generacion de mascaras a 256 x 256 como logits, escalables al espacio de la imagen original.
- Ejecucion en navegador mediante ONNX Runtime Web con los archivos empaquetados.
- Pipeline `mask-generation` compatible con la infraestructura de Hugging Face Transformers.
- Entrada fija de 1024 x 1024 con relleno en la parte superior izquierda y normalizacion ImageNet (media 0,485/0,456/0,406; desviacion 0,229/0,224/0,225).
- No es un modelo generativo de texto: no dispone de tool calling, razonamiento multi-step ni capacidades linguisticas.

## Casos de uso

- Segmentacion interactiva en aplicaciones web: el usuario hace clic sobre un objeto en una fotografia y el modelo devuelve la mascara, ejecutandose integramente en el navegador gracias a los 11,2 MB totales de los dos archivos empaquetados.
- Edicion de imagen en cliente: seleccion de recortes o fondos sin enviar la imagen a un servidor, util en herramientas de recorte o retoque que priorizan privacidad.
- Etiquetado asistido de datos para investigacion: generacion rapida de mascaras preliminares sobre lotes pequenos de imagenes para acelerar la creacion de datasets de segmentacion.
- Aplicaciones moviles y dispositivos de borde: el pico de memoria de unos 0,6 GB del encoder permite ejecutar el modelo en dispositivos con memoria limitada o sobre ONNX Runtime con aceleracion limitada.
- Prototipado de pipelines de vision: al exponer entradas y salidas ONNX convencionales (`pixel_values`, `input_points`, `input_labels`, `pred_masks`, `iou_scores`), facilita la integracion en pruebas automatizadas y comparativas de calidad de mascaras.
- Segmentacion de objetos en flujos de vision documental: seleccion de regiones de interes sobre capturas o escaneos normalizados a 1024 x 1024 para posteriores pasos de OCR o analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una comparativa interna frente al modelo original: en 18 puntos de prueba sobre 9 fotos, la superposicion de area fue de 0,98 de IoU medio y 0,90 en el peor caso, y las salidas del encoder difieren menos de 0,000001 respecto al original.

| Metrica | Valor | Contexto |
|---|---|---|
| IoU medio vs. original | 0,98 | 18 puntos en 9 fotos |
| IoU peor caso vs. original | 0,90 | 18 puntos en 9 fotos |
| Diferencia maxima encoder | < 0,000001 | Salidas numericas |
| Pico de memoria encoder | ~0,6 GB | Frente a ~1,9 GB del original |

## Requisitos de hardware

- VRAM estimada: muy baja en los archivos empaquetados, con un pico de memoria de aproximadamente 0,6 GB durante el encoder segun la model card; los ONNX en float32 sin empaquetar ocupan 23,3 MB (encoder) y 16,6 MB (decoder) en disco.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en navegadores mediante ONNX Runtime Web. Cualquier GPU moderna con al menos 1 GB de memoria libre es suficiente.
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual e incluso en dispositivos integrados.
- Opciones de despliegue: ONNX Runtime Web, ONNX Runtime (CPU/GPU), integracion via Transformers con el modelo base `nielsr/slimsam-77-uniform` y la exportacion `Xenova/slimsam-77-uniform`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SlimSAM-77 uniform (empaquetado Tbs4y) | 77 M | 1024 x 1024 fijo | Apache 2.0 | ONNX + `.lpq.zst` (int8) | Hugging Face, 0 descargas |
| nielsr/slimsam-77-uniform | 77 M | 1024 x 1024 | Apache 2.0 | Safetensors/PyTorch | Hugging Face |
| Xenova/slimsam-77-uniform | 77 M | 1024 x 1024 | Apache 2.0 | ONNX float32 | Hugging Face |
| SAM original (ViT-B, 91 M) | 91 M | 1024 x 1024 | Apache 2.0 | PyTorch | Repositorio original |

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto ni responde a prompts en lenguaje natural.
- Resolucion fija de 1024 x 1024 con relleno: no admite entradas de otra resolucion sin reescalado previo.
- La cuantizacion int8 a bloques y la compresion Zstandard implican reconstruccion a float32 antes de la ejecucion, con pequenas perdidas numericamente acotadas pero no identicas al modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original del modelo: no hay garantias de mantenimiento ni de soporte.
- Los sesgos heredados del modelo base SAM y de sus datos de entrenamiento no se documentan en esta ficha.
- Riesgo de segmentaciones erroneas en objetos pequenos o poco contrastados, coherente con una comparativa de peor caso de 0,90 de IoU.
- Licencia Apache 2.0 permitida para uso comercial; se conserva la copia sin modificar del `LICENSE.txt` del repositorio SlimSAM.
- Requiere verificar la integridad de los archivos mediante los hashes SHA-256 publicados antes de desplegar.

## Enlaces

- [Repositorio Hugging Face del modelo empaquetado](https://huggingface.co/Tbs4y/SlimSAM-77-uniform)
- [Pesos originales: nielsr/slimsam-77-uniform](https://huggingface.co/nielsr/slimsam-77-uniform)
- [Exportacion ONNX: Xenova/slimsam-77-uniform](https://huggingface.co/Xenova/slimsam-77-uniform)
- [Codigo original de SlimSAM](https://github.com/czg1225/SlimSAM)
