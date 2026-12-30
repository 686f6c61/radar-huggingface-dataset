# OmkarVahile/phravia-transliterator-33lang-v1-int8

## Resumen

Phravia 33-Language Offline Neural Transliterator (v1, INT8 ONNX) es un modelo compacto de transliteracion y romanizacion con arquitectura encoder-decoder, desarrollado por OmkarVahile y publicado en Hugging Face bajo licencia Apache-2.0. El modelo cuenta con 16,26 millones de parametros y se distribuye ya cuantizado a INT8 en formato ONNX, con un peso total de aproximadamente 17,17 MB repartido entre el encoder (11,71 MB) y el decoder (5,46 MB).

Su proposito es generar salida romanizada en tiempo real y por lotes de forma completamente offline, orientado a ejecucion en dispositivo ("on-device") dentro del ecosistema Phravia. Segun la model card, cubre 33 idiomas, aunque no se detalla la lista concreta de lenguas ni los pares de transliteracion soportados.

Es relevante ahora por su combinacion de tamano minimo, cuantizacion INT8 y empaquetado ONNX, que permite integrar transliteracion neuronal en entornos sin conectividad y con recursos muy limitados (moviles, navegador o microcontroladores con ONNX Runtime). El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano de repo reportado es de 0,0 GB, lo que sugiere un modelo muy reciente o de escasa difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal (tipo transformer, no detallado en la model card) |
| Parametros totales | 16,26 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | 33 idiomas (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX cuantizado a INT8 (encoder.int8.onnx, decoder_step.int8.onnx), tokenizador BPE en JSON |

## Arquitectura y entrenamiento

La model card describe un encoder-decoder compacto de 16,26 millones de parametros, distribuido en dos grafos ONNX: `encoder.int8.onnx` (11.710.051 bytes) y `decoder_step.int8.onnx` (5.463.476 bytes). El sufijo `step` del decoder indica una decodificacion autorregresiva paso a paso, coherente con un esquema encoder-decoder clasico para secuencias. El vocabulario de salida se gestiona mediante un tokenizador BPE almacenado en `output_bpe.json`, y el mapeo de idiomas en `lang_map.json` (596 bytes), lo que sugiere un mecanismo de seleccion de idioma de origen o destino mediante un identificador.

No se proporcionan en la informacion disponible datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Tampoco se documenta si el entrenamiento partio de un modelo base o se realizo desde cero. Todos los ficheros incluyen hashes SHA-256 publicados en la model card, lo que facilita la verificacion de integridad en despliegues.

## Capacidades

- Transliteracion y romanizacion de texto entre 33 idiomas (lista no disponible).
- Generacion de salida romanizada en modo en vivo (streaming paso a paso) y en modo por lotes.
- Ejecucion completamente offline mediante ONNX Runtime.
- Inferencia en dispositivo con huella de memoria reducida gracias a la cuantizacion INT8.
- Seleccion de idioma mediante fichero de mapeo (`lang_map.json`).
- Tokenizacion BPE integrada (`output_bpe.json`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- **Transliteracion en aplicaciones moviles sin conexion**: el modelo puede integrarse con ONNX Runtime Mobile para convertir nombres propios o texto entre sistemas de escritura en dispositivos sin acceso a red, gracias a sus ~17 MB de pesos INT8.
- **Romanizacion de entradas de usuario en formularios**: normalizar nombres y direcciones escritos en distintos alfabetos a una representacion latina canonica antes de almacenarlos en bases de datos, usando el modo por lotes.
- **Procesamiento de documentos historicos o multilingues offline**: convertir lotes de texto de 33 idiomas a romanizacion para indexacion o busqueda en entornos air-gapped sin GPU.
- **Soporte a buscadores y sistemas de recuperacion**: generar formas romanizadas de consultas para mejorar el recall en indices que solo almacenan texto latinizado, ejecutando el modelo en el propio servidor de busqueda con CPU.
- **Integracion en navegador via ONNX Runtime Web**: ofrecer transliteracion en el cliente sin enviar datos a servidores, util en aplicaciones de privacidad o entornos con conectividad intermitente.
- **Preprocesado en pipelines de TTS o ASR**: romanizar texto de entrada para sistemas de sintesis de voz que solo aceptan grafia latina, con latencia baja al tratarse de un modelo de 16,26 M de parametros.
- **Etiquetado y normalizacion de datasets multilingues**: convertir corpus de 33 idiomas a una forma romanizada comun para tareas de analisis comparativo o deduplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en GPU; en CPU, huella de memoria del orden de decenas de MB dado el peso INT8 de ~17 MB mas buffers de activacion no documentados.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) ejecutaria el modelo con holgura, aunque el diseno apunta a CPU y dispositivos moviles.
- Cabe en cualquier GPU consumer, en Raspberry Pi y en moviles con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, C++, Java, JS/Web, Mobile), integracion en aplicaciones Phravia; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI al no ser un formato GGUF ni un LLM generativo estandar.
- Latencia y throughput estimados: no disponibles. El decoder paso a paso en modo `decoder_step` implica generacion autorregresiva secuencial, por lo que la latencia crecera con la longitud de la secuencia de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phravia transliterator 33lang v1 INT8 | 16,26 M | no disponible | Apache-2.0 | ONNX INT8 | 33 idiomas, offline, on-device |
| Helsinki-NLP OPUS-MT (familia) | ~70-300 M | ~512 tokens (segun variante) | Apache-2.0 / MIT (variable) | PyTorch / safetensors / ONNX | Traduccion par a par, no transliteracion pura |
| ai4bharat IndicTrans2 (variantes pequenas) | ~33-300 M | ~256 tokens | MIT (segun variante) | PyTorch | Enfocado en idiomas de la India, no 33 idiomas globales |
| No disponible | - | - | - | - | No se han identificado transliteradores ONNX INT8 directamente comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: al ser un encoder-decoder de transliteracion, puede producir romanizaciones incorrectas o inconsistentes en nombres propios, prestamos y palabras fuera de dominio; no hay evaluacion publicada.
- Limitaciones de contexto e idioma: la longitud maxima de contexto no esta especificada, lo que impide garantizar el comportamiento con entradas largas. Los 33 idiomas no se enumeran, por lo que no se puede verificar cobertura concreta.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones siempre que se conserve el aviso de licencia y se documenten cambios; los hashes proporcionados por el autor resultan utiles para verificar el artefacto original.
- Caveats para produccion: el modelo no documenta versionado de API, no tiene datos de rendimiento ni evaluaciones, y presenta 0 descargas y 0 likes, por lo que conviene evaluar con datos propios antes de desplegarlo. El tamano de repo reportado (0,0 GB) no concuerda con los ~17 MB de ficheros declarados en la model card, detalle a tener en cuenta al descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmkarVahile/phravia-transliterator-33lang-v1-int8
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
