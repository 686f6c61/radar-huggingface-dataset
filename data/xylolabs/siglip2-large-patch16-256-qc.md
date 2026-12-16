# Xylolabs/siglip2-large-patch16-256-QC

## Resumen

`Xylolabs/siglip2-large-patch16-256-QC` es una version cuantizada en W8A16 del modelo dual-encoder SigLIP2 de Google (`google/siglip2-large-patch16-256`, commit `787800c8990e`), empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo conserva la tarea original de recuperacion y clasificacion de imagen zero-shot: un codificador visual que procesa imagenes de 256x256 y un codificador de texto con ventana de 64 tokens y dimension de embedding D=1024, ambos exportados a ONNX Runtime con el ejecutor QNN.

El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, no afiliada a Qualcomm. Su relevancia practica esta en que permite ejecutar un SigLIP2 de escala "large" en hardware movil y de borde con aceleracion NPU, algo inviable en FP32 en esos dispositivos. El repositorio ocupa 1,3 GB y publica latencias medidas en un QCS6490 DragonWing (Hexagon HTP v68), con paridad coseno frente a FP32 de 0,9951 para el codificador visual y 0,9992 para el de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder SigLIP2 (transformer visual ViT patch16 256x256 + encoder de texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto; imagenes de 256x256 |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

SigLIP2 es un modelo de vision-lenguaje de tipo dual-encoder con funcion de perdida sigmoidea, sucesor de SigLIP. El repositorio no incluye detalles del entrenamiento original (tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos datos deben consultarse en la model card de `google/siglip2-large-patch16-256`. Lo que si documenta esta version es el proceso de cuantizacion: exportacion a ONNX y compilacion a binarios de contexto QNN para Hexagon HTP con precision W8A16.

La innovacion tecnica de esta ficha es el empaquetado para NPU: el codificador visual ocupa 389,6 MB y el de texto 333,6 MB en W8A16. Se incluye un script de inferencia (`run_siglip2_qc.py`) y un documento `BENCHMARKS.md` con el desglose de precision y paridad numerica.

## Capacidades

- Clasificacion de imagen zero-shot mediante similitud entre embeddings de imagen y etiquetas textuales.
- Recuperacion imagen-texto y texto-imagen (retrieval) con embeddings de dimension 1024.
- Codificacion visual de imagenes de 256x256 con patch de 16x16.
- Codificacion de texto hasta 64 tokens.
- Soporte multilingue segun los metadatos del modelo (en, multilingual).
- Ejecucion acelerada en NPU Qualcomm Hexagon via ONNX Runtime QNN.
- No dispone de generacion de texto, tool calling, capacidades de agente ni modo de razonamiento.

## Casos de uso

- Clasificacion de imagenes en el borde: en una camara o dispositivo IoT con QCS6490, el codificador visual a 226,9 ms por imagen (4,4 FPS) permite etiquetar escenas localmente sin enviar datos a la nube.
- Busqueda visual en galerias locales: indexar embeddings de imagen y consultar con texto (hasta 64 tokens) usando el codificador de texto a 53,5 ms por consulta (18,7 QPS).
- Moderacion de contenido en dispositivo: comparar imagenes contra un conjunto de etiquetas textuales de politicas para filtrar contenido antes de subirlo.
- Clasificacion de productos en retail o inventario: zero-shot sobre categorias definidas en texto, evitando reentrenar el modelo cuando cambian las categorias.
- Filtrado previo en pipelines de vision: usar el modelo como primera etapa de descarte rapido en NPU y reservar modelos mayores para los casos dudosos.
- Accesibilidad en movil: describir o etiquetar imagenes capturadas por el usuario con etiquetas predefinidas, manteniendo la inferencia en el dispositivo.
- Prototipado de retrieval multimodal en prototipos con Qualcomm: validar la precision W8A16 frente a FP32 antes de integrar en producto.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| Codificador visual (256x256) | QCS6490 DragonWing | W8A16 | 389,6 MB | 226,9 ms (4,4 FPS) | 0,9951 cos vs FP32 |
| Codificador de texto (64 tok) | QCS6490 DragonWing | W8A16 | 333,6 MB | 53,5 ms (18,7 QPS) | 0,9992 cos vs FP32 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (ImageNet zero-shot, COCO retrieval, etc.) para esta version cuantizada.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); no se documenta compatibilidad con otras versiones de HTP.
- VRAM/RAM estimada: los binarios suman aproximadamente 723 MB en W8A16 (389,6 MB vision + 333,6 MB texto); el repo completo ocupa 1,3 GB.
- GPU recomendadas: no aplica; el paquete esta orientado a NPU Qualcomm, no a GPU NVIDIA/AMD.
- Consumer GPU: no se documenta soporte; la ejecucion prevista es via `onnxruntime-qnn` en dispositivos Qualcomm.
- Opciones de despliegue: ONNX Runtime con el ejecutor QNN (`onnxruntime-qnn`), script `run_siglip2_qc.py`, descarga con `huggingface-hub`.
- Latencia y throughput: 226,9 ms por imagen (4,4 FPS) y 53,5 ms por consulta de texto (18,7 QPS) en QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/siglip2-large-patch16-256-QC | no disponible | 64 tokens texto / 256x256 imagen | W8A16 (QNN) | apache-2.0 | Hugging Face |
| google/siglip2-large-patch16-256 | no disponible | 64 tokens texto / 256x256 imagen | FP32/BF16 | apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-256 | no disponible | 64 tokens texto / 256x256 imagen | FP32/BF16 | apache-2.0 | Hugging Face |

La diferencia clave frente al modelo base es la cuantizacion W8A16 y el empaquetado para NPU Hexagon, con una perdida de paridad coseno inferior al 1 % en ambos codificadores. Frente a la variante base de SigLIP2, esta version "large" ofrece mayor capacidad pero no se han publicado metricas comparativas en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion W8A16 introduce una degradacion minima pero medible (cos 0,9951 en vision, 0,9992 en texto) frente a FP32; conviene validar en la tarea concreta antes de produccion.
- El codificador de texto esta limitado a 64 tokens, insuficiente para descripciones largas o prompts complejos.
- La resolucion de imagen esta fijada en 256x256; imagenes de mayor resolucion requieren redimensionado previo.
- El modelo solo realiza clasificacion/retrieval zero-shot: no genera texto ni responde preguntas abiertas.
- Dependencia fuerte de hardware Qualcomm Hexagon HTP v68; no se documenta funcionamiento en otras NPU ni en GPU.
- Riesgo de sesgos heredados del modelo base SigLIP2 en la asociacion imagen-texto; no se detallan analisis de sesgo en la informacion disponible.
- Licencia Apache-2.0 heredada de Google; revisar `NOTICE` para atribuciones.
- Proyecto comunitario no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/siglip2-large-patch16-256-QC
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-256
- Repositorio del proyecto (assets y codigo): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks: BENCHMARKS.md (referenciado en la model card del repositorio)
- Aviso de licencia: NOTICE (referenciado en la model card del repositorio)
