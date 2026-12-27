# sivasub987/nekospeak-neutts-mini-1

## Resumen

NekoSpeak mirror: NeuTTS Mini 1 es un espejo no oficial y sin modificar de los ficheros del modelo NeuTTS Mini 1 de Neuphonic, preparado por el usuario sivasub987 para su integración en la aplicación Android NekoSpeak 1.6.0. Se trata de un sistema de texto a voz (TTS) de pequeño tamaño pensado para ejecución en dispositivo, con pesos en formato GGUF cuantizados a Q8_0.

El paquete incluye el backbone (`neutts-backbone-q8_0.gguf`, 54,1 MB), el decoder (`neutts-decoder-q8_0.gguf`, 24,5 MB), la configuración a 24 kHz y 22 voces integradas (20 utilizables en 8 idiomas, más 2 voces en japonés que requieren un diccionario excluido del espejo). Con 37.043.409 parámetros totales según los metadatos del Hub y un tamaño de repositorio de unos 0,1 GB, es un modelo ligero orientado a síntesis de voz local sin dependencia de la nube.

Su relevancia radica en que permite síntesis de voz multilingüe en dispositivos con recursos limitados (móviles Android, portátiles) y en que los ficheros son idénticos byte a byte a los del repositorio upstream `neuphonic/neutts-mini-1`, verificado mediante SHA-256, lo que facilita su uso cuando el repositorio original está restringido (gated). La licencia NeuTTS Open License v1.1 permite uso comercial solo por debajo de 1.000.000 USD de ingresos anuales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS con backbone y decoder separados; el backbone incorpora tokenizador de texto de Qwen3-TTS) |
| Parámetros totales | 37.043.409 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (backbone y decoder; formato GGUF) |
| Idiomas soportados | en, fr, de, es, pt, it, ko, zh (ja listado pero no usable en este espejo) |
| Licencia | NeuTTS Open License v1.1 (uso comercial limitado a entidades con ingresos anuales < 1.000.000 USD) |
| Formato de pesos | GGUF (Q8_0); config.json y voces .mtv |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni del entrenamiento en la información proporcionada. Lo que sí se documenta es que el sistema se compone de dos ficheros GGUF: un backbone (`neutts-backbone-q8_0.gguf`, 54.083.840 bytes) y un decoder (`neutts-decoder-q8_0.gguf`, 24.452.704 bytes). El backbone contiene el tokenizador de texto procedente de Qwen3-TTS-12Hz-1.7B-Base (Licencia Apache 2.0, Copyright 2026 Alibaba Cloud) y el decoder incorpora dos proyecciones de salida de cuantizador y una inversa de la misma procedencia.

