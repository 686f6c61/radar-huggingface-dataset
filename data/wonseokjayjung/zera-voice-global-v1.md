# WonseokJayJung/ZERA-Voice-Global-v1

## Resumen

ZERA Voice Global v1 es un conjunto de adaptadores LoRA para síntesis de voz neuronal multilingüe, desarrollado por CONNECT AI LAB (publicado en Hugging Face por el usuario WonseokJayJung), que cubre cuatro idiomas: coreano, inglés, japonés y español. Se apoya en los modelos base Qwen3-TTS-12Hz de 0,6B y 1,7B parámetros de Qwen y distribuye variantes de estilo de voz (personas sintéticas Noir, Aria y Pulse) más un modo sin audio de referencia (Zero-Ref).

El problema que resuelve es el colapso de pronunciación en cambio de código (code-switching) entre idiomas CJK y ASCII en modelos TTS: los adaptadores van acompañados de una capa de normalización G2P llamada ZERA Global G2P v2, que según la model card reduce el CER de hasta el 545,5 % con bucles infinitos de EOS a un 1,8 % en el caso japonés citado. Es relevante porque ofrece inferencia local de bajo consumo en Apple Silicon (1,30 GB de RSS pico en un portátil M5 de 16 GB, con 1,3–1,94x tiempo real) y también en Google Colab T4 gratuito, sin ninguno de los adaptadores superando los 67 MB.

