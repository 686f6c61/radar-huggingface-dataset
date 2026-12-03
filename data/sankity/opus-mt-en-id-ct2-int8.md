# sankity/opus-mt-en-id-ct2-int8

## Resumen
`sankity/opus-mt-en-id-ct2-int8` es un artefacto de traducción automática inglés→indonesio en formato CTranslate2 int8, convertido a partir del checkpoint `Helsinki-NLP/opus-mt-en-id` del proyecto OPUS-MT de la Universidad de Helsinki. No se trata de un modelo nuevo: los pesos subyacentes son los mismos del checkpoint original, únicamente recomprimidos a cuantización int8 para reducir el tamaño y acelerar la inferencia en CPU. El repositorio ocupa aproximadamente 0,1 GB y el binario principal `model.bin` pesa 74.261.035 bytes.

El modelo resuelve un caso de uso muy concreto: desplegar traducción EN→ID en entornos con recursos limitados, sin GPU y con latencia baja. Al estar en formato CTranslate2, se integra directamente con el runtime de CTranslate2 y permite ejecución multihilo en CPU con beam search configurable. La arquitectura de origen es un transformer de tipo `transformer-align` con tokenización SentencePiece, entrenado sobre datos OPUS.

La relevancia actual es acotada pero clara: para pipelines de traducción de alto volumen en CPU, un modelo int8 de 74 MB con latencia media de 46,6 ms por frase (4 hilos, beam 1) es una opción práctica y de licencia permisiva. La model card documenta hashes SHA256 de todos los ficheros y una validación sobre 30 pares de frases, lo que facilita la reproducibilidad y la verificación de integridad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `transformer-align` (OPUS-MT), tokenizacion SentencePiece |
| Parametros totales | no disponible (no declarado en la model card) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | ingles (origen) e indonesio (destino) |
| Licencia | Apache-2.0 (la model card de Helsinki-NLP la declara; el proyecto OPUS-MT tambien describe sus modelos publicos como CC BY 4.0, discrepancia registrada por el autor) |
| Formato de pesos | CTranslate2 (`model.bin`), mas `source.spm`, `target.spm`, `vocab.json`, `shared_vocabulary.json` y `config.json` |
| Tamano del repositorio | 0,1 GB |
| Herramienta de conversion | `ct2-transformers-converter` de CTranslate2 4.9.1 |
| Checkpoint de origen | `Helsinki-NLP/opus-mt-en-id` (OPUS-MT `opus-2019-12-18.zip`) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer de traducción de tipo `transformer-align`, el formato estándar de los modelos OPUS-MT publicados por la Universidad de Helsinki. Utiliza tokenización SentencePiece con modelos separados para origen (`source.spm`, 795.925 bytes) y destino (`target.spm`, 800.687 bytes), y un vocabulario compartido (`shared_vocabulary.json`, 994.511 bytes). El checkpoint original corresponde al paquete `opus-2019-12-18.zip` del repositorio OPUS-MT para el par en-id.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; la model card no los documenta. El proceso aplicado en este repositorio es exclusivamente una conversión de formato y cuantización: `ct2-transformers-converter` con `--quantization int8`, copiando los ficheros SentencePiece y el vocabulario. No hay reentrenamiento ni ajuste fino. La innovación técnica es, por tanto, la propia cuantización int8 en CTranslate2, que reduce el peso del binario a 74 MB y habilita inferencia eficiente en CPU multihilo.

## Capacidades
- Traducción de texto inglés→indonesio, tarea única del modelo.
- Ejecución en CPU con CTranslate2, con beam search configurable (la validación usa beam 1).
- Procesamiento por frases con terminación explícita de tokens de origen mediante `</s>` y sin prefijo de destino.
- Tokenización SentencePiece integrada para ambos lados del par de idiomas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Capacidad multilingüe limitada estrictamente al par EN→ID; no traduce otros idiomas.

## Casos de uso
- Traducción de documentación técnica EN→ID en pipelines por lotes: el modelo procesa frases de forma independiente y puede encadenarse en scripts de preprocesado que segmenten párrafos, traduzcan y recompongan; el tamaño de 74 MB permite ejecutarlo en contenedores ligeros sin GPU.
- Localización de interfaces y cadenas de aplicación: con latencia media de 46,6 ms por frase en CPU de 4 hilos, es viable traducir catálogos de cadenas de UI en tiempo de build sin añadir dependencias de GPU.
- Atención al cliente en indonesio sobre contenido generado en inglés: se puede usar como capa de traducción previa o posterior a un LLM, traduciendo respuestas o consultas de forma determinista y con licencia permisiva.
- Moderación de contenido y análisis de sentimiento en mercados indonesios: traducción EN→ID de taxonomías, etiquetas y guías para que los sistemas de clasificación operen sobre texto localizado.
- Generación de subtítulos y transcripciones: traducción de subtítulos en formato SRT/VTT segmento a segmento, aprovechando la baja latencia y la independencia entre frases.
- Investigación en traducción automática de bajo recursos: el artefacto sirve como baseline reproducible en formato CTranslate2 para comparar con modelos OPUS-MT sin cuantizar o con otras cuantizaciones, gracias a los hashes SHA256 documentados.
- Despliegue en dispositivos edge o servidores sin acelerador: al ser int8 y ejecutarse en CPU, encaja en entornos con restricciones de memoria y sin GPU disponible.

