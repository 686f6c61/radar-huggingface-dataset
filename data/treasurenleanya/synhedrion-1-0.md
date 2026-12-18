# treasurenleanya/Synhedrion-1.0

## Resumen

Synhedrion 1.0 es un ensemble enrutado de codigo abierto para imagen medica y vision-lenguaje, publicado por treasurenleanya bajo la libreria kynox. No es un modelo unico entrenado, sino un registro agregado de aproximadamente 600B parametros repartidos entre 34 encoders de modalidad (rayos X, CT, MRI, patologia, retina, ecografia, mamografia, endoscopia, dermatologia y segmentacion), 10 voters VLM medicos independientes, 2 writers de informe, 2 revisores y 6 cabezas de percepcion (cuerpo extrano, hemorragia intracraneal, fractura, neumotorax, nodulo y lesion mamaria). El router selecciona los encoders y voters que coinciden con la modalidad de la imagen, de modo que solo se sirven aproximadamente 114B parametros por peticion y nunca se cargan todos a la vez.

La propuesta tecnica es relevante porque aborda un problema real en IA medica: la heterogeneidad de arquitecturas y licencias de los modelos upstream. En lugar de promediar pesos (imposible entre arquitecturas distintas), el ensemble fusiona predicciones y evidencia, y exige consenso de dos familias independientes para declarar un hallazgo. Es una release de investigacion, no un dispositivo medico, y requiere revision clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble enrutado de encoders de imagen medica, VLM voters, writers y cabezas de percepcion (arquitecturas heterogeneas) |
| Parametros totales | ~600B registrados en el registro agregado |
| Parametros activos | ~114B servidos por peticion (layout seleccionado: 45 unicos / 480.71B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (encoders), INT4/FP8 (voters), BF16 (writers), GGUF para edge; bandas: 8 BF16/FP16 medidos, 4 FP8/INT8 medidos, 34 FP16 estimados, 13 solo por tamano, 6 con desajuste de bundle |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-upstream (con fuentes research-only y no comerciales que requieren aprobacion explicita) |
| Formato de pesos | safetensors (no alojados en el repo; se descargan de upstream con verificacion SHA-256), GGUF para edge |

## Arquitectura y entrenamiento

Synhedrion no entrena un modelo base propio: todos los pesos son releases upstream y no existe una capa de adaptadores. El pipeline funciona en seis fases: los pixeles determinan la ruta de la modalidad (el nombre del fichero nunca decide la modalidad), los encoders se ejecutan en FP16 para representacion y recuperacion, las cabezas de percepcion devuelven cajas, contornos o mascaras, los voters responden de forma independiente, los writers componen el informe y una pasada de seguridad revisa en cada estudio cuerpos extranos, dispositivos, fractura, hemorragia, neumotorax, masa/nodulo, artefactos y manipulacion sintetica.

La fusion se realiza sobre predicciones y evidencia, no sobre tensores, porque las arquitecturas heterogeneas no admiten promediado de pesos. Un hallazgo solo se declara si lo confirman dos familias independientes, con soporte ponderado suficiente y sin que ninguna familia supere el 60% del peso. El campo `confidence` es una cuota de acuerdo ponderada, no una probabilidad de diagnostico (un acuerdo 3-de-4 es 3/4, no "75% de certeza"). Los writers pueden anadir observaciones no confirmadas, que se etiquetan y marcan y nunca cuentan como hallazgos de voter. No se dispone de datos de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO, porque el modelo no se entrena en este repositorio.

## Capacidades

- Analisis de imagen medica multimodal en rayos X, CT/3D, MRI/neuro, patologia, retina, ecografia, mamografia, endoscopia y dermatologia.
- Recuperacion imagen-texto y representacion de estudios mediante encoders especializados (por ejemplo CT-FM, 3DINO, UNI, CONCH, Virchow2, Prov-GigaPath, RETFound, USFM, Mammo-CLIP, EndoFM, DermLIP PanDerm).
- Segmentacion con cajas, contornos o mascaras cuando esta configurado (MedSAM, MedSAM2, VISTA3D, BrainSegFounder).
- Deteccion de percepcion en seis hallazgos: cuerpo extrano, hemorragia intracraneal, fractura, neumotorax, nodulo y lesion mamaria.
- Generacion de informes radiologicos con writers y verificacion cruzada entre familias.
- Razonamiento multi-paso mediante votacion independiente y consenso ponderado entre familias.
- Pasada de seguridad automatica en cada estudio, incluso sin peticion explicita del usuario.
- Bloqueo de imagenes sinteticas para diagnostico cuando se declaran o se detectan.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Triage de radiografia de torax en urgencias: el router envia la imagen a los encoders de rayos X y a los voters de VLM medico, y la pasada de seguridad comprueba neumotorax, fractura y cuerpo extrano antes de que el clinico revise el estudio, reduciendo el riesgo de omitir hallazgos criticos.
- Segunda lectura de CT abdominal: los encoders 3D (CT-FM, 3DINO, SMB, VISTA3D) generan representaciones y segmentaciones de organos, y los voters contrastan hallazgos con consenso de dos familias independientes.
- Apoyo a patologia digital: UNI, CONCH, Virchow2, Prov-GigaPath, Phikon-v2, H-optimus-0 y Hibou-L aportan representaciones de laminas, y el writer compone un borrador de informe revisable por el patologo.
- Cribado de retina y mamografia: RETFound y Mammo-CLIP alimentan la ruta de retina y mama, con la cabeza de lesion mamaria como apoyo y el requisito de consenso entre familias para declarar hallazgo.
- Redaccion asistida de informes: los dos writers (report y co-writer) producen el texto y los dos revisores de familia cruzada verifican coherencia; las observaciones no confirmadas quedan etiquetadas para revision humana.
- Investigacion retrospectiva sobre cohortes: el pipeline de recuperacion imagen-texto y las representaciones FP16 permiten indexar estudios y comparar hipotesis, con la restriccion de que las fuentes no comerciales exigen aprobacion.
- Despliegue en edge o entornos con recursos limitados: la ruta llama.cpp con GGUF permite ejecutar componentes seleccionados fuera de un cluster, mientras el resto de la ruta se sirve en vLLM/ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ofrece ninguna cifra de precision, latencia o disponibilidad sin un run manifest, y que el arnes de evaluacion compara el panel enrutado contra su mejor miembro individual e informa de abstencion. El objetivo de "20 segundos de analisis en frio" se declara como meta, no como medicion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el modelo sirve ~114B parametros por peticion y nunca carga el registro completo (~600B / 480.71B en el layout seleccionado).
- Encoders en FP16, voters en INT4/FP8 y writers en BF16 implican requisitos heterogeneos por componente; no se publican cifras de VRAM por ruta.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; la ruta edge con llama.cpp/GGUF sugiere ejecucion parcial en hardware limitado, pero sin datos de VRAM.
- Opciones de despliegue: ONNX Runtime (FP16) para encoders, ONNX/Triton para percepcion, vLLM (INT4/FP8) para voters, vLLM (BF16) para writers y llama.cpp (GGUF) para edge.
- Reglas de arranque en frio: hornear o montar los pesos, fijar revisiones, calentar una inferencia antes de readiness y mantener una replica caliente.
- Latencia y throughput: no disponibles; el objetivo de 20 s en frio no esta medido.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (ensembles enrutados de imagen medica) ni datos de rendimiento que permitan una comparacion cuantitativa. Como referencia estructural, el propio modelo se compara internamente contra su mejor miembro individual mediante el arnes de evaluacion, pero no se publican resultados.

## Limitaciones y advertencias

- Release de investigacion, no dispositivo medico; requiere revision por un clinico en cualquier uso real.
- Licencia mixta: varias fuentes upstream son solo para investigacion o no comerciales y exigen aprobacion explicita (`--accept-noncommercial`); el uso comercial puede estar restringido segun la fuente.
- Los pesos no se alojan en el repositorio; hay que descargarlos de upstream con verificacion SHA-256, tamano y revision, lo que anade complejidad operativa.
- Seis entradas presentan desajuste de bundle (incluyen optimizador o multiples ficheros) y sus bytes brutos no equivalen al tamano FP16 de los pesos.
- No hay detector no solicitado de bala o fractura; la segmentacion funciona solo con prompt.
- Las imagenes sinteticas se bloquean para diagnostico cuando se declaran o detectan, pero la deteccion no es infalible.
- `confidence` es una cuota de acuerdo ponderada, no una probabilidad de diagnostico; interpretarla como certeza clinica seria incorrecto.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Las observaciones no confirmadas de los writers pueden aparecer en el informe; deben revisarse y no cuentan como hallazgos de voter.
- El objetivo de 20 s de analisis en frio no esta medido; no hay cifras de latencia ni de disponibilidad sin run manifest.

## Enlaces

- Hugging Face: https://huggingface.co/treasurenleanya/Synhedrion-1.0
- Licencias: https://huggingface.co/treasurenleanya/Synhedrion-1.0/blob/main/LICENSES.md
- Fuentes upstream: https://huggingface.co/treasurenleanya/Synhedrion-1.0/blob/main/sources.json
- Documentacion de matematica del ensemble: https://huggingface.co/treasurenleanya/Synhedrion-1.0/blob/main/docs/ENSEMBLE_MATH.md
- Documentacion de despliegue: https://huggingface.co/treasurenleanya/Synhedrion-1.0/blob/main/docs/DEPLOY.md
- Script de descarga de safetensors: https://huggingface.co/treasurenleanya/Synhedrion-1.0/blob/main/scripts/pull_safetensors.py
