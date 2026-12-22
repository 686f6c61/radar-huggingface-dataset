# sankity/opus-mt-ru-en-ct2-int8

## Resumen

`sankity/opus-mt-ru-en-ct2-int8` es un artefacto convertido del modelo de traducción automática `Helsinki-NLP/opus-mt-ru-en` (familia OPUS-MT, Universidad de Helsinki) a formato CTranslate2 con cuantización int8. No se trata de un modelo nuevo, sino de los mismos pesos upstream optimizados para inferencia en CPU mediante el motor CTranslate2, lo que reduce el tamaño del fichero de pesos a unos 78 MB (`model.bin`) y permite ejecutar la traducción ruso→inglés con latencias de decenas de milisegundos por frase en CPU.

El modelo original es un transformer encoder-decoder con tokenización SentencePiece, entrenado con el corpus OPUS para el par de idiomas ruso-inglés. La conversión conserva los ficheros `source.spm`, `target.spm` y el vocabulario compartido, de modo que el pipeline es autocontenido: basta con cargar el `model.bin` y los tokenizadores en CTranslate2 o en librerías compatibles.

Su relevancia práctica es acotada pero clara: sirve como pieza de traducción ligera y desplegable en entornos sin GPU, con licencia permisiva CC BY 4.0 y trazabilidad completa de los ficheros (hashes SHA256 publicados). El repositorio tiene un tamaño total de 0,1 GB y apenas 31 descargas, por lo que se trata de un artefacto de nicho con poca validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | ruso (origen) → ingles (destino) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), SentencePiece (`source.spm`, `target.spm`), JSON de vocabulario |

## Arquitectura y entrenamiento

El modelo upstream `Helsinki-NLP/opus-mt-ru-en` es un transformer estándar de tipo encoder-decoder con tokenización SentencePiece, entrenado dentro del proyecto OPUS-MT de la Universidad de Helsinki sobre corpus paralelos agregados del ecosistema OPUS (correspondiente al paquete `opus-2020-02-26.zip`). El artefacto aquí publicado no reentrena ni modifica los pesos: aplica `ct2-transformers-converter` (CTranslate2 4.9.4) con `--quantization int8` y copia los ficheros de tokenización (`source.spm`, `target.spm`, `vocab.json`).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si el modelo upstream empleó técnicas de ajuste adicional como RLHF o DPO; la model card del artefacto convertido no los documenta. La innovación técnica del artefacto es exclusivamente la cuantización int8 para CTranslate2, que reduce el peso de los pesos a ~78 MB y habilita inferencia eficiente en CPU.

## Capacidades

- Traducción automática de texto ruso a inglés (pipeline `translation`).
- Tokenización SentencePiece integrada mediante `source.spm` y `target.spm`.
- Inferencia en CPU con CTranslate2 (validada por el autor con 4 hilos y beam 1).
- Ejecución autocontenida: el repositorio incluye pesos, tokenizadores y vocabularios.
- No soporta tool calling, function calling ni agentes.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No soporta visión, audio ni modalidades distintas de texto.
- Capacidad multilingüe limitada al par ruso→inglés; no se declaran otros idiomas.

## Casos de uso

