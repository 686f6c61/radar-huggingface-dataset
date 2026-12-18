# Younicorn/punct_cap_seg_47_language-ONNX

## Resumen

`Younicorn/punct_cap_seg_47_language-ONNX` es la conversion a formato ONNX del modelo `1-800-BAD-CODE/punct_cap_seg_47_language`, un modelo de la familia T5 (text2text) especializado en tres tareas de post-procesado de texto: restauracion de puntuacion, deteccion de limites de frase (sentence boundary detection) y truecasing (recuperacion de mayusculas y minusculas). El autor de la conversion es el usuario de Hugging Face Younicorn, y el modelo original pertenece a 1-800-BAD-CODE.

El interes de esta publicacion es que reune en un unico repositorio todas las precisiones del grafo ONNX (`fp32`, `fp16`, `int16`, `q8`, `yd-q4xf16`, `yd-q4sf16` y `mxfp4`), con pesos externos adyacentes, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente. El modelo cubre 47 idiomas y esta pensado para escenarios de transcripcion automatica del habla (ASR) y normalizacion de texto sin puntuar, donde la salida del reconocedor carece de puntuacion y mayusculas.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El modelo no es un LLM generativo de proposito general, sino un modelo discriminativo/generativo pequeno orientado a una tarea concreta de preprocesado y postprocesado de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer text2text (familia T5, segun el pipeline_tag `text2text-generation` del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q8 (int8 dinamico), yd-q4xf16 (5.3 bits medios, computo fp16), yd-q4sf16 (4.5 bits medios, computo fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | 47: af, am, ar, bg, bn, de, el, en, es, et, fa, fi, fr, gu, hi, hr, hu, id, is, it, ja, kk, kn, ko, ky, lt, lv, mk, ml, mr, nl, or, pa, pl, ps, pt, ro, ru, rw, so, sr, sw, ta, te, tr, uk, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); tamano de repo 0.9 GB |

## Arquitectura y entrenamiento

El modelo base `1-800-BAD-CODE/punct_cap_seg_47_language` es un modelo de la familia T5 (encoder-decoder) entrenado para tres tareas conjuntas de post-procesado: insertar puntuacion, segmentar frases y aplicar truecasing en 47 idiomas. La model card del modelo base no esta incluida en la informacion disponible, por lo que no se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La contribucion tecnica de esta publicacion es la conversion y cuantizacion del grafo ONNX a multiples precisiones, incluyendo una cuantizacion dinamica propia denominada "Youni Dynamic" (`yd-q4xf16` y `yd-q4sf16`) y una variante MXFP4 con pesos en float de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling). La model card indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas.

## Capacidades

- Restauracion de puntuacion en texto sin puntuar (tarea principal).
- Deteccion de limites de frase (sentence boundary detection).
- Truecasing: recuperacion de mayusculas y minusculas a partir de texto en minusculas.
- Soporte multilingue en 47 idiomas, incluyendo espanol, ingles, frances, aleman, chino, arabe, hindi, japones, coreano y la mayoria de lenguas europeas.
- Ejecucion en multiples backends: GPU (CUDA), CPU, WebGPU y WASM via ONNX Runtime.
- No se indica soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- No se indica soporte de vision ni audio.

## Casos de uso

