# SanookAi/drama-3-thai

## Resumen

Drama-3 Thai es una adaptación al tailandés del modelo de síntesis de voz Fish Audio Drama-3, desarrollada por SanookAi. El modelo base es un transformer disperso de mezcla de expertos (MoE) de 35.900 millones de parámetros, orientado a generación de voz expresiva, clonación de voz y narración dramática multihablante. SanookAi publica cuatro variantes cuantizadas en formato GGUF (Any GPU, Pro, Turbo y Max) que comprimen el modelo original de 22,97 GiB hasta 3,05 GiB en el caso más agresivo, permitiendo su ejecución en GPUs de consumo con solo 4 GB de VRAM.

La relevancia del proyecto reside en su estrategia de compresión: emplea una cuantización propia denominada Q2_LF (W2A16, sin tabla de consulta), poda de expertos guiada por valores atípicos de imatrix y kernels CUDA específicos para arquitecturas antiguas como Pascal (sm_61). El resultado es un modelo que corre íntegramente en VRAM en una GTX 1050 Ti de 2016, con una tasa de error de caracteres (CER) media de 0,413 % en su conjunto de validación tailandés, inferior al 0,530 % de referencia de ElevenLabs según el autor.

El modelo se distribuye bajo la licencia comunitaria Fish Audio 1.0 y está pensado para narración dramática, doblaje y clonación de voz en tailandés, con soporte secundario de inglés. La librería de referencia es audio.cpp, con binarios propios que incluyen micro-batching (B=2..8) y adaptación automática a la GPU disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso MoE (base fishaudio/drama-3 V2), con poda de expertos y cuantización Q2_LF |
| Parametros totales | 35.900 millones (modelo base); variantes podadas: 1.980 de 10.240 expertos en Any GPU |
| Parametros activos | top_k=6 expertos por token (configuración Any GPU) |
| Longitud de contexto | 1.536 tokens (ctx por defecto en las mediciones de VRAM) |
| Tipos de cuantizacion | Q2_LF (W2A16, sin LUT), iq1_s, iq2_xxs, F32+Q4 (modo 4 GB), res1024 sin pérdida para la torre de audio |
| Idiomas soportados | Tailandés (principal), inglés |
| Licencia | fish-audio-community-license-1.0 |
| Formato de pesos | GGUF (librería audio.cpp) |

## Arquitectura y entrenamiento

El modelo base fishaudio/drama-3 es un transformer de mezcla de expertos dispersa de 35.900 millones de parámetros, especializado en texto a voz con clonación y control expresivo. SanookAi no reentrena el modelo desde cero, sino que aplica un pipeline de compresión sobre los pesos originales: poda de expertos guiada por valores atípicos de imatrix (selección de 1.980 de 10.240 expertos en la variante Any GPU), cuantización Q2_LF de 2 bits en pesos con activaciones de 16 bits y reparación de las matrices down_proj en fp16 junto con 30 expertos compartidos conjuntos. Según la model card, este proceso de ajuste reduce el MSE de validación un 57,00 % y alcanza un coseno de 0,99739 en la capa 39.

La calibración se realizó con corpus tailandeses de licencia abierta: Common Voice 22.0, FLEURS, el dataset Yodas2 Sidon TH TTS y el dataset de dialecto isan de Typhoon AI. El autor declara un 0 % de datos privados y un 0 % de datos de ElevenLabs. La innovación técnica principal es el motor V4 de gestión de VRAM (ahorro bit-exacto de unos 800 MiB), los kernels CUDA GEMV para Pascal sin Tensor Cores, el micro-batching real en C++ (B=2..8) y el streaming DAC causal en GPU.

## Capacidades

- Síntesis de voz en tailandés con pronunciación nativa y front-end fonético específico.
- Clonación de voz a partir de muestras de referencia.
- Narración dramática con control de emoción y entonación.
- Diálogo multihablante de 1 a 16 personajes en una misma generación.
- Generación de audio por streaming causal en GPU.
- Micro-batching (B=2..8) para aumentar el rendimiento en GPUs con margen de VRAM.
- Adaptación automática a la GPU disponible (Auto-GPU).
- Soporte de inglés como idioma secundario.
- No se documenta soporte de tool calling ni de razonamiento multi-paso; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Audiolibros y literatura tailandesa: la variante Max (11,87 GiB) está pensada para textos con vocabulario real, sánscrito-pali y dialecto isan, donde su CER bruto de 0,90 % supera al resto de variantes en palabras difíciles.
- Doblaje y narración dramática: el modelo maneja 1 a 16 personajes por generación, lo que permite producir escenas dialogadas completas sin segmentar manualmente el guion.
- Clonación de voz para podcasts: a partir de una muestra de referencia se puede mantener la identidad vocal del locutor en episodios largos con contexto de 1.536 tokens.
- Atención al cliente con voz sintética: la variante Any GPU cabe en 3,17 GiB de VRAM, por lo que puede desplegarse junto a otros servicios en una GPU de 8 GB sin desplazar cargas.
- Producción audiovisual en estaciones de trabajo modestas: con una GTX 1050 Ti se obtiene entre 1,06 y 1,86 veces tiempo real, suficiente para previsualizar y generar borradores de voz.
- Investigación en TTS de bajos recursos: el proyecto publica los binarios, las recetas de cuantización y las métricas de CER, lo que facilita reproducir y comparar estrategias de poda de expertos en modelos MoE de audio.
- Localización de contenido al tailandés: el front-end de pronunciación y los corpus de calibración (Common Voice, FLEURS, isan) permiten adaptar material doblado a registros regionales.

