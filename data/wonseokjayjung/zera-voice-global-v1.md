# WonseokJayJung/ZERA-Voice-Global-v1

## Resumen

ZERA Voice Global v1 es una suite de adaptadores LoRA para síntesis de voz neuronal (text-to-speech) entrenada por CONNECT AI LAB sobre la familia de modelos base Qwen3-TTS-12Hz de Qwen (variantes de 0,6B y 1,7B de parámetros). El modelo cubre cuatro idiomas —coreano, inglés, japonés y español— con tres personas vocales sintéticas de estudio (Noir, Aria y Pulse) y un checkpoint ultraligero "Pico" de 0,6B diseñado para ejecutarse en portátiles Apple Silicon de 16 GB.

El proyecto se posiciona como "soberanía de IA local": toda la inferencia puede ejecutarse en el dispositivo del usuario con MLX en Apple Silicon, sin subir datos a la nube. La relevancia técnica reside en dos hallazgos documentados por el autor: un problema severo de colapso en cambio de código (code-switching) lingüístico con acrónimos técnicos que provocaba bucles infinitos de EOS en Qwen3-TTS-1.7B, y su solución mediante un normalizador G2P propio (`zera_global_g2p.py`), además de una transición de fase asimétrica en el entrenamiento LoRA por idioma.

El modelo se publica bajo una licencia propia restrictiva (ZERA SF-1.1), orientada a uso personal, investigación y fundadores individuales, lo que condiciona su empleo comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre backbone TTS Qwen3-TTS-12Hz (Talker de 196 capas, r=16, alpha=16) |
| Parámetros totales | Backbone 0,6B o 1,7B + adaptador LoRA de 38,54 MB a 66,54 MB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Backbone MLX en 8 bits (mlx-community/Qwen3-TTS-12Hz-*-8bit); adaptadores en safetensors |
| Idiomas soportados | Coreano (ko), inglés (en), japonés (ja), español (es) |
| Licencia | ZERA Solo-Founder & Non-Commercial License 1.1 (ZERA SF-1.1) |
| Formato de pesos | Safetensors (adaptadores LoRA); backbone en formato MLX |
| Librería | mlx-audio |
| Tamaño del repositorio | 0,4 GB |
| Sample rate de salida | 24 kHz (según el ejemplo de código) |

## Arquitectura y entrenamiento

Arquitectura híbrida: el backbone es un modelo TTS de Qwen (Qwen3-TTS-12Hz, en variantes de 0,6B y 1,7B) con un módulo "talker" de 196 capas que genera tokens de audio a 12 Hz. Sobre este backbone se entrenan adaptadores LoRA (r=16, alpha=16) aplicados únicamente a las capas del talker, dejando congelado el `code_predictor` del backbone. El autor documenta que esto obliga a romper el prior de hablante con energía de actualización dependiente del idioma: el inglés cambia a `lr=1e-4` mientras que el coreano exige `lr=3e-4` (3× más).

El conjunto incluye seis checkpoints: Noir, Aria y Pulse sobre el backbone de 1,7B; Pico sobre el de 0,6B; Noir Zero-Ref (modo sin audio de referencia, con reducción de `ΔF0_KO` de 98,9 Hz a 14,7 Hz, un -85,1 %); y un adaptador bilingüe KO-EN. Todo el entrenamiento y los anchors de referencia (`anchors/`) son 100 % sintéticos, sin datos de clonación de voces humanas. El autor informa de una innovación clave: el normalizador `ZERA Global G2P v2`, que cura el colapso de acrónimos técnicos en japonés y coreano, reduciendo de 655,36 s y 545,5 % CER a 12,56 s y 1,8 % CER en un caso documentado (reducción de error de 300×).

## Capacidades

- Generación de voz (text-to-speech) con calidad de estudio en cuatro idiomas: coreano, inglés, japonés y español.
- Tres personas vocales sintéticas: Noir (barítono profundo), Aria (voz editorial femenina) y Pulse (creador energético).
- Checkpoint "Pico 0.6B" para dispositivos de borde (8-16 GB de RAM) con 1,30 GB de RSS pico verificado en una Apple M5 de 16 GB y velocidad de 1,3-1,94× tiempo real.
- Modo Zero-Ref para síntesis sin audio de referencia de hablante.
- Soporte de cambio de código (code-switching) multilingüe dentro de una misma frase, mediado por el normalizador `zera_global_g2p.py` (`detect_language`, `normalize_for_tts`).
- Inferencia local en Apple Silicon vía MLX, sin subida a nube.
- Ejecución gratuita en Google Colab T4 GPU (badge de Colab incluido).
- No se documentan capacidades de ASR (reconocimiento de voz), clonación de voz humana, vision ni tool calling.

