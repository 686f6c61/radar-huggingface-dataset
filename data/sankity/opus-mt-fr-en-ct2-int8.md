# sankity/opus-mt-fr-en-ct2-int8

## Resumen

`opus-mt-fr-en-ct2-int8` es un artefacto de traduccion automatica frances-ingles derivado del checkpoint `Helsinki-NLP/opus-mt-fr-en` del proyecto OPUS-MT (Universidad de Helsinki), convertido al formato CTranslate2 con cuantizacion int8. No es un modelo nuevo: es la misma red `transformer-align` con tokenizacion SentencePiece, reempaquetada para inferencia eficiente en CPU.

El modelo resuelve traduccion unidireccional fr→en en entornos donde no hay GPU disponible o donde el coste de inferencia en CPU es critico. Con un `model.bin` de 76,7 MB en int8 y una latencia media de 51,5 ms por frase en CPU con 4 hilos (beam 1), es adecuado para servicios de traduccion de bajo coste, preprocesado de corpus y pipelines de datos.

Su relevancia practica reside en que ofrece un binario ligero, con hashes SHA256 verificados y una receta de conversion reproducible con `ct2-transformers-converter` (CTranslate2 4.9.4), lo que facilita su despliegue en contenedores sin dependencias de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (`transformer-align`) |
| Parametros totales | no disponible (peso int8 de 76,7 MB; el checkpoint original no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de traduccion por frases; sin ventana declarada) |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | frances (origen) e ingles (destino) |
| Licencia | Apache-2.0 (segun model card del upstream; OPUS-MT tambien declara CC BY 4.0) |
| Formato de pesos | CTranslate2 (`model.bin`) + SentencePiece (`source.spm`, `target.spm`) + `vocab.json`, `shared_vocabulary.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `transformer-align`, la arquitectura encoder-decoder de OPUS-MT, con tokenizacion SentencePiece independiente para origen y destino (los ficheros `source.spm` y `target.spm` se distribuyen junto al binario). El checkpoint original corresponde al paquete `opus-2020-02-26.zip` publicado por el proyecto OPUS-MT de la Universidad de Helsinki.

La conversion se realizo con `ct2-transformers-converter` de CTranslate2 4.9.4 usando `--quantization int8` y copiando los ficheros de tokenizacion y vocabulario. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; el proyecto OPUS-MT se basa en corpus paralelos de OPUS, pero la model card de este artefacto no detalla cifras. Tampoco se declara ninguna innovacion tecnica adicional mas alla de la cuantizacion int8 y el formato CTranslate2.

## Capacidades

- Traduccion de texto frances a ingles, frase a frase, con SentencePiece.
- Inferencia en CPU optimizada mediante CTranslate2 (soporte de beam search configurable; la validacion usa beam 1).
- Uso con `</s>` como terminador de tokens de origen y sin prefijo de destino, segun la receta de validacion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada a la pareja fr→en; no traduce otros idiomas.
- No hay soporte declarado de traduccion inversa (en→fr) en este artefacto.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de datos: el modelo procesa frases en CPU con ~51,5 ms de media, lo que permite traducir lotes de articulos o README franceses a ingles sin GPU.
- Preprocesado de corpus para entrenamiento: al ser un binario int8 de 76,7 MB, se puede ejecutar en paralelo en varios contenedores para normalizar datasets franceses antes de alimentar otros modelos.
- Atencion al cliente en entornos sin GPU: integrado en un servidor CPU con CTranslate2, traduce mensajes entrantes en frances a ingles para que un sistema posterior (reglas o LLM) los procese.
- Traduccion en el borde (edge) o en dispositivos con recursos limitados: el tamano reducido del `model.bin` permite desplegarlo en instancias CPU pequenas o incluso en entornos embebidos con CTranslate2.
- Moderacion de contenido multilingue: traducir comentarios franceses a ingles antes de pasarlos por un clasificador entrenado solo en ingles.
- Localizacion de interfaces y cadenas cortas: la latencia de ~50 ms por frase encaja en flujos interactivos de traduccion de etiquetas y mensajes de UI.
- Generacion de subtitulos o transcripciones traducidas: combinado con un ASR en frances, traduce segmentos cortos a ingles en tiempo casi real sobre CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (BLEU, MMLU, HumanEval u otros). La unica metrica proporcionada es la validacion del autor: 5 frases curadas fr→en, CPU, 4 hilos, beam 1, tokens de origen terminados en `</s>`, sin prefijo de destino, con una media de 51,5 ms por frase y p95 de 59,5 ms. Ejemplo: `Bonjour, comment allez-vous aujourd'hui ?` → `Hello, how are you today?`.

## Requisitos de hardware

- VRAM estimada: 0 GB en inferencia CPU; el binario int8 ocupa 76,7 MB en disco y cabe holgadamente en RAM de cualquier maquina moderna.
- GPU recomendadas: no requiere GPU; CTranslate2 puede ejecutarse en CPU. Si se usa GPU, cualquier CUDA compatible con CTranslate2 sirve, pero no aporta ventaja significativa para este tamano.
- Cabe en GPU consumer: si, en cualquier RTX o integrada, aunque el caso de uso natural es CPU.
- Opciones de despliegue: CTranslate2 (nativo), servidor CTranslate2, integracion via `ctranslate2` en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput estimados: 51,5 ms de media por frase y p95 de 59,5 ms en CPU con 4 hilos y beam 1 (dato del autor). El throughput no se declara.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sankity/opus-mt-fr-en-ct2-int8` | no disponible (int8 76,7 MB) | no disponible | 51,5 ms/frase CPU (beam 1) | Apache-2.0 / CC BY 4.0 | Hugging Face (22 descargas) |
| `Helsinki-NLP/opus-mt-fr-en` | no disponible | no disponible | no disponible en esta ficha | Apache-2.0 / CC BY 4.0 | Hugging Face (upstream) |
| Otros modelos OPUS-MT fr-en en CTranslate2 | no disponible | no disponible | no disponible | Apache-2.0 / CC BY 4.0 | no disponible |

No se dispone de datos de benchmarks comparativos ni de otros artefactos CTranslate2 equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto convertido, no un modelo nuevo: cualquier limitacion del checkpoint `Helsinki-NLP/opus-mt-fr-en` se hereda.
- Riesgo de alucinacion en traduccion: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas en frases ambiguas o fuera de dominio.
- Solo traduce fr→en; no hay soporte para otros idiomas ni para la direccion inversa.
- No hay datos de contexto maximo declarados; el uso previsto es por frases, no por documentos largos.
- Discrepancia de licencia registrada por el autor: la model card del upstream declara Apache-2.0, mientras que OPUS-MT describe sus modelos publicos como CC BY 4.0. Conviene verificar antes de uso comercial y mantener la atribucion a OPUS-MT (Universidad de Helsinki).
- El autor indica que no se usan pesos de NLLB.
- El modelo tiene 22 descargas y 0 likes; no hay evidencia comunitaria de uso en produccion.
- La validacion se limita a 5 frases curadas; no hay evaluacion BLEU ni pruebas en dominios diversos.

## Enlaces

- Hugging Face: https://huggingface.co/sankity/opus-mt-fr-en-ct2-int8
- Upstream checkpoint: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- OPUS-MT source (paquete original): https://object.pouta.csc.fi/OPUS-MT-models/fr-en/opus-2020-02-26.zip
- CTranslate2 (herramienta de conversion): no se proporciona URL en la informacion disponible.
