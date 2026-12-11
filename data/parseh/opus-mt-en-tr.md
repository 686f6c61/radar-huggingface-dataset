# parseh/opus-mt-en-tr

## Resumen

opus-mt-en-tr (parseh) es una conversión a ONNX con cuantización int8 del modelo de traducción automática Helsinki-NLP/opus-mt-tc-big-en-tr, desarrollado originalmente por el grupo de investigación Helsinki-NLP de la Universidad de Helsinki en el marco del proyecto OPUS-MT y del Tatoeba Translation Challenge. El modelo traduce exclusivamente de inglés a turco y emplea una arquitectura transformer encoder-decoder de tipo Marian, la misma familia que el resto de modelos OPUS-MT.

La aportación de parseh no es el entrenamiento ni el ajuste fino, sino el empaquetado: exporta los pesos originales a formato ONNX (opset 17) mediante el exportador de optimum y aplica cuantización dinámica de 8 bits para ONNX Runtime, con pesos QUInt8 por canal. El resultado son dos grafos —encoder y decoder merged— que suman aproximadamente 356 MB, lo que permite ejecutar la traducción en dispositivos con recursos limitados, como la aplicación Android Parseh para la que fue creado.

Es relevante para desarrolladores que necesiten un motor de traducción en-tr ligero, offline y sin dependencias de PyTorch, integrable directamente con ONNX Runtime. La licencia CC-BY-4.0 del modelo original se mantiene, y el autor advierte explícitamente de que la conversión no está avalada por Helsinki-NLP y de que no se ha medido la calidad de traducción de la versión cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), 6 capas de decoder, 16 cabezas de 64 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | max_length de generación 512 tokens (valor del modelo original) |
| Tipos de cuantizacion | int8 dinámica (QUInt8, por canal) para ONNX Runtime |
| Idiomas soportados | inglés (en) y turco (tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder_model.int8.onnx, decoder_model_merged.int8.onnx); tokenizadores SentencePiece (source.spm, target.spm) y vocab.json |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder de la familia Marian, en su variante "big" del Tatoeba Translation Challenge (opusTCv20210807+bt_transformer-big, release 2022-02-25). El decoder consta de 6 capas con 16 cabezas de atención de 64 dimensiones, y el modelo emplea tokenización SentencePiece con vocabularios separados para origen y destino. El token de pad del decoder tiene el id 57059 y el de fin de secuencia el id 43741; el token de desconocido es el 52508. La búsqueda por defecto del modelo original es beam search de anchura 4.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; la model card de esta conversión no los detalla y remite al modelo original de Helsinki-NLP. La innovación técnica de esta ficha es puramente de despliegue: exportación con optimum (tarea text2text-generation-with-past, decoder merged en un único grafo para todos los pasos), opset 17 y cuantización dinámica de ONNX Runtime con subgrafos incluidos. El decoder merged usa la rama `use_cache_branch` para alternar entre el primer paso (sin caché, con tensores past_key_values vacíos de forma [1, 16, 0, 64]) y los pasos posteriores con caché de auto-atención y cross-atención.

## Capacidades

- Traducción automática unidireccional de inglés a turco.
- Generación de texto condicionada a la tarea de traducción, sin capacidades generales de chat ni instrucciones.
- Tokenización SentencePiece con vocabularios de origen y destino independientes.
- Ejecución con caché KV (decoder merged) para generación autorregresiva eficiente.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU ni de PyTorch.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada estrictamente al par en-tr.

## Casos de uso

