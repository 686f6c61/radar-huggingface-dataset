# tysirai/PARSeq-STR

## Resumen

PARSeq-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado en Hugging Face por el usuario tysirai bajo el identificador `tysirai/PARSeq-STR`. No es un modelo de lenguaje: es un modelo de vision especializado en transcribir texto presente en imagenes naturales (letreros, senalizacion, documentos fotografiados) a cadenas de texto. Su implementacion se distribuye como un modelo "hosted" dentro del ecosistema TysirAI, con una interfaz declarada de entrada `images` (tipo imagen) y salida `text:labels` (tipo texto por lote).

El modelo deriva del trabajo publicado por Bautista y Atienza en ECCV 2022, "Scene Text Recognition with Permuted Autoregressive Sequence Models" (arXiv:2207.06966), cuyo codigo original esta en el repositorio `baudm/parseq`. Los pesos incluidos en este repositorio son una conversion de la release original `parseq-bb5792a6.pt` al formato TysirAI, con verificacion de fidelidad frente a la implementacion de referencia. El recuento de parametros reportado por el archivo safetensors es de 23.832.671 (aproximadamente 23,8 millones), lo que lo situa en la gama ligera y apta para inferencia en CPU o GPU de consumo.

La relevancia actual del modelo es practica: el reconocimiento de texto en escena sigue siendo un componente necesario en digitalizacion documental, accesibilidad, analitica de imagenes y pipelines de extraccion de informacion. PARSeq aporta una formulacion autoregresiva con permutaciones que unifica los paradigmas de decodificacion no autoregresiva y autoregresiva, y este repositorio facilita su consumo mediante una API unificada. La licencia Apache-2.0 tanto para codigo como para pesos simplifica su adopcion comercial, si bien la licencia de los datos de entrenamiento figura como desconocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con decodificacion autoregresiva permutada (PARSeq, segun arXiv:2207.06966) |
| Parametros totales | 23.832.671 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; la longitud de secuencia de salida esta acotada por la configuracion de decodificacion, no documentada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no disponible (el modelo predice 94 caracteres: letras en mayuscula y minuscula, digitos y puntuacion; no se declara cobertura idiomatica) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PARSeq es un modelo transformer de reconocimiento de texto en escena que combina un encoder visual con un decoder autoregresivo entrenado mediante un esquema de prediccion permutada. La innovacion central del paper es el entrenamiento con permutaciones del orden de los tokens objetivo, lo que permite que un mismo modelo opere en modo no autoregresivo (NAR) y autoregresivo (AR) sin cambios arquitectonicos, y habilita tecnicas de refinamiento iterativo. La model card de este repositorio indica que la decodificacion de fidelidad se realiza "autoregressive decoding with one refinement", es decir, una pasada autoregresiva seguida de un refinamiento.

En cuanto a datos, el autor declara entrenamiento sobre COCO-Text, RCTW17, Uber-Text, ArT, LSVT, MLT19, ReCTS, TextOCR y OpenVINO, todos en split de entrenamiento. No se especifica el numero de tokens, imagenes ni la composicion exacta del dataset, ni se documenta si hubo etapas de ajuste adicionales. Los pesos de este repositorio son una conversion directa de la release oficial `parseq-bb5792a6.pt`; la fidelidad se valido comparando las salidas contra la implementacion original con tolerancias `atol=0` y `rtol=0` sobre el conjunto `fidelity`, lo que implica coincidencia exacta en la salida decodificada.

## Capacidades

- Reconocimiento de texto en escena: transcribe texto contenido en imagenes naturales a cadenas de texto.
- Prediccion de 94 caracteres: letras en mayuscula y minuscula, digitos y signos de puntuacion.
- Procesamiento por lotes: la interfaz declara entrada `images` y salida `text:labels` con dimension de lote `B`.
- Decodificacion autoregresiva con un paso de refinamiento, segun la nota de fidelidad de la model card.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue explicita ni cobertura por idioma.
- No se documentan capacidades de vision general, audio, thinking mode ni generacion de texto libre.

## Casos de uso

- Digitalizacion de documentos fotografiados: el modelo transcribe el texto de capturas de movil o escaneres informales, adecuado por su naturaleza de reconocimiento de escena y su bajo coste computacional.
- Lectura de senalizacion y rotulos: extraccion de texto de fotografias de calles, comercios o paneles, util en inventarios urbanos y analitica geoespacial.
- Accesibilidad: conversion de texto presente en imagenes a texto legible por sintetizadores de voz o lectores de pantalla.
- Extraccion de informacion en pipelines de vision: integracion como etapa OCR dentro de flujos que combinan deteccion de texto y posterior procesamiento semantico.
- Moderacion y analitica de contenido visual: deteccion de texto incrustado en imagenes de plataformas para clasificacion o busqueda.
- Procesamiento de documentos historicos o administrativos escaneados: transcripcion de formularios y registros con tipografia variable, apoyandose en el entrenamiento sobre datasets como RCTW17, ReCTS y LSVT.
- Automatizacion de la entrada de datos: captura de matriculas, tickets o etiquetas en aplicaciones moviles o sistemas de logistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una comprobacion de fidelidad frente a la implementacion original (coincidencia exacta con `atol=0` y `rtol=0` sobre el conjunto `fidelity`), sin cifras de exactitud sobre conjuntos de evaluacion publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 23,8 millones de parametros, mas el coste de activaciones del encoder visual; no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria; el modelo es lo bastante pequeno para ejecutarse en GPUs de consumo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier modelo con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.); no se documenta compatibilidad verificada.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/PARSeq-STR@v1")`); no se documentan exportaciones a vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/PARSeq-STR | 23,8 M | no disponible | no disponible | Apache-2.0 | Hugging Face (repo `tysirai/PARSeq-STR`) |
| PARSeq original (`baudm/parseq`) | no disponible en la informacion | no disponible | no disponible | Apache-2.0 (codigo) | GitHub, release v1.0.0 |
| Alternativas STR (p. ej. TRBA, ViTSTR) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos competidores en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo de vision especializado en STR: no es un modelo de lenguaje y no debe emplearse para generacion de texto, razonamiento o tareas conversacionales.
- La licencia de los datos de entrenamiento figura como desconocida, lo que puede afectar a la seguridad juridica en despliegues comerciales pese a que codigo y pesos sean Apache-2.0.
- El conjunto de caracteres esta limitado a 94 simbolos (letras, digitos y puntuacion); no se documenta cobertura de alfabetos no latinos ni de caracteres acentuados o diacriticos.
- La evaluacion declarada compara palabras en minuscula y sin puntuacion, por lo que el rendimiento real con mayusculas o signos puede diferir.
- Riesgo de error en imagenes con baja resolucion, tipografias deformadas, oclusiones o perspectivas extremas, comun en todos los sistemas STR.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de los conjuntos de entrenamiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion independiente por la comunidad.
- La fecha de creacion del repositorio (2026-12-05) es posterior a la fecha de publicacion del paper de referencia; conviene verificar la integridad y procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/PARSeq-STR
- Paper: Bautista and Atienza, "Scene Text Recognition with Permuted Autoregressive Sequence Models", ECCV 2022: https://arxiv.org/abs/2207.06966
- Codigo original: https://github.com/baudm/parseq
- Pesos originales: https://github.com/baudm/parseq/releases/download/v1.0.0/parseq-bb5792a6.pt
