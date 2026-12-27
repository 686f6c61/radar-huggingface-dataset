# TilLabs/pocket-tts-kz

## Resumen

pocket-tts-kz es un modelo de síntesis de voz (text-to-speech) en kazajo desarrollado por TilLabs, obtenido por ajuste fino de kyutai/pocket-tts. Su propuesta principal es ofrecer TTS emocional y multi-locutor que se ejecuta más rápido que el tiempo real en CPU: el paquete int8 ocupa 179 MB y alcanza 4,26 veces el tiempo real en 4 núcleos de una CPU de servidor de 2014, con una latencia hasta el primer audio de unos 70 ms.

El repositorio incluye cuatro variantes: un modelo destilado de 6 capas en int8 (179 MB) y en fp32 (438 MB), un modelo de 24 capas sin destilar (1,34 GB) pensado como profesor de destilación y para inferencia en GPU, y una base kazaja de 24 capas (1,34 GB) con 5 locutores para ajuste fino propio. El modelo de 6 capas tiene 89 M de parámetros y los de 24 capas 316 M, a los que se suman unos 20 M del códec de audio Mimi.

Su relevancia radica en cubrir un idioma con poca oferta de TTS de calidad (kazajo, código kk) con un modelo desplegable sin GPU, seis emociones conmutables dentro de un mismo texto y una receta de ajuste fino abierta bajo licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de TTS basado en kyutai/pocket-tts con códec de audio Mimi; variantes de 6 y 24 capas |
| Parámetros totales | 89 M (6 capas) + 20 M del códec Mimi; 316 M (24 capas) + 20 M del códec Mimi |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (archivo principal) y fp32 |
| Idiomas soportados | Kazajo (kk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de kyutai/pocket-tts y la adapta al kazajo mediante ajuste fino sobre la base kazaja de 24 capas. Existen dos escalas: una de 6 capas (89 M de parámetros) obtenida por destilación y una de 24 capas (316 M) sin destilar que actúa como profesor y como base de fine-tuning. En ambos casos se añade el códec de audio Mimi (20 M de parámetros) para la representación y decodificación del audio a 24 kHz mono.

El entrenamiento se realizó sobre datos de voz en kazajo con procedencia declarada en la evaluación: KazakhTTS2 y KazEmoTTS. La model card no detalla el número total de tokens ni la composición exacta del dataset, ni menciona etapas de RLHF o DPO. La innovación destacable es la combinación de destilación a 6 capas con cuantización int8, que permite inferencia en CPU a 4,26 veces el tiempo real, junto con etiquetas de emoción insertadas en el propio texto que conmutan la prosodia sin cambiar de modelo.

## Capacidades

- Síntesis de voz en kazajo a 24 kHz mono con salida en tensor o en streaming por chunks.
- Dos voces predefinidas: `female` y `male`.
- Seis emociones conmutables dentro de un mismo texto mediante etiquetas: neutral, happy, sad, angry, fear y surprise. Una etiqueta permanece activa hasta la siguiente; el texto sin etiquetar se sintetiza en neutral.
- Modo int8 por defecto y opción de precisión completa (`precision="fp32"`).
- Streaming de audio a medida que se genera.
- Ajuste fino sobre la base de 24 capas para nuevas voces o datos propios (5 locutores en la base).
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales: es un modelo puramente de texto a voz.

## Casos de uso

- Atención al cliente en kazajo con voz sintética de bajo coste: el modelo cabe en 179 MB y corre en CPU, por lo que puede desplegarse en servidores sin GPU para responder llamadas o mensajes con voz natural.
- Audiolibros y narración con matices emocionales: las etiquetas de emoción permiten alternar tramos felices, tristes o de sorpresa dentro de un mismo capítulo sin cambiar de modelo.
- Sistemas de megafonía y avisos ferroviarios o aeroportuarios: la latencia de unos 70 ms hasta el primer audio y el streaming permiten emitir avisos con respuesta casi inmediata.
- Accesibilidad para personas con discapacidad visual: lectura de contenidos en kazajo con dos voces y control de la prosodia, desplegable en dispositivos de bajo consumo.
- Doblaje y locución de contenido educativo: la conmutación de emociones dentro del texto facilita guiones con giros expresivos.
- Generación de voces para prototipos y pruebas de producto en kazajo: la receta abierta con configs y scripts de evaluación permite adaptar el modelo a voces propias con la base de 24 capas.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Notas |
|---|---|---|---|
| WER, int8 en CPU (ASR GigaAM) | 2,57 % | 700 frases kazajas no vistas en entrenamiento × 2 voces | El autor reporta 2,80 % para las grabaciones humanas evaluadas del mismo modo |
| CER, int8 en CPU (ASR GigaAM) | 0,41 % | 700 frases kazajas no vistas en entrenamiento × 2 voces | No verificado por terceros |

Los resultados proceden del model-index de la model card y no están verificados por terceros. El conjunto de evaluación se compone de 500 frases de KazakhTTS2 y 200 de KazEmoTTS, ausentes del entrenamiento para cada locutor, sintetizadas en ambas voces.

## Requisitos de hardware

- VRAM estimada para inferencia: 179 MB en int8 y 438 MB en fp32 para el modelo de 6 capas; 1,34 GB para los modelos de 24 capas. La VRAM es irrelevante en el caso de CPU, que es el uso recomendado del paquete int8.
- GPU recomendadas: los modelos de 24 capas están pensados para GPU (destilación y fine-tuning); no se especifican modelos concretos en la información disponible.
- Cabe en cualquier CPU: el autor reporta 4,26 veces el tiempo real en 4 núcleos de una CPU de servidor de 2014.
- Opciones de despliegue: paquete `pocket-tts` instalado desde el repositorio de GitHub de Kyutai en un commit concreto, con `soundfile`, `pyyaml` y `huggingface_hub`; el código de inferencia se incluye en el propio repositorio (`pocket_tts_kz.py` y `run_24l.py` para 24 capas). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primera muestra de audio a aproximadamente 70 ms y 4,26 veces el tiempo real en 4 núcleos de CPU (modelo int8).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Emociones | Licencia | Ejecución en CPU | Disponibilidad |
|---|---|---|---|---|---|---|
| pocket-tts-kz (6 capas, int8) | 89 M + 20 M códec | Kazajo | 6, conmutables en texto | CC-BY-4.0 | Sí, 4,26× tiempo real | Hugging Face |
| pocket-tts (kyutai, base) | No disponible | No disponible | No disponible | No disponible en la información | No disponible | Hugging Face |
| Alternativas TTS en kazajo | No disponible | — | — | — | — | — |

Solo se dispone de la comparación con el modelo base kyutai/pocket-tts, del que la información consultada no detalla parámetros, idiomas ni licencia. No se han identificado en la información proporcionada otros modelos comparables de TTS en kazajo.

## Limitaciones y advertencias

- Solo soporta kazajo; no hay capacidades multilingües declaradas.
- Los números como cifras deben escribirse como palabras y los nombres extranjeros en cirílico para obtener una pronunciación correcta.
- Las etiquetas de emoción permanecen activas hasta la siguiente; un texto sin etiquetar se lee en neutral, lo que puede provocar prosodia plana si no se controla el marcado.
- El modelo int8 omite el codificador del códec Mimi, necesario para codificar voces nuevas; para clonar o añadir voces hay que usar los modelos de 24 capas.
- Los benchmarks son declarados por el autor y figuran como no verificados; la evaluación usa un ASR externo (GigaAM) como proxy.
- La licencia CC-BY-4.0 exige atribución; es compatible con uso comercial siempre que se cumplan sus condiciones.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto en la información disponible.
- El repositorio tiene 2 descargas y 0 likes, lo que indica un modelo recién publicado y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/TilLabs/pocket-tts-kz
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio pocket-tts: https://github.com/kyutai-labs/pocket-tts
- Paper referenciado (arxiv:2404.01033): https://arxiv.org/abs/2404.01033
- Pesos int8: https://huggingface.co/TilLabs/pocket-tts-kz/resolve/main/model_int8.safetensors
- Pesos fp32: https://huggingface.co/TilLabs/pocket-tts-kz/resolve/main/model.safetensors
- Carpeta emotional_24l: https://huggingface.co/TilLabs/pocket-tts-kz/tree/main/emotional_24l
- Carpeta base_24l: https://huggingface.co/TilLabs/pocket-tts-kz/tree/main/base_24l
- Perfiles de los autores: https://www.linkedin.com/in/anuar-sultanbekov-747288249, https://www.linkedin.com/in/altair-balakhazy-197843354/, https://www.linkedin.com/in/nuraidar-mambetaly-b4120a330/
