# OpenVoiceOS-Model-Exports/precise-hey-kit-loom

## Resumen

`precise-hey-kit-loom` es un modelo de deteccion de palabra de activacion (wake word) para la frase "hey kit", exportado a formato GGUF para su uso con el runtime `loom-py-rt`. Lo publica la organizacion OpenVoiceOS-Model-Exports y deriva del modelo Precise-lite `hey_kit` del repositorio OpenVoiceOS/precise-lite-models. No es un modelo de lenguaje generativo: es un clasificador binario de audio que distingue entre "no activacion" y "activacion" a partir de fragmentos de senal de voz.

El modelo resuelve un problema muy concreto en el ecosistema de asistentes de voz open source: proporcionar un detector de wake word ligero, ejecutable localmente y compatible con el plugin `ovos-ww-plugin-loom` de OpenVoiceOS. Su relevancia es practica para desarrolladores de asistentes de voz que quieran integrar un detector de activacion sin depender de frameworks ONNX en produccion, reutilizando la infraestructura de grafos GGUF de loom.

El modelo es extremadamente pequeno: 2.264 parametros en total. No dispone de ventana de contexto en el sentido de un LLM; opera sobre ventanas de audio de 1.600 muestras (frames) y ventanas completas de 24.000 muestras (1,5 segundos). Los pesos se distribuyen en tres ficheros GGUF especializados (extractor de caracteristicas, clasificador y ventana completa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera tipo Precise-lite (clasificador de audio), exportada como grafos GGUF |
| Parametros totales | 2.264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 24.000 muestras (1,5 s) en el grafo de ventana completa |
| Tipos de cuantizacion | no disponible (solo se documenta GGUF sin detallar niveles de cuantizacion) |
| Idiomas soportados | no disponible (depende de la frase de activacion "hey kit", en ingles) |
| Licencia | other (el repositorio de origen no incluye fichero de licencia) |
| Formato de pesos | GGUF (tres grafos: `precise_frame.gguf`, `hey_kit_classifier.gguf`, `hey_kit_fullwindow.gguf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Precise-lite, la variante ligera del sistema Precise de Mycroft para deteccion de wake words. El pipeline se divide en dos etapas encadenadas: un extractor de caracteristicas que convierte 1.600 muestras de audio en float a 13 valores MFCC (expuesto como `m.embed` en `precise_frame.gguf`), y un clasificador que recibe las ultimas 29 tramas de 13 valores MFCC aplanadas y devuelve dos salidas (`m.speech2class.infer`) correspondientes a [no-wake, wake]. Existe ademas un grafo de ventana completa (`hey_kit_fullwindow.gguf`) que acepta 24.000 muestras (1,5 s) y produce la misma puntuacion en una sola llamada, a mayor coste por salto.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de horas de audio, la composicion de muestras positivas y negativas ni si hubo tecnicas de aumento de datos o entrenamiento contrastivo. La model card solo documenta el proceso de exportacion y la paridad numerica: las puntuaciones coinciden con onnxruntime sobre el fichero ONNX de origen usando el MFCC de sonopy, y el fichero `parity.json` recoge las diferencias medidas. El script de extraccion se encuentra en la carpeta `export/`.

## Capacidades

- Deteccion binaria de la wake word "hey kit" en flujo de audio continuo.
- Extraccion de caracteristicas MFCC (13 coeficientes) a partir de ventanas de 1.600 muestras.
- Clasificacion por tramas: puntua las ultimas 29 tramas para decidir activacion.
- Modo de ventana completa: clasifica 1,5 segundos de audio en una sola inferencia.
- Integracion con el plugin `ovos-ww-plugin-loom` de OpenVoiceOS mediante los grafos divididos.
- Ejecucion local de baja latencia gracias al tamano minimo del modelo (2.264 parametros).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Asistentes de voz locales: integrar el detector en un pipeline de OpenVoiceOS para activar el asistente con la frase "hey kit", procesando audio en streaming trama a trama con bajo coste computacional.
- Dispositivos embebidos y Raspberry Pi: el modelo cabe holgadamente en cualquier SoC moderno y puede ejecutarse en CPU sin GPU, lo que lo hace adecuado para altavoces inteligentes de bajo consumo.
- Sustitucion de ONNX por GGUF en produccion: equipos que ya usan loom-py-rt pueden desplegar este detector sin anadir la dependencia de onnxruntime, manteniendo la paridad numerica documentada.
- Investigacion en wake word detection: servir como referencia ligera para comparar latencia y precision frente a otros detectores en experimentos academicos.
- Prototipado rapido de asistentes personalizados: al estar dividido en extractor y clasificador, permite sustituir el clasificador por otro entrenado para una frase distinta reutilizando el extractor MFCC.
- Pruebas de regresion de pipelines de audio: el fichero `parity.json` y el grafo de ventana completa permiten validar que una implementacion de MFCC produce puntuaciones equivalentes a la referencia.
- Educacion y demos: ejemplo minimo de exportacion de un modelo de audio a GGUF y de ejecucion de inferencia con loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la paridad numerica con onnxruntime sobre el ONNX de origen usando el MFCC de sonopy, cuyas diferencias se recogen en `parity.json`. No se dispone de tasas de falsos positivos, falsos negativos, precision, recall ni latencia medida.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo tiene 2.264 parametros y cabe en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier tarjeta con soporte CUDA puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en microcontroladores con suficiente memoria para el runtime.
- Opciones de despliegue: `loom-py-rt` con los grafos GGUF; integracion mediante `ovos-ww-plugin-loom`. No se documentan otras opciones (llama.cpp, Ollama, vLLM o TGI no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card indica que el grafo de ventana completa tiene mayor coste por salto que los grafos divididos, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| precise-hey-kit-loom | 2.264 | Detector de wake word (Precise-lite) | GGUF | other | Objeto de esta ficha |
| Precise-lite hey_kit (ONNX original) | no disponible | Detector de wake word | ONNX | no disponible (sin fichero de licencia) | Origen del que deriva; paridad numerica documentada |
| Precise (Mycroft, modelo completo) | no disponible | Detector de wake word | varios | open source (Mycroft) | Version no lite, mas pesada; no se dispone de comparacion directa |

No se dispone de datos de rendimiento comparado con alternativas como Porcupine, Snowboy o Vosk wake word, por lo que la comparativa se limita a aspectos estructurales.

## Limitaciones y advertencias

- Licencia ambigua: la model card indica licencia "other" y advierte que el repositorio de origen no contiene fichero de licencia; es necesario verificar los terminos antes de cualquier uso, incluido el comercial.
- Frase de activacion fija: el modelo solo detecta "hey kit"; no es reconfigurable sin reentrenar el clasificador.
- Idioma: la frase esta en ingles y no se documentan otros idiomas.
- Sin datos de robustez: no se han publicado tasas de falsos positivos o negativos, ni comportamiento frente a ruido, acentos o distancia al microfono.
- Riesgo de activaciones espurias en entornos ruidosos no cuantificado.
- Sin informacion sobre sesgos acusticos: al desconocerse el dataset de entrenamiento, no puede evaluarse la representatividad de voces, edades o acentos.
- Dependencia del runtime loom: el formato GGUF especifico de loom no es directamente portable a otros motores sin conversion.
- Modelo sin mantenimiento aparente: cero descargas y cero likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- No apto para tareas de lenguaje, razonamiento o generacion; su uso fuera de la deteccion de wake word no tiene sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-hey-kit-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
- Plugin de OpenVoiceOS: `ovos-ww-plugin-loom` (no se proporciona URL en la informacion disponible)
- Runtime loom: `loom-py-rt` (no se proporciona URL en la informacion disponible)
