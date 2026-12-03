# Oulasong/IndexTTS-2.5-MLX

## Resumen

IndexTTS-2.5-MLX es una conversión nativa a MLX del modelo de síntesis de voz IndexTTS-2.5 desarrollado por IndexTeam (bilibili), empaquetada por Oulasong para su ejecución en Apple Silicon sin dependencia de PyTorch en tiempo de inferencia. El objetivo es ofrecer clonación de voz zero-shot en Macs con chip de la serie M, eliminando la pila habitual de torch, torchaudio, Transformers y librosa, y sustituyéndola por MLX, NumPy, soundfile y el front-end de texto.

El paquete integra en un único repositorio de 2,4 GB todos los componentes necesarios: los pesos de IndexTTS-2.5 (GPT cuantizado a 8 bits, resto en float16), el codificador de hablante CAMPPlus convertido a MLX, las estadísticas de referencia del codificador W2V-BERT 2.0 y las capas 0-16 de dicho encoder en float16. Frente al montaje MLX habitual (1,6 GB de pesos más 2,3 GB de W2V-BERT en PyTorch), esta distribución reduce la descarga y permite inferencia completamente nativa.

Es relevante para desarrolladores que quieran integrar TTS con clonación de voz en aplicaciones macOS sin arrastrar dependencias de PyTorch, con un consumo medido de 5,8 GB de memoria MLX en un M3 Max de 36 GB. La licencia es la bilibili Model Use License Agreement, con umbrales de uso comercial y obligaciones downstream que deben revisarse antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IndexTTS-2.5: GPT (autoregresivo) + s2mel + BigVGAN + codec, con front-end de referencia W2V-BERT 2.0 y CAMPPlus |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPT en 8 bits; resto de componentes en float16; W2V-BERT en float16 (capas 0-16) |
| Idiomas soportados | chino (zh), ingles (en), japones (ja), espanol (es), arabe (ar) |
| Licencia | bilibili-model-use-license-agreement (Other); CAMPPlus Apache-2.0; W2V-BERT 2.0 MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente IndexTTS-2.5 combina un módulo GPT autoregresivo que genera tokens de audio a partir de texto y de la referencia de voz, seguido de un decodificador s2mel y un vocoder BigVGAN, con un codec de audio intermedio. La clonación de voz se apoya en un front-end de referencia que extrae características del audio de referencia mediante W2V-BERT 2.0 (capas 0-16, cuyo output es lo único que consume IndexTTS) y un codificador de hablante CAMPPlus, junto con matrices de hablante y emoción precalculadas.

