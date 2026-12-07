# zhagaramlabs/kuyil-1.4m

## Resumen

Kuyil 1.4M (குயில், "cuco" en tamil) es un modelo de sintesis de voz (text-to-speech) en tamil desarrollado por Zhagaram Labs, un laboratorio sin animo de lucro centrado en IA para tamil. A diferencia de los TTS neuronales convencionales, que requieren cientos de millones de parametros y GPUs para inferencia en tiempo real, Kuyil comprime el pipeline completo (codificador de texto, predictor de duracion, decodificador acustico y vocoder FARGAN) en 1.401.562 parametros, lo que permite sintesis a 18-22 veces la velocidad de tiempo real en un solo hilo de CPU.

El modelo lee escritura tamil, palabras inglesas en alfabeto latino y numeros o cantidades en rupias tal como se pronuncian coloquialmente. Esta disenado para entornos con recursos muy limitados: telefonos moviles, lectores de pantalla y agentes de voz embebidos. La receta arquitectonica deriva de PiVo-1.4M, reconstruida para el inventario fonetico del tamil con un frontend de texto especifico que modela alofonia de oclusivas y consonantes geminadas del tamil hablado.

Es relevante ahora porque demuestra que un TTS de calidad util (error de caracter del 2,4 % en habla sintetica frente al 2,7 % de las grabaciones originales, medido con reconocimiento automatico) cabe en menos de 1,5 millones de parametros con licencia CC BY 4.0, lo que abre la sintesis de voz tamil a dispositivos sin acelerador. El modelo se distribuye en formato safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de texto + predictor de duracion + decodificador causal FARGAN (estilo PiVo) |
| Parametros totales | 1.401.562 (incluye vocoder); 585.005 en safetensors del repo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 frames maximos por token (`max_token_frames`: 200); ventana de 64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX) |
| Idiomas soportados | tamil (ta) e ingles (en, palabras en alfabeto latino) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, ONNX |
| Frecuencia de muestreo de salida | 16 kHz |
| Voces | 2 (femenina y masculina) |
| Vocabulario | 128 tokens |
| Anchura del modelo | 96 (`width`), FF 192, 4 cabezas, 2 cabezas KV |
| Capas | 6 de texto, 2 de decodificador |
| Features acusticas | 20 dimensiones FARGAN cada 10 ms |
| Dataset de entrenamiento | SPRINGLab/IndicTTS_Tamil (IIT Madras): 8.876 enunciados, 23,0 h |

## Arquitectura y entrenamiento

Kuyil sigue la receta de PiVo-1.4M adaptada al tamil. El pipeline consta de un encoder de texto que convierte la secuencia de fonemas en representaciones, un predictor de duracion que estima cuantos frames ocupa cada unidad, y un decodificador causal de 2 capas que predice 20 caracteristicas FARGAN cada 10 ms. El vocoder FARGAN de PiVo (incluido en el subdirectorio `pivo/`) transforma esas caracteristicas en audio a 16 kHz. La configuracion exacta es: vocabulario de 128, anchura 96, FF 192, 4 cabezas de atencion con 2 cabezas KV, kernel 5, anchura de duracion 64, dropout 0,1.

El entrenamiento usa el corpus IndicTTS Tamil de IIT Madras (via el espejo SPRINGLab/IndicTTS_Tamil), con 9.437 frases de un hablante femenino y uno masculino. Tras recorte de bordes y deduplicacion por texto normalizado (0 % de solapamiento entre train, val y test), se empaquetan 8.876 enunciados (23,0 h): 8.559 de entrenamiento, 149 de validacion y 168 de test. La alineacion fonetica se obtiene con Montreal Forced Aligner 3.4.3 entrenado sobre el split de entrenamiento con un inventario fonetico tamil propio. La funcion de perdida combina smooth-L1 sobre caracteristicas normalizadas y 0,1 x error cuadratico sobre log-duraciones. Se entreno con batch 8, learning rate 3e-4 y 90 epocas en una H100 (3 semillas en paralelo por tamano); los pesos publicados corresponden a la epoca 53, la de menor perdida de validacion (0,2089). No se aplico el refinamiento adversarial de PiVo. El frontend de texto mapea letras tamil a 74 fonemas, modela alofonia de oclusivas y consonantes geminadas, y enruta palabras inglesas por CMUdict mapeado a fonemas tamil.

## Capacidades

- Sintesis de voz en tamil a partir de texto en escritura tamil.
- Lectura de palabras inglesas en alfabeto latino dentro de texto tamil (via CMUdict).
- Lectura de numeros y cantidades en rupias (₹) segun la pronunciacion coloquial.
- Dos voces: femenina y masculina, ambas derivadas de hablantes reales de IndicTTS.
- Inferencia en CPU a 18-22 veces tiempo real (RTF 0,045) en un solo hilo de Apple Silicon, vocoder incluido.
- Salida de audio a 16 kHz como array NumPy en la API de Python.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta vision ni audio de entrada.

## Casos de uso

