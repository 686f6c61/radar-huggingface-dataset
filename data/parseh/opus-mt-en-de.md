# parseh/opus-mt-en-de

## Resumen

`parseh/opus-mt-en-de` es una conversión a ONNX e cuantización a int8 del modelo de traducción automática OPUS-MT en dirección inglés → alemán, desarrollado originalmente por Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT y el Tatoeba Translation Challenge. El autor de esta ficha, `parseh`, no ha reentrenado ni ajustado los pesos: se limita a convertir el release nativo `opusTCv20210807+bt-2021-12-08.zip` a PyTorch mediante el conversor Marian de `transformers`, exportarlo a ONNX con `optimum` (opset 17, decodificador fusionado) y cuantizarlo dinámicamente a 8 bits para ONNX Runtime.

El modelo está pensado para ejecutarse en el traductor de la aplicación Parseh en Android sobre ONNX Runtime, lo que explica su empaquetado compacto (0,4 GB en el repositorio) y la separación en dos grafos: `encoder_model.int8.onnx` (143,9 MB) y `decoder_model_merged.int8.onnx` (237,0 MB). Es, por tanto, una pieza de infraestructura de despliegue más que un modelo nuevo: un Marian de 6 capas en el decodificador con 16 cabezas de 64 dimensiones, contexto de origen de hasta 512 tokens y búsqueda por defecto con beam 6.