## Benchmarks y rendimiento
La model card reporta una validación propia sobre 30 pares de frases EN→ID cuidados manualmente, en CPU, 4 hilos, beam 1, tokens de origen terminados en `</s>` y sin prefijo de destino:

| Metrica | Valor |
|---|---|
| chrF | 87,9 |
| Latencia media por frase | 46,6 ms |
| Latencia p95 por frase | 57,0 ms |
| Conjunto de evaluacion | 30 pares EN→ID curados manualmente |
| Hardware | CPU, 4 hilos |
| Beam | 1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU sobre WMT, etc.) en la información disponible. Los datos anteriores son una validación interna del autor, no una evaluación sobre un conjunto público reconocido.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU. En GPU, el binario int8 de 74 MB ocupa una fracción mínima de memoria, pero no se documentan requisitos específicos.
- GPU recomendadas: no disponibles; el artefacto está optimizado para CPU mediante CTranslate2.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el requisito práctico es memoria RAM suficiente para el runtime y el binario (del orden de cientos de MB).
- Opciones de despliegue: CTranslate2 (runtime nativo), con integración en servidores de traducción propios. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es CTranslate2 y no GGUF ni safetensors.
- Latencia y throughput: latencia media de 46,6 ms por frase y p95 de 57,0 ms en CPU de 4 hilos con beam 1, según la validación del autor. El throughput agregado no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `sankity/opus-mt-en-id-ct2-int8` | no disponible | no disponible | CTranslate2 int8 | Apache-2.0 / CC BY 4.0 (discrepancia registrada) | 74 MB, latencia 46,6 ms/frase en CPU 4 hilos, chrF 87,9 en 30 frases |
| `Helsinki-NLP/opus-mt-en-id` | no disponible | no disponible | safetensors/PyTorch | Apache-2.0 (declarada) | Checkpoint original sin cuantizar; mayor peso y dependencia de PyTorch |
| OPUS-MT en-id sin cuantizar en CTranslate2 (float32/float16) | no disponible | no disponible | CTranslate2 | Apache-2.0 / CC BY 4.0 | Misma calidad esperada, mayor tamaño y menor velocidad en CPU que la versión int8 |
| NLLB-200 (variantes pequeñas) | no disponible | no disponible | safetensors | CC BY-NC 4.0 en varias variantes | Multilingüe, pero con restricciones de uso comercial; la model card indica que este artefacto no usa pesos NLLB |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer diferencias de calidad entre estas alternativas.

## Limitaciones y advertencias
- Modelo de un solo par de idiomas (EN→ID); no traduce otros idiomas ni direcciones inversas.
- No es un modelo nuevo: la calidad es la del checkpoint `Helsinki-NLP/opus-mt-en-id`; la cuantización int8 puede introducir degradación menor no cuantificada en la model card.
- La validación se limita a 30 pares de frases curados manualmente; no hay evaluación sobre conjuntos públicos amplios, por lo que la generalización a dominios especializados no está demostrada.
- Riesgo de alucinación y de traducciones literales en terminología técnica, nombres propios y expresiones idiomáticas, habitual en modelos OPUS-MT de tamaño reducido.
- Discrepancia de licencia: la model card de Helsinki-NLP declara Apache-2.0, mientras que el proyecto OPUS-MT describe sus modelos públicos como CC BY 4.0. El autor registra la discrepancia sin resolverla; conviene verificar antes de uso comercial.
- Requiere atribución a OPUS-MT (Universidad de Helsinki) donde sea aplicable la CC BY 4.0.
- El formato CTranslate2 limita el despliegue a ese runtime; no es directamente cargable en transformers, llama.cpp u Ollama.
- No dispone de soporte de tool calling, agentes ni multimodalidad; no debe emplearse en esos escenarios.
- La longitud de contexto no está documentada; para textos largos conviene segmentar en frases.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sankity/opus-mt-en-id-ct2-int8
- Checkpoint de origen: https://huggingface.co/Helsinki-NLP/opus-mt-en-id
- Paquete OPUS-MT original: https://object.pouta.csc.fi/OPUS-MT-models/en-id/opus-2019-12-18.zip
- Proyecto OPUS-MT (Universidad de Helsinki): https://github.com/Helsinki-NLP/OPUS-MT
- CTranslate2: https://github.com/OpenNMT/CTranslate2
