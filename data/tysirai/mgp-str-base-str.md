# tysirai/MGP-STR-Base-STR

## Resumen

MGP-STR-Base-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por TysirAI bajo el identificador `tysirai/MGP-STR-Base-STR`. No es un modelo de lenguaje generativo, sino un modelo de vision especializado en transcribir texto presente en imagenes a cadenas de caracteres. Su origen es el trabajo de Wang et al. "Multi-Granularity Prediction for Scene Text Recognition" (ECCV 2022, arXiv:2209.03592), desarrollado por AlibabaResearch, cuyos pesos originales han sido convertidos al formato TysirAI y verificados contra la implementacion de referencia.

El modelo emplea la arquitectura MGP-STR, que combina un backbone transformer tipo ViT (parches de 4x4 sobre imagenes de 32x128) con un esquema de prediccion multi-granularidad: tres cabezas de decodificacion (BPE, WordPiece y una tercera basada en caracteres) cuyas salidas se fusionan seleccionando la respuesta de la cabeza mas confiada. Cuenta con 147.952.305 parametros totales y un tamano de repositorio de 0,6 GB.

Es relevante para desarrolladores que necesitan un componente de OCR de texto en escena con licencia Apache-2.0, pesos abiertos y una interfaz de inferencia sencilla (imagen de entrada, etiquetas de texto de salida). Su publicacion es reciente (diciembre de 2026) y, de momento, no registra descargas ni interacciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MGP-STR (backbone transformer tipo ViT con prediccion multi-granularidad de tres cabezas) |
| Parametros totales | 147.952.305 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 32x128 segun el nombre del checkpoint original) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con MJSynth y SynthText, datasets sinteticos de texto en escena predominantemente en ingles) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MGP-STR sigue un diseno de transformer de vision con atencion global sobre parches de imagen de 4x4, procesando entradas de 32x128 pixeles. La innovacion central del paper es la prediccion multi-granularidad: en lugar de una unica cabeza de decodificacion, el modelo produce simultaneamente tres representaciones (BPE, WordPiece y una granularidad adicional), y en inferencia se fusionan seleccionando la prediccion de la cabeza con mayor confianza. En esta conversion, las cabezas BPE y WordPiece se decodifican con los tokenizadores lentos de `openai-community/gpt2` (MIT) y `google-bert/bert-base-uncased` (Apache-2.0), cargados en commits fijados.

El entrenamiento se realizo sobre MJSynth y SynthText, dos datasets sinteticos de texto en escena generados por composicion de texto sobre imagenes de fondo. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni si hubo etapas de ajuste fino adicionales. Los pesos se han convertido desde el checkpoint original `mgp_str_base_patch4_32_128.pth` y se han validado contra la implementacion original con un conjunto de fidelidad que reporta tolerancias atol=0 y rtol=0 en la salida `text:labels`, es decir, coincidencia exacta con la referencia. Se conservan los epsilon de LayerNorm originales (1e-6 en los bloques transformer, 1e-5 en los modulos A3). La norma final y la cabeza del backbone original se descartan porque no participan en el forward pass.

## Capacidades

