# wq2012/univ_full_eres2conformer_base_diar

## Resumen

`univ_full_eres2conformer_base_diar` es un modelo de extraccion de embeddings de locutor (speaker embeddings) de 256 dimensiones, desarrollado por el usuario `wq2012` dentro del proyecto FlaxSpeaker. No es un modelo generativo: su funcion es convertir fragmentos de audio en vectores que permiten tareas de verificacion y reconocimiento de locutor, asi como diarizacion. Esta implementado en JAX/Flax a partir de la reimplementacion desde cero de los articulos publicados de GE2E, Dr-Vectors, ATP y PFAS, y exportado tambien a SafeTensors, TFLite y ONNX.

La arquitectura es un backbone `eres2conformer` en variante `base`, con pooling temporal `catp` y una cabeza de clasificacion entrenada con Sub-Center ArcFace (K=3, escala 32, margen 0,32). El checkpoint tiene 7.249.162 parametros de inferencia (7.278.042 en los metadatos del Hub) y produce un vector de 256 dimensiones que se compara mediante similitud coseno. El modelo se entreno durante 140.000 pasos con lote de 512 sobre un corpus de 22.929 locutores y 2.345.502 enunciados limpios, con aumento de datos mediante perturbacion de velocidad en tres vias y MUSAN/RIR.