- Traducción offline en aplicaciones móviles: la conversión está pensada para la app Android Parseh con ONNX Runtime; los dos grafos int8 (aproximadamente 356 MB en total) caben en el almacenamiento de un dispositivo móvil y permiten traducir sin conexión.
- Traducción de documentación técnica en inglés a turco dentro de pipelines de CI/CD: al ser un modelo ONNX sin dependencias de PyTorch, puede integrarse en un script de publicación que traduzca READMEs o notas de versión antes del despliegue.
- Preprocesamiento de contenidos para usuarios turcos: traducción de titulares, descripciones de producto o metadatos de catálogo en lote, con la ventana de 512 tokens suficiente para párrafos cortos.
- Atención al cliente bilingüe: traducción de mensajes entrantes en inglés a turco para agentes que trabajan en turco, o de respuestas en turco a inglés, con latencia baja en CPU.
- Servicio de traducción en el borde (edge computing): despliegue en dispositivos con recursos limitados o en entornos sin acceso a la nube, usando ONNX Runtime en CPU.
- Investigación en traducción automática de bajo recursos: el par en-tr y la familia OPUS-MT son referencia habitual en experimentos de destilación, cuantización y evaluación de calidad frente a modelos mayores.
- Generación de subtítulos o transcripciones traducidas: para segmentos cortos de audio transcritos en inglés que deban mostrarse en turco, respetando el límite de 512 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la comprobación realizada se limita a verificar que la salida está en el alfabeto turco, es idéntica en dos ejecuciones, no contiene el token de pad y ocupa una sola línea no vacía; el autor afirma que no se realizó ninguna medición de calidad de traducción.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario previsto (CPU con ONNX Runtime); en GPU, los dos grafos int8 ocupan aproximadamente 356 MB de pesos, por lo que caben en cualquier GPU con 1-2 GB de memoria libre.
- GPU recomendadas: no se especifican; el modelo está validado con ONNX Runtime 1.32.0 en CPU (Python). Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo con holgura, pero no es el caso de uso declarado.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual, dado el tamaño reducido de los pesos.
- Opciones de despliegue: ONNX Runtime (validado), y en general cualquier runtime compatible con ONNX (por ejemplo, integraciones de ONNX en aplicaciones móviles). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y arquitectura.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| parseh/opus-mt-en-tr (esta ficha) | no disponible (base "big") | 512 tokens de generación | en → tr | CC-BY-4.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-big-en-tr | no disponible (base "big") | 512 tokens de generación | en → tr | CC-BY-4.0 | safetensors / PyTorch |
| Helsinki-NLP/opus-mt-en-tr (variante estándar) | no disponible | 512 tokens de generación | en → tr | CC-BY-4.0 | safetensors / PyTorch |
| NLLB-200 (variantes destiladas) | 600M / 1.3B / 3.3B en versiones destiladas | hasta 512 tokens | multilingüe (200 idiomas) | CC-BY-NC-4.0 en varias variantes | safetensors / PyTorch |

La comparación con NLLB-200 es orientativa: cubre muchos más idiomas, pero sus licencias restrictivas para uso comercial en varias variantes y su mayor tamaño la diferencian del propósito de esta conversión. Los datos de parámetros de las variantes OPUS-MT no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce de inglés a turco; no es un modelo multilingüe ni bidireccional.
- La cuantización int8 puede degradar la calidad de traducción respecto al modelo original; el autor no ha medido esa degradación.
- La model card advierte de que la conversión no está avalada por Helsinki-NLP.
- Riesgo de alucinación y de traducciones incorrectas en dominios especializados, frases largas o terminología técnica; no hay evaluación publicada que lo cuantifique.
- Límite de 512 tokens en la generación; los textos más largos deben segmentarse.
- La licencia CC-BY-4.0 exige atribución a Helsinki-NLP y permite uso comercial con esa condición; debe conservarse el aviso de licencia y la atribución del modelo original.
- El token de pad (id 57059) debe excluirse de la selección en cada paso; ignorarlo produce salidas corruptas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay historial de uso que respalde su robustez en producción.
- No se han publicado benchmarks ni evaluaciones de calidad; la validación se limita a comprobaciones de formato de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parseh/opus-mt-en-tr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Artículo OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61
- Artículo Tatoeba Translation Challenge (WMT 2020): https://aclanthology.org/2020.wmt-1.139
- European Language Grid: https://www.european-language-grid.eu/
- Proyecto piloto 2866 en ELG: https://live.european-language-grid.eu/catalogue/#/resource/projects/2866
- Proyecto FoTran: https://www.helsinki.fi/en/researchgroups/natural-language-understanding-with-cross-lingual-grounding