## Casos de uso

- **Audiolibros multilingües**: el modelo permite narrar contenido en cuatro idiomas con una voz consistente (`ΔF0 = 2,8 Hz` a `9,8 Hz` entre idiomas) y muestra métricas de calidad de pronunciación publicadas (`Pure EN/ES WER = 0.0%` en Aria), adecuadas para edición sin retrabajo manual.
- **Atención al cliente en dispositivos locales**: el perfil Pico de 0,6B corre en 1,30 GB de RSS en un portátil de 16 GB, lo que permite síntesis de voz en el propio dispositivo del usuario sin exponer texto a un tercero.
- **Locución de vídeo para creadores**: la persona Pulse (`JA CS_CER = 0.0%`, `Cos = 0.9888`) es adecuada para contenido de YouTube o podcast en japonés y español con acrónimos técnicos, donde la normalización G2P evita los bucles infinitos de EOS documentados en el backbone sin adaptador.
- **Prototipos de asistentes de voz en Colab**: el badge de Colab T4 permite evaluar las cuatro lenguas y tres personas vocales sin GPU local, útil para pruebas de concepto y validación de producto.
- **Aplicaciones de privacidad en sectores regulados**: al ejecutarse con MLX y no subir datos a la nube (0 bytes subidos según el autor), encaja en flujos de trabajo de salud, legal o educación donde el audio no puede salir del dispositivo.
- **Generación de prompts de voz para agentes conversacionales**: la salida a 24 kHz con anchors sintéticos permite producir bancos de prompts de audio para asistentes de voz multi-idioma en evaluación offline.
- **Investigación en TTS multilingüe**: las métricas de transición de fase y de colapso de code-switching son reproducibles y permiten estudiar el efecto del LoRA sobre el prior de hablante del `code_predictor` congelado.

## Benchmarks y rendimiento

| Métrica | Valor | Checkpoint | Nota |
|---|---|---|---|
| Pass rate global | 16/16 | Noir, Aria, Pulse (1,7B) | Verificado en held-out |
| `JA CS_CER` | -76,7 % vs Base | Noir 1,7B | Reducción de error en japonés code-switching |
| `Pure EN/ES WER` | 0,0 % | Aria 1,7B | Inglés y español puros |
| `JA CS_CER` | 0,0 % | Pulse 1,7B | Japonés code-switching |
| `ΔF0` (KO/EN/JA/ES) | 2,8 Hz | Pico 0,6B | Consistencia de tono entre idiomas |
| `ΔF0` (KO/EN/JA/ES) | 9,8 Hz | Aria 1,7B | Consistencia de tono entre idiomas |
| `ΔF0_KO` Zero-Ref | 98,9 → 14,7 Hz (-85,1 %) | Noir Zero-Ref | Sin audio de referencia |
| `KO_CER` | 0,0 % | Bilingüe KO-EN 1,7B | Coreano puro |
| `CS_CER` | 7,5 % | Bilingüe KO-EN 1,7B | Code-switching KO-EN |
| RSS pico | 1,30 GB | Pico 0,6B | Apple M5 física con 16 GB |
| Velocidad real-time | 1,3-1,94× | Pico 0,6B | En Apple M5 de 16 GB |
| Cos (similitud hablar) | 0,9888 | Pulse 1,7B | Métrica de similitud de hablante |

No se han publicado en la información disponible resultados comparativos con benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS.

## Requisitos de hardware

