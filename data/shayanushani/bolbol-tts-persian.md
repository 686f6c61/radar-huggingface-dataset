# shayanushani/bolbol-tts-persian

## Resumen

Bolbol es un modelo de síntesis de voz (text-to-speech) en persa (farsi) desarrollado por el usuario de Hugging Face shayanushani, entrenado como ajuste fino del modelo Chatterbox de Resemble AI. Su principal particularidad es que acepta tanto texto en escritura persa como Finglish (también llamado Pinglish, persa transcrito con letras latinas), un formato muy habitual en la comunicación informal por mensajería. El modelo ofrece dos voces: Anahita (femenina, por defecto) y Rudaki (masculina), ambas construidas como mezclas de voces de voluntarios y no diseñadas para imitar a ninguna persona real.

El modelo cuenta con aproximadamente 669 millones de parámetros en pesos safetensors y un tamaño de repositorio de 2,8 GB. Se distribuye bajo licencia Apache 2.0 y funciona de forma local y sin conexión, lo que resulta relevante para aplicaciones de privacidad y para despliegues en entornos sin acceso a la nube. El autor lo entrenó en un único MacBook Pro (M4 Max, 48 GB) durante unas 14 horas, lo que lo convierte en un caso interesante de ajuste fino accesible de un modelo TTS open source.

