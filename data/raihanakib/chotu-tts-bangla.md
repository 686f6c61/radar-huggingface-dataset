# RaihanAkib/Chotu-TTS-Bangla

## Resumen

Chotu-TTS Bangla es un modelo de síntesis de voz (text-to-speech) en bengalí de apenas 0,9 millones de parámetros y 3,6 MB, developed por RaihanAkib a partir de Chotu-TTS v0.3 de KingNish mediante ajuste fino (*finetune*) sobre aproximadamente dos horas de voz bengalí de Bangladesh. Incluye seis voces predefinidas y un pipeline mínimo que convierte texto bengalí en audio WAV.

El modelo cubre una necesidad poco atendida: TTS en bengalí con un tamaño tan reducido que puede ejecutarse en CPU o en hardware muy limitado. Su relevancia ahora es sobre todo investigativa y de prototipado: demuestra que un modelo de menos de un millón de parámetros puede producir voz inteligible en un idioma de bajos recursos, aunque el propio autor lo describe como un experimento temprano.

La ficha se basa únicamente en la información publicada en la model card de Hugging Face. No hay datos de benchmarks, latencia ni evaluación formal de calidad subjetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS basado en Chotu-TTS v0.3; implementación en PyTorch) |
| Parametros totales | 0,9 millones (tamaño del archivo de pesos: 3,6 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de texto a voz; no se especifica límite de caracteres en la model card) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch FP32 por defecto; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Bengalí (bn), concretamente bengalí de Bangladesh |
| Licencia | CC BY-SA 4.0 para modelo y muestras; código (`bn_g2p.py`, `speak.py`) bajo Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, archivo `chotu_tts_bangla.pt`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Chotu-TTS v0.3 de KingNish (Apache-2.0), un modelo extremadamente compacto de 0,9 millones de parámetros. No se detalla en la model card la arquitectura interna (si es autoregresiva, no autoregresiva o un híbrido); solo se indica que está implementada en PyTorch y que la conversión de texto a fonemas se hace mediante `bn_g2p.py`, un script propio construido sobre la librería `uccharan` para aplicar reglas de pronunciación del bengalí.

El entrenamiento utilizó aproximadamente dos horas de audio de seis hablantes del subconjunto bengalí de Bangladesh del corpus OpenSLR SLR37 (Google, CC BY-SA 4.0). Antes del entrenamiento se realinearon una segunda vez las duraciones de los fonemas, porque la primera alineación comprimía algunos sonidos y provocaba tartamudeo en palabras como "চলবে". No se menciona uso de RLHF, DPO ni otras técnicas de alineación preferencial. El autor indica que las herramientas de entrenamiento se apoyan en el trabajo de tubackkhoa.

## Capacidades

- Síntesis de voz en bengalí de Bangladesh a partir de texto en escritura bengalí.
- Seis voces masculinas diferenciadas (`--voice 1` a `--voice 6`).
- Conversión de texto a fonemas mediante reglas y listas de palabras (`bn_g2p.py`), no mediante un modelo neuronal de G2P.
- Generación de archivos WAV mediante el script `speak.py`.
- No hay soporte de tool calling, agentes, razonamiento ni capacidades multimodales: es exclusivamente un modelo TTS.
- No convierte números ni palabras en inglés: el usuario debe escribirlos en letras bengalíes.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Prototipado de interfaces de voz en bengalí: un desarrollador puede integrar el modelo en una aplicación de escritorio o web para leer mensajes cortos en voz alta gracias a que el peso de 3,6 MB cabe en cualquier entorno y no requiere GPU.
- Accesibilidad para personas con discapacidad visual: lectura de notificaciones o textos breves en bengalí en dispositivos de recursos limitados, como Raspberry Pi, donde un modelo TTS convencional sería demasiado pesado.
- Generación de avisos y locuciones en aplicaciones móviles offline: el tamaño de 3,6 MB permite empaquetar el modelo dentro del APK sin dependencias de servidores externos.
- Aprendizaje de idiomas: los seis perfiles de voz permiten practicar escucha de frases cortas en bengalí de Bangladesh con pronunciación fija.
- Evaluación académica de TTS de bajos recursos: sirve como línea base para comparar métodos de G2P y de entrenamiento sobre corpus pequeños (dos horas de audio).
- Investigación sobre reutilización de checkpoints: al ser un finetune de Chotu-TTS v0.3, es un punto de partida para adaptar el modelo a otros idiomas o dialectos con corpus igualmente reducidos.
- Avisos públicos automatizados en comercios o transporte: locuciones prefijadas de frases cortas que se regeneran en función del contexto y se reproducen por altavoz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que no hay pruebas de escucha ni métricas (MOS, WER u otras): la calidad solo ha sido valorada subjetivamente por un único hablante nativo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB, dado que los pesos ocupan 3,6 MB y el modelo tiene 0,9 millones de parámetros; puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU (incluso integrada) es suficiente.
- Cabe en cualquier GPU de consumo (RTX 3050, RTX 4090, etc.) e incluso en hardware sin GPU.
- Opciones de despliegue: la model card solo documenta el uso mediante el paquete `chotu-tts[torch]` y el script `speak.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de software: Python 3.10 o superior, `chotu-tts[torch]`, `soundfile` y, para la conversión fonética, la dependencia `uccharan`.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia de categoría, el modelo base Chotu-TTS v0.3 (KingNish, Apache-2.0) es el punto de partida del finetune, pero la model card no ofrece métricas que permitan comparar calidad ni rendimiento con sistemas TTS bengalíes de mayor tamaño.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chotu-TTS Bangla (este modelo) | 0,9 M | No aplica | CC BY-SA 4.0 (modelo) / Apache-2.0 (código) | Hugging Face |
| Chotu-TTS v0.3 (base) | 0,9 M | No aplica | Apache-2.0 | Hugging Face |
| Otros modelos TTS bengalíes | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La calidad solo ha sido juzgada por un único hablante nativo; no existen pruebas de escucha ni puntuaciones objetivas.
- Las seis voces son de tono masculino y el autor advierte de que pueden sonar algo robóticas.
- La pronunciación depende de reglas escritas a mano y de listas de palabras cortas, por lo que palabras poco frecuentes, nombres propios y préstamos lingüísticos pueden pronunciarse de forma incorrecta.
- Los números y las palabras en inglés no se convierten automáticamente: deben escribirse en letras bengalíes.
- Entrenado con bengalí de Bangladesh, no con bengalí de India; puede presentar diferencias de pronunciación en el dialecto indio.
- La licencia CC BY-SA 4.0 obliga a citar la autoría y a compartir cualquier versión modificada bajo la misma licencia, también en uso comercial.
- El autor pide explícitamente no emplear el modelo para simular la voz de personas reales ni para hacer creer que alguien dijo algo que no dijo.
- Es un experimento temprano sin garantías de robustez para producción; conviene validar manualmente la salida antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RaihanAkib/Chotu-TTS-Bangla
- Modelo base Chotu-TTS v0.3: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Repositorio Chotu-TTS (KingNish): https://github.com/KingNish24/chotu-tts
- Contribución de herramientas de entrenamiento (tubackkhoa): https://github.com/KingNish24/chotu-tts/pull/2
- Corpus OpenSLR SLR37: https://www.openslr.org/37/
- Librería `uccharan`: https://pypi.org/project/uccharan/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Artículo SLTU 2018 sobre datos TTS de bengalí y otros idiomas: http://dx.doi.org/10.21437/SLTU.2018-14
