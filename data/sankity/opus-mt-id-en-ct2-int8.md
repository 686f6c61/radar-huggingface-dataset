# sankity/opus-mt-id-en-ct2-int8

## Resumen

`opus-mt-id-en-ct2-int8` es un artefacto de traducción automática indonesio → inglés en formato CTranslate2 con cuantización int8, derivado del checkpoint original `Helsinki-NLP/opus-mt-id-en` del proyecto OPUS-MT de la Universidad de Helsinki. No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión de los mismos pesos upstream a un formato optimizado para inferencia en CPU, realizada con `ct2-transformers-converter` de CTranslate2 4.9.1. El autor del artefacto es el usuario `sankity`, y el repositorio ocupa aproximadamente 0,1 GB.

El modelo subyacente emplea la arquitectura `transformer-align` de OPUS-MT con tokenización SentencePiece, un diseño encoder-decoder clásico orientado a traducción neuronal de alta eficiencia. La conversión a int8 reduce el peso del binario principal a unos 74 MB, lo que lo hace apto para despliegues en entornos con recursos limitados, servicios de traducción de alto volumen en CPU o aplicaciones embebidas.

Su relevancia práctica radica en que ofrece un pipeline de traducción listo para producción con CTranslate2, un runtime que prioriza velocidad en CPU mediante cuantización y gestión eficiente de memoria, sin necesidad de GPU. La validación publicada por el autor reporta un chrF de 87,4 sobre 30 pares de frases curados manualmente, con una latencia media de 52,4 ms por frase en CPU con 4 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (`transformer-align`, OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | indonesio (origen) → inglés (destino) |
| Licencia | Apache-2.0 (con discrepancia documentada frente a CC BY 4.0 de OPUS-MT) |
| Formato de pesos | CTranslate2 (`model.bin`), SentencePiece (`source.spm`, `target.spm`), JSON de vocabulario |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `transformer-align` de OPUS-MT, un transformer encoder-decoder con alineación de atención supervisada, tokenización SentencePiece y vocabulario compartido. Los pesos provienen del paquete `opus-2019-12-18.zip` publicado por el proyecto OPUS-MT, que entrena modelos de traducción sobre corpus paralelos del proyecto OPUS. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni la aplicación de RLHF o DPO en la información proporcionada.

La innovación técnica de este artefacto no reside en el modelo en sí, sino en la conversión a CTranslate2 con cuantización int8, que reduce el tamaño del binario a 74.261.035 bytes y habilita inferencia rápida en CPU. La conversión se realizó con el comando documentado en la model card, copiando los ficheros `source.spm`, `target.spm` y `vocab.json`. El repositorio incluye hashes SHA256 de cada fichero para verificación de integridad. No se emplean pesos de NLLB.

## Capacidades

- Traducción de texto de indonesio a inglés, tarea única del pipeline `translation`.
- Tokenización SentencePiece con modelos de origen y destino separados.
- Inferencia en CPU con CTranslate2, incluyendo decodificación con beam search configurable (la validación usa beam 1).
- Gestión de frases individuales con terminación explícita mediante `</s>` en los tokens de origen.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al par indonesio-inglés; no se documentan otros pares.

## Casos de uso

- Traducción por lotes de documentación técnica: el modelo procesa frases de forma independiente con latencia de ~52 ms por frase en CPU de 4 hilos, adecuado para pipelines que traducen manuales o documentación de productos desde indonesio a inglés sin GPU.
- Servicio de traducción de bajo coste en producción: al ocupar 0,1 GB y ejecutarse en CPU, puede desplegarse en contenedores pequeños o funciones serverless para atender picos de tráfico de traducción sin aprovisionar GPU.
- Preprocesamiento de datos para NLP: traducción de corpus indonesios a inglés antes de alimentar modelos de análisis de sentimiento, clasificación o búsqueda semántica entrenados principalmente en inglés.
- Atención al cliente en mercados indonesios: traducción en tiempo real de mensajes de usuarios indonesios a inglés para agentes o sistemas que operan en inglés, con latencia inferior a 65 ms en el percentil 95.
- Localización de contenido web y aplicaciones: integración en pipelines de CI/CD que traduzcan cadenas de interfaz o contenido editorial desde indonesio a inglés de forma automatizada.
- Investigación en traducción automática: uso como línea base ligera y reproducible para comparar con modelos más grandes o para estudiar el impacto de la cuantización int8 en calidad de traducción, dado que se documentan hashes y parámetros de conversión.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| chrF | 87,4 | 30 pares de frases ID→EN curados manualmente |
| Latencia media por frase | 52,4 ms | CPU, 4 hilos, beam 1 |
| Latencia p95 por frase | 64,4 ms | CPU, 4 hilos, beam 1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WMT) en la información disponible. Los datos anteriores proceden de la validación del propio autor y no son directamente comparables con evaluaciones sobre conjuntos de test públicos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU.
- Tamaño en disco: ~0,1 GB en total; el binario principal `model.bin` ocupa 74,3 MB.
- GPU recomendadas: no aplica; el formato CTranslate2 int8 está optimizado para CPU.
- Cabe en cualquier equipo consumer: sí, incluidos portátiles y dispositivos de gama baja, dado su tamaño reducido.
- Opciones de despliegue: CTranslate2 (runtime nativo), así como servidores compatibles con CTranslate2 como `ctranslate2-server` o integraciones en Python mediante la API de CTranslate2. No se distribuye en formato GGUF ni está pensado para llama.cpp u Ollama, al ser un modelo encoder-decoder de traducción.
- Latencia y throughput: 52,4 ms de media y 64,4 ms en p95 por frase con 4 hilos y beam 1; el throughput escalará con el número de hilos y el tamaño de lote, aunque no se documentan cifras de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-id-en-ct2-int8` | no disponible | no disponible | CTranslate2 int8 | Apache-2.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-id-en` | no disponible | no disponible | PyTorch/safetensors | Apache-2.0 / CC BY 4.0 | Hugging Face |
| NLLB-200 (variante ID→EN) | no disponible | no disponible | PyTorch | CC BY-NC 4.0 | Hugging Face |