La generación de voz se complementa con ficheros de voz `.mtv` de 80–101 KB cada uno. Las voces integradas se construyen a partir de grabaciones con licencias CC BY 4.0 y CC0 1.0 (fuentes FLEURS y Common Voice). El sistema funciona en CPU en Android según indica la documentación del paquete; las variantes Core ML para Apple Neural Engine existen en upstream pero quedan excluidas de este espejo. Tampoco se incluye el encoder de voz (`neutts-voice-encoder-q8_0.gguf`, 49 MB), por lo que no es posible clonar voces nuevas desde grabaciones con este paquete; solo se pueden usar las 20 voces utilizables integradas.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz con 22 voces integradas (20 utilizables, 2 en japonés bloqueadas).
- Soporte multilingüe en 8 idiomas: inglés, francés, alemán, español, portugués, italiano, coreano y chino.
- Voces por idioma: en (amelia, oscar), de (jonas, lena, felix), es (lucia, carmen, diego), fr (camille, chloe, louis), it (giulia, marco), ko (minji, junho), pt (rafael, beatriz), zh (wei, mei, hao), ja (haruka, kenji, no usables).
- Ejecución en dispositivo sin necesidad de conexión a la nube.
- Selección de voz mediante ficheros `.mtv` y apertura por ruta (`neutts_voice_open[_ex]`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni visión en la información disponible.
- No es un modelo de texto generativo; es un sistema específico de TTS.

## Casos de uso

- Integración en aplicaciones móviles Android: el tamaño total (menos de 80 MB de pesos) y la ejecución en CPU permiten empaquetar el modelo en una APK o descargarlo bajo demanda para leer notificaciones, mensajes o contenido en voz alta sin conexión.
- Lectura por voz de contenido accesible: para personas con discapacidad visual o lectoras de pantalla, el modelo ofrece 20 voces en 8 idiomas que cubren la mayoría de casos de lectura de texto en aplicaciones.
- Asistentes de voz locales: al funcionar en dispositivo, permite construir asistentes con privacidad por diseño, donde el texto no sale del dispositivo antes de convertirse en audio.
- Locución en aplicaciones educativas: generación de audio para lecciones, ejercicios y material de idiomas en varios idiomas europeos y asiáticos, con voces asignadas por idioma.
- Sistemas de navegación o avisos embarcados: anuncios cortos en tiempo real con una latencia reducida al no requerir red ni servidores externos.
- Contenido de audio interno para empleados o sistemas corporativos con ingresos por debajo del umbral de la licencia: avisos, mensajes de bienvenida o síntesis de textos internos sin coste por uso de API.
- Prototipado de productos de voz en investigación: al ser pesos idénticos a los de upstream y estar disponibles sin restricciones gated, permite reproducir resultados de NeuTTS Mini 1 en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tres pesos aproximadamente de 78,5 MB en Q8_0 (54,1 MB backbone + 24,5 MB decoder), más unos 2 MB de voces y configuraciones. La VRAM o RAM necesaria es muy reducida, por debajo de 0,2 GB contando buffers de inferencia.
- Diseñado para ejecución en CPU; el paquete está orientado a Android (donde la librería corre en CPU) y las variantes Core ML para Apple Neural Engine se excluyen en este espejo.
- Cabe en tarjetas consumer de cualquier generación (RTX 3090, RTX 4090, RTX 4060) y en dispositivos móviles, pero la aceleración GPU no se documenta en esta versión.
- Opciones de despliegue: runtime de NeuTTS (`neutts` v2.0.1, descargado aparte del espejo); no se documenta el uso con vLLM, llama.cpp, Ollama o TGI, dado que el formato GGUF aquí se usa con el runtime propio de NeuTTS.
- Latencia y throughput: no disponible en la información proporcionada.
- Frecuencia de muestreo de salida: 24 kHz (según `config.json`).

## Comparativa con modelos similares

No hay información suficiente en la documentación para comparar con alternativas concretas. Se indica que el backbone incorpora el tokenizador de Qwen3-TTS-12Hz-1.7B-Base (Qwen, Alibaba Cloud), pero el tamaño y licencia de Qwen3-TTS difieren sustancialmente de NeuTTS Mini 1 (1,7B frente a 37M parámetros).

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NekoSpeak mirror: NeuTTS Mini 1 | 37,04 M | no disponible | NeuTTS Open License v1.1 | Espejo público; upstream gated |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7 B (según nombre) | no disponible | Apache 2.0 | Público en Hugging Face |
| Otras alternativas TTS en dispositivo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio es un espejo no oficial y no está afiliado ni respaldado por Neuphonic.
- Licencia no OSI: la NeuTTS Open License v1.1 restringe el uso comercial a entidades con ingresos anuales inferiores a 1.000.000 USD; por encima de ese umbral se requiere licencia de pago de Neuphonic. Las organizaciones sin ánimo de lucro cualificadas están exentas solo para uso no comercial o de investigación.
- El japonés aparece listado en `config.json` pero no es usable: el diccionario Open JTalk (`japanese/`, 107 MB) queda excluido del espejo. Debe tratarse como idioma no disponible y el sistema rechaza su síntesis.
- Sin encoder de voz: no se puede clonar ni crear una voz nueva a partir de una grabación con este paquete; solo se dispone de las voces integradas.
- Riesgo de calidad limitada en la síntesis por el tamaño reducido (37 M parámetros) y la cuantización Q8_0 fija, que no se puede cambiar en este paquete.
- No se documentan datos sobre sesgos por voz, acento o idioma; las voces proceden de FLEURS y Common Voice y heredan las características y sesgos de esas grabaciones.
- No hay información de entrenamiento ni de métricas; no se puede evaluar calidad objetiva sin probar las voces.
- Excluye los artefactos Core ML, por lo que no se beneficia del Apple Neural Engine en dispositivos Apple.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/sivasub987/nekospeak-neutts-mini-1
- Repositorio upstream (gated): https://huggingface.co/neuphonic/neutts-mini-1
- Repositorio de código upstream: https://github.com/neuphonic/neutts
- Qwen3-TTS (componente con licencia Apache 2.0): https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Neuphonic: https://neuphonic.com