- Reconocimiento de texto en escena: transcribe texto contenido en imagenes a cadenas de caracteres.
- Prediccion multi-granularidad con fusion de tres cabezas de decodificacion (BPE, WordPiece y una tercera), seleccionando la de mayor confianza.
- Entrada de imagen unica y salida de etiquetas de texto por lote (`Text(B)`).
- Integracion mediante la libreria `tysirai` con carga desde Hugging Face (`hf://tysirai/MGP-STR-Base-STR@v1`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de vision, no un modelo de lenguaje.
- Capacidades multilingues: no documentadas; el entrenamiento con MJSynth y SynthText sugiere dominio principal del ingles.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Digitalizacion de documentos escaneados: extraer texto de facturas, formularios y recibos fotografiados, usando el modelo como motor OCR sobre recortes de imagen y agregando las transcripciones en un pipeline posterior.
- Lectura de matricula y senalizacion: reconocimiento de texto en fotografias de vehiculos, carteles o paneles, adecuado por su entrenamiento en texto en escena sintetico con variaciones de fondo y perspectiva.
- Accesibilidad: convertir texto presente en imagenes (capturas, fotos de carteles, etiquetas de productos) en texto legible por lectores de pantalla.
- Indexacion de archivos multimedia: extraer texto de fotogramas de video o imagenes de un repositorio para hacerlas buscables, procesando cada imagen de forma independiente y por lotes.
- Moderacion y verificacion de contenido: detectar y transcribir texto superpuesto en imagenes subidas por usuarios para aplicar filtros o revisiones automaticas.
- Preprocesamiento para pipelines de NLP: usar las transcripciones como entrada de modelos de lenguaje o de extraccion de entidades en flujos de digitalizacion documental.
- Automatizacion de archivo historico: transcribir texto de fotografias de documentos y carteles para catalogos y busquedas, con revision humana posterior dada la tasa de error esperable en texto degradado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la fidelidad de la conversion frente a la implementacion original (atol=0, rtol=0 en `text:labels`), sin cifras de exactitud sobre conjuntos de evaluacion estandar de STR (por ejemplo, IIIT5K, SVT o IC13).

## Requisitos de hardware

- VRAM estimada para inferencia: con 147,95 millones de parametros, los pesos en fp32 ocupan aproximadamente 0,59 GB; en fp16, unos 0,30 GB. La memoria adicional depende del tamano de lote y de las activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para lotes pequenos; para procesamiento por lotes a gran escala se recomiendan A100, H100 o L4.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), e incluso en CPU para volumenes moderados.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load(...)`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MGP-STR-Base-STR (este) | 147,95 M | imagen 32x128 | STR | Apache-2.0 | Hugging Face (TysirAI) |
| MGP-STR original (AlibabaResearch) | no disponible | imagen 32x128 | STR | Apache-2.0 (codigo) | GitHub releases (.pth) |
| Alternativas STR comerciales (por ejemplo, Google Cloud Vision OCR, AWS Textract) | no disponible | no disponible | OCR/STR | propietaria | API de pago |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en reconocimiento de texto en escena; no genera texto libre, no razona y no soporta instrucciones.
- Entrenado unicamente con datos sinteticos (MJSynth, SynthText); el rendimiento en texto real degradado, manuscrito o con fuentes muy alejadas de la distribucion de entrenamiento puede ser inferior al de modelos ajustados con datos reales.
- Idiomas soportados no documentados; el sesgo hacia el ingles es probable dado el origen de los datos.
- Riesgo de error en caracteres ambiguos (O/0, l/1, I) y en texto con baja resolucion, rotacion o oclusion, inherente a la tarea STR.
- La licencia de los datos de entrenamiento figura como "unknown", lo que puede ser relevante para auditorias de cumplimiento en uso comercial, aunque codigo y pesos sean Apache-2.0.
- Dependencia de pesos externos (GPT-2 y BERT-base-uncased) cargados desde sus repositorios en commits fijados; conviene verificar su disponibilidad y licencias en produccion.
- Sin descargas ni validacion comunitaria: no hay evidencia externa de robustez en dominios reales.
- La interfaz depende de la libreria `tysirai`, cuyo ecosistema y soporte a largo plazo no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/MGP-STR-Base-STR
- Paper: https://arxiv.org/abs/2209.03592
- Codigo original: https://github.com/AlibabaResearch/AdvancedLiterateMachinery
- Pesos originales: https://github.com/AlibabaResearch/AdvancedLiterateMachinery/releases/download/V1.0.1-ECCV2022-model/mgp_str_base_patch4_32_128.pth
- Tokenizador GPT-2: https://huggingface.co/openai-community/gpt2
- Tokenizador BERT-base-uncased: https://huggingface.co/google-bert/bert-base-uncased