- **VRAM/RAM estimada para el perfil Pico (0,6B cuantizado a 8 bits)**: 1,30 GB de RSS pico verificados en Apple M5 física de 16 GB.
- **Backbone 1,7B cuantizado a 8 bits**: requisito orientativo (no publicado) de ~2-4 GB de memoria; se recomienda Apple Silicon de 16 GB o más.
- **GPU recomendadas**: Apple Silicon (M-series) con MLX para inferencia local; Google Colab T4 para ejecución sin GPU propia.
- **¿Cabe en GPU consumer?**: sí, el perfil Pico cabe en Apple M5 de 16 GB; no se documenta soporte para RTX 4090 u otras GPU CUDA, ya que la librería es mlx-audio (exclusiva de Apple Silicon).
- **Opciones de despliegue**: mlx-audio (librería oficial del modelo); Google Colab (T4); no se documentan vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo MLX-only.
- **Latencia y throughput**: 1,3-1,94× tiempo real en M5 de 16 GB para Pico 0,6B; en colapso sin G2P se documentan 655,36 s para una sola frase en 1,7B (bug del backbone sin adaptador).

## Comparativa con modelos similares

No se han publicado en la información disponible modelos comparables dentro del repositorio ni referencias explícitas a alternativas de la misma categoría. Los únicos términos de comparación internos son:

| Modelo | Backbone | Tamaño adaptador | Idiomas | Licencia |
|---|---|---|---|---|
| ZERA Voice Global Noir 1.7B | Qwen3-TTS-12Hz-1.7B | 66,54 MB | 4 (ko, en, ja, es) | ZERA SF-1.1 |
| ZERA Voice Global Pico 0.6B | Qwen3-TTS-12Hz-0.6B | 38,54 MB | 4 (ko, en, ja, es) | ZERA SF-1.1 |
| ZERA Bilingüe KO-EN | Qwen3-TTS-12Hz-1.7B | 66,54 MB | 2 (ko, en) | ZERA SF-1.1 |

## Limitaciones y advertencias

- **Licencia**: ZERA SF-1.1 es una licencia propia "Solo-Founder & Non-Commercial". Cualquier uso comercial que no encaje en la definición de fundador individual requiere permiso expreso; revisa el archivo LICENSE antes de integrarlo en producción.
- **Exclusividad de plataforma**: la librería es mlx-audio, por lo que la inferencia está limitada a Apple Silicon. No hay soporte documentado para CUDA, ROCm ni despliegue en contenedores Linux sin Apple Silicon.
- **Riesgo de bucles infinitos de EOS**: el backbone Qwen3-TTS sin la normalización G2P puede colapsar en frases con acrónimos técnicos en japonés y coreano (hasta 655,36 s y 545,5 % CER documentados). Es obligatorio aplicar `zera_global_g2p.py` antes de la inferencia o combinar adaptadores.
- **Datos 100 % sintéticos**: no se ha utilizado voz humana real; no se debe esperar clonación de voces de usuarios reales ni identidad biométrica de hablante.
- **Idiomas**: solo se ofrece coreano, inglés, japonés y español. Otros idiomas no están cubiertos.
- **Sesgos**: no se documenta análisis de sesgos lingüísticos ni de género en las personas vocales (Noir barítono, Aria femenina, Pulse energético).
- **Pitch attractors dependientes del idioma**: el autor documenta atracciones de tono específicas por idioma (KO 123 Hz, EN 192 Hz, JA 262 Hz, ES 231 Hz) que pueden limitar el control prosódico fino.
- **Reproducibilidad**: las métricas de benchmark son autoinformadas en la model card; no hay papers ni suite pública verificable en la información disponible.
- **Descargas**: 0 descargas en el momento de la consulta y 4 likes, por lo que la comunidad de usuarios y el soporte externo son escasos.
- **Contexto**: no se especifica longitud de contexto del backbone; el control de duración de audio depende del gestor de cola y del EOS.

## Enlaces

- Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-Voice-Global-v1
- Colab: https://colab.research.google.com/gist/wonseokjung/099c51eafbf33fd81f009801d4591bef/ZERA_Voice_Global_Colab.ipynb
- Sitio del proyecto: https://www.ezerai.xyz
- Licencia en el repositorio: `LICENSE` (relativa en Hugging Face)
- Backbone 1,7B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Backbone 0,6B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Backbone 0,6B MLX 8 bits: mlx-community/Qwen3-TTS-12Hz-0.6B-Base-8bit
- Backbone 1,7B MLX 8 bits: mlx-community/Qwen3-TTS-12Hz-1.7B-Base-8bit
