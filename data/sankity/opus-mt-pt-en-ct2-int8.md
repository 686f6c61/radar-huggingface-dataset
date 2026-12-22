# sankity/opus-mt-pt-en-ct2-int8

## Resumen

`opus-mt-pt-en-ct2-int8` es un artefacto de traduccion automatica portugues-ingles derivado del checkpoint `Helsinki-NLP/opus-mt-ROMANCE-en` del proyecto OPUS-MT de la Universidad de Helsinki. No es un modelo nuevo: el autor, sankity, ha convertido los pesos originales a formato CTranslate2 con cuantizacion int8 mediante `ct2-transformers-converter` (CTranslate2 4.9.4), con el objetivo de reducir el tamano y acelerar la inferencia en CPU.

El modelo emplea una arquitectura transformer encoder-decoder clasica de OPUS-MT con tokenizacion SentencePiece (ficheros `source.spm` y `target.spm`). El repositorio ocupa aproximadamente 0,1 GB, con un `model.bin` de 79,5 MB, lo que lo hace adecuado para despliegues ligeros en entornos con recursos limitados.

Su relevancia practica reside en que permite ejecutar traduccion PT-EN de baja latencia (el autor reporta 54,2 ms de media por frase en CPU con 4 hilos y beam 1) sin necesidad de GPU, integrándose facilmente en pipelines de CTranslate2 o servidores de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | portugues a ingles (modelo upstream multilingue ROMANCE-en) |
| Licencia | Apache-2.0 (segun model card; el proyecto OPUS-MT declara tambien CC BY 4.0) |
| Formato de pesos | CTranslate2 (`model.bin`), SentencePiece (`source.spm`, `target.spm`), `vocab.json`, `shared_vocabulary.json` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder estandar de la familia OPUS-MT, entrenado originalmente por la Universidad de Helsinki sobre corpus OPUS. El checkpoint upstream `opus-mt-ROMANCE-en` cubre un conjunto amplio de lenguas romances (frances, espanol, portugues, catalan, italiano, gallego, rumano, latin, entre otras) hacia ingles; este artefacto se presenta como especializado en PT-EN, aunque los pesos subyacentes son los del modelo ROMANCE-en completo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. La unica innovacion tecnica destacable es la conversion a CTranslate2 con cuantizacion int8, que reduce el peso del `model.bin` a 79,5 MB y habilita inferencia rapida en CPU. El repositorio incluye hashes SHA256 de todos los ficheros para verificacion de integridad.

## Capacidades

- Traduccion de texto portugues a ingles.
- Inferencia en CPU con baja latencia (54,2 ms de media por frase, p95 de 69,4 ms, en 4 hilos y beam 1).
- Compatible con el runtime CTranslate2, lo que permite integracion en servidores de traduccion y pipelines de procesamiento por lotes.
- Soporte multilingue limitado al conjunto ROMANCE-en del checkpoint upstream, aunque el uso declarado es PT-EN.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica PT-EN en pipelines de CI/CD: el modelo puede procesar ficheros Markdown o cadenas de recursos en lote usando CTranslate2, con latencia de decenas de milisegundos por frase en CPU.
- Localizacion de interfaces y mensajes de aplicaciones: al ser un modelo ligero (79,5 MB en int8), puede desplegarse en el mismo servidor de aplicaciones sin GPU y traducir cadenas de UI bajo demanda.
- Procesamiento de correos y tickets de soporte en portugues: integrado en un pipeline de preprocesamiento, traduce el contenido a ingles antes de pasarlo a un clasificador o a un LLM de mayor tamano.
- Traduccion de articulos y noticias en sistemas de agregacion de contenido: el bajo coste computacional permite traducir grandes volumenes de texto en CPU.
- Generacion de subtitulos o transcripciones bilingues: combinado con un sistema ASR en portugues, traduce las segmentaciones a ingles con latencia compatible con post-procesado casi en tiempo real.
- Servicio de traduccion on-premise para entornos con restricciones de conectividad o privacidad: al ejecutarse localmente con CTranslate2 y licencia Apache-2.0, es adecuado para organizaciones que no pueden enviar texto a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una validacion manual con 5 frases PT-EN en CPU (4 hilos, beam 1): latencia media de 54,2 ms por frase y p95 de 69,4 ms. Ejemplo incluido: `Bom dia, como você está hoje?` → `Good morning, how are you today?`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el `model.bin` int8 ocupa 79,5 MB, por lo que la huella de memoria es inferior a 1 GB incluyendo buffers.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requieren A100 ni H100.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) y en CPU convencional.
- Opciones de despliegue: CTranslate2 (runtime nativo), servidor de traduccion de CTranslate2, integracion via Python con la libreria `ctranslate2`. No se menciona soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 54,2 ms de media por frase en CPU con 4 hilos y beam 1 (p95 69,4 ms), segun la validacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `sankity/opus-mt-pt-en-ct2-int8` | no disponible | no disponible | CTranslate2 int8 | Apache-2.0 | Conversion del checkpoint OPUS-MT ROMANCE-en; 79,5 MB |
| `Helsinki-NLP/opus-mt-ROMANCE-en` | no disponible | no disponible | PyTorch / safetensors | Apache-2.0 (declarada) | Checkpoint upstream original, sin cuantizar |
| `Helsinki-NLP/opus-mt-pt-en` (si existe) | no disponible | no disponible | PyTorch | Apache-2.0 | Modelo OPUS-MT especifico PT-EN; no verificado en la informacion disponible |

La comparativa se limita a los datos disponibles; no se han proporcionado cifras de benchmarks para establecer diferencias de calidad entre alternativas.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo: la calidad de traduccion es la del checkpoint upstream `opus-mt-ROMANCE-en`, sin mejoras adicionales.
- No se han publicado evaluaciones de calidad (BLEU, COMET, etc.) en la informacion disponible.
- La longitud de contexto no esta documentada; los modelos OPUS-MT suelen estar limitados a secuencias relativamente cortas, por lo que textos largos deben segmentarse.
- Riesgo de alucinacion y errores en terminologia especializada, nombres propios y frases idiomaticas, comun en modelos de traduccion de este tamano.
- Discrepancia de licencia: la model card declara Apache-2.0, mientras que el proyecto OPUS-MT describe sus modelos publicos como CC BY 4.0; el autor lo deja registrado sin resolverlo. Para uso comercial conviene verificar la licencia aplicable y mantener la atribucion a OPUS-MT (Universidad de Helsinki).
- El modelo upstream cubre multiples lenguas romances; el uso declarado es PT-EN, pero no hay garantia de que la salida sea exclusivamente inglesa si la entrada no es portuguesa.
- Solo se validaron 5 frases en la prueba reportada, lo que es una muestra muy reducida para evaluar robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sankity/opus-mt-pt-en-ct2-int8
- Checkpoint upstream: https://huggingface.co/Helsinki-NLP/opus-mt-ROMANCE-en
- OPUS-MT modelos: https://object.pouta.csc.fi/OPUS-MT-models/fr+fr_BE+fr_CA+fr_FR+wa+frp+oc+ca+rm+lld+fur+lij+lmo+es+es_AR+es_CL+es_CO+es_CR+es_DO+es_EC+es_ES+es_GT+es_HN+es_MX+es_NI+es_PA+es_PE+es_PR+es_SV+es_UY+es_VE+pt+pt_br+pt_BR+pt_PT+gl+lad+an+mwl+it+it_IT+co+nap+scn+vec+sc+ro+la-en/opus-2020-04-01.zip
