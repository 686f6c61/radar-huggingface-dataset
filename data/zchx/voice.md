# zchx/VOICE

## Resumen

Morph2Mol es un modelo fundacional disenado para predecir la expresion genica espacial de celula individual a partir de imagenes de histologia H&E. Lo desarrolla el autor zchx y se distribuye bajo el identificador `zchx/VOICE` en Hugging Face. El modelo aborda un problema central en patologia computacional: obtener perfiles de transcriptomica espacial sin necesidad de medir la expresion en la muestra objetivo, algo que normalmente requiere tecnicas costosas y destructivas.

La arquitectura combina un codificador de imagenes (UNI2-h), un decodificador espacial y un banco de referencia de celulas con expresion medida. El modelo predice hasta 18.580 genes del panel y utiliza contexto espacial de celulas vecinas seleccionadas en un radio de 137 µm. El repositorio ocupa 3,4 GB y la libreria es PyTorch.

La relevancia actual reside en que permite generar matrices de expresion en formato `.h5ad` directamente desde imagenes SVS, NDPI, MRXS, PNG, JPEG o TIFF, sin requerir expresion medida ni caracteristicas de imagen precomputadas para la muestra objetivo. La segmentacion de nucleos se realiza con Cellpose y la prediccion combina la salida del modelo con la recuperacion de expresion de referencia mediante pesos de fusion ajustados por organo y panel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagenes (UNI2-h) + decodificador espacial + banco de referencia de celulas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 128 celulas objetivo y 64 celulas de contexto por bloque, contexto en radio de 137 µm |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen a expresion genica) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`pytorch_model.bin` para UNI2-h); pesos de fusion en JSON |
| Genes predichos | hasta 18.580 genes del modelo |
| Organos con pesos de fusion | 15 organos, 20 grupos organo/panel |
| Resolucion de imagen | metadatos MPP o parametro `--mpp` manual |
| Formatos de imagen | SVS, NDPI, MRXS (via OpenSlide), PNG, JPEG, TIFF |

## Arquitectura y entrenamiento

El modelo sigue un diseno de tres componentes. Un codificador de imagenes basado en UNI2-h extrae caracteristicas de recortes centrados en celula. Un decodificador espacial procesa bloques de hasta 128 celulas objetivo junto con 64 celulas de contexto seleccionadas en un radio de 137 µm, donde todas las celulas del bloque participan en la atencion pero solo se guardan las predicciones de las celulas objetivo. Finalmente, un banco de referencia de celulas con expresion medida aporta una prediccion recuperada que se combina con la prediccion del modelo mediante pesos de fusion ajustados por organo y panel.

La particion en bloques es determinista para un identificador de muestra y semilla fijos, y cada celula se emite una sola vez. Los pesos de fusion se ajustan por gen como la media equitativa de los pesos ajustados entre las laminas de referencia contribuyentes de ese grupo organo/panel, recuperando de otras laminas de referencia y excluyendo la lamina de consulta y sus muestras relacionadas de donante/bloque. Los grupos se clasifican como `narrow` (menos de 1.000 genes del modelo medidos en la referencia de ajuste) o `wide` (al menos 1.000). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Prediccion de expresion genica espacial de celula individual a partir de imagenes H&E.
- Segmentacion automatica de nucleos con Cellpose, con opcion de usar limites celulares suministrados por el usuario.
- Prediccion de hasta 18.580 genes del modelo, con seleccion de subconjuntos mediante lista ordenada de simbolos genicos.
- Seleccion de pesos de fusion por organo y ancho de panel (`narrow` o `wide`) en 15 organos y 20 grupos organo/panel.
- Procesamiento de imagenes de laminas completas en formatos OpenSlide (SVS, NDPI, MRXS) y formatos estandar (PNG, JPEG, TIFF).
- Guardado de caracteristicas de imagen y espaciales con `--save-embeddings`.
- Exposicion de objetos de referencia especificos para excluir del banco mediante `--exclude`.
- Inferencia en GPU (CUDA por defecto) o CPU con `--device cpu --amp fp32`.
- Escritura de matrices de prediccion a disco por lotes, con tamano de salida proporcional al numero de celulas y genes solicitados.
- No requiere expresion medida ni caracteristicas de imagen precomputadas para la lamina objetivo.