Todos los clips de entrenamiento y anclas de voz son sintéticos, por lo que el autor declara ausencia de riesgo biométrico por clonación de voz humana. El registro de parámetros de la arquitectura subyacente no está detallado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3-TTS-12Hz (modelo TTS neural de Qwen); loRA en capas talker, r=16, alpha=16, 196 capas talker |
| Parametros totales | No disponible (backbone base Qwen3-TTS-12Hz-0.6B-Base y -1.7B-Base; adaptadores de 38,54 MB a 66,54 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Versiones MLX 8-bit del backbone (mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit y -1.7B-Base-8bit) |
| Idiomas soportados | Coreano (ko), inglés (en), japonés (ja), español (es) |
| Licencia | ZERA SF-1.1 (ZERA Solo-Founder & Non-Commercial License 1.1, licencia personalizada "other") |
| Formato de pesos | safetensors (adapters.safetensors) para LoRA; backbone en formato MLX |

## Arquitectura y entrenamiento

El modelo se compone de adaptadores LoRA de rango 16 y alpha 16 aplicados a 196 capas del talker de Qwen3-TTS-12Hz, tanto sobre el backbone de 0,6B como sobre el de 1,7B. No se modifica el code_predictor congelado del backbone; el entrenamiento de LoRA se realizó en MLX para Apple Silicon. Según la model card, la superación del prior de hablante congelado depende del idioma: el inglés invierte el comportamiento con lr=1e-4 mientras que el coreano exige lr=3e-4, y la media de adaptadores de género opuesto (0,5 Noir + 0,5 Aria) elimina el bucle de EOS hasta un 0,0 % de error en los cuatro idiomas, con atractores de tono específicos por idioma (KO 123 Hz, EN 192 Hz, JA 262 Hz, ES 231 Hz).

No se indica el número de tokens de entrenamiento, la composición del dataset ni el uso de métodos como RLHF o DPO. Sí se documenta que todos los clips de entrenamiento y anclas son 100% sintéticos y que no se empleó ninguna voz humana real. El componente ZERA Global G2P v2 es una capa de normalización texto-lenguaje sin dependencias para acronyms CJK+ASCII, que en el caso japonés citado reduce un bucle infinito de 655,36 s a 12,56 s y el CER de 545,5 % a 1,8 %.

## Capacidades

- Síntesis de voz neuronal (text-to-speech) en coreano, inglés, japonés y español con un mismo adaptador global.
- Cambio de código (code-switching) entre los cuatro idiomas dentro de una misma frase, con normalización G2P para acronyms técnicos.
- Tres personas de estudio sintéticas con estilos diferenciados: Noir (barítono grave), Aria (femenina cálida editorial) y Pulse (creadora enérgica).
- Modo Zero-Ref sin audio de referencia: el adaptador zera_voice_global_noir_zeroref permite sintetizar sin ninguna muestra de referencia (ΔF0_KO de 98,9 a 14,7 Hz, -85,1 % según la model card).
- Variante especializada bilingüe KO-EN (zera_voice_v1_bilingual_ko_en) con CER_KO de 0,0 % y CS_CER de 7,5 %.
- Detección automática de idioma (detect_language) y normalización para TTS (normalize_for_tts) incluidas en el código de ejemplo.
- Inferencia local en Apple Silicon mediante mlx-audio y ejecución en Google Colab T4.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la propia síntesis de voz.

## Casos de uso

- Asistentes de voz locales en Apple Silicon: el adaptador Pico 0.6B consume 1,30 GB de RSS pico en un M5 de 16 GB y sintetiza a 1,3–1,94x tiempo real, lo que permite un asistente de voz íntegramente en el dispositivo sin subir audio a la nube.
- Atención al cliente multilingüe en español: el adaptador Aria 1.7B reporta WER de 0,0 % en inglés y español puros, idóneo para respuestas telefónicas o de chat con locución en español peninsular o de otros mercados.
- Locución de contenido para creadores: Pulse 1.7B está orientado a estilo enérgico de creador y reporta CS_CER de 0,0 % en japonés, útil para vídeos, podcasts y narraciones con jerga técnica y marcas en inglés.
- Audiolibros y narración editorial: Noir 1.7B con ΔF0 de 4,6 Hz en los cuatro idiomas ofrece una voz grave estable para lectura largo-formato sin fatiga auditiva.
- Demos educativas y prototipado en Colab: la notebook incluida permite ejecutar el modelo en una T4 gratuita, adecuada para talleres y pruebas de concepto sin GPU local.
- Doblaje técnico con cambio de código: con ZERA Global G2P v2 integrado, el modelo maneja frases coreanas o japonesas con términos técnicos en inglés (MLX, LoRA, LoKr) con CER cercano a 0 % en el caso reportado, útil para tutoriales y formación técnica.
- Interfaces de voz para aplicaciones soberanía/privacidad: al no enviar audio a la nube, encaja en requisitos de soberanía de datos y entornos regulados.

## Benchmarks y rendimiento

Resultados publicados en la model card (el autor no detalla el conjunto de evaluación completo, solo/salida de "held-out"):

| Adaptador | Resultado reportado |
|---|---|
| Noir 1.7B | 16/16 pass, JA CS_CER -76,7 % frente al Base, ΔF0 = 4,6 Hz en KO/EN/JA/ES |
| Aria 1.7B | 16/16 pass, WER de 0,0 % en EN y ES puros, ΔF0 = 9,8 Hz |
| Pulse 1.7B | 16/16 pass, JA CS_CER = 0,0 %, similitud coseno = 0,9888 |
| Pico 0.6B | ΔF0 = 2,8 Hz en los 4 idiomas, 1,30 GB RSS pico en M5 de 16 GB, 1,3–1,94x tiempo real |
| Noir Zero-Ref | ΔF0_KO de 98,9 a 14,7 Hz (-85,1 %) sin audio de referencia |
| Bilingual KO-EN | KO_CER = 0,0 %, CS_CER = 7,5 %, ΔF0_KO = 7,3 Hz |
| G2P v2 sobre Qwen3-TTS-1.7B | ja_cs_1: 655,36 s / 545,5 % CER → 12,56 s / 1,8 % CER (reducción de error 300x) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; los datos anteriores son métricas internas del autor centradas en calidad de voz y cambio de código.

## Requisitos de hardware

- VRAM/RAM estimada: el adaptador Pico 0.6B se verificó con 1,30 GB de RSS pico en un portátil Apple M5 de 16 GB; los adaptadores 1.7B sobre el backbone 1.7B no tienen cifra publicada.
- GPU recomendadas: Apple Silicon (M5 de 16 GB verificado); también ejecutable en Google Colab con T4 gratuita según la model card.
- Cabe en GPU de consumo: sí, al menos en Apple Silicon de 16 GB con la variante 0.6B; no hay datos para GPUs NVIDIA de consumo como RTX 4090.
- Opciones de despliegue: mlx-audio (biblioteca nativa Apple Silicon) y Google Colab; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables al backbone TTS MLX de forma directa en la información disponible).
- Latencia y throughput: 1,3–1,94x tiempo real para Pico 0.6B en M5 de 16 GB; no se proporcionan latencias para los adaptadores 1.7B.