Su relevancia actual radica en cubrir un hueco poco atendido: la síntesis de voz en persa de calidad razonable con una licencia permisiva, soporte para transliteración latina y un proceso de entrenamiento y evaluación documentado de forma transparente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS derivado de ResembleAI/chatterbox; arquitectura interna no detallada en la información) |
| Parámetros totales | 669.418.127 aproximadamente (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Persa (farsi, código `fa`), incluyendo entrada en Finglish/Pinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Bolbol es un ajuste fino del modelo Chatterbox de Resemble AI, del que hereda la arquitectura base de síntesis de voz; la información disponible no detalla la arquitectura interna de dicha base (tipo de red, códec de audio o mecanismo de generación). El autor entrenó el modelo sobre un MacBook Pro con chip M4 Max y 48 GB de memoria durante aproximadamente 14 horas, partiendo de unos 200 horas de habla en persa con licencia abierta procedente de cuatro fuentes: Mana-TTS, Neyshekar, GPTInformal-Persian y HomoRich-G2P-Persian.

El proceso de datos incluyó la eliminación de clips ruidosos o con desajustes, el recorte a clips cortos (alrededor de 5 segundos de media) y la limitación del peso de un mismo hablante en el conjunto. Dado que el persa rara vez escribe las vocales, se incorporó un paso de pronunciación (G2P) que las infiere, con correcciones manuales de los errores conocidos del sistema. El autor indica además que realizó rondas sucesivas de escucha ciega para seleccionar las variantes que mejor funcionaban. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Síntesis de voz en persa a partir de texto en escritura persa.
- Síntesis de voz a partir de Finglish/Pinglish (persa escrito con letras latinas), con un léxico curado de más de 1.000 palabras y expresiones y más de 50.000 palabras adicionales procedentes de texto abierto en persa; las palabras nuevas se sondean mediante reglas de pronunciación.
- Dos voces seleccionables: Anahita (femenina, por defecto) y Rudaki (masculina).
- Ejecución completamente local y sin conexión a internet.
- Interfaz de línea de comandos (`bolbol "texto"`, con opciones `--voice` y `--out`) y API de Python (`Voice().say(...).save(...)`).
- No se documentan capacidades de clonación de voz, control de emociones, ni soporte de otros idiomas distintos del persa.

## Casos de uso

- Audiolibros y locuciones en persa: el modelo genera ficheros WAV a partir de texto y permite alternar entre voz femenina y masculina, adecuado para narración de contenido literario o educativo en persa.
- Lectura de mensajes en Finglish: al aceptar persa transliterado a caracteres latinos, puede convertir mensajes informales escritos habitualmente en redes de mensajería en audio comprensible.
- Generación de voces en off para vídeo y pódcast: con una velocidad de aproximadamente 20 segundos de procesamiento por cada 10 segundos de audio en un M4 Max, es viable para producción de audio no en tiempo real.
- Sistemas de accesibilidad para personas con discapacidad visual: al ejecutarse localmente y sin conexión, puede integrarse en lectores de pantalla o dispositivos de bajo coste orientados a usuarios persas.
- Aplicaciones con requisitos estrictos de privacidad: el procesamiento íntegro en local evita enviar texto a servicios en la nube, útil en entornos sanitarios, jurídicos o administrativos.
- Prototipado de asistentes de voz en persa: su licencia Apache 2.0 permite incorporarlo en pruebas de concepto y en productos comerciales sin las restricciones de otros modelos TTS con licencias no comerciales.
- Formación y experimentación en TTS: el repositorio publica el método, las notas de entrenamiento y el conjunto de pruebas de escucha, lo que lo convierte en una referencia práctica para quien quiera reproducir un ajuste fino de Chatterbox a otro idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (tipo MOS de un conjunto independiente, CER o WER) en la información disponible. El autor aporta una evaluación subjetiva propia: 100 clips de prueba calificados por el propio autor, con un 97 % considerados "Good" o "Excellent". La información proporcionada incluye únicamente encabezados parciales de la tabla del test de escucha de 100 frases (gradación de 1 a 5 realizada por una sola persona), sin cifras completas, por lo que no se reproducen aquí números adicionales.

| Evaluación | Resultado | Metodología |
|---|---|---|
| Calidad subjetiva (100 clips) | 97 % Good o Excellent | Evaluación del propio autor, un único evaluador |
| Test de escucha de 100 frases | Resultados parciales no disponibles | Gradación de 1 a 5 por un único evaluador |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,8 GB y el autor indica unos 2,6 GB de descarga para la voz.
- Hardware probado por el autor: MacBook Pro con M4 Max y 48 GB de memoria unificada.
- El autor indica que se necesita un Mac reciente o un equipo con tarjeta gráfica; no detalla modelos concretos de GPU (A100, H100, RTX 4090, etc.).
- No se confirma el soporte en GPU de consumo de gama media ni en CPU sin aceleración.
- Opciones de despliegue: el autor publica la librería `bolbol`, instalable con `pip install git+https://github.com/shayanushani/bolbol-tts-persian`, con interfaz de línea de comandos y API de Python. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y rendimiento: aproximadamente 20 segundos de cálculo por cada 10 segundos de audio generado en el M4 Max del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bolbol (shayanushani) | 669 M aprox. | No disponible | Persa (y Finglish como entrada) | Apache 2.0 | Hugging Face, repositorio GitHub del autor |
| ResembleAI/chatterbox | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otros modelos TTS en persa | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no describe alternativas específicas de TTS en persa con las que comparar parámetros, contexto, rendimiento o licencia; la única referencia comparable documentada es el modelo base Chatterbox, del que Bolbol es un ajuste fino.

## Limitaciones y advertencias

- Evaluación subjetiva realizada por una única persona y sobre un conjunto de 100 clips; el propio autor advierte de que debe interpretarse como orientativa.
- Las voces son mezclas de voces de voluntarios, por lo que no se garantiza que no exista cierta similitud con las voces originales; no están diseñadas para imitar a personas reales.
- No se documentan métricas objetivas (MOS de evaluadores independientes, WER, CER) ni comparación con modelos comerciales.
- El modelo solo cubre persa y variantes transcritas en caracteres latinos; no soporta otros idiomas.
- El sistema de pronunciación del persa infiere las vocales no escritas mediante reglas, con correcciones manuales de errores conocidos; es previsible cierta tasa de errores en palabras atípicas o nombres propios.
- El rendimiento indicado (20 s para 10 s de audio) está lejos del tiempo real; no está orientado a conversación interactiva de baja latencia.
- Aunque la licencia es Apache 2.0, debe verificarse la licencia de los conjuntos de datos de entrenamiento (Mana-TTS, Neyshekar, GPTInformal-Persian y HomoRich-G2P-Persian) en caso de despliegue comercial.
- El repositorio tiene 0 descargas y 1 me gusta en el momento de la consulta, lo que indica un nivel de validación por la comunidad todavía muy bajo.

## Enlaces

- Hugging Face: https://huggingface.co/shayanushani/bolbol-tts-persian
- Repositorio GitHub: https://github.com/shayanushani/bolbol-tts-persian
- Test de escucha (100 clips): https://github.com/shayanushani/bolbol-tts-persian/tree/main/test
- Documentación "How it works": https://github.com/shayanushani/bolbol-tts-persian/blob/main/docs/HOW-IT-WORKS.md
- Documentación "The story": https://github.com/shayanushani/bolbol-tts-persian/blob/main/docs/JOURNEY.md
- Notas de entrenamiento: https://github.com/shayanushani/bolbol-tts-persian/blob/main/docs/TRAIN.md
- Modelo base ResembleAI/chatterbox: https://huggingface.co/ResembleAI/chatterbox
- Datasets mencionados: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS, https://huggingface.co/datasets/shekar-ai/Neyshekar, https://huggingface.co/datasets/MahtaFetrat/GPTInformal-Persian, https://huggingface.co/datasets/MahtaFetrat/HomoRich-G2P-Persian
