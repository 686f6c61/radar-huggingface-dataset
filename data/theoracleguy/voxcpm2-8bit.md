# theoracleguy/VoxCPM2-8bit

## Resumen
VoxCPM2-8bit es una versión cuantizada a 8 bits del modelo de síntesis de voz VoxCPM2 de OpenBMB (2.000 millones de parámetros), convertida al formato MLX para su ejecución local en Apple Silicon. El repositorio, publicado por theoracleguy y distribuido bajo el ecosistema OpenVox AI, ofrece inferencia offline de text-to-speech con salida de audio a 48 kHz, clonación de voz zero-shot y diseño de voz mediante instrucciones en lenguaje natural.

El modelo cubre 30 idiomas y está orientado a creadores y desarrolladores que necesitan generar voz de calidad de estudio sin depender de servicios en la nube. La cuantización 8-bit reduce el tamaño del modelo aproximadamente un 35 % respecto a BF16 (hasta 3,23 GB) y, según el autor, acelera la generación unas 1,77 veces. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en red neuronal; framework MLX / MLX Audio) |
| Parametros totales | 2.000 millones (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | 30 idiomas: ar, my, zh, da, nl, en, fi, fr, de, el, he, hi, id, it, ja, km, ko, lo, ms, no, pl, pt, ru, es, sw, sv, tl, th, tr, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura interna del modelo (tipo de red, mecanismo de atención, codec de audio) ni sobre el proceso de entrenamiento del modelo base openbmb/VoxCPM2: número de tokens, composición del dataset o uso de RLHF/DPO no están documentados en la información disponible.

Lo que sí se documenta es el proceso de conversión: se trata de un fine-tune/cuantización del modelo base openbmb/VoxCPM2 a 8 bits en formato MLX, optimizado para Apple Silicon. La cuantización reduce el tamaño de 6,2 GB (repositorio) a unos 3,23 GB de pesos y reporta una mejora de velocidad de aproximadamente 1,77x frente a la variante BF16. El modelo produce audio a 48 kHz y soporta clonación de voz zero-shot y control de estilo mediante texto.

## Capacidades
- Síntesis de voz multilingüe en 30 idiomas con salida de audio a 48 kHz.
- Clonación de voz zero-shot a partir de una grabación de referencia corta y autorizada, sin entrenamiento adicional.
- Diseño de voz (voice design): creación de voces sintéticas nuevas mediante descripciones en lenguaje natural.
- Control de estilo y expresión: ajuste de tono, estilo de habla y entrega emocional mediante instrucciones de texto.
- Inferencia totalmente offline y local, sin envío de datos a la nube.
- Optimización para Apple Silicon mediante MLX / MLX Audio.
- Compatibilidad con la aplicación de escritorio OpenVox AI (Mac y Windows mediante backend compatible).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada (ASR).

## Casos de uso
- Locución profesional para vídeo y presentaciones: generar narración a 48 kHz con control de estilo mediante instrucciones de texto, adecuado para contenido corporativo y educativo.
- Audiolibros y narración de textos largos: convertir libros y guiones en audio narrado de forma local, evitando costes por carácter de servicios cloud.
- Doblaje multilingüe: producir voces en varios de los 30 idiomas soportados a partir de flujos de trabajo basados en subtítulos, manteniendo coherencia de voz mediante clonación.
- Podcasts y diálogos multi-locutor: combinar varias voces (clonadas o diseñadas) para generar conversaciones, entrevistas y ficción sonora.
- Clonación de voz para accesibilidad: reproducir la voz de un usuario autorizado en lectores de pantalla o asistentes personales, con procesamiento 100 % local por privacidad.
- Integración en aplicaciones de escritorio: usar los pesos MLX dentro de apps macOS nativas (o vía OpenVox AI) para funciones de lectura en voz alta sin conexión.
- Prototipado de asistentes de voz: generar clips de prueba con distintas voces y estilos antes de contratar locuciones reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la mejora de velocidad de aproximadamente 1,77x de la variante 8-bit frente a BF16, junto con una reducción de tamaño de aproximadamente el 35 %.

## Requisitos de hardware
- VRAM/unified memory estimada: no disponible de forma oficial; el repositorio ocupa 6,2 GB y los pesos 8-bit unos 3,23 GB, por lo que se requiere memoria unificada suficiente para cargar los pesos más el overhead de inferencia (orientativamente 4-6 GB en Apple Silicon).
- GPU recomendadas: Apple Silicon (M-series) con MLX; no se documenta soporte nativo para GPU NVIDIA/AMD en este repositorio.
- Cabe en equipos consumer Apple Silicon con memoria unificada de 8 GB o superior (estimación basada en el tamaño de pesos; no confirmada por el autor).
- Opciones de despliegue: MLX / MLX Audio (librería principal), aplicación OpenVox AI (Mac App Store); en Windows, OpenVox mediante backend compatible. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica la mejora relativa de 1,77x frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxCPM2-8bit (este) | 2B | no disponible | 30 | Apache 2.0 | Hugging Face, MLX, OpenVox AI |
| openbmb/VoxCPM2 (BF16) | 2B | no disponible | 30 | Apache 2.0 | Hugging Face |
| Otros modelos TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base openbmb/VoxCPM2 en BF16: misma arquitectura y capacidades, pero la variante 8-bit ocupa aproximadamente un 35 % menos y reporta 1,77x más velocidad. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- No se han publicado benchmarks objetivos (MOS, WER, latencia) que permitan verificar la calidad subjetiva del audio.
- La cuantización 8-bit puede introducir degradación en la calidad de voz frente a BF16; no se cuantifica.
- La clonación de voz exige grabaciones de referencia autorizadas; el uso indebido puede vulnerar derechos de imagen y voz, y existen riesgos de suplantación (deepfakes).
- El repositorio está optimizado específicamente para Apple Silicon (MLX); en otras plataformas el soporte es indirecto (OpenVox en Windows).
- No se documentan sesgos por idioma ni el rendimiento relativo entre los 30 idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir la normativa aplicable sobre síntesis de voz y consentimiento.
- El alcance del recuento de parámetros no está verificado según la propia ficha de Hugging Face.

## Enlaces
- Hugging Face: https://huggingface.co/theoracleguy/VoxCPM2-8bit
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- OpenVox AI: https://openvoxai.com/
- Guía de VoxCPM2 en OpenVox: https://openvoxai.com/models/voxcpm2
- Mac App Store: https://apps.apple.com/us/app/openvox-ai-text-to-speech/id6758789314
- MLX (Apple): https://github.com/ml-explore/mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