La comparación directa con el checkpoint upstream `Helsinki-NLP/opus-mt-id-en` es la más relevante: comparten pesos, pero el artefacto CTranslate2 int8 ofrece menor tamaño y mayor velocidad en CPU a costa de una posible pérdida de calidad por cuantización, no cuantificada en la información disponible. NLLB-200 es una alternativa multilingüe de mayor cobertura, pero con licencia no comercial en su variante estándar. No se dispone de datos de benchmarks comparativos entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce indonesio → inglés; no soporta el sentido inverso ni otros pares de idiomas.
- La validación se basa en 30 pares de frases curados manualmente, una muestra pequeña que no garantiza el rendimiento en dominios especializados (legal, médico, técnico).
- La cuantización int8 puede introducir degradación de calidad respecto al checkpoint original en frases largas o ambiguas; no se documenta una comparación cuantitativa con el modelo sin cuantizar.
- Riesgo de alucinación y de traducciones literalmente incorrectas en terminología específica, nombres propios o expresiones idiomáticas.
- Discrepancia de licencia documentada: la model card upstream declara Apache-2.0, mientras que OPUS-MT describe sus modelos públicos como CC BY 4.0; el autor registra la discrepancia sin resolverla, lo que conviene verificar antes de uso comercial.
- Los ficheros de tokenización (`source.spm`, `target.spm`, `vocab.json`) deben copiarse junto al binario; un despliegue incompleto romperá la inferencia.
- No se documentan sesgos específicos del par indonesio-inglés en la información disponible.
- El repositorio tiene 23 descargas y 0 likes, por lo que no cuenta con validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sankity/opus-mt-id-en-ct2-int8
- Checkpoint upstream: https://huggingface.co/Helsinki-NLP/opus-mt-id-en
- Paquete OPUS-MT original: https://object.pouta.csc.fi/OPUS-MT-models/id-en/opus-2019-12-18.zip
- Proyecto OPUS-MT (Universidad de Helsinki): no disponible en la información proporcionada
- Repositorio de CTranslate2: no disponible en la información proporcionada
