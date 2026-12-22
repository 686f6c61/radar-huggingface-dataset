# sankity/opus-mt-en-hi-ct2-int8

## Resumen

`sankity/opus-mt-en-hi-ct2-int8` es un artefacto de traduccion automatica ingles-hindi derivado del checkpoint `Helsinki-NLP/opus-mt-en-hi` del proyecto OPUS-MT (Universidad de Helsinki). No es un modelo nuevo: son los mismos pesos convertidos al formato CTranslate2 con cuantizacion int8 mediante `ct2-transformers-converter` (CTranslate2 4.9.4), lo que reduce el peso del repositorio a unos 0,1 GB.

La arquitectura subyacente es `transformer-align` con tokenizacion SentencePiece, un modelo encoder-decoder clasico de traduccion neuronal entrenado sobre corpus OPUS. Su relevancia practica radica en que el formato CTranslate2 int8 permite inferencia en CPU con latencias bajas (el autor reporta 54,2 ms de media por frase en CPU con 4 hilos y beam 1), lo que lo hace util para despliegues ligeros sin GPU.

El repositorio incluye los ficheros de tokenizacion (`source.spm`, `target.spm`, `vocab.json`, `shared_vocabulary.json`), `config.json` y `model.bin`, con hashes SHA256 publicados por el autor para verificacion de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (`transformer-align`) con SentencePiece |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | Ingles (origen) e hindi (destino) |
| Licencia | Apache-2.0 (segun model card de Helsinki-NLP); el proyecto OPUS-MT tambien declara CC BY 4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), tokenizadores SentencePiece (`.spm`) y JSON |

## Arquitectura y entrenamiento

El modelo es un `transformer-align` de traduccion neuronal, la arquitectura estandar de OPUS-MT, con encoder y decoder Transformer y alineamiento de atencion. La tokenizacion se realiza con SentencePiece en origen y destino. El checkpoint upstream corresponde a `opus-2020-06-17.zip` del repositorio Tatoeba-MT-models del proyecto OPUS.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; el autor no las detalla y el modelo card se limita a documentar la conversion. La innovacion tecnica del artefacto es exclusivamente la cuantizacion int8 en CTranslate2, que reduce el tamano del binario a 77.981.115 bytes y habilita ejecucion eficiente en CPU. No se emplean pesos de NLLB.

## Capacidades

- Traduccion de texto de ingles a hindi, unica direccion soportada.
- Traduccion frase a frase con tokenizacion SentencePiece; el autor indica que las secuencias de origen deben terminar con `</s>` y sin prefijo de destino.
- Ejecucion en CPU con CTranslate2, sin necesidad de GPU.
- Inferencia con beam search configurable (la validacion se hizo con beam 1).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento.
- Capacidad multilingue limitada al par ingles-hindi.

## Casos de uso

- Traduccion de documentacion tecnica EN→HI en pipelines de localizacion: el modelo puede traducir parrafos y cadenas de texto en lote desde CPU, integrándose en scripts de CI/CD sin requerir GPU.
- Subtitulado y traduccion de contenido audiovisual: con latencias de ~54 ms por frase en CPU (4 hilos, beam 1), es viable traducir transcripciones o subtitulos en tiempo casi real en servidores modestos.
- Atencion al cliente en hindi: traduccion de respuestas generadas en ingles por otro sistema hacia hindi en un pipeline de dos etapas, aprovechando el bajo coste de inferencia en CPU.
- Traduccion de correos y mensajes en aplicaciones de mensajeria: el tamano reducido (0,1 GB) permite empaquetar el modelo en contenedores pequenos o incluso en entornos edge con CPU.
- Procesamiento de formularios y tickets de soporte: traduccion automatica de campos de texto libre en ingles a hindi antes de su almacenamiento o analisis.
- Prototipado e investigacion en traduccion automatica: como baseline ligero y reproducible (hashes SHA256 publicados) para comparar calidad o latencia frente a modelos mayores.
- Traduccion de contenido web estatico: generacion de versiones en hindi de paginas o articulos en ingles mediante procesamiento por lotes en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una validacion cualitativa y de latencia: 5 frases EN→HI curadas, CPU, 4 hilos, beam 1, con una media de 54,2 ms por frase y p95 de 66,0 ms. Ejemplo incluido: `Good morning, how are you today?` → `सुप्रभात, आप आज कैसे हैं?`.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para inferencia en CPU. En GPU, el binario int8 ocupa aproximadamente 78 MB, por lo que cabria en cualquier GPU consumer.
- GPU recomendadas: no disponibles; el autor no reporta pruebas en GPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~0,1 GB de memoria libre (practicamente todas las RTX y GTX modernas).
- Opciones de despliegue: CTranslate2 (libreria Python `ctranslate2`), con soporte de ejecucion en CPU y GPU; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 54,2 ms de media por frase y p95 de 66,0 ms en CPU con 4 hilos y beam 1 (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-en-hi-ct2-int8` | no disponible | no disponible | 54,2 ms/frase en CPU (4 hilos, beam 1) | Apache-2.0 / CC BY 4.0 | Hugging Face (27 descargas) |
| `Helsinki-NLP/opus-mt-en-hi` | no disponible | no disponible | no disponible | Apache-2.0 / CC BY 4.0 | Hugging Face (checkpoint upstream) |
| Otros modelos EN→HI de OPUS-MT | no disponible | no disponible | no disponible | Apache-2.0 / CC BY 4.0 | Hugging Face |

No se dispone de datos de benchmarks publicados para establecer una comparativa cuantitativa de calidad frente a alternativas.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo: la calidad de traduccion es la del checkpoint `Helsinki-NLP/opus-mt-en-hi` sin mejoras adicionales.
- Solo traduce ingles a hindi; no soporta la direccion inversa ni otros pares de idiomas.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos OPUS-MT, especialmente en frases largas, terminologia especializada o dominio tecnico.
- Longitud de contexto no documentada; el modelo esta disenado para frases o parrafos cortos, no para documentos largos.
- Discrepancia de licencia registrada por el autor: la model card de Helsinki-NLP declara Apache-2.0, mientras que el proyecto OPUS-MT describe sus modelos publicos como CC BY 4.0. Conviene verificar antes de uso comercial.
- Requiere atribucion a OPUS-MT (Universidad de Helsinki) donde aplique la CC BY 4.0.
- La validacion publicada es muy limitada (5 frases) y no constituye una evaluacion de calidad representativa.
- El uso requiere terminar las secuencias de origen con `</s>` y no usar prefijo de destino, segun las instrucciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sankity/opus-mt-en-hi-ct2-int8
- Checkpoint upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-hi
- OPUS-MT source (eng-hin): https://object.pouta.csc.fi/Tatoeba-MT-models/eng-hin/opus-2020-06-17.zip
