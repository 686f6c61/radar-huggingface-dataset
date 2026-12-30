# smdesai/Zonos3-mini-CoreAI

## Resumen

Zonos3-mini-CoreAI es una conversión nativa a Apple Core AI del modelo de texto a voz Zyphra/ZONOS3-Mini, publicada por el usuario smdesai en Hugging Face. El paquete exporta todos los componentes neuronales a bundles `.aimodel` autocontenidos (sin dependencias de `ggml` ni `.gguf`), pensados para ejecutarse completamente en local en Apple Silicon bajo iOS 27+ y macOS 27+.

El modelo resuelve síntesis de voz offline con diseño expresivo de voz, reproducción en streaming y clonación de voz en dispositivo. Integra un decoder MoE híbrido GDN/GQA de 11 capas, un codec de audio iSTFT `keep2_plain`, un encoder de hablante `MECT-B2` y una proyección de salida de 10 codebooks. El repo ocupa 4,7 GB e incluye pesos en formato Core AI y pesos opcionales en Metal puro (`zmetal`) con mapeo de memoria sin copia.

Resulta relevante porque demuestra inferencia TTS de alta fidelidad (paridad de tokens con el PyTorch FP32 original y PSNR de codec de 67–83 dB) con una huella de memoria de 543–707 MB en iOS 27.4 y un time-to-first-audio de 0,67–0,77 s, lo que habilita TTS local en dispositivos móviles sin nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder MoE híbrido GDN/GQA de 11 capas + codec de audio iSTFT `keep2_plain` + encoder de hablante `MECT-B2`/ASTP |
| Parámetros totales | No disponible (el decoder `step16.aimodel` ocupa 1,67 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1.024 filas/tokens |
| Tipos de cuantización | FP32 dense weights, FP16 MoE experts, FP32 recurrence; salida FP32 y FP16 opcional |
| Idiomas soportados | 44 códigos de idioma (según `catalog.json`) |
| Licencia | MIT |
| Formato de pesos | Core AI `.aimodel`, Metal puro `.zmetal`, tablas binarias `tables.bin`, `manifest.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

Se trata de una conversión de inferencia, no de un entrenamiento nuevo: el modelo deriva de Zyphra/ZONOS3-Mini. El decoder es un LM MoE híbrido GDN/GQA de 11 capas con estado persistente de Core AI (`state`, `history`, `past0`, `past1`) y dos entrypoints de pesos compartidos: `main` (decodificación de 1 fila) y `prefill` (prefill fragmentado de 16 filas). Los expertos MoE se almacenan en FP16 y la recurrencia en FP32.

El pipeline de audio incluye un tronco de codec neuronal iSTFT multi-resolución `keep2_plain` con entrypoints `chunk8` y `chunk1`, una proyección de salida por defecto FP32 de 10 codebooks (`[1,1024] → [1,10,4098]`) y una variante FP16 para ANE. Un encoder de hablante `ownmect_s2` (`MECT-B2` + ASTP) genera embeddings de 192 dimensiones a partir de clips de hasta 60 s. El host DSP realiza la tokenización SuperBPE (8.192 tokens base), fbank Kaldi de 80 mel, iSTFT overlap-add, mezclador FIR y remuestreo sinc 44.160→44.100 Hz. La verificación reporta paridad total (3.030/3.030 tokens generados) frente a PyTorch FP32 y 0 delta PCM16 entre Core AI y Metal.

## Capacidades

- Síntesis de voz de texto a audio offline en dispositivo.
- Diseño expresivo de voz y control de estilo (moods, acentos, emociones, susurro) mediante definiciones de síntesis.
- Clonación de voz a partir de embeddings de hablante (clips de 0,5 a 60 s).
- Reproducción en streaming con decodificación fragmentada (`chunk8`/`chunk1`).
- Control fino por vector de dirección (65 vectores de steering).
- Soporte de 44 códigos de idioma según el catálogo.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso (es un modelo TTS).

## Casos de uso

- Narración offline en apps iOS: lectura de documentos o artículos con voz personalizada generada localmente, sin despliegue en nube, aprovechando la ventana de 1.024 tokens y el prefill fragmentado.
- Asistentes de voz en dispositivo: integración del decoder MoE y el codec iSTFT dentro de una app iOS 27+ para respuestas habladas con time-to-first-audio inferior a 1 s.
- Clonación de voz en macOS: apps de creación de audio que generan locuciones con la voz del usuario a partir de clips de hasta 60 s mediante el encoder `MECT-B2`.
- Accesibilidad: síntesis de texto a voz con control de emoción y ritmo para lectores de pantalla y aplicaciones de apoyo.
- Producción de pódcast o audiolibros locales: generación por lotes en Mac con `material` Metal y streaming multi-pasaje (huella ~591 MB).
- Pruebas de regresión de TTS: uso de la paridad reportada (0 delta de muestra Core AI vs Metal) para validar pipelines de audio en desarrollo de apps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad TTS (como MOS o MMLU) en la información disponible. Los únicos datos cuantitativos son de fidelidad y rendimiento de ejecución:

| Métrica | Valor |
|---|---|
| Fidelidad de tokens del LM | 3.030/3.030 coincidentes con PyTorch FP32 |
| Delta PCM16 Core AI vs Metal | 0 muestras |
| PSNR del codec vs PyTorch `keep2_plain` | 67,2–83,1 dB |
| PSNR Core AI vs Metal | 110,2–115,3 dB (1–2 LSB de delta máximo) |
| Similitud coseno del encoder de hablante | 0,99999994–1,00000000 (max_abs ≤ 4,0e-6) |
| Huella de memoria en iOS 27.4 | ~543–707 MB pico; ~591 MB en streaming largo |
| Time-to-first-audio en caliente | 0,67–0,77 s |

## Requisitos de hardware

- Ejecución en Apple Silicon con Core AI: Mac con macOS 27+ o iPhone con iOS 27+.
- Memoria pico de ~543–707 MB en iOS 27.4 durante síntesis y ~591 MB en streaming multi-pasaje.
- Almacenamiento: repositorio de 4,7 GB; el bundle `step16.aimodel` son 1,67 GB y `zac_decode.aimodel` 320 MB.
- Componente DSP de host para E/S de audio (iSTFT, resampler sinc, fbank Kaldi).
- No se documentan opciones de despliegue en GPU de servidor (vLLM, TGI, llama.cpp/Ollama no aplican: no hay pesos GGUF).
- Los pesos opcionales Metal `.zmetal` requieren mapeo de memoria de 16 KiB con alineación de página.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar con alternativas TTS concretas (parámetros totales, calidad subjetiva o licencias de modelos equivalentes no están disponibles). La única referencia directa es el modelo base Zyphra/ZONOS3-Mini en PyTorch, frente al cual esta conversión mantiene paridad de tokens con menor huella de memoria en dispositivos Apple.

## Limitaciones y advertencias

- Requiere el runtime Core AI y versiones de sistema muy recientes (iOS 27+, macOS 27+); no es portable a Windows, Linux ni Android.
- Depende de un componente DSP de host externo para tokenización, fbank, iSTFT y remuestreo; el repo no incluye un ejecutable de referencia completo.
- No se han publicado datos de sesgos, riesgo de alucinación de voz ni calidad subjetiva (MOS).
- La licencia MIT cubre la conversión, pero las condiciones del modelo base Zyphra/ZONOS3-Mini deben verificarse en el repositorio upstream.
- El paquete es una cuantización/conversión: la precisión numérica varía respecto al PyTorch original (PSNR mínimo de 67,2 dB en codec), aunque la selección de tokens es idéntica.
- Los 44 idiomas provienen del catálogo; no hay evaluación de calidad por idioma.
- En producción en dispositivo, el pico de ~707 MB puede ser un límite en terminales con poca memoria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/Zonos3-mini-CoreAI
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