- Post-procesado de transcripciones ASR: tras un reconocedor de voz que emite texto sin puntuar ni mayusculas, el modelo anade puntuacion, delimita frases y restaura mayusculas, mejorando la legibilidad de subtitulos y actas.
- Normalizacion de texto en pipelines de datos para entrenamiento de modelos: aplicar truecasing y puntuacion a corpus de texto en minusculas antes de usarlos en tareas de clasificacion o generacion.
- Generacion de subtitulos para video: segmentar y puntuar transcripciones de 47 idiomas para producir subtitulos legibles en plataformas de video.
- Procesado en navegador con transformers.js: las variantes `q8`, `yd-q4xf16` y `yd-q4sf16` (37-59 MB) permiten ejecutar el modelo en WebGPU/WASM para aplicaciones web que normalizan texto en el cliente sin servidor.
- Normalizacion de texto en aplicaciones de accesibilidad: convertir dictado por voz en texto legible con puntuacion y mayusculas correctas en tiempo real.
- Limpieza de datos en tareas de OCR: restaurar puntuacion y mayusculas en texto extraido de imagenes antes de almacenarlo o indexarlo.
- Segmentacion de documentos largos sin puntuar: dividir texto continuo en frases para alimentar pipelines posteriores de traduccion o resumen.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad (punct_f1) y rendimiento medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (punct_f1 fleurs-en) | Calidad (punct_f1 fleurs-fr) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 233 MB | 74,90 % | 75,30 % | 1995,6 texts/s (GPU) | 373 MB |
| fp16 | 117 MB | 74,90 % | 75,30 % | 2550,2 texts/s (GPU) | 325 MB |
| int16 | 157 MB | 74,68 % | 75,35 % | no disponible | no disponible |
| q8 | 59 MB | 74,30 % | 74,95 % | 108,5 texts/s | 77 MB |
| yd-q4xf16 | 43 MB | 75,33 % | 75,12 % | 2427,6 texts/s (GPU) | 247 MB |
| yd-q4sf16 | 37 MB | 74,84 % | 73,58 % | 2419,8 texts/s (GPU) | 241 MB |
| mxfp4 | 86 MB | 75,44 % | 75,48 % | no disponible | no disponible |

Notas de la model card: la fidelidad se mide como similitud coseno de las salidas frente al grafo fp32 (1 = identico). La velocidad y memoria de `mxfp4` no se midieron porque ONNX Runtime 1.29 no dispone de kernel para computar float de 4 bits en la maquina de pruebas; su calidad se midio decodificando los mismos pesos a float16. La velocidad de `q8` es de CPU (108,5 texts/s), no de GPU.

## Requisitos de hardware

- VRAM estimada: desde 77 MB de memoria de proceso para `q8` hasta 373 MB para `fp32`, segun la model card (medido a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas).
- GPU recomendadas: la model card reporta mediciones en una NVIDIA RTX 4070 Ti (12 GB); el modelo cabe en cualquier GPU consumer moderna, incluso integradas, dado su tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer; las variantes `q8` (59 MB) y `yd-q4sf16` (37 MB) incluso en CPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con proveedores CUDA, CPU, WebGPU y WASM. Para WebGPU se requiere `onnxruntime-web/webgpu` 1.30 o posterior; la importacion `onnxruntime-web` estandar tiene un proveedor WebGPU antiguo en el que no cargan las capas de 8 bits y algunos grafos `fp16` dan salidas incorrectas.
- Latencia y throughput: `fp16` alcanza 2550,2 texts/s en GPU y `yd-q4xf16` 2427,6 texts/s en GPU; `q8` alcanza 108,5 texts/s en CPU.
- `mxfp4` esta pensado para GPUs que computan FP4 (TensorRT, CPU), pero no se midio velocidad ni memoria.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de puntuacion, truecasing y segmentacion en la informacion proporcionada, por lo que no se puede ofrecer una comparativa numerica con alternativas. La unica comparacion disponible es interna entre las precisiones del propio modelo (ver tabla de benchmarks).

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinacion; al ser un modelo de post-procesado de texto, el riesgo principal es insertar puntuacion incorrecta o limites de frase erroneos, no la generacion de contenido falso.
- La calidad se ha medido solo en ingles y frances (fleurs-en y fleurs-fr); no hay metricas publicadas para el resto de los 47 idiomas.
- La longitud de contexto no esta disponible en la informacion proporcionada; los textos muy largos pueden requerir segmentacion previa.
- `mxfp4` no puede ejecutarse con velocidad medida en ONNX Runtime 1.29 (no hay kernel FP4); su uso practico requiere GPUs con soporte FP4.
- En navegador, el proveedor WebGPU antiguo de `onnxruntime-web` produce salidas incorrectas en algunos grafos `fp16` y no carga las capas de 8 bits; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base debe verificarse por si el autor original impone condiciones adicionales (la model card indica que la licencia es la del modelo base).
- El modelo no es un LLM generativo de proposito general: no debe usarse para generacion de texto libre, razonamiento ni tareas fuera del post-procesado de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/punct_cap_seg_47_language-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punct_cap_seg_47_language
