# shiqianyan/TangYuGe-S2-Pro

## Resumen

TangYuGe-S2-Pro es un modelo de síntesis de voz (text-to-speech) en chino mandarín especializado en la clonación de la voz del personaje Tang Yuge (唐语歌) de la novela visual *Sparkling Memories* (夏日花火). Lo desarrolla el usuario shiqianyan como un fine-tune del modelo base FishAudio S2 Pro (`fishaudio/s2-pro`), mediante LoRA de rango 32 que posteriormente se fusiona en pesos completos. El repositorio es autocontenido: incluye los pesos fusionados, el códec DAC, el tokenizador, una referencia de audio para clonación, un script de inferencia y otro de entrenamiento.

El modelo resuelve un problema muy concreto: generar diálogos doblados de un personaje específico con fidelidad de timbre alta, algo útil para mods de juegos, doblaje de fan-made, bots de personaje o investigación sobre clonación de voz few-shot. No es un TTS generalista: está entrenado exclusivamente con 694 clips del personaje (unos 45 minutos) más datos auxiliares, y solo acepta texto en chino. Su relevancia radica en que demuestra un flujo completo de personalización de un TTS de última generación con un presupuesto de datos muy reducido y con métricas objetivas publicadas (similitud de voz, CER, calidad percibida).

