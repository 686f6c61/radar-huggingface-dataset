# trojan0x/sauti-rw-ctc-01

## Resumen

Sauti-RW es un modelo experimental de reconocimiento automático del habla (ASR) para kinyarwanda, desarrollado por el usuario trojan0x. Parte del encoder amhárico de Zapformer publicado en el repositorio TelegramMessenger/TinyASR y le añade una nueva cabeza CTC de carácter para transcribir kinyarwanda. Cuenta con 61.338.136 parámetros y está pensado como demostración privada de investigación para transcribir grabaciones cortas en local.

Su relevancia radica en que el kinyarwanda es un idioma con recursos ASR muy limitados y este modelo ofrece un punto de partida reproducible sobre datos Afrivoice y FLEURS, con pesos empaquetados a 4 bits que reducen el almacenamiento de 245,42 MB a 39,98 MB. No obstante, los resultados son todavía descriptivos y el propio autor advierte de que corresponde a un checkpoint de época 10 de un piloto de 12 épocas, sin streaming nativo ni formato de runtime TinyASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder TinyASR) con cabeza CTC de caracteres |
| Parametros totales | 61.338.136 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (transcribe clips completos de 0,5 a 30 s) |
| Tipos de cuantizacion | Empaquetado a 4 bits por peso con escala y offset cada 32 valores en las matrices grandes del encoder; resto de tensores en FP16; checkpoint FP32 completo en el repositorio privado |
| Idiomas soportados | Kinyarwanda (rw) |
| Licencia | no disponible |
| Formato de pesos | safetensors empaquetado (y safetensors FP32 completo en el repositorio privado) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder Zapformer del subconjunto TinyASR de TelegramMessenger (revisión 688bb321efd4609a4ff1378647faba0a6ce4e48e), originalmente entrenado para amhárico, bajo licencia Apache 2.0, y sustituye la cabeza de salida por una CTC de nivel de carácter para kinyarwanda. La decodificación es codiciosa y el vocabulario de salida se limita a letras minúsculas, espacios y apóstrofes; dígitos y la mayoría de signos de puntuación se eliminan durante la evaluación.

El entrenamiento usa 3.373 clips de 917 hablantes (14,54 horas) procedentes de Afrivoice Kinyarwanda (Digital Umuganda, CC BY 4.0), tomando prefijos consecutivos del archivo en dominios de agricultura, educación, finanzas, gobierno y salud. Se normalizaron transcripciones y se remuestreó el audio a 16 kHz mono. La validación emplea 706 clips (3,06 horas) con hablantes excluidos del entrenamiento y deduplicación de audio y transcripciones normalizadas. No se documentan fases de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en kinyarwanda para clips completos de 0,5 a 30 segundos (hasta 10 MB por archivo en la demo).
- Salida en minúsculas, espacios y apóstrofes; eliminación de dígitos y puntuación durante la puntuación.
- Inferencia local en CPU mediante carga y expansión de los pesos empaquetados.
- Demo web local en http://127.0.0.1:8071 con grabación desde micrófono o subida de archivo, además de CLI (`transcribe.py`).
- Funcionamiento offline tras la primera descarga de dependencias.
- No soporta streaming nativo ni el formato de runtime TinyASR (trabajo futuro según el autor).
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en kinyarwanda: el modelo procesa clips de hasta 30 segundos y permite encadenar segmentos cortos en una tubería local sin enviar audio a la nube.
- Prototipado de ASR de bajo recurso: sirve como línea base reproducible (scripts `devdata.py` y `compare.py`) para investigadores que quieran iterar sobre Afrivoice sin partir de cero.
- Evaluación comparativa de arquitecturas Zapformer en idiomas africanos: permite contrastar el encoder TinyASR reutilizado frente a modelos wav2vec o Whisper ajustados al kinyarwanda.
- Herramientas educativas offline: la demo local con grabación desde el navegador facilita prácticas de transcripción en entornos con conectividad limitada.
- Anonimización y etiquetado de corpus: al eliminar dígitos y puntuación, la salida sirve para generar transcripciones limpias de material de entrenamiento adicional.
- Integración en aplicaciones de escritorio macOS/Linux: el empaquetado a 4 bits (39,98 MB) permite distribuir el modelo junto a una app de dictado ligera.

## Benchmarks y rendimiento

| Conjunto | Pesos | Clips | WER | CER |
|---|---|---:|---:|---:|
| Afrivoice validación | FP32 | 706 | 38,36 % | 9,49 % |
| mbazaNLP desarrollo | FP32 | 323 | 70,68 % | 26,97 % |
| mbazaNLP desarrollo | Empaquetado 4 bits | 323 | 70,96 % | 27,09 % |

La comparativa externa usó las mismas 323 grabaciones (aproximadamente 64,8 minutos) con decodificación codiciosa. El WER se calcula como ediciones de palabras sobre el total de palabras de referencia y el CER incluye espacios. No se empleó split de test, la validación contiene solo 15 hablantes y el conjunto externo puede incluir indicaciones repetidas; el autor califica las cifras como descriptivas.

## Requisitos de hardware

- Inferencia en CPU con pesos empaquetados: el almacenamiento cae a 39,98 MB, pero el cargador expande los pesos en memoria, por lo que el pico de RAM es superior al tamaño del fichero.
- GPU recomendadas: no disponible (la demo está diseñada para CPU; el autor no documenta requisitos de VRAM ni pruebas en GPU).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: demo local (`start.sh`, `demo.py`) y CLI (`transcribe.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Resultados publicados |
|---|---|---|---|---|---|
| Sauti-RW | 61,3 M | Clips de 0,5–30 s | Kinyarwanda | no disponible | WER 38,36 % en Afrivoice; 70,68 % en mbazaNLP |
| TinyASR (TelegramMessenger) | no disponible | no disponible | Amhárico | Apache 2.0 | no disponible |
| Alternativas específicas para kinyarwanda | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado experimental: checkpoint de época 10 de un piloto de 12 épocas; el autor recomienda revisar cada transcripción antes de usarla.
- Rendimiento descriptivo: solo 15 hablantes en validación, sin split de test y con posible repetición de indicaciones en el conjunto externo.
- Errores elevados en mbazaNLP (WER 70,68 %), lo que lo hace poco fiable para dominios fuera de la distribución de Afrivoice.
- Sin streaming nativo: solo transcribe clips completos de hasta 30 segundos.
- Vocabulario restringido: la salida omite dígitos y puntuación, lo que limita su uso en nombres propios y datos financieros.
- Riesgo de alucinación en audio ruidoso o fuera de dominio, agravado por la decodificación codiciosa.
- Licencia no disponible para el modelo en sí; el código del encoder TinyASR es Apache 2.0 y los datos Afrivoice y FLEURS son CC BY 4.0.
- Mayor consumo de memoria que el tamaño del fichero empaquetado, al expandir los pesos en CPU.
- El repositorio de Hugging Face figura como privado en la información del autor, por lo que la disponibilidad pública de los pesos completos no está garantizada.

## Enlaces

- https://huggingface.co/trojan0x/sauti-rw-ctc-01
- https://huggingface.co/TelegramMessenger/TinyASR/tree/688bb321efd4609a4ff1378647faba0a6ce4e48e
- https://huggingface.co/datasets/DigitalUmuganda/Afrivoice_Kinyarwanda/tree/042a5a95fe09a8ee49efce9efde3c620b623bcd2
- https://huggingface.co/datasets/mbazaNLP/fleurs-kinyarwanda/tree/7b7389dab5ce6964197447161c2ece5f0564706e