Esta conversión no reentrena el modelo: reproduce los pesos originales con el GPT cuantizado a 8 bits y el resto en float16, más los assets de referencia convertidos a formato MLX. Las validaciones reportadas indican que el encoder W2V-BERT truncado en float16 mantiene una similitud coseno de 0,99997 a 0,999999 frente al modelo completo en float32, que el front-end MLX reproduce las características de referencia con un error relativo de ~1e-5 y las formas de onda con ~1e-3, y que los pesos de 8 bits igualan a fp32 en similitud de hablante (0,875) y UTMOS (3,78 frente a 3,80) en 26 líneas de prueba en chino e inglés. No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en chino, inglés, japonés, español y árabe.
- Clonación de voz zero-shot a partir de un audio de referencia, con extracción de hablante y emoción.
- Control de emoción y similitud de hablante mediante matrices precalculadas incluidas en el paquete.
- Inferencia nativa en Apple Silicon con MLX, sin PyTorch, torchaudio, Transformers ni librosa en tiempo de ejecución.
- Generación de audio en formato WAV mediante CLI (`mlx-indextts generate`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Clonación de voz para doblaje y localización: el modelo permite generar voces sintéticas que imitan un hablante de referencia en cinco idiomas, útil para adaptar contenido audiovisual a español, inglés, chino, japonés o árabe manteniendo el timbre del locutor original.
- Audiolibros y narración personalizada: con un audio de referencia del narrador se puede generar narración multi-idioma con control de emoción, integrándolo en pipelines de producción editorial en macOS.
- Asistentes de voz en aplicaciones macOS: al ejecutarse de forma nativa con MLX y sin PyTorch, se puede empaquetar dentro de apps de escritorio para Apple Silicon con un consumo de memoria contenido (5,8 GB en M3 Max).
- Prototipado rápido de TTS en investigación: el paquete único de 2,4 GB y la CLI simplifican la experimentación con clonación de voz sin montar un entorno PyTorch completo.
- Accesibilidad: generación de voz personalizada para usuarios que necesiten una voz sintética concreta, con la referencia adecuada y respetando los derechos sobre las grabaciones.
- Integración en herramientas de creación de contenido (por ejemplo, ThunderTalk): el paquete está pensado como carpeta de voces IndexTTS para dicha aplicación, lo que facilita su uso como backend TTS en editores o generadores de vídeo.
- Evaluación comparativa de TTS en hardware Apple: sirve para medir latencia y calidad de clonación en Macs frente a alternativas basadas en GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible, al tratarse de un modelo TTS. Sí se reportan métricas de calidad y rendimiento de la conversión:

| Metrica | Resultado |
|---|---|
| Similitud coseno W2V-BERT float16 truncado vs float32 completo | 0,99997 a 0,999999 en cuatro voces de referencia |
| Error relativo del front-end MLX vs PyTorch (características) | ~1e-5 |
| Error en formas de onda MLX vs PyTorch | ~1e-3 |
| Tiempo de preparación de voz de referencia (MLX vs PyTorch) | 0,14-0,48 s frente a 0,72-4,3 s |
| Similitud de hablante, 8 bits vs fp32 (26 líneas zh/en) | 0,875 en ambos |
| UTMOS, 8 bits vs fp32 | 3,78 frente a 3,80 |
| Inferencia medida (M3 Max 36 GB, macOS 15, MLX 0.31) | 4 frases, 23,3 s de audio en 19,2 s; pico de memoria MLX 5,8 GB |

## Requisitos de hardware

- VRAM/memoria unificada: pico medido de 5,8 GB de memoria MLX en un M3 Max de 36 GB para cuatro frases (23,3 s de audio).
- Hardware objetivo: Apple Silicon (serie M). El rendimiento medido corresponde a M3 Max; no se documentan cifras para M1, M2, M3 base, M4 ni otros chips.
- GPU NVIDIA/AMD: no soportadas por esta conversión MLX; para esas plataformas habría que usar el modelo original IndexTTS-2.5 con PyTorch.
- Cabe en equipos consumer Apple Silicon con memoria unificada suficiente (el pico de 5,8 GB sugiere que 16 GB son holgados).
- Despliegue: paquete `indextts-mlx` (instalación vía pip desde GitHub), CLI `mlx-indextts generate`; requiere MLX, NumPy, soundfile y el front-end de texto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 19,2 s para 23,3 s de audio en M3 Max (aproximadamente 0,82x tiempo real en ese hardware y configuración).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndexTTS-2.5-MLX (esta ficha) | no disponible | no disponible | zh, en, ja, es, ar | bilibili Model Use License | Hugging Face, MLX |
| IndexTTS-2.5 (original) | no disponible | no disponible | zh, en, ja, es, ar | bilibili Model Use License | Hugging Face, PyTorch |
| vanch007/mlx-indextts2-2.5-8bit | no disponible | no disponible | zh, en, ja, es, ar | bilibili Model Use License | Hugging Face, MLX (solo pesos GPT) |

No se dispone en la información proporcionada de datos de benchmarks comparativos con otros modelos TTS (por ejemplo, XTTS, CosyVoice o F5-TTS), por lo que la comparación se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos son una obra derivada de IndexTTS-2.5 y se rigen por la bilibili Model Use License Agreement, con umbrales de uso comercial, obligaciones downstream y usos de alto riesgo prohibidos que deben revisarse antes de cualquier despliegue.
- El titular original no respalda ni garantiza las modificaciones de esta obra derivada y declina toda responsabilidad sobre ella.
- Riesgo de uso indebido en clonación de voz: solo deben usarse grabaciones de referencia sobre las que se tenga derecho; no se documentan mecanismos de mitigación de suplantación.
- Idiomas limitados a cinco (zh, en, ja, es, ar); no se garantiza calidad fuera de ellos.
- Solo Apple Silicon: no es ejecutable en GPU NVIDIA/AMD ni en CPU convencional mediante MLX.
- No se documentan sesgos específicos del modelo ni tasas de alucinación o errores de pronunciación más allá de las pruebas de lectura reportadas.
- El rendimiento medido (19,2 s para 23,3 s de audio) corresponde a un M3 Max; en chips inferiores la latencia será mayor.
- La cuantización a 8 bits del GPT se validó con métricas objetivas y A/B ciego, pero puede degradar casos límite no cubiertos por las 26 líneas de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/Oulasong/IndexTTS-2.5-MLX
- Modelo base: https://huggingface.co/IndexTeam/IndexTTS-2.5
- Repositorio de inferencia: https://github.com/realAllenSong/indextts-mlx
- Evaluaciones: https://github.com/realAllenSong/indextts-mlx/tree/main/evals
- Pesos 8-bit de referencia: https://huggingface.co/vanch007/mlx-indextts2-2.5-8bit
- CAMPPlus: https://huggingface.co/funasr/campplus
- Conversión MLX de assets: https://github.com/blossomstack/mlx-indextts
- W2V-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
- ThunderTalk: https://github.com/realAllenSong/ThunderTalk