- Traducción por lotes de documentos rusos en pipelines de datos: el modelo puede procesar ficheros de texto o subtítulos en CPU sin GPU, con un rendimiento de ~58 ms por frase en 4 hilos según la validación del autor, lo que permite traducir miles de frases por hora en una máquina convencional.
- Preprocesado para sistemas de búsqueda o análisis: normalizar contenido en ruso a inglés antes de indexarlo en un motor de búsqueda o pasarlo a un modelo de clasificación entrenado en inglés.
- Traducción en el borde (edge) o en contenedores ligeros: al ocupar ~78 MB en int8, cabe en imágenes Docker pequeñas y en dispositivos con recursos limitados donde no es viable cargar modelos mayores.
- Moderación de contenido multilingüe: traducir mensajes en ruso a inglés para aplicar filtros o clasificadores existentes en inglés, reduciendo la necesidad de modelos específicos por idioma.
- Localización de soporte técnico: traducir tickets o correos de usuarios rusos a inglés para que el equipo de soporte los revise, con latencia baja por frase.
- Generación de subtítulos traducidos: integrar el modelo en un pipeline de transcripción (por ejemplo, ASR en ruso) seguido de traducción al inglés para publicar subtítulos en ambos idiomas.
- Evaluación comparativa de motores de traducción: usar este artefacto como baseline cuantizado en int8 frente a versiones fp32 o fp16 del mismo checkpoint para medir el impacto de la cuantización en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica proporcionada por el autor es una validación de latencia sobre 5 frases ruso→inglés en CPU con 4 hilos y beam 1: media de 58,4 ms por frase y p95 de 72,9 ms. No se reportan métricas de calidad como BLEU, COMET o chrF.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; en GPU el `model.bin` int8 ocupa ~78 MB, por lo que cabría en cualquier GPU con unos pocos cientos de MB libres.
- GPU recomendadas: no se especifican; el artefacto está pensado para CPU con CTranslate2.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (por ejemplo, GTX 1050, RTX 3060, RTX 4090), aunque el caso de uso principal es CPU.
- Opciones de despliegue: CTranslate2 (motor nativo), `ctranslate2` Python, servidores compatibles con CTranslate2; no se documenta compatibilidad con vLLM, llama.cpp ni Ollama (formatos distintos a GGUF).
- Latencia y throughput estimados: 58,4 ms por frase de media (p95 72,9 ms) en CPU con 4 hilos y beam 1, según la validación del autor sobre 5 frases.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `sankity/opus-mt-ru-en-ct2-int8` | no disponible | no disponible | ru→en | CC BY 4.0 | CTranslate2 int8 |
| `Helsinki-NLP/opus-mt-ru-en` | no disponible | no disponible | ru→en | CC BY 4.0 | PyTorch / safetensors |
| `facebook/nllb-200-distilled-600M` | 600M | no disponible | multilingüe (200 idiomas) | CC BY-NC 4.0 | PyTorch |
| `Helsinki-NLP/opus-mt-en-ru` | no disponible | no disponible | en→ru | CC BY 4.0 | PyTorch |

La diferencia principal frente al checkpoint original de Helsinki-NLP es el formato y la cuantización: el artefacto de `sankity` está optimizado para CTranslate2 int8 y CPU, mientras que el upstream se distribuye en formato PyTorch. Frente a NLLB-200 distilled, el modelo OPUS-MT es mucho más pequeño y de licencia comercial permisiva (CC BY 4.0 frente a CC BY-NC 4.0), pero cubre un único par de idiomas.

## Limitaciones y advertencias

- Es un artefacto derivado, no un modelo nuevo: cualquier limitación del checkpoint `Helsinki-NLP/opus-mt-ru-en` se hereda íntegramente.
- No se documentan sesgos específicos del modelo en la información disponible; al ser un modelo entrenado con corpus OPUS, es esperable que refleje los sesgos de dichos corpus.
- Riesgo de alucinación en traducción: como todo modelo seq2seq, puede producir traducciones fluidas pero incorrectas en frases ambiguas, nombres propios o terminología especializada.
- La validación publicada se limita a 5 frases, lo que no permite extraer conclusiones robustas sobre calidad ni sobre comportamiento en dominios concretos.
- La cuantización int8 puede introducir una pérdida de calidad frente al checkpoint fp32 original; no se han publicado métricas que cuantifiquen esa degradación.
- Licencia CC BY 4.0: permite uso comercial con atribución a OPUS-MT (Universidad de Helsinki); es obligatorio conservar la atribución.
- Longitud de contexto no documentada: no se especifica el límite de tokens de entrada, lo que dificulta planificar el troceado de documentos largos.
- El repositorio tiene muy pocas descargas (31) y ningún "like", por lo que carece de validación comunitaria amplia.
- No se declara compatibilidad con ecosistemas como vLLM, llama.cpp u Ollama; el despliegue está atado a CTranslate2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sankity/opus-mt-ru-en-ct2-int8
- Checkpoint upstream: https://huggingface.co/Helsinki-NLP/opus-mt-ru-en
- Paquete OPUS-MT original: https://object.pouta.csc.fi/OPUS-MT-models/ru-en/opus-2020-02-26.zip
- Proyecto OPUS-MT (Universidad de Helsinki): no disponible en la información proporcionada
- CTranslate2: no disponible en la información proporcionada