## Casos de uso

- Investigacion en transcriptomica espacial sin medida directa: el modelo genera una matriz `.h5ad` de expresion por celula a partir de una lamina H&E, lo que permite explorar perfiles transcriptomicos en muestras donde no se dispone de medicion espacial.
- Analisis retrospectivo de cohortes historicas: laminas de patologia archivadas en formatos SVS o NDPI pueden procesarse para obtener expresion predicha, habilitando estudios sobre material que no puede someterse a nuevas mediciones.
- Priorizacion de regiones de interes: con `--genes genes.txt` se puede predecir un panel reducido de genes marcadores para cribar rapidamente laminas antes de un analisis mas profundo.
- Estudios multi-organo: los pesos de fusion cubren 15 organos (bone, brain, breast, cervix, colon, heart, kidney, liver, lung, lymph_node, ovary, pancreas, prostate, skin, tonsil), lo que permite aplicar el modelo a tejidos diversos seleccionando el grupo adecuado con `--tissue`.
- Analisis de contexto celular: el bloque de 128 celulas objetivo con 64 celulas de contexto en 137 µm captura interacciones de vecindad, util para estudiar microambiente tumoral o nichos celulares.
- Integracion en pipelines de patologia computacional: la salida `.h5ad` es compatible con el ecosistema Scanpy/AnnData, y la segmentacion se guarda junto a la prediccion, lo que facilita la trazabilidad en flujos automatizados.
- Validacion de modelos de expresion: los pesos de fusion por gen y el manifiesto con checksums permiten reproducir y auditar las predicciones en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo ofrece `--enc-chunk 32 --query-batch 64` para reducir el uso transitorio de memoria GPU.
- GPU recomendadas: no disponible. El autor no especifica modelos concretos; CUDA es el dispositivo por defecto.
- Inferencia en CPU disponible con `--device cpu --amp fp32`.
- Opciones de despliegue: ejecucion directa con `predict/predict.py` sobre PyTorch; existe una demo de inferencia en linea en Hugging Face Spaces.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio ocupa 3,4 GB; se requiere ademas acceso separado a UNI2-h (`MahmoodLab/UNI2-h`) y descarga del modelo Cellpose en la primera segmentacion.
- Memoria de sistema: las laminas grandes deben usar un formato legible por OpenSlide para evitar cargar la imagen completa en memoria.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de prediccion de transcriptomica espacial a partir de histologia.

## Limitaciones y advertencias

- La licencia no esta especificada, por lo que no se puede confirmar el uso comercial.
- UNI2-h requiere acceso separado aprobado en `MahmoodLab/UNI2-h` y autenticacion con la cuenta propia de Hugging Face.
- La segmentacion automatica produce nucleos; para limites celulares completos debe suministrarse `--cells` con limites existentes.
- Si la imagen no contiene metadatos de resolucion fisica, es obligatorio aportar los micrometros por pixel reales con `--mpp`; un valor incorrecto afecta a la seleccion de contexto espacial.
- La prediccion es una estimacion basada en imagen y banco de referencia, no una medicion directa; no se han publicado metricas de error en la informacion disponible.
- Los pesos de fusion solo cubren los 15 organos y 20 grupos listados; organos fuera de esa lista no tienen pesos ajustados.
- El ajuste de pesos excluye la lamina de consulta y muestras relacionadas de donante/bloque, lo que puede limitar la generalizacion a cohortes con caracteristicas muy distintas a las de referencia.
- El modelo no es multilingue ni de texto: no soporta tool calling, agentes ni generacion de texto.
- Riesgo de sesgo por la composicion del banco de referencia y de las laminas usadas para ajustar los pesos de fusion; no se documenta la diversidad de esa referencia.
- No se han publicado resultados de benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/zchx/VOICE
- Portal del proyecto: https://morph2mol.vercel.app/
- Demo de inferencia en linea: https://huggingface.co/spaces/zchx/Morph2Mol-demo
- Codigo en GitHub: https://github.com/zchxhcz1/Morph2Mol
- Paper: https://arxiv.org/abs/2608.08366
- Estructura de pesos: https://github.com/zchxhcz1/Morph2Mol/blob/main/weights/README.md
- UNI2-h (acceso separado): https://huggingface.co/MahmoodLab/UNI2-h
