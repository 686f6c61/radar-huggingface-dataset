# santoshdahal/meena-small

## Resumen

Meena Small es un modelo de síntesis de voz (text-to-speech) especializado en nepalí, desarrollado por Santosh Dahal. Su principal singularidad es que todo el sistema se empaqueta en un único archivo ONNX de 90 MB que convierte texto en audio directamente sobre una CPU convencional, sin necesidad de fonemizador, dependencias del sistema ni GPU. El modelo acepta texto en nepalí (escritura devanagari) y en inglés, y también maneja mezcla de ambos idiomas dentro de una misma frase.

El repositorio incluye una implementación en Python (`meena.py`) que actúa tanto como CLI como servidor HTTP para agentes de voz, y el formato ONNX permite ejecutarlo desde Node.js, navegador (onnxruntime-web), C#, Java, Rust o C++. Existe una versión mayor, Meena Large (355 MB), con la misma voz y mejor precisión de pronunciación, pero a mayor coste computacional.

Su relevancia radica en ofrecer TTS de calidad razonable para un idioma con pocos recursos (nepalí) en un despliegue extremadamente ligero y con licencia CC BY 4.0 que permite uso comercial sin restricciones más allá de la atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX de un solo archivo; no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; límite de 500 caracteres por llamada de síntesis |
| Tipos de cuantizacion | no disponible (se distribuye un único archivo ONNX de 90 MB) |
| Idiomas soportados | nepalí (devanagari) e inglés |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`meena-small.onnx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo ni los datos de entrenamiento empleados: no se especifica si se trata de un transformer, un modelo acústico con vocoder integrado u otra variante. Lo que sí se indica es la interfaz de inferencia: el modelo recibe un tensor `text` de tipo int64 con los puntos de código Unicode del texto normalizado en NFC, y un tensor `scales` de tipo float32 de longitud 3 que controla variación, longitud y variación de ritmo (valores por defecto `0.333, 1.16, 0.8`). La salida es un tensor `audio` float32 con audio mono a 22.050 Hz.

No se mencionan datos sobre número de tokens de entrenamiento, composición del dataset, ni técnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones técnicas específicas más allá de la integración en un único archivo ONNX sin fonemizador externo. La evaluación reportada se realizó sobre 60 frases retenidas (20 en nepalí, 20 mixtas y 20 en inglés) que no se usaron para construir el modelo.

## Capacidades

- Síntesis de voz en nepalí escrito en devanagari, incluyendo el signo danda (।) y puntuación común.
- Mezcla de nepalí e inglés dentro de una misma frase, cada idioma en su escritura correspondiente (por ejemplo, "तपाईंको order confirm भयो").
- Síntesis de frases completas en inglés, con menor precisión que en nepalí.
- Lectura de números: los dígitos devanagari se leen en nepalí (२०२६ → दुई हजार छब्बीस) y los dígitos occidentales se leen en inglés (2026 → two thousand twenty six).
- Control de velocidad de habla mediante el parámetro `speed` (rango 0,8 a 1,3).
- Síntesis por frases con streaming (`tts.sentences()`), devolviendo fragmentos float32 a 22.050 Hz.
- Servidor HTTP integrado (`--serve`) con endpoints `GET /speak` y `POST /speak` que devuelven un archivo WAV.
- Ejecución multiplataforma vía ONNX Runtime: Python, Node.js, navegador, C#, Java, Rust y C++.
- No dispone de control de emociones, estilos de habla ni selección de voz: hay una única voz y un único estilo.

## Casos de uso

- Atención al cliente automatizada en nepalí: el modelo puede integrarse en un agente de voz que convierta respuestas de texto en audio en tiempo real, ejecutándose en CPU de servidores pequeños sin GPU, lo que reduce costes de infraestructura para mercados con recursos limitados.
- Recordatorios y notificaciones telefónicas: la síntesis de frases cortas como recordatorios de citas o avisos de entrega encaja con el límite de 500 caracteres por llamada y con el bajo consumo de CPU del modelo.
- Sistemas de información de saldo o estado de pedidos: el modelo lee correctamente números en devanagari y frases mixtas nepalí-inglés, adecuado para mensajes del tipo "तपाईंको balance २०२६ रुपैयाँ छ".
- Integración en aplicaciones web o móviles sin backend pesado: al ser un archivo ONNX de 90 MB, puede ejecutarse en el navegador con onnxruntime-web o en apps de escritorio, evitando el envío de texto a servicios en la nube.
- Accesibilidad para personas con discapacidad visual en nepalí: lectura de contenido textual en devanagari mediante la API de streaming por frases, que permite reproducir párrafos largos troceados en oraciones.
- Generación de audio para contenidos educativos o informativos en nepalí: locuciones para vídeos, cursos o boletines donde se necesita una voz sintética ligera y con licencia permisiva para uso comercial.
- Prototipado de agentes de voz multiidioma: el servidor HTTP integrado permite conectar el TTS a un pipeline de agente conversacional (ASR + LLM + TTS) en un entorno local sin GPU.

## Benchmarks y rendimiento

| Metrica | Meena Small | Meena Large |
|---|---|---|
| Naturalidad UTMOS (1–5, mayor es mejor): nepalí / mixto / inglés | 3,97 / 3,96 / 4,28 | 3,92 / 3,96 / 4,26 |
| Tasa de error de caracteres (ASR), nepalí | 3,8 % | 3,2 % |
| Velocidad en 1 hilo de CPU (menor es más rápido) | 0,04× tiempo real | 0,08× tiempo real |

Evaluación realizada sobre 60 frases retenidas (20 nepalí, 20 mixtas, 20 inglés) no utilizadas en la construcción del modelo. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; no se menciona soporte GPU en la model card.
- Cabe en cualquier CPU moderna: el archivo pesa 90 MB y la velocidad reportada es de 0,04× tiempo real en un solo hilo de CPU (es decir, aproximadamente 25 segundos de cómputo por segundo de audio).
- Opciones de despliegue: ONNX Runtime en Python (script `meena.py` con modo CLI y modo servidor HTTP), Node.js (`onnxruntime-node`), navegador (`onnxruntime-web`), C#, Java, Rust y C++.
- Latencia y throughput: 0,04× tiempo real en 1 hilo de CPU para Meena Small; 0,08× para Meena Large. El modelo permite procesar varias voces en paralelo en el mismo servidor.
- Dependencias: `onnxruntime`, `numpy` y `huggingface_hub` para Python; no requiere fonemizador ni paquetes del sistema.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Ejecucion | Licencia | Notas |
|---|---|---|---|---|---|
| Meena Small | 90 MB (ONNX) | nepalí, inglés | CPU, multiplataforma | CC BY 4.0 | Un solo archivo, sin fonemizador, 0,04× tiempo real |
| Meena Large | 355 MB (ONNX) | nepalí, inglés | CPU, multiplataforma | CC BY 4.0 | Misma voz, mejor pronunciación, 0,08× tiempo real |
| Alternativas TTS para nepalí | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre otros modelos comparables en la documentación proporcionada |

## Limitaciones y advertencias

- No soporta nepalí romanizado: el texto debe escribirse en devanagari; las cadenas en alfabeto latino se leen como inglés.
- Las cadenas largas de dígitos (más de siete, como números de teléfono o de cuenta) se leen incorrectamente; deben agruparse ("९८४१ २३४ ५६७") o escribirse en palabras.
- Las abreviaturas y símbolos se leen tal como están escritos; hay que expandirlos manualmente si se desea otra pronunciación.
- Existe una única voz y un único estilo de habla; no hay control de emociones ni de entonación.
- El inglés se sintetiza con menor precisión que el nepalí.
- Límite de 500 caracteres por llamada; los textos más largos deben trocearse por frases (el script `meena.py` lo hace automáticamente).
- Riesgo de uso indebido: al ser una voz sintética, la model card advierte explícitamente contra su uso para suplantación de identidad, fraude, acoso o desinformación, y recomienda informar a los oyentes de que se trata de voz sintética.
- Licencia CC BY 4.0: permite uso comercial sin autorización previa, pero exige atribución ("Meena by Santosh Dahal" con enlace a la página del modelo).
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento fuera de los dominios evaluados.

## Enlaces

- Hugging Face (Meena Small): https://huggingface.co/santoshdahal/meena-small
- Hugging Face (Meena Large): https://huggingface.co/santoshdahal/meena-large
- Script de inferencia: https://huggingface.co/santoshdahal/meena-small/resolve/main/meena.py
- Muestras de audio: https://huggingface.co/santoshdahal/meena-small/resolve/main/samples/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Contacto del autor: https://www.suntos.com.np/#contact
