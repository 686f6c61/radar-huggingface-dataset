# tysirai/ABINet-Synth-STR

## Resumen

ABINet-Synth-STR es una reconstruccion del modelo ABINet (Autonomous, Bidirectional and Iterative Language Modeling for Scene Text Recognition), presentado por Fang et al. en CVPR 2021. Esta publicacion concreta la distribuye el usuario tysirai bajo el ecosistema TysirAI, que empaqueta modelos de investigacion con una interfaz propia de carga e inferencia. La tarea que resuelve es el reconocimiento de texto en escenas (scene text recognition, STR): dada una imagen de una palabra o linea de texto en un entorno natural, devuelve la cadena de caracteres correspondiente.

El modelo combina un backbone visual con un modulo de modelado linguistico bidireccional e iterativo, de ahi su nombre. Segun la model card, esta version concreta fue entrenada con MJSynth, SynthText y WikiText-103, y predice 36 caracteres (letras minusculas y digitos). Los pesos no se redistribuyen: la reconstruccion se genera localmente a partir del checkpoint original publicado por los autores y un mapa de pesos del catalogo de TysirAI.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de referencia en STR con arquitectura y paper bien conocidos; por otro, advierte de que se trata de un artefacto de reconstruccion con licencia no declarada y sin datos publicados de benchmarks en la informacion disponible, lo que limita su uso directo en produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ABINet: backbone visual con modelado linguistico bidireccional e iterativo (transformer sobre secuencia de caracteres) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto de tokens; decodifica secuencias de hasta el maximo de la CharsetMapper de 36 caracteres) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el vocabulario de salida se limita a 36 caracteres: letras minusculas y digitos) |
| Licencia | unknown (la licencia del repositorio original es "ABINet for non-commercial purposes") |
| Formato de pesos | no disponible (reconstruccion local; no se redistribuyen los pesos) |

## Arquitectura y entrenamiento

ABINet sigue un diseno de tres modulos: un extractor de caracteristicas visuales (backbone CNN), un modelo linguistico bidireccional que aprende dependencias entre caracteres en ambas direcciones, y un mecanismo iterativo de refinamiento que combina las predicciones visuales con las linguisticas a lo largo de varias iteraciones. La reconstruccion de TysirAI implementa tres iteraciones, segun la model card, y decodifica con la CharsetMapper del repositorio original. Los nodos de TysirAI (str.ABINetModel@1) se escribieron a partir del paper y de los nombres y formas de los checkpoints, no del codigo del repositorio.

El entrenamiento declarado usa MJSynth y SynthText como datos sinteticos de entrenamiento, y WikiText-103 como corpus linguistico para el modulo de lenguaje. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de reconocimiento). La fidelidad de la reconstruccion se valido contra la implementacion original (modules/model_abinet_iter.py, tres iteraciones) con tolerancias atol=0 y rtol=0 sobre la salida text:labels.

## Capacidades

- Reconocimiento de texto en escenas (STR): recibe imagenes y devuelve etiquetas de texto.
- Salida restringida a 36 caracteres: letras minusculas y digitos.
- Modelado linguistico bidireccional para corregir predicciones visuales ambiguas.
- Refinamiento iterativo de la prediccion (tres iteraciones en la reconstruccion).
- Interfaz programatica via `tysirai.load("hf://tysirai/ABINet-Synth-STR@v1")` con entrada `images` y salida `text:labels`.
- No soporta tool calling, function calling, agentes, vision general, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el vocabulario de salida limita a caracteres latinos en minuscula y digitos.

## Casos de uso

- Digitalizacion de carteles y rotulos: el modelo reconoce texto en imagenes de escenas naturales, adecuado para inventariar senaletica en fotos de calle o interiores.
- Lectura de matriculas y etiquetas en imagenes controladas: con el vocabulario de 36 caracteres, encaja en tareas donde el texto esperado es alfanumerico en minuscula.
- Preprocesado en pipelines de OCR de documentos escaneados: util como modulo de reconocimiento de linea tras un detector de texto.
- Extraccion de texto de capturas y fotogramas: para indexar contenido visual en archivos multimedia.
- Investigacion en reconocimiento de texto: reproduce el modelo ABINet para experimentos comparativos con otros STR (PARSeq, TRBA, etc.).
- Prototipos de accesibilidad: lectura en voz alta de rotulos capturados con camara, integrado con un sintetizador de voz.
- Verificacion de fidelidad de implementaciones: la tolerancia cero de la fidelidad permite usarlo como referencia para validar reimplementaciones del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no declararse el numero de parametros ni el formato de pesos, no se puede estimar con rigor.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la interfaz documentada es la libreria `tysirai`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo de vision para STR, estos servidores de inferencia de LLM no son aplicables directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ABINet-Synth-STR (esta ficha) | STR | no disponible | no aplica (36 caracteres de salida) | unknown (original: no comercial) | Reconstruccion, pesos no redistribuidos |
| ABINet original (Fang et al.) | STR | no disponible en la informacion | no aplica | no comercial | Checkpoint en Google Drive / BaiduNetdisk |
| PARSeq | STR | no disponible en la informacion | no aplica | no disponible en la informacion | Repositorio publico del autor |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada (unknown) tanto para codigo como para pesos y datos; el repositorio original de ABINet se distribuye para fines no comerciales, lo que impide asumir uso comercial sin aclaracion expresa.
- Los pesos no se redistribuyen en el repositorio de Hugging Face; es necesario descargarlos del release original y reconstruir localmente.
- Vocabulario de salida muy limitado: solo 36 caracteres (minusculas y digitos), sin mayusculas, signos de puntuacion ni caracteres acentuados.
- Riesgo de alucinacion en el sentido de correcciones linguisticas incorrectas: el modulo de lenguaje puede "corregir" una lectura visual valida hacia una palabra mas probable del corpus.
- Sin datos publicados de benchmarks, latencia ni requisitos de hardware; no se puede garantizar su comportamiento en produccion sin evaluacion propia.
- Idiomas soportados no declarados; el alcance linguistico queda restringido por el vocabulario y por el corpus WikiText-103 usado en el entrenamiento.
- Artefacto de reconstruccion de un tercero, no una publicacion oficial de los autores originales; la fidelidad se valido solo contra la implementacion de referencia con tolerancia cero en la salida declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ABINet-Synth-STR
- Paper: Fang et al., "Read Like Humans: Autonomous, Bidirectional and Iterative Language Modeling for Scene Text Recognition", CVPR 2021: https://arxiv.org/abs/2103.06495
- Codigo original: https://github.com/FangShancheng/ABINet
- Pesos originales: https://drive.google.com/file/d/1mYM_26qHUom_5NU7iutHneB_KHlLjL5y/view?usp=sharing