## Benchmarks y rendimiento

| Metrica | Any GPU (3,05 GiB) | Pro (6,10 GiB) | Turbo (5,92 GiB) | Max (11,87 GiB) | Modelo completo (22,97 GiB) |
|---|---|---|---|---|---|
| CER medio (7-beat) | 0,413 % (mejor 0,237 %) | 0,27 % (V3 B=4) / 0,63 % (V4 B=4) | 0,75 % (4-beat 0,00 %) | 0,90 % bruto (IPA PER 0,34 %) | 1,01 % |
| VRAM pico (B=1, ctx=1536) | 3,17 GiB | 5,51 GiB (V4) | ~5,33 GiB (V4) | ~6,88 GiB (8 GB, c=56) | 39,4 GB RAM |
| Tiempo por minuto de audio (RTX 3070 Ti) | ~13,0–13,7 s (B=4) | ~14,6–16,5 s (B=4) | ~13,3 s (B=4) | ~52 s en 8 GB | ~4 min 17 s |
| Referencia ElevenLabs (7-beat) | — | — | — | — | 0,530 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo de texto a voz. Las cifras anteriores son las reportadas por el autor en la model card.

## Requisitos de hardware

- VRAM mínima: 3,17 GiB para la variante Any GPU en modo 4 GB; 5,33–5,51 GiB para Turbo y Pro; unos 6,88 GiB para Max en configuración de 8 GB.
- GPUs verificadas: GTX 1050 Ti (sm_61, Pascal, sin Tensor Cores), GTX 1650, RTX 3050, RTX 3070 Ti; el binario cubre sm_61 hasta sm_89 con PTX.
- Cabe en GPUs de consumo: sí, desde 4 GB (Any GPU) hasta 12–24 GB para Max.
- Despliegue: audio.cpp V3 y V4 (binarios propios del repositorio); la variante Turbo es compatible con audio.cpp v0.9.7 estándar. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 4,39–4,60 veces tiempo real en RTX 3070 Ti con B=4; 1,06–1,86 veces tiempo real en GTX 1050 Ti; el motor V4 reduce el prefill un 50,5 % y el uso de VRAM unos 600 MiB frente a V3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3 Thai (SanookAi) | 35,9B MoE (podado a 1.980 expertos) | 1.536 tokens | Fish Audio Community 1.0 | TTS tailandés cuantizado para 4 GB | Hugging Face, GGUF |
| fishaudio/drama-3 (base) | 35,9B MoE | no disponible | Fish Audio Community 1.0 | TTS multilingüe expresivo | Hugging Face |
| ElevenLabs (referencia propietaria) | no disponible | no disponible | Propietaria | TTS comercial | API de pago |

La model card solo ofrece comparación cuantitativa con ElevenLabs (CER 0,530 % frente a 0,413 % del modelo) y con el modelo base completo (1,01 % de CER, 39,4 GB de RAM y 4 min 17 s por minuto de audio). No se dispone de datos de otros modelos TTS tailandeses comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado para tailandés; el rendimiento en inglés no se cuantifica en la model card.
- Las métricas de CER proceden del conjunto de validación del propio autor (300 clips de apertura, 7-beat), por lo que pueden no generalizar a otros dominios.
- La cuantización agresiva (iq1_s en 24 capas intermedias de Any GPU) puede degradar la fidelidad en voces o registros no representados en la calibración.
- Riesgo de alucinación fonética y artefactos en textos con nombres propios, siglas o mezcla de idiomas no cubiertos por el front-end.
- La licencia fish-audio-community-license-1.0 impone restricciones que deben revisarse antes de un uso comercial; no es una licencia de código abierto estándar.
- El despliegue requiere los binarios propios de audio.cpp del repositorio (salvo Turbo con v0.9.7); no hay integración documentada con frameworks de inferencia habituales.
- El repositorio ocupa 29,0 GB y contiene múltiples variantes; conviene descargar solo el GGUF necesario.
- La clonación de voz plantea riesgos de suplantación y requiere consentimiento explícito de la persona cuya voz se replica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SanookAi/drama-3-thai
- Variante Any GPU independiente: https://huggingface.co/SanookAi/drama-3-thai-anygpu
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Paper de referencia: https://arxiv.org/abs/2509.17052
- Dataset Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Yodas2 Sidon TH TTS: https://huggingface.co/datasets/Chalermdej/yodas2_sidon_th_tts
- Dataset de dialecto isan: https://huggingface.co/datasets/typhoon-ai/thai-dialect-isan-dataset
