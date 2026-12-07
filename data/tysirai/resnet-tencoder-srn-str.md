# tysirai/ResNet-TEncoder-SRN-STR

## Resumen

ResNet-TEncoder-SRN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Su tarea es convertir una imagen que contiene texto (un recorte de una palabra o linea de texto) en la cadena de caracteres correspondiente. El nombre sugiere una arquitectura hibrida: un backbone convolucional de tipo ResNet como extractor visual, un codificador de tipo transformer (TEncoder) y un modulo de reconocimiento SRN (Semantic Reasoning Network, habitual en las propuestas de decodificacion con razonamiento semantico global).

El modelo es pequeno: 57.301.994 parametros (unos 57,3 millones) y un repositorio de 0,2 GB en formato safetensors. Esta escala lo situa en la liga de los reconocedores de texto ligeros, aptos para inferencia en CPU o en GPUs de consumo, no en la de los grandes modelos multimodales. Se ha entrenado con los datasets sinteticos MJSynth y SynthText, que son el estandar de preentrenamiento en este dominio.

Es relevante para quien necesite un componente OCR de palabras integrable en pipelines propios (digitalizacion de documentos, lectura de matricula, extraccion de texto en imagenes) sin depender de APIs externas. La model card declara resultados en el banco de pruebas STR de TysirAI sobre diez y tantos datasets (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los benchmarks de Union14M-L), con una precision de palabra que va del 88,2 % en IC03 al 6,76 % en el benchmark de texto curvo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone ResNet + codificador transformer (TEncoder) + modulo SRN de reconocimiento |
| Parametros totales | 57.301.994 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrenado con MJSynth y SynthText, mayoritariamente texto latino sintetico) |
| Licencia | unknown (la model card declara `license: unknown` para codigo, pesos y datos) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La denominacion del modelo apunta a una arquitectura de tres bloques: un extractor de caracteristicas visuales basado en ResNet, un codificador transformer que modela las dependencias espaciales de la secuencia de caracteristicas y un cabezal de reconocimiento SRN. El enfoque SRN (Semantic Reasoning Network) es habitual en reconocedores de texto en escena porque combina un decodificador autoregresivo con un modulo de razonamiento semantico que refina la prediccion global, mejorando la coherencia de la palabra completa frente a la decodificacion caracter a caracter.

El entrenamiento se realizo sobre MJSynth y SynthText, dos corpus sinteticos generados por composicion de texto sobre imagenes de fondo, que son la base estandar para preentrenar reconocedores STR. No se documenta el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO (no aplicables en este dominio). Tampoco se detalla en la informacion disponible ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en escena (STR): dada una imagen recortada con texto, devuelve la cadena de caracteres.
- Procesamiento de palabras y lineas cortas de texto en imagenes naturales.
- Tolerancia parcial a variaciones de iluminacion, fondo y tipografia, segun se deduce de sus resultados en SVT, IC03 e IC13.
- Capacidad limitada ante texto curvo, multi-orientado, artistico o de escenas muy desordenadas (ver benchmarks).
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni capacidades agenticas.
- Capacidades multilingues: no documentadas; el entrenamiento sintetico con MJSynth/SynthText sugiere un sesgo hacia caracteres latinos.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede leer recortes de palabras o lineas de un PDF escaneado y devolver el texto, integrado en un pipeline OCR que primero detecte las cajas de texto y luego las reconozca con este modelo. Su tamano de 57 M de parametros permite procesar lotes grandes en CPU.
- Lectura de matriculas y senalizacion: reconocimiento de cadenas cortas y bien delimitadas en imagenes de trafico, donde los resultados en IC13 (84,02 % de precision de palabra) son razonables para un modelo ligero.
- Extraccion de texto en capturas de pantalla y UI: lectura de etiquetas y campos en imagenes de interfaz generadas digitalmente, donde el texto suele ser recto y limpio.
- Preprocesado para sistemas de busqueda visual: indexar el texto contenido en imagenes de un catalogo para permitir busquedas por palabra clave.
- Moderacion y filtrado de contenido: deteccion de texto ofensivo incrustado en imagenes mediante un OCR previo que alimente un clasificador de texto.
- Reconocimiento en dispositivos con recursos limitados: al ocupar 0,2 GB en safetensors y 57 M de parametros, es viable en GPUs de consumo e incluso en CPU para tareas de bajo volumen.
- Verificacion de documentos KYC: lectura de campos de texto en fotografias de documentos de identidad, siempre que el recorte sea recto y legible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el banco STR de TysirAI (version 2026.3, ejecucion 3881f5ed5a89639f). Todos los valores estan marcados como `verified: false`.

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 84,60 | 94,78 |
| SVT | 83,93 | 94,22 |
| IC03 | 88,20 | 93,91 |
| IC13 | 84,02 | 92,47 |
| IC15 | 65,05 | 84,49 |
| SVTP | 71,63 | 88,68 |
| CUTE80 | 68,40 | 84,99 |
| SVHN | 40,74 | 41,37 |
| COCO-Text-V2 (valid) | 51,46 | 69,40 |
| TextZoom | 78,88 | 89,02 |
| Union14M-L curve | 6,76 | 39,94 |
| Union14M-L multi-oriented | 0,51 | 9,78 |
| Union14M-L artistic | 28,67 | 70,21 |

