# Nivoraq/en-tr-onnx

## Resumen

Nivoraq/en-tr-onnx es una conversion a ONNX con cuantizacion de 8 bits del modelo de traduccion automatica Helsinki-NLP/opus-mt-tc-big-en-tr, desarrollado originalmente por el grupo de Tecnologia del Lenguaje de la Universidad de Helsinki (Jorg Tiedemann y colaboradores) en el marco de los proyectos OPUS-MT y Tatoeba-Challenge. El modelo traduce exclusivamente de ingles a turco y se distribuye como artefacto ONNX listo para inferencia con ONNX Runtime, lo que elimina la dependencia de PyTorch en produccion.

La relevancia de esta copia radica en su empaquetado: pesos en formato ONNX con cuantizacion dinamica de 8 bits (task text2text-generation-with-past, es decir, con cache de atencion para decodificacion autoregresiva) y las dos vocabularios SentencePiece fusionados en un unico tokenizer.json sin alterar piezas ni puntuaciones. Esto facilita el despliegue en entornos con recursos limitados o en stacks no basados en Python/PyTorch.

Se trata de un transformer encoder-decoder de traduccion, sin datos publicos sobre numero exacto de parametros en la informacion disponible, con licencia CC BY 4.0 que permite uso comercial con atribucion. El modelo base pertenece a la familia opus-mt-tc-big, entrenada sobre OPUS/Tatoeba-Challenge con retrotraducciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia OPUS-MT, Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX Runtime dynamic quantization a 8 bits (int8) |
| Idiomas soportados | ingles (en) y turco (tr); direccion unica en → tr |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (task text2text-generation-with-past) + tokenizer.json |

## Arquitectura y entrenamiento

El modelo original es un transformer encoder-decoder de traduccion de la familia OPUS-MT, construido sobre la arquitectura Marian y entrenado con los datos de OPUS y del Tatoeba Translation Challenge (opusTCv20210807) complementados con retrotraducciones. La variante "tc-big" corresponde al tamano grande de la familia. No se dispone en la informacion proporcionada del numero exacto de parametros, tokens de entrenamiento ni detalles de composicion del dataset mas alla de la mencion a OPUS/Tatoeba-Challenge.

Esta copia concreta no reentrena el modelo: convierte los pesos a ONNX con la tarea text2text-generation-with-past (incluyendo cache de atencion para generacion autoregresiva) y aplica cuantizacion dinamica de 8 bits de ONNX Runtime. Las dos vocabularios SentencePiece originales se consolidan en un unico tokenizer.json conservando piezas y puntuaciones. El autor advierte que la cuantizacion puede alterar ligeramente las traducciones respecto al modelo original.

## Capacidades

- Traduccion automatica unidireccional de ingles a turco.
- Generacion de texto seq2seq con decodificacion autoregresiva y cache de atencion (past key values).
- Inferencia sin PyTorch mediante ONNX Runtime.
- No soporta tool calling ni function calling.
- No incorpora modo de razonamiento, vision ni audio.
- No es un modelo conversacional ni de agentes; no soporta multi-step reasoning.
- Cobertura linguistica limitada a los dos idiomas declarados (en, tr).

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias de ingles a turco en pipelines por lotes, aprovechando el formato ONNX para ejecucion en servidores sin GPU o con GPU modestas.
- Localizacion de interfaces y cadenas de producto: integrado en un pipeline de CI/CD que traduzca ficheros de recursos (JSON, YAML) del ingles al turco antes de cada release.
- Subtitulado y post-edicion: traduccion de subtitulos o transcripciones en ingles al turco como primer paso, con revision humana posterior dado el riesgo de errores.
- Atencion al cliente en turco: traduccion de mensajes entrantes en ingles a turco para agentes que trabajen en ese idioma, con la salvedad de que no es un modelo conversacional.
- Procesamiento de corpus y analisis: traduccion masiva de articulos o reseñas en ingles para su analisis en turco, beneficiandose de la cuantizacion int8 para alto throughput.
- Despliegue en edge o entornos embebidos: al ser ONNX int8, puede ejecutarse en dispositivos con recursos limitados donde instalar PyTorch no es viable.
- Traduccion en aplicaciones de escritorio o moviles: el artefacto ONNX se integra en runtimes ligeros (ONNX Runtime Mobile) para traduccion offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al ser un modelo de traduccion de tamano "big" cuantizado a int8, la huella es reducida y probablemente inferior a unos pocos GB, pero no se confirma en la informacion.
- GPU recomendadas: no disponible. Por su naturaleza, deberia funcionar en GPUs consumer (por ejemplo, RTX 3060 en adelante) e incluso en CPU.
- Cabe en GPU consumer: previsiblemente si, dado el formato int8 y la tarea de traduccion, aunque no se aportan cifras.
- Opciones de despliegue: ONNX Runtime (principal), con soporte para CPU y GPU; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nivoraq/en-tr-onnx | no disponible | no disponible | en → tr | CC BY 4.0 | ONNX int8 |
| Helsinki-NLP/opus-mt-tc-big-en-tr | no disponible | no disponible | en → tr | CC BY 4.0 | PyTorch (safetensors/bin) |
| Helsinki-NLP/opus-mt-en-tr | no disponible | no disponible | en → tr | CC BY 4.0 | PyTorch |

La diferencia principal frente al modelo base es el formato (ONNX int8 frente a PyTorch) y la consolidacion del tokenizer; el rendimiento de traduccion deberia ser muy similar, con posibles variaciones menores por la cuantizacion.

## Limitaciones y advertencias

- Solo traduce de ingles a turco; no soporta la direccion inversa ni otros pares de idiomas.
- La cuantizacion a 8 bits puede introducir cambios en las traducciones respecto al modelo original.
- Riesgo de alucinacion y de traducciones incorrectas, especialmente en dominios especializados o textos largos; el autor lo advierte explicitamente.
- No es un modelo conversacional ni soporta instrucciones; su uso esta restringido a traduccion.
- Licencia CC BY 4.0: permite uso comercial pero exige atribucion a Helsinki-NLP y a los autores originales (Tiedemann y Thottingal; Tiedemann).
- Los autores del modelo original no respaldan esta copia, segun indica el propio autor de la conversion.
- Se desconoce la longitud de contexto soportada, lo que limita la planificacion de traduccion de documentos largos sin fragmentacion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Nivoraq/en-tr-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- OPUS: https://opus.nlpl.eu/
- Cita OPUS-MT: Tiedemann y Thottingal, "OPUS-MT" (EAMT 2020)
- Cita Tatoeba-Challenge: Tiedemann, "The Tatoeba Translation Challenge" (WMT 2020)