Su relevancia es práctica: ofrece traducción inglés-alemán de calidad OPUS-MT en un formato ejecutable en CPU y dispositivos móviles sin dependencias de PyTorch, bajo licencia CC-BY-4.0. No obstante, conviene subrayar que el autor declara explícitamente que no se ha realizado ninguna medición de calidad de traducción, solo una comprobación de que la inferencia produce salida no vacía y estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (6 capas en el decodificador, 16 cabezas de 64 dimensiones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de origen (`max_length` del modelo fuente) |
| Tipos de cuantizacion | int8 dinámica (pesos QUInt8, por canal, subgrafos incluidos) para ONNX Runtime |
| Idiomas soportados | en (origen), de (destino) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder y decoder fusionado, ambos int8); tokenizador SentencePiece (`source.spm`, `target.spm`) y `vocab.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder-decoder de Marian, el framework de traducción de Helsinki-NLP. El decodificador tiene 6 capas con 16 cabezas de atención de dimensión 64, y el grafo exportado usa un decodificador fusionado (`decoder_model_merged`) que cubre tanto el paso inicial sin caché como los pasos posteriores con `past_key_values`. El tokenizador es SentencePiece, con modelos separados para origen y destino, y el vocabulario se mapea a través de `vocab.json`. El decodificador arranca con el token de padding (id 65000), que debe excluirse de la selección en cada paso, y la generación se detiene en `</s>` (id 0) o al alcanzar el límite de longitud.

No hay entrenamiento ni ajuste fino en esta ficha: los pesos son los del release `opusTCv20210807+bt-2021-12-08` de Helsinki-NLP, entrenado con datos OPUS/Tatoeba según la model card original (composición exacta del dataset no disponible en la información proporcionada). La única transformación es la exportación a ONNX con `optimum` (exportador `text2text-generation-with-past`, opset 17) y la cuantización dinámica de ONNX Runtime. Las herramientas declaradas son huggingface-hub 0.36.2, numpy 2.5.5, onnx 1.23.2, onnxruntime 1.32.0, optimum 2.1.0, optimum-onnx 0.1.0, sentencepiece 0.2.3, torch 2.9.1+cpu y transformers 4.57.6. La verificación realizada por el autor se limita a una frase corta por dirección con decodificación greedy, comprobando que la salida está en el alfabeto destino, es idéntica en dos ejecuciones, no contiene el token de padding y ocupa una sola línea no vacía.

## Capacidades

- Traducción automática directa inglés → alemán, con salida en el alfabeto alemán.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch en tiempo de inferencia.
- Decodificación con caché de clave/valor (decodificador fusionado), lo que reduce el coste por paso en secuencias largas.
- Búsqueda configurable: el modelo fuente usa beam 6 por defecto; el autor verificó con greedy.
- Tokenizador SentencePiece empaquetado, con vocabulario y modelos de origen y destino incluidos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada a un único par de idiomas; no es un modelo multilingüe con tokens de destino `>>xx<<` en esta release (la model card menciona la convención general, pero la dirección es solo en-de).

## Casos de uso

- Traducción integrada en aplicaciones Android: el paquete ONNX int8 y la ejecución sobre ONNX Runtime permiten incorporar traducción inglés-alemán offline en la app Parseh sin servidor ni GPU, con un peso de repositorio de 0,4 GB.
- Preprocesado de documentación técnica: traducir manuales, README o notas de versión de inglés a alemán en pipelines por lotes, aprovechando el contexto de 512 tokens para párrafos completos.
- Localización de interfaces y cadenas de texto: traducir catálogos de mensajes cortos con latencia baja en CPU, donde un modelo Marian cuantizado es suficiente y el coste de infraestructura es mínimo.
- Servicio de traducción de bajo coste en servidores sin GPU: desplegar el par de grafos ONNX con ONNX Runtime en contenedores CPU para atender peticiones de traducción de frases sueltas o párrafos.
- Traducción en el navegador o en el borde: al ser ONNX, puede ejecutarse con `onnxruntime-web` en clientes, útil para prototipos de traducción sin backend.
- Generación de datos sintéticos para evaluación: producir traducciones de referencia aproximadas en inglés-alemán para pruebas de pipelines de NLP, siempre que no se requiera calidad de publicación.
- Traducción de correspondencia y correo electrónico: frases y párrafos de longitud media dentro del límite de 512 tokens, con salida directa en alemán.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la comprobación realizada no es una medición de calidad de traducción y que no se hizo ninguna. No se dispone de BLEU, chrF, MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal (ejecución en CPU); en GPU, los grafos int8 ocupan aproximadamente 381 MB en disco (143,9 MB encoder + 237,0 MB decoder), más el estado de ejecución y las cachés de atención.
- GPU recomendadas: no disponibles; el autor verificó únicamente con ONNX Runtime 1.32.0 en CPU (Python). Cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT) podría ejecutarlo, pero no hay datos de rendimiento.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque no se han publicado pruebas en RTX 4090, RTX 3060 u otras.
- Opciones de despliegue: ONNX Runtime (principal, verificado), `onnxruntime-web` para navegador, y potencialmente servidores de inferencia compatibles con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles. Solo se sabe que la verificación fue con decodificación greedy y una frase corta por dirección.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `parseh/opus-mt-en-de` | no disponible | 512 | en→de | CC-BY-4.0 | ONNX int8 | Conversión cuantizada de OPUS-MT, orientada a ONNX Runtime y Android |
| Helsinki-NLP `opus-mt-en-de` (original) | no disponible | 512 | en→de | CC-BY-4.0 | PyTorch/safetensors | Modelo fuente sin cuantizar; requiere `transformers` y PyTorch |
| Otros OPUS-MT en-de del Tatoeba Challenge | no disponible | 512 | en→de | CC-BY-4.0 | PyTorch | Variantes de entrenamiento del mismo proyecto; calidad variable según release |

La comparación con alternativas de la misma categoría (por ejemplo, modelos NLLB o M2M100) no está disponible en la información proporcionada, y no se han publicado métricas que permitan situar este modelo frente a ellos.

## Limitaciones y advertencias

- Solo traduce inglés → alemán; no cubre la dirección inversa ni otros pares de idiomas.
- El autor no ha medido la calidad de traducción; la verificación se limita a comprobar que la salida es estable, no vacía y en el alfabeto correcto. No debe asumirse calidad de producción sin evaluación propia.
- Riesgo de alucinación y de traducciones literales en frases ambiguas, dominios especializados o terminología técnica, inherente a un modelo Marian de tamaño moderado.
- Límite de 512 tokens de origen; textos más largos deben segmentarse.
- La cuantización int8 dinámica puede degradar ligeramente la calidad respecto al modelo original en PyTorch; no se ha cuantificado esa pérdida.
- El token de padding (id 65000) debe excluirse explícitamente de la selección en cada paso; de lo contrario, la generación puede romperse.
- La licencia CC-BY-4.0 exige atribución a Helsinki-NLP y al proyecto OPUS-MT/Tatoeba; es compatible con uso comercial siempre que se mantenga la atribución y se indiquen los cambios.
- Esta conversión no está respaldada por Helsinki-NLP, según declara el propio autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-en-de
- Release original de OPUS-MT/Tatoeba-MT: https://object.pouta.csc.fi/Tatoeba-MT-models/eng-deu/opusTCv20210807+bt-2021-12-08.zip
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Artículo OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61
- Artículo Tatoeba Translation Challenge (WMT 2020): https://aclanthology.org/2020.wmt-1.139
- European Language Grid, proyecto piloto 2866: https://live.european-language-grid.eu/catalogue/#/resource/projects/2866
- Proyecto FoTran: https://www.helsinki.fi/en/researchgroups/natural-language-understanding-with-cross-lingual-grounding
