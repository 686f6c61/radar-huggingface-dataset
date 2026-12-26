# Xylolabs/kanana-2-o-1.3b-QC

## Resumen

kanana-2-o-1.3b-QC es una distribucion cuantizada del modelo multimodal kakaocorp/kanana-2-o-1.3b, publicada por Xylolabs como binarios de contexto QNN para la NPU Qualcomm Hexagon. El paquete incluye tres componentes: un codificador de vision a 384x384 en W8A16, un codificador de audio en W8A16 y un decodificador de texto en W4A16 con KV cache en UINT8 y una longitud de contexto de 1024 tokens.

El modelo base es un transformer multimodal de 1.3b parametros orientado a tareas image-text-to-text y conversacionales, con soporte para coreano e ingles. Su relevancia radica en que permite ejecutar inferencia multimodal completa (texto, imagen y audio) sobre hardware de borde con NPU Hexagon, con un peso total de repo de 1.9 GB y un decodificador de 740 MB.

La ficha se centra en la distribucion QC (ONNX Runtime QNN) y en los datos publicados por el autor de la cuantizacion; los detalles de entrenamiento del modelo base no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + torres de vision y audio) |
| Parametros totales | 1.3b (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len del decodificador en esta distribucion) |
| Tipos de cuantizacion | W4A16 (decodificador de texto), W8A16 (torres de vision y audio), UINT8 KV cache |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (libreria onnxruntime) |
| Tamano del repo | 1.9 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | Qualcomm Hexagon NPU (QNN, onnxruntime-qnn) |
| Resolucion de vision | 384x384 |
| Tamanos de binario | Decodificador 740 MB (AR=1), vision 129.2 MB, audio 121.8 MB |

## Arquitectura y entrenamiento

La distribucion QC contiene tres submodelos compilados como binarios de contexto QNN: un decodificador de texto cuantizado en W4A16 con KV cache en UINT8 y ventana de 1024 tokens, una torre de vision W8A16 a resolucion 384x384 y una torre de audio W8A16. La arquitectura del modelo base es un transformer multimodal de 1.3b parametros; no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el empaquetado para NPU: los pesos se convierten a binarios de contexto QNN ejecutables sobre Hexagon HTP v68 en modo `burst`, con cuantizacion especifica por componente (W4A16 para el decodificador, W8A16 para las torres perceptivas) y paridad verificada frente al modelo de referencia (paridad exacta en coreano e ingles para el decodificador; similitud coseno de 0.9860 en vision y 0.9907 en audio). Incluye un script `run_kanana_omni.py` para ejecucion local.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Comprension de imagen (image-text-to-text) con torre de vision a 384x384.
- Comprension de audio mediante torre de audio dedicada.
- Entrada multimodal combinada: imagen, audio y texto en un mismo prompt.
- Ejecucion en NPU Qualcomm Hexagon via ONNX Runtime QNN.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el modelo integra torre de audio (63.9 ms de latencia en QCS6490) y decodificador de texto, lo que permite construir interfaces conversacionales por voz completamente locales en hardware con NPU Hexagon.
- Descripcion de imagenes en camaras o dispositivos IoT: la torre de vision a 384x384 (748.3 ms en QCS6490) permite generar descripciones o responder preguntas sobre capturas en el propio dispositivo, sin enviar datos a la nube.
- Aplicaciones de accesibilidad en movilidad: un asistente que combina reconocimiento de audio y analisis de imagen puede describir escenas o leer texto para usuarios con discapacidad visual en un dispositivo de bajo consumo.
- Traduccion y asistencia bilingue coreano-ingles: el decodificador mantiene paridad exacta en KO/EN, adecuado para aplicaciones de traduccion o atencion al cliente en mercados coreanos.
- Automatizacion industrial con inspeccion visual: el modelo puede clasificar o describir imagenes de producto en lineas de montaje con hardware DragonWing, evitando latencia de red.
- Prototipado de agentes multimodales en embebido: con `pp128` a 130.54 tokens/s y `tg32` a 6.95 tokens/s en QCS6490, es viable para demos y prototipos de pipelines que combinan imagen, audio y texto en un solo modelo.
- Documentacion automatica de reuniones o notas de voz: la torre de audio mas el decodificador permiten transcribir y resumir audio localmente, con la ventaja de privacidad al no salir del dispositivo.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | Paridad |
|---|---|---|---|---|---|
| Decodificador de texto | QCS6490 DragonWing | W4A16 + UINT8 KV | 740 MB (AR=1) | pp128 130.54 / tg32 6.95 | exacta KO/EN |
| Torre de vision | QCS6490 DragonWing | W8A16 | 129.2 MB | 748.3 ms | 0.9860 cos |
| Torre de audio | QCS6490 DragonWing | W8A16 | 121.8 MB | 63.9 ms | 0.9907 cos |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (QNN), probado en QCS6490 DragonWing con HTP v68 en modo `burst`.
- VRAM/RAM estimada: el repo completo ocupa 1.9 GB; el decodificador son 740 MB, la torre de vision 129.2 MB y la de audio 121.8 MB.
- GPU recomendadas: no aplica; esta distribucion esta compilada para NPU Hexagon, no para GPU CUDA.
- Compatibilidad con GPU consumer: no disponible; los binarios QNN no se ejecutan en RTX 4090 u otras GPU consumer sin reconversion.
- Opciones de despliegue: ONNX Runtime con el proveedor `onnxruntime-qnn`; script `run_kanana_omni.py` incluido en el repo.
- Latencia y throughput estimados: en QCS6490, `pp128` 130.54 tokens/s, `tg32` 6.95 tokens/s, vision 748.3 ms, audio 63.9 ms.
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow`, `soundfile`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-QC (esta ficha) | 1.3b | 1024 tokens | QNN / NPU Hexagon | Kanana Open License | Hugging Face (146 descargas) |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3b | no disponible | Pesos originales / GPU | Kanana Open License | Hugging Face |
| Otros modelos multimodales de ~1.3b en NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas equivalentes en NPU Hexagon no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 1024 tokens en esta distribucion, insuficiente para conversaciones largas o documentos extensos.
- Solo soporta coreano e ingles; no hay evidencia de otros idiomas.
- Los binarios QNN estan atados a hardware Qualcomm Hexagon (probado en HTP v68); no son portables a GPU o CPU sin reconversion.
- Riesgo de alucinacion inherente a modelos de 1.3b parametros; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Licencia Kanana Open License Agreement: es necesario revisar sus terminos antes de uso comercial; el campo `license` aparece como `other`.
- La cuantizacion W4A16 y W8A16 puede degradar ligeramente la calidad respecto al modelo base; la paridad reportada es exacta en texto KO/EN y coseno ~0.99 en vision y audio, pero no se detalla la degradacion en tareas complejas.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm Incorporated.
- No se dispone de informacion sobre sesgos conocidos del modelo base.
- El modelo base no documenta en esta informacion el numero de tokens de entrenamiento ni el proceso de alineacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE (Kanana Open License Agreement, en el repositorio de Hugging Face)