Su relevancia actual es practica: es un modelo pequeno (repo de 0,1 GB), con licencia Apache 2.0, entrenado con exclusion estricta de todos los locutores de VoxCeleb1 para permitir evaluacion zero-shot en VoxCeleb1-O/E/H, y con exportaciones listas para despliegue en entornos sin JAX (TFLite y ONNX). La variante `diar` esta orientada a diarizacion de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `eres2conformer` (variante `base`) con pooling temporal `catp` |
| Parametros totales | 7.249.162 de inferencia (7.278.042 en metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; ventana de entrenamiento de `U(80, 220)` frames; inferencia JAX con mascara hasta 3000 frames (30 s); exportaciones TFLite con ventana fija de 180 frames (1,8 s) |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones TFLite y ONNX) |
| Idiomas soportados | no disponible (modelo de locutor independiente del idioma; corpus multilingue en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`), ONNX (`model_fp32.onnx`, `model_int8.onnx`) |

## Arquitectura y entrenamiento

El backbone es un `eres2conformer`, una familia de conformers orientada a reconocimiento de locutor que combina bloques conformer con modulos de atencion multi-escala para capturar informacion de habla de corta y larga duracion. Sobre el backbone se aplica un pooling temporal `catp` (attentive temporal pooling, basado en el articulo ATP de identificacion de idioma) que agrega las representaciones a lo largo del tiempo en un vector de 256 dimensiones. La cabeza de entrenamiento utiliza Sub-Center ArcFace (K=3 subcentros, escala 32, margen 0,32) y la verificacion en inferencia se realiza por similitud coseno. El frontend de audio es especifico del proyecto (`flaxspeaker.AudioFrontend`): 80 dimensiones de Mel en escala logaritmica natural a 16 kHz, VAD por energia a nivel de frame y CMVN; no es un `AutoFeatureExtractor` estandar de Hugging Face.

El entrenamiento cubre 7 corpus (VoxCeleb2-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome con turnos conversacionales con solapamiento restado), con 22.929 locutores base y 2.345.502 enunciados limpios, expandidos mediante perturbacion de velocidad en tres vias y MUSAN/RIR. Se ejecutaron 140.000 pasos con lote de 512 (aproximadamente 29,47 epocas) y semilla 42, con recortes de longitud variable `U(80, 220)` frames y mascara de validez exacta. Todos los locutores de VoxCeleb1 se excluyeron para evaluar zero-shot en VoxCeleb1-O/E/H. La desviacion estandar entre semillas del EER agrupado de 1 enunciado es de 0,08-0,41 % absoluto, frente a un intervalo de confianza bootstrap del 95 % de aproximadamente 0,8 %. La perdida en el paso 0 con la configuracion liberada es de 12,3947.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones a partir de audio de 16 kHz.
- Verificacion de locutor (misma persona o distinta) mediante similitud coseno.
- Reconocimiento de locutor (identificacion frente a un conjunto de referencias).
- Diarizacion de hablantes (variante `diar`), especialmente orientada a audio conversacional con solapamientos.
- Funcionamiento independiente del idioma del contenido vocal, aunque el entrenamiento se realizo con corpus en ingles y chino.
- Inferencia por lotes en JAX con secuencias enmascaradas de hasta 3000 frames (30 s).
- Exportaciones para despliegue en entornos sin JAX: TFLite FP32/INT8 y ONNX dinámico (ventana fija de 180 frames en el caso TFLite).
- No incluye generacion de texto, tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Verificacion biometrica en aplicaciones de acceso: el modelo convierte una locucion de referencia y una locucion de prueba en embeddings de 256 dimensiones y compara con coseno; con un EER de 1,12 % en VoxCeleb1-O bajo inferencia JAX completa es adecuado para umbrales de seguridad moderados.
- Diarizacion de reuniones y llamadas: la variante `diar` se entreno sobre AMI, ICSI y CallHome con turnos solapados restados, por lo que es aplicable a la segmentacion por hablante en grabaciones de reuniones o centros de atencion.
- Indexacion y busqueda de archivos de audio por locutor: los embeddings permiten construir un indice vectorial (por ejemplo con FAISS) de miles de horas de audio y recuperar fragmentos del mismo hablante por similitud coseno.
- Control de calidad de grabaciones de call center: agrupar llamadas por agente y detectar posibles suplantaciones comparando la voz del agente con su voiceprint registrado.
- Preprocesado de transcripciones con identificacion de hablante: los embeddings por segmento se combinan con un sistema ASR para etiquetar quien habla en transcripciones de reuniones o entrevistas.
- Despliegue en dispositivos con TFLite u ONNX: las exportaciones FP32 e INT8 con ventana fija de 180 frames (1,8 s) permiten ejecutar verificacion local con perdida de fidelidad minima (coseno medio INT8 frente a FP32 de 0,9994 y EER de 2,74 % frente a 2,73 % en VoxCeleb1-O con recorte central).
- Auditoria zero-shot de sistemas de reconocimiento: al excluirse VoxCeleb1 del entrenamiento, el modelo sirve como referencia de evaluacion en VoxCeleb1-O/E/H sin fuga de datos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| EER 1-utt en VoxCeleb1-O (inferencia JAX enmascarada completa) | 1,12 % | secuencia completa hasta 3000 frames |
| EER 1-utt en VoxCeleb1-O (TFLite FP32) | 2,73 % | ventana fija de 180 frames, recorte central, 37.611 ensayos |
| EER 1-utt en VoxCeleb1-O (TFLite INT8) | 2,74 % | ventana fija de 180 frames, recorte central |
| Fidelidad coseno INT8 frente a FP32 | 0,999403 (media) | entradas de 180 frames |
| Desviacion estandar entre semillas del EER agrupado 1-utt | 0,08-0,41 % absoluto | semillas 0-2 |
| Semiancho del IC bootstrap al 95 % | ~0,8 % | 8.000 remuestreos |
| EER, minDCF, ROC-AUC multi-dominio (1-utt y 3-utt) | disponible en `eval_results.json` del repositorio | no detallado en la informacion proporcionada |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- Inferencia en JAX/Flax: el modelo ocupa alrededor de 7,25 millones de parametros (unos 29 MB en FP32 y unos 14,5 MB en un formato de 16 bits), por lo que cabe en cualquier GPU de consumo, incluida una RTX 3060 o inferior; tambien en CPU sin problema para audio de duracion corta o media.
- Para lotes grandes y secuencias de hasta 3000 frames (30 s), se recomienda una GPU con al menos 8 GB de VRAM; una RTX 4090 o A100 da margen para procesar cientos de segmentos por lote.
- Exportaciones TFLite FP32/INT8: disenadas para ejecucion en movil y edge; el modelo INT8 requiere aproximadamente la mitad de memoria que FP32.
- Exportaciones ONNX: aptas para `onnxruntime` en CPU o GPU, y para despliegue en servidores con ONNX Runtime o Triton.
- Opciones de despliegue: JAX/Flax nativo (referencia), TFLite (edge y movil), ONNX Runtime (servidores y CPU). No se menciona soporte de vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible en la informacion proporcionada. Como referencia interna, la prueba CPU FP32 con recortes variables queda a menos de 0,0001 del valor archivado en TPU `bfloat16` en la perdida del paso 0, lo que indica consistencia numerica, no velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_base_diar` | 7,25 M | 256 dim, coseno | hasta 3000 frames (JAX); 180 frames (TFLite) | Apache 2.0 | Hugging Face, GitHub FlaxSpeaker, PyPI `flaxspeaker` |
| ECAPA-TDNN (referencia clasica de reconocimiento de locutor) | no disponible en esta informacion | embeddings de 192 dim tipicamente | no disponible | variable segun implementacion | implementaciones multiples en SpeechBrain, etc. |
| x-vector TDNN (referencia clasica) | no disponible en esta informacion | embeddings de 512 dim tipicamente | no disponible | variable | Kaldi y derivados |
| Conformer de reconocimiento de locutor generico | no disponible en esta informacion | no disponible | no disponible | variable | repositorios academicos |

No se han proporcionado datos numericos de modelos comparables en la informacion disponible; la comparacion se limita a las caracteristicas arquitectonicas y de licencia conocidas.

## Limitaciones y advertencias

- Sesgos: no se han publicado analisis de sesgo por genero, edad, acento o etnia en la informacion proporcionada. El entrenamiento combina corpus en ingles y chino, por lo que el rendimiento en otros idiomas no esta documentado.
- Alucinacion: no aplica en el sentido generativo, pero si existe riesgo de puntuaciones de similitud erroneas en audio con ruido extremo, musica, habla solapada o canales telefonicos no representados en el entrenamiento.
- Contexto y ventana: las exportaciones TFLite solo aceptan ventanas fijas de 180 frames (1,8 s) con recorte central, lo que empeora el EER (2,73-2,74 %) frente a la inferencia JAX completa (1,12 % en VoxCeleb1-O). Para segmentos largos debe usarse JAX/ONNX con mascara o dividir el audio en ventanas.
- Evaluacion zero-shot: las metricas se obtuvieron excluyendo todos los locutores de VoxCeleb1; los resultados en dominios muy distintos (por ejemplo, voz sintetizada o audio muy comprimido) no estan cubiertos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el aviso del autor de que no es un producto oficialmente soportado de Google y que es una reimplementacion independiente de los articulos publicados.
- Cuantizacion INT8: la fidelidad coseno media es 0,9994 frente a FP32, pero en produccion conviene recalibrar el umbral de decision al cambiar de precision.
- Tamaño de muestra limitado: la variacion entre semillas del EER es de hasta 0,41 % absoluto y el semiancho del IC bootstrap es de ~0,8 %, por lo que diferencias por debajo de ~1 % absoluto entre sistemas no son concluyentes.
- Dependencia del frontend: el pipeline requiere el `AudioFrontend` de `flaxspeaker` (Mel logaritmico de 80 dimensiones a 16 kHz, VAD por energia y CMVN); usar otro extractor de caracteristicas invalida los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
- Coleccion FlaxSpeaker Core Flagships: https://huggingface.co/collections/wq2012/flaxspeaker
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- Articulo GE2E: https://arxiv.org/abs/1710.10467
- Articulo Dr-Vectors: https://arxiv.org/abs/2104.01989
- Articulo ATP: https://arxiv.org/abs/2202.12163
- Articulo PFAS: https://arxiv.org/abs/2203.05642