Lectura de los datos: el modelo rinde bien en benchmarks clasicos de texto recto y limpio (IC03, IIIT5K, SVT, IC13, todos por encima del 83 % de precision de palabra) y cae de forma acusada en escenas dificiles: texto curvo (6,76 %), multi-orientado (0,51 %) y artistico (28,67 %). SVHN, con digitos en escenas naturales, queda en 40,74 %. Esto es coherente con un entrenamiento exclusivamente sintetico sobre MJSynth y SynthText.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 (57 M de parametros, ~230 MB de pesos) y en torno a 0,5-1 GB con activaciones para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es mas que suficiente. Para lotes grandes, A100 o H100 permiten maximizar throughput, aunque el modelo no las necesita.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4090) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: al usar la libreria propia `tysirai` y no estar integrado en transformers, el despliegue requiere cargar los pesos safetensors con el codigo del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-TEncoder-SRN-STR (este) | 57,3 M | imagen de texto | 84,60 % | unknown | Hugging Face |
| Alternativas STR ligeras (p. ej. CRNN, SAR, SATRN) | 5-50 M | imagen de texto | variable, 80-95 % segun variante | habitualmente permisiva | repositorios publicos |
| Modelos multimodales tipo OCR (p. ej. TrOCR) | 60-600 M | imagen + texto | no comparable directamente | variable | Hugging Face |

No se dispone de datos verificados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion numerica debe tomarse con cautela. La ventaja principal de este modelo es su tamano reducido y su formato safetensors; su desventaja es la falta de documentacion sobre licencia y de integracion con ecosistemas estandar.

## Limitaciones y advertencias

- Licencia `unknown`: no se especifican condiciones para uso comercial, redistribucion ni modificacion. Es un riesgo legal relevante para produccion.
- Resultados de benchmarks no verificados (`verified: false`): deben tratarse como declaraciones del autor, no como evaluaciones independientes.
- Rendimiento muy bajo en texto curvo (6,76 %), multi-orientado (0,51 %) y artistico (28,67 %): no es adecuado para escenas naturales complejas sin un paso previo de rectificacion.
- Sesgo hacia texto sintetico latino: no hay evidencia de soporte multilingue ni de caracteres no latinos.
- Riesgo de alucinacion en el sentido de producir cadenas plausibles pero incorrectas cuando la imagen es ambigua o de baja calidad; el NED ayuda a medir la gravedad del error, pero no lo elimina.
- Dependencia de la libreria `tysirai`: no hay integracion con transformers, lo que complica el despliegue estandar y la portabilidad.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier uso conversacional requeriria un LLM adicional.
- Fecha de creacion futura (2026-12-02) en los metadatos: conviene verificar la procedencia y el estado real del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ResNet-TEncoder-SRN-STR
- Banco de resultados STR de TysirAI: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia citado en los tags (arXiv:2003.12294): https://arxiv.org/abs/2003.12294
- Dataset MJSynth: no disponible como enlace directo en la informacion proporcionada
- Dataset SynthText: no disponible como enlace directo en la informacion proporcionada