- Lectores de pantalla en dispositivos moviles: el modelo cabe en un telefono sin GPU y sintetiza a 18-22x tiempo real en un hilo de CPU, lo que permite leer texto de pantalla en tamil con latencia imperceptible y sin conexion.
- Agentes de voz embebidos: al ser un TTS de 1,4 M de parametros con RTF 0,045, se puede integrar en asistentes por voz locales que necesiten responder en tamil sin depender de la nube.
- Accesibilidad para personas con discapacidad visual: lectura de documentos, noticias o interfaces en tamil con calidad de inteligibilidad comparable a grabaciones humanas (2,4 % de error de caracter frente a 2,7 % de las originales).
- Audiolibros y contenido literario: el modelo esta entrenado sobre lectura literaria de IndicTTS, por lo que es adecuado para narrar prosa y poesia en tamil con entonacion de lectura.
- Anuncios y avisos automatizados: lectura de numeros, cantidades en rupias y texto mixto tamil-ingles para sistemas de megafonia, IVR o notificaciones telefonicas.
- Prototipado e investigacion en TTS de bajos recursos: al ser un modelo diminuto con licencia CC BY 4.0 y codigo abierto, sirve como base para experimentar con nuevos idiomas o voces en entornos academicos.
- Sistemas de navegacion o kioscos interactivos: sintesis local de indicaciones en tamil sin necesidad de conectividad ni acelerador hardware.

## Benchmarks y rendimiento

Evaluacion sobre 168 frases estrictamente no vistas de IndicTTS (0 % de solapamiento de texto normalizado con entrenamiento), transcritas con IndicConformer-600M y comparadas con las grabaciones originales. Son frases literarias con palabras compuestas largas, por lo que el error de palabra es alto incluso en las grabaciones; el error de caracter es la medida mas estable.

| Audio | Error de caracter | Error de palabra |
|---|---|---|
| Grabaciones originales | 2,7 % | 17,2 % |
| Kuyil 1.4M (v1.1, run `1.4m-s44`) | 2,4 % | 14,6 % |

Factor de tiempo real (RTF): 0,045 en un hilo de CPU de Apple Silicon, vocoder incluido (18-22x mas rapido que tiempo real). No se han publicado resultados de naturalidad subjetiva (MOS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU. Con 1,4 M de parametros, el peso en memoria es del orden de unos pocos MB.
- GPU recomendadas: no necesarias. Cualquier CPU moderna es suficiente; se ha medido en un hilo de Apple Silicon.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con suficiente RAM.
- Opciones de despliegue: el repositorio oficial `github.com/zhagaramlabs/kuyil` (Python, gestionado con `uv`), pesos en safetensors y ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un TTS de este tamano).
- Latencia y throughput: RTF 0,045 en un hilo de CPU de Apple Silicon; 18-22x tiempo real.
- Entrenamiento: una H100 para el modelo publicado (3 semillas en paralelo por tamano).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuyil 1.4M | 1,4 M (con vocoder) | tamil, ingles (palabras) | 200 frames max. por token | CC BY 4.0 | Hugging Face, GitHub |
| Kuyil 5M | no disponible | tamil, ingles | no disponible | CC BY 4.0 | Hugging Face |
| Kuyil 20M | no disponible | tamil, ingles | no disponible | CC BY 4.0 | Hugging Face |
| PiVo-1.4M | 1,4 M (aprox.) | no disponible | no disponible | no disponible | Hugging Face (empero-ai) |

Los tres tamanos de Kuyil (1.4m, 5m, 20m) igualan o superan a las grabaciones originales en inteligibilidad segun la model card. No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo dos voces, ambas de lectura de estudio de tamil literario; el habla conversacional sonara leida.
- El frontend de texto maneja tanglish, pero el modelo nunca ha escuchado habla tanglish, por lo que la pronunciacion puede ser incorrecta.
- La naturalidad no ha sido evaluada por oyentes nativos (sin MOS publicado).
- Riesgo de alucinacion acustica o pronunciacion erronea en palabras fuera del inventario fonetico o en neologismos.
- Las voces corresponden a dos personas reales grabadas para la base de datos TTS de IIT Madras: no deben usarse para suplantar identidades y debe indicarse que el habla es sintetica cuando sea relevante.
- Licencia CC BY 4.0: permite uso comercial con atribucion a Zhagaram Labs y a IndicTTS de IIT Madras; deben conservarse los avisos del fichero `NOTICE`.
- Entrenado unicamente sobre IndicTTS Tamil (23 h, dos hablantes); la cobertura de estilos y acentos es muy limitada.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhagaramlabs/kuyil-1.4m
- Variante 5M: https://huggingface.co/zhagaramlabs/kuyil-5m
- Variante 20M: https://huggingface.co/zhagaramlabs/kuyil-20m
- Codigo: https://github.com/zhagaramlabs/kuyil
- Sitio del autor: https://zhagaramlabs.com
- Dataset: https://huggingface.co/datasets/SPRINGLab/IndicTTS_Tamil
- Modelo base de la receta (PiVo-1.4M): https://huggingface.co/empero-ai/PiVo-1.4M
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