## Comparativa con modelos similares

| Modelo | Parametros (backbone) | Idiomas | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| ZERA Voice Global v1 (este) | 0,6B / 1,7B + LoRA 38–67 MB | ko, en, ja, es | ZERA SF-1.1 (no comercial) | HF + Colab | Ver tabla de benchmarks |
| Qwen3-TTS-12Hz-0.6B-Base | 0,6B | No disponible (inglés habitualmente) | Según Qwen | HF / mlx-community | Base de referencia; el autor muestra G2P v2 con 1,8 % CER frente a 545,5 % en el Base |
| Qwen3-TTS-12Hz-1.7B-Base | 1,7B | No disponible (inglés habitualmente) | Según Qwen | HF / mlx-community | Base de referencia, citada con bucles de EOS en code-switching |
| Otros TTS multilingües open source (p. ej. XTTS, Bark) | No disponible | No disponible | No disponible | No disponible | No disponibles |

Los únicos modelos comparables con datos en la información proporcionada son los propios backbones de Qwen3-TTS; la comparativa con terceros no está disponible.

## Limitaciones y advertencias

- Licencia restrictiva: ZERA SF-1.1 solo es gratuita para uso personal, investigación y solo-fundadores según el texto disponibles; el uso comercial no está permitido sin acuerdo aparte. Verificar LICENSE antes de producción.
- Riesgo de bucles de EOS: la propia model card documenta que el backbone Qwen3-TTS-1.7B presenta bucles catastróficos de hasta 545,5 % CER con acronyms sin normalizar; es imprescindible aplicar ZERA Global G2P v2 antes de la inferencia.
- El adaptador LoRA solo se aplica a las capas talker; el code_predictor congelado puede imponer un prior de hablante indeseado si se fuerza el rango de escala fuera de los valores recomendados (0,35–0,5 típicos, 0,70–1,0 en Zero-Ref).
- Idiomas soportados limitados a ko, en, ja y es; no hay datos de calidad en otros idiomas.
- El ajuste de idioma y pitch se probó solo en un número reducido de frases (el autor cita 16/16 pass por adaptador); el conjunto de evaluación no está publicado, por lo que la generalización a textos largos no está verificada.
- Todos los datos de entrenamiento son sintéticos; no se documenta el número de horas ni la composición, por lo que la cobertura de estilos y condiciones fuera de los citados es desconocida.
- Repositorio publicado hace menos de un día según las fechas de la ficha, con 0 descargas y 0 likes: ecosistema mínimo y poco probado por terceros.
- Aviso sobre etiquetas think: la model card no menciona modo thinking; este es un modelo TTS, no de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-Voice-Global-v1
- Colab: https://colab.research.google.com/gist/wonseokjung/099c51eafbf33fd81f009801d4591bef/ZERA_Voice_Global_Colab.ipynb
- Sitio web del autor: https://www.ezerai.xyz
- Licencia (en el repo): LICENSE
- Modelos base en Hugging Face: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base y https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Versiones cuantizadas MLX: mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit y mlx-community/Qwen3-TTS-12Hz-1.7B-Base-8bit