Arquitectura y tamaño exacto de parámetros no están detallados en la model card; se sabe que es un modelo dual-AR (autoregresivo dual) sobre Fish Speech, con pesos en fp32 para capas lineales (unos 16,2 GB) y bf16 para embeddings y normalización (unos 1,0 GB), totalizando alrededor de 17,2 GB en `model.pth`. La longitud de contexto no se especifica, aunque el entrenamiento usó secuencias de 4096 tokens. Existen variantes cuantizadas FP8 (unos 5,1 GB) e INT4 (unos 3,2 GB) publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FishAudio S2 Pro (dual-AR, text-to-speech con clonación few-shot) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 4096 tokens) |
| Tipos de cuantizacion | fp32/bf16 (repo principal), FP8 nativo (repo FP8), INT4 nativo (repo Int4) |
| Idiomas soportados | chino mandarín (zh) |
| Licencia | other (Fish Audio Research License: investigación y no comercial) |
| Formato de pesos | `.pth` (PyTorch) para LLM y códec; tokenizador en JSON |
| Frecuencia de salida | 44,1 kHz mono WAV |
| Códec de audio | DAC (`codec.pth`, unos 1,9 GB) |
| Tamaño del repositorio | 19,1 GB |
| Modelo base | fishaudio/s2-pro |
| Método de ajuste | LoRA rank 32 fusionado (scale 0.8, 275 pasos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de FishAudio S2 Pro, un TTS dual-AR con códec neuronal DAC que convierte texto en tokens de audio y estos en波形 a 44,1 kHz. Sobre esa base se aplicó un fine-tune LoRA de rango 32 (AdamW, learning rate 1e-4, batch size 8, longitud de secuencia 4096, schedule sampling desactivado) y posteriormente se fusionó el adaptador en los pesos completos con un factor de escala de 0,8. La fusión se hizo en fp32 para las capas lineales, lo que explica que el `model.pth` pese 17,2 GB frente a los 9,1 GB de una versión bf16 equivalente.

Los datos de entrenamiento son 702 clips del personaje (48,8 minutos), que tras deduplicación y filtrado quedan en 694 clips (45,2 minutos), con silencios internos de más de 0,6 s recortados a 0,35 s. Se añadieron 87 clips de risa etiquetados con `[laughing]` (verificados automáticamente, no escuchados uno a uno) y 170 clips de AISHELL-3 (25 hablantes, unos 12 minutos, 19,4 % del total). El conjunto final se dividió en 904 muestras de entrenamiento y 47 de validación. El entrenamiento principal se detuvo por early stopping a los 400 pasos, con mínimo de pérdida de validación en el paso 100; una búsqueda fina situó el punto óptimo entre 225 y 275 pasos, y la versión publicada corresponde al paso 275 con escala 0,8, elegida por mejor timbre y menos silencios internos que las alternativas (soup de pesos y escala 1,2 descartadas).

## Capacidades

- Síntesis de voz en chino mandarín a partir de texto, con salida WAV mono a 44,1 kHz.
- Clonación de voz few-shot: usa una referencia de audio de 10–30 segundos (la incluida dura 25,16 s) para fijar el timbre; el contenido de la referencia no se filtra a la salida.
- Etiqueta de risa `[laughing]`: insertada en el texto genera risa suspirada o ligera en lugar de leer literalmente "噗/噗嗤/哈哈哈".
- Control de pausas: el script de inferencia recorta silencios internos de más de 0,8 s a 0,3 s por defecto (desactivable con `--no-trim`).
- Ajuste de parámetros de muestreo recomendados: `top_p=0.8`, `top_k=5`, `temperature=0.7`, `max_new_tokens=1200`.
- No soporta tool calling, function calling, agentes, visión ni audio de entrada; es exclusivamente TTS.
- Multilingüismo: solo chino; no se ha entrenado para otros idiomas.

## Casos de uso

- Doblaje de mods de juegos o novelas visuales: sustituir o ampliar las líneas de Tang Yuge en *Sparkling Memories* con texto nuevo, usando la referencia de 25 s incluida para mantener el timbre del personaje.
- Bots de personaje en Discord o Telegram: generar respuestas habladas en chino con la voz del personaje a partir de texto dinámico, integrando el script de inferencia en un servicio que reciba mensajes y devuelva WAV.
- Creación de contenido fan-made: producir audio para vídeos, cómics doblados o radionovelas con diálogos escritos por el creador, sin necesidad de grabar al actor de voz.
- Investigación en clonación de voz few-shot: el repositorio incluye el script de entrenamiento LoRA y las métricas de evaluación, lo que permite reproducir el flujo con otros personajes o corpus y comparar resultados.
- Pruebas de calidad de TTS en producción: al publicar métricas objetivas (similitud ECAPA-TDNN, CER con Paraformer-large-zh, pDNSMOS), sirve como caso de referencia para pipelines de evaluación de voz.
- Generación de audiolibros o audiodescripciones con una voz concreta y consistente: el modelo mantiene el timbre a lo largo de textos largos si se respeta el límite de `max_new_tokens` y se trocea el texto en fragmentos.
- Prototipado de asistentes conversacionales en chino con voz personalizada: útil en entornos de investigación donde la licencia no comercial es aceptable.

## Benchmarks y rendimiento

La model card publica una evaluación propia con 19 frases fijas y 2 semillas (38 muestras), midiendo similitud de voz con SpeechBrain ECAPA-TDNN, CER con Paraformer-large-zh, calidad con pDNSMOS y tasa de colas mudas de más de 3 s.

| Versión | Similitud de voz | pDNSMOS | CER | Colas mudas | Silencios internos ≥1 s |
|---|---|---|---|---|---|
| Repo principal (scale 0.8, 275 pasos) | 0,7932 | 3,7190 | 0,0403 | 0/38 | 4 |
| Búsqueda fina 275 pasos | 0,7889 | 3,6704 | 0,0591 | 0/38 | 15 |
| Búsqueda fina 225 pasos | 0,7774 | 3,6517 | 0,0549 | 0/38 | 19 |
| Entrenamiento principal 200 pasos | 0,7618 | 3,6835 | 0,0657 | 0/38 | 20 |
| Entrenamiento principal 100 pasos | 0,7568 | 3,6751 | no disponible | 0/38 | no disponible |

No se han publicado comparaciones con otros modelos TTS en la información disponible. La variante FP8 reporta una retención de similitud de voz del 100,2 % respecto al modelo completo según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se cargan en bf16, unos 9,1 GB para el LLM más aproximadamente 1,9 GB del códec DAC, lo que sitúa el mínimo práctico en torno a 12 GB de VRAM.
- GPU recomendadas: el autor validó en una RTX PRO 6000 Blackwell de 96 GB (Google Colab G4); para uso real es suficiente una RTX 4090 (24 GB) o una A100/H100 si se necesita concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080 (16 GB, justo) y RTX 3090 (24 GB). En GPUs de 8 GB no cabe la versión completa; habría que recurrir a la variante INT4 (unos 3,2 GB de pesos) más el códec.
- Opciones de despliegue: el flujo oficial es Fish Speech (repositorio `fishaudio/fish-speech`) con el script `scripts/inference.py` incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que referencias de audio de más de 30 s ralentizan la inferencia y la vuelven inestable, y recomienda no superar el minuto.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto / referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TangYuGe-S2-Pro | TTS fine-tune de FishAudio S2 Pro | Chino | Referencia de 10–30 s | Fish Audio Research License (no comercial) | Hugging Face, 52 descargas |
| FishAudio S2 Pro (`fishaudio/s2-pro`) | TTS base few-shot | Multilingüe (según base) | Referencia de 10–30 s | Fish Audio Research License | Hugging Face |
| TangYuGe-S2-Pro-FP8 | Cuantización FP8 del mismo modelo | Chino | Igual | Fish Audio Research License | Hugging Face, unos 5,1 GB |
| TangYuGe-S2-Pro-Int4 | Cuantización INT4 del mismo modelo | Chino | Igual | Fish Audio Research License | Hugging Face, unos 3,2 GB |

No se dispone de datos de benchmarks de modelos TTS alternativos en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con otros sistemas.

## Limitaciones y advertencias

- Solo acepta texto en chino; cualquier entrada en otro idioma producirá resultados degradados o incorrectos.
- La licencia es la Fish Audio Research License, que restringe el uso a investigación y no comercial; no se permite uso comercial sin autorización expresa.
- El modelo está entrenado para imitar la voz de un personaje de ficción; su uso para suplantar a personas reales, difundir desinformación o cualquier fin ilegal está explícitamente desaconsejado por el autor.
- Riesgo de alucinación acústica: puede generar ruidos, respiraciones o entonaciones no solicitadas, especialmente con textos largos o fuera de dominio.
- La referencia de audio condiciona el timbre; si se cambia la referencia sin actualizar el texto de referencia correspondiente, la pronunciación y el ritmo se degradan notablemente.
- El modelo está sobreajustado al personaje: para clonar otras voces hay que usar el modelo base S2 Pro o reducir la escala del LoRA a aproximadamente 0,5, según el autor.
- La etiqueta `[laughing]` se validó automáticamente y no se revisó clip a clip, por lo que su fiabilidad en contextos variados no está garantizada.
- El repositorio ocupa 19,1 GB y los pesos están en fp32; para producción conviene usar las variantes FP8 o INT4, que reducen el tamaño a un 30 % y un 17 % respectivamente.
- No se documentan sesgos demográficos ni de otro tipo; al estar entrenado con un único personaje y un corpus auxiliar pequeño (25 hablantes de AISHELL-3), la generalización a otros timbres o estilos es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro
- Variante FP8: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro-FP8
- Variante INT4: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro-Int4
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Repositorio Fish Speech: https://github.com/fishaudio/fish-speech
