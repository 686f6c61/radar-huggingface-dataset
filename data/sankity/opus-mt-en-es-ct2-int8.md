# sankity/opus-mt-en-es-ct2-int8

## Resumen

`opus-mt-en-es-ct2-int8` es un artefacto de traduccion automatica ingles-castellano derivado del checkpoint `Helsinki-NLP/opus-mt-en-es` del proyecto OPUS-MT de la Universidad de Helsinki. No se trata de un modelo nuevo: es una conversion de los pesos originales a formato CTranslate2 con cuantizacion int8, realizada con `ct2-transformers-converter` de CTranslate2 4.9.4. El resultado ocupa unos 0,1 GB en el repositorio y el fichero de pesos `model.bin` pesa 79.567.635 bytes.

El modelo resuelve traduccion unidireccional EN→ES en entornos donde el rendimiento y el tamano importan mas que la flexibilidad generativa: es un transformer encoder-decoder clasico con tokenizacion SentencePiece (`source.spm`, `target.spm`), pensado para inferencia en CPU o GPU con baja latencia. En la validacion declarada por el autor, cinco frases curadas EN→ES en CPU con 4 hilos y beam 1 arrojan una media de 53,5 ms por frase (p95 de 67,6 ms).

Su relevancia practica es acotada pero clara: ofrece un pipeline de traduccion listo para produccion, con licencia permisiva y huellas SHA256 publicadas para cada fichero, lo que facilita la verificacion de integridad en despliegues. El repositorio tiene 24 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT, `transformer`) |
| Parametros totales | no disponible (el fichero `model.bin` pesa 79.567.635 bytes en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | ingles → castellano (unidireccional) |
| Licencia | Apache-2.0 (el proyecto OPUS-MT tambien declara CC BY 4.0; discrepancia registrada por el autor) |
| Formato de pesos | CTranslate2 (`model.bin`), SentencePiece (`source.spm`, `target.spm`), `shared_vocabulary.json`, `vocab.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder de traduccion de OPUS-MT, concretamente el paquete `opus-2020-08-18.zip` del par eng-spa, con tokenizacion SentencePiece. La conversion a CTranslate2 con cuantizacion int8 reduce el peso del fichero de pesos a unos 79,6 MB, lo que permite ejecutar la inferencia en CPU con latencias de decenas de milisegundos por frase.

El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional mas alla de la propia cuantizacion int8 y del uso de CTranslate2 como motor de inferencia. La model card indica explicitamente que no se han usado pesos de NLLB y que el artefacto es una conversion de los mismos pesos upstream, no un modelo reentrenado.

## Capacidades

- Traduccion de texto unidireccional de ingles a castellano.
- Traduccion frase a frase mediante SentencePiece, con terminacion de tokens fuente con `</s>` y sin prefijo de destino (segun la validacion del autor).
- Inferencia en CPU con CTranslate2; el autor reporta 53,5 ms de media por frase con 4 hilos y beam 1.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- Capacidad multilingue limitada al par EN→ES; no se documentan otros idiomas.

## Casos de uso

- Traduccion de documentacion tecnica EN→ES en pipelines de CI: el modelo puede integrarse como paso de preprocesado para generar versiones en castellano de READMEs y guias, con la ventaja de que el artefacto pesa unos 80 MB y se ejecuta en CPU sin GPU.
- Localizacion de cadenas de interfaz de usuario: al ser un modelo frase a frase con baja latencia (53,5 ms de media en CPU con 4 hilos), es adecuado para traducir lotes de cadenas cortas en procesos por lotes nocturnos.
- Traduccion de correos y tickets de soporte: el modelo puede procesar mensajes individuales en un servicio HTTP ligero desplegado con CTranslate2, sin necesidad de infraestructura GPU.
- Generacion de subtitulos o transcripciones traducidas: su coste computacional bajo permite traducir segmentos cortos en tiempo casi real en entornos con CPU.
- Preprocesado de datasets para entrenamiento: util para traducir corpus EN→ES antes de alimentar otros modelos o para construir conjuntos de evaluacion bilingues.
- Traduccion en dispositivos con recursos limitados: el formato int8 y el peso reducido permiten desplegarlo en contenedores pequenos o en entornos edge donde no cabe un modelo generativo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la validacion del autor: 5 frases curadas EN→ES, CPU, 4 hilos, beam 1, con una media de 53,5 ms por frase y un p95 de 67,6 ms. Ejemplo reportado: `Good morning, how are you today?` → `Buenos días, ¿cómo estás hoy?`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el fichero `model.bin` de 79,6 MB en int8 cabe holgadamente en cualquier GPU con al menos 1 GB de memoria libre, aunque no se documenta el consumo exacto.
- GPU recomendadas: no disponible; el autor solo valida en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (por ejemplo, GTX 1650 o superior) dado el tamano del artefacto, aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: CTranslate2 (motor nativo del artefacto); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 53,5 ms de media por frase en CPU con 4 hilos y beam 1 (p95 de 67,6 ms), segun la validacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-en-es-ct2-int8` | no disponible (79,6 MB en int8) | no disponible | 53,5 ms/frase en CPU (4 hilos, beam 1) | Apache-2.0 (discrepancia con CC BY 4.0 de OPUS-MT) | Hugging Face, CTranslate2 |
| `Helsinki-NLP/opus-mt-en-es` | no disponible | no disponible | no disponible | Apache-2.0 / CC BY 4.0 | Hugging Face, transformers |
| Otros modelos OPUS-MT EN→ES convertidos a CTranslate2 | no disponible | no disponible | no disponible | Apache-2.0 / CC BY 4.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. La comparativa se limita a la relacion de dependencia con el checkpoint upstream `Helsinki-NLP/opus-mt-en-es`, del que este artefacto es una conversion directa.

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo nuevo: cualquier sesgo o limitacion del checkpoint `Helsinki-NLP/opus-mt-en-es` se hereda sin cambios.
- Riesgo de alucinacion en traduccion: como todo modelo encoder-decoder de traduccion, puede producir traducciones fluidas pero incorrectas en frases ambiguas o con terminologia especializada; no se documentan evaluaciones de fidelidad.
- Limitacion de contexto: no se documenta la longitud maxima de contexto; la validacion se realizo con frases cortas y beam 1.
- Unidireccionalidad: solo traduce EN→ES; no soporta ES→EN ni otros pares.
- Discrepancia de licencia: la model card de Helsinki-NLP declara Apache-2.0, mientras que el proyecto OPUS-MT describe sus modelos publicos como CC BY 4.0; el autor registra la discrepancia sin resolverla, lo que exige revision legal antes de uso comercial.
- Atribucion requerida: OPUS-MT de la Universidad de Helsinki (CC BY 4.0 donde aplique).
- Sin garantias de produccion: no se documentan pruebas de robustez, toxicidad ni evaluacion en dominios especificos; el repositorio tiene 24 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.
- El formato CTranslate2 limita las opciones de despliegue frente a un checkpoint transformers estandar.

## Enlaces

- Hugging Face: https://huggingface.co/sankity/opus-mt-en-es-ct2-int8
- Checkpoint upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- OPUS-MT fuente: https://object.pouta.csc.fi/Tatoeba-MT-models/eng-spa/opus-2020-08-18.zip
