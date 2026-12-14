# rahulmandal11/bhashascribe-whisper-small-ct2

## Resumen

BhashaScribe Whisper-small es un modelo de reconocimiento automático del habla (ASR) obtenido mediante ajuste fino con LoRA de `openai/whisper-small` para cinco idiomas índicos: hindi (`hi`), bengalí (`bn`), maratí (`mr`), guyaratí (`gu`) y tamil (`ta`). Lo desarrolla el usuario de Hugging Face `rahulmandal11` y se publica bajo licencia Apache-2.0. La distribución publicada es una exportación a CTranslate2 en cuantización int8, pensada para su uso con la librería `faster-whisper`, lo que reduce el peso del repositorio a unos 0,2 GB.

El problema que aborda es el bajo rendimiento del Whisper-small original en idiomas índicos: según la propia model card, el modelo base obtiene tasas de error de palabra (WER) superiores al 100 % en bengalí, maratí y guyaratí sobre FLEURS test. El ajuste con LoRA sobre datos de FLEURS y Kathbath reduce esos errores de forma sustancial (por ejemplo, de 1,114 a 0,465 en bengalí) manteniendo la capacidad de traducción de voz a inglés del modelo original.

Su relevancia práctica radica en que ofrece una alternativa ligera (hereda la arquitectura y el tamaño de Whisper-small, unos 244 millones de parámetros) para transcripción en idiomas índicos con requisitos de hardware modestos, sin necesidad de recurrir a modelos de mayor tamaño como Whisper-large-v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con adaptadores LoRA durante el ajuste fino |
| Parametros totales | No disponible de forma explícita en la información proporcionada; el modelo base `openai/whisper-small` tiene aproximadamente 244 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | int8 (exportación CTranslate2 para faster-whisper) |
| Idiomas soportados | hi, bn, mr, gu, ta (reconocimiento); traducción a inglés mantenida |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (int8) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder para tareas de reconocimiento y traducción de voz. El ajuste se realizó con LoRA de rango 32 y alpha 64, con dropout de 0,05, aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1` y `fc2`. El entrenamiento usó AdamW con tasa de aprendizaje 0,001, 500 pasos de calentamiento, batch efectivo de 32, 2000 pasos totales y precisión fp16.

Los datos de entrenamiento provienen de FLEURS train (todas las locuciones) y Kathbath train (5000 locuciones por idioma), mezclados con muestreo por temperatura (alpha = 0,7). Para preservar la capacidad de traducción, el 18 % de los clips de FLEURS se repiten con la frase en inglés como objetivo `translate`. Se aplicó aumento de datos en línea con ruido MUSAN a 0-20 dB de SNR, filtro paso banda telefónico, códecs de baja tasa de bits y cambios de ganancia y velocidad.

## Capacidades

- Reconocimiento automático del habla en hindi, bengalí, maratí, guyaratí y tamil.
- Traducción de voz a inglés (capacidad heredada y mantenida explícitamente durante el ajuste).
- Robustez ante ruido ambiental moderado (0-20 dB SNR), audio telefónico y códecs de baja tasa de bits, gracias al aumento de datos.
- Ejecución eficiente mediante CTranslate2 int8 con `faster-whisper`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR y traducción.

## Casos de uso

- Transcripción de reuniones y llamadas en idiomas índicos: el modelo puede procesar audio de forma local con `faster-whisper` y cuantización int8, lo que permite desplegarlo en servidores modestos para generar actas o subtítulos en hindi, bengalí, maratí, guyaratí o tamil.
- Subtitulado de contenido audiovisual: al soportar cinco idiomas índicos con un modelo de 0,2 GB, es adecuado para pipelines de generación de subtítulos en plataformas de vídeo regionales, con opción de traducir a inglés.
- Atención al cliente por voz en centros de contacto: la robustez ante ruido y filtro telefónico lo hace apto para transcribir llamadas grabadas con calidad de telefonía en idiomas índicos.
- Archivado y búsqueda de grabaciones: transcripción por lotes de archivos de audio históricos en hindi o tamil para indexación y búsqueda textual, aprovechando la baja huella de memoria del modelo.
- Evaluación de calidad de audio y detección de incidencias: al comparar transcripciones generadas con guiones de referencia se pueden identificar segmentos problemáticos en grabaciones de campo.
- Integración en aplicaciones móviles o de borde: la exportación int8 y el tamaño reducido permiten ejecutar la transcripción en dispositivos con recursos limitados o en contenedores ligeros.
- Traducción de voz a inglés para documentación: el modelo conserva la tarea `translate`, útil para convertir entrevistas o notas de voz en idiomas índicos a texto en inglés.

## Benchmarks y rendimiento

WER en desarrollo (mejor checkpoint, paso 2000; 100 locuciones retenidas por idioma):

| Idioma | hi | bn | mr | gu | ta | Macro |
|---|---|---|---|---|---|---|
| WER | 0,219 | 0,375 | 0,352 | 0,404 | 0,436 | 0,357 |

WER en FLEURS test:

| Sistema | hi | bn | mr | gu | ta |
|---|---|---|---|---|---|
| whisper-small | 0,533 | 1,114 | 1,055 | 1,103 | 0,693 |
| whisper-large-v3 | 0,274 | 0,761 | 0,749 | 0,680 | 0,459 |
| bhashascribe | 0,227 | 0,465 | 0,347 | 0,563 | 0,398 |

Los resultados se calculan tras normalización de texto (eliminación de puntuación y normalización de escrituras); la salida sin procesar puede diferir en puntuación y estilo de dígitos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,2 GB en int8; la inferencia con `faster-whisper` en int8 requiere del orden de 1 GB o menos de VRAM, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, con amplio margen, gracias a la cuantización int8.
- Opciones de despliegue: `faster-whisper` (formato nativo CTranslate2); para el modelo base sin exportar se podría usar `transformers`, pero la distribución publicada está en CTranslate2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER FLEURS test (macro aprox.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BhashaScribe Whisper-small (este) | ~244 M (base) | Ventanas de 30 s | 0,400 (media de hi, bn, mr, gu, ta) | Apache-2.0 | Hugging Face, CTranslate2 int8 |
| openai/whisper-small | ~244 M | Ventanas de 30 s | 0,820 (media de los mismos idiomas) | MIT/Apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | Ventanas de 30 s | 0,585 (media de los mismos idiomas) | MIT/Apache-2.0 | Hugging Face |

La comparativa se basa únicamente en los datos de la model card; no se dispone de información sobre otros modelos ajustados a idiomas índicos.

## Limitaciones y advertencias

- Entrenado con habla leída; el habla conversacional, el code-mixing y el audio de campo lejano siguen siendo más difíciles.
- Las métricas de desarrollo y test provienen únicamente de FLEURS y Kathbath, por lo que la generalización a otros dominios no está validada.
- Las cifras de WER se calculan tras normalización; la salida cruda puede presentar diferencias en puntuación y estilo de dígitos.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de silencio o ruido extremo.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del modelo base; los datos de entrenamiento (FLEURS y Kathbath) son CC-BY-4.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/rahulmandal11/bhashascribe-whisper-small-ct2
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
