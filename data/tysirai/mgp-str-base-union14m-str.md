# tysirai/MGP-STR-Base-Union14M-STR

## Resumen

MGP-STR-Base-Union14M-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. No es un modelo de lenguaje: es un modelo de vision-lenguaje especializado que recibe una imagen y devuelve la cadena de texto que aparece en ella. Internamente implementa la arquitectura Multi-Granularity Prediction (MGP) propuesta por Wang et al. en el paper "Multi-Granularity Prediction for Scene Text Recognition" (ECCV 2022, arXiv:2209.03592), cuyo codigo original pertenece a AlibabaResearch.

El modelo cuenta con 147.952.305 parametros y un tamano de repositorio de 0,6 GB en formato safetensors. La version publicada por tysirai es una conversion de los pesos originales `mgp_str_base_union14.pth` al formato y runtime propios de TysirAI, con verificacion de fidelidad respecto a la implementacion de referencia. Esta entrenado sobre MJSynth, SynthText, Real y Union14M-L, lo que lo situa en la estela de los reconocedores entrenados con datos sinteticos masivos y datos reales de Union14M.

Su relevancia actual es practica: ofrece un reconocedor STR de referencia con licencia Apache-2.0 para pesos y codigo, integrable mediante una API Python minima (`model(images=images)`), y con salida verificada numericamente contra el modelo original. Es util para pipelines de digitalizacion, OCR de escenas naturales y evaluacion comparativa de reconocedores, aunque no es un modelo conversacional ni soporta instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-Granularity Prediction (MGP): backbone visual con bloques transformer y cabezas de prediccion multi-granularidad (A3, BPE y WordPiece) |
| Parametros totales | 147.952.305 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen a texto, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: unknown |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MGP (Multi-Granularity Prediction) combina un backbone visual con bloques transformer y tres cabezas de decodificacion paralelas que predicen el texto a distintos niveles de granularidad: una cabeza A3 (atencion sobre caracteres), una cabeza BPE y una cabeza WordPiece. En esta conversion, las cabezas BPE y WordPiece se decodifican con los tokenizadores lentos de `openai-community/gpt2` (MIT) y `google-bert/bert-base-uncased` (Apache-2.0), cargados en commits fijados, y la salida final corresponde a la de la cabeza con mayor confianza entre las tres. Los bloques transformer conservan el epsilon de LayerNorm original (1e-6 en `block_norm_eps`) y los modulos A3 usan 1e-5, igual que el modelo de referencia.

El entrenamiento original utiliza MJSynth y SynthText como datos sinteticos, junto con el conjunto Real y Union14M-L. No se detalla en la informacion disponible el numero exacto de tokens ni la composicion cuantitativa del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo STR de este tipo). La conversion a TysirAI descarta la normalizacion final y la cabeza del backbone original porque su forward pass no las utiliza, y la fidelidad se valido contra las salidas del `test_final.py` original con decodificacion fusionada, con tolerancias atol=0 y rtol=0 sobre la salida `text:labels`.

## Capacidades

- Reconocimiento de texto en escena: dada una imagen, devuelve la cadena de texto contenida en ella.
- Prediccion multi-granularidad mediante tres cabezas (A3, BPE, WordPiece) con seleccion por confianza.
- Procesamiento por lotes: la interfaz declara entrada `images` de tipo imagen y salida `text:labels` con dimension de batch B.
- Integracion con el runtime TysirAI mediante `tysirai.load("hf://tysirai/MGP-STR-Base-Union14M-STR@v1")`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision general, audio ni generacion de texto libre.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo recibe la imagen de un recorte de texto y devuelve la transcripcion, adecuado para pipelines de archivo y gestion documental donde se requiere una licencia permisiva.
- Lectura de matricula o rotulos en imagenes de trafico: reconocimiento de cadenas cortas en escenas naturales, aprovechando el entrenamiento sobre Union14M-L y datos reales.
- Extraccion de texto en capturas de pantalla o interfaces: integrable en herramientas de accesibilidad o automatizacion de pruebas que necesiten leer etiquetas de UI.
- Procesamiento de imagenes de productos y tickets: transcripcion de texto impreso en fotografias para inventario o contabilidad, con salida por lotes.
- Preprocesado para pipelines de OCR mas complejos: uso como etapa de reconocimiento de linea tras un detector de texto, sustituyendo al reconocedor de referencia con pesos Apache-2.0.
- Evaluacion comparativa de reconocedores STR: al mantener fidelidad exacta (atol=0, rtol=0) frente al modelo original, sirve como baseline reproducible en experimentos academicos.
- Prototipado rapido en Python: la API de una linea permite validar hipotesis de reconocimiento sin montar el repositorio original de AlibabaResearch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 147,95 millones de parametros y pesos en safetensors de 0,6 GB, la huella en memoria es moderada y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas en la informacion; por tamano, cualquier GPU con al menos unos pocos GB de VRAM libre es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, por el tamano del modelo (0,6 GB de pesos).
- Opciones de despliegue: runtime TysirAI (`tysirai.load`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MGP-STR-Base-Union14M-STR (este) | 147.952.305 | no aplica | STR (imagen a texto) | Apache-2.0 | Hugging Face, runtime TysirAI |
| MGP-STR original (AlibabaResearch) | no disponible | no aplica | STR | no disponible en la informacion | GitHub releases (.pth) |
| Reconocedores STR alternativos | no disponible | no disponible | STR | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos comparables, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo especializado en STR: no genera texto libre, no responde a instrucciones y no debe emplearse como modelo de lenguaje.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con MJSynth, SynthText, Real y Union14M-L, puede heredar los sesgos de esos conjuntos (fuentes, idiomas y dominios sobrerrepresentados).
- Riesgo de alucinacion: en STR, el fallo tipico es la transcripcion incorrecta de caracteres, especialmente en texto borroso, rotado o con fuentes no vistas.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el alcance linguistico depende de los datos de entrenamiento, no declarados.
- Restricciones de licencia: codigo y pesos son Apache-2.0, lo que permite uso comercial; sin embargo, la licencia de los datos de entrenamiento figura como `unknown`, lo que conviene revisar antes de un despliegue en produccion.
- Dependencia de pesos externos: el grafo carga `openai-community/gpt2` (MIT) y `google-bert/bert-base-uncased` (Apache-2.0) en commits fijados; su disponibilidad futura condiciona la reproducibilidad.
- Runtime propietario: la inferencia se realiza a traves de la libreria TysirAI, no de transformers estandar, lo que limita la portabilidad.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MGP-STR-Base-Union14M-STR
- Paper: https://arxiv.org/abs/2209.03592
- Codigo original: https://github.com/AlibabaResearch/AdvancedLiterateMachinery
- Pesos originales: https://github.com/AlibabaResearch/AdvancedLiterateMachinery/releases/download/V1.0.1-ECCV2022-model/mgp_str_base_union14.pth
- Tokenizador GPT-2: https://huggingface.co/openai-community/gpt2
- Tokenizador BERT base uncased: https://huggingface.co/google-bert/bert-base-uncased
