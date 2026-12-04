# zealerx/IndexTTS-2.5-mlx

## Resumen

IndexTTS-2.5-mlx es una conversión a MLX del modelo de síntesis de voz IndexTTS 2.5 desarrollado por bilibili (IndexTeam), publicada por el usuario zealerx. Se trata de un sistema de text-to-speech zero-shot con clonación de voz que permite generar audio a partir de texto utilizando una muestra de referencia de pocos segundos del hablante objetivo. La conversión reescribe todas las redes del modelo original en MLX con precisión float32, lo que permite ejecutar la inferencia íntegramente en Apple Silicon sin depender de PyTorch.

El modelo resuelve el problema de la síntesis de voz personalizada en hardware de consumo de Apple: mantiene una paridad numérica muy alta con la implementación oficial (logits del GPT dentro de 2,5e-5 y tokens greedy idénticos) y ofrece una aceleración de aproximadamente 2x sobre PyTorch en la GPU de Apple. El repositorio ocupa 5,6 GB y está pensado para desarrolladores que quieran integrar TTS con clonación de voz en aplicaciones nativas de macOS o iOS.

Es relevante ahora porque amplía el ecosistema MLX al terreno de la síntesis de voz de alta calidad, un área donde las alternativas nativas para Apple Silicon eran escasas. No obstante, se trata de una conversión de un modelo base de terceros y hereda las restricciones de la licencia bilibili, además de estar limitado a chino e inglés según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS zero-shot con componente GPT y decoder de audio; detalles no especificados en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float32 (pesos convertidos tal como se publicaron); no se documentan otras precisiones |
| Idiomas soportados | Chino e inglés |
| Licencia | bilibili-model-license (Bilibili Model Use License Agreement) |
| Formato de pesos | Pesos MLX (librería mlx); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo original más allá de mencionar un componente GPT cuyos logits se comparan con la implementación de PyTorch, y un decoder que introduce ruido en la generación de la forma de onda. La conversión a MLX reescribe cada red del modelo original en float32, manteniendo la estructura del IndexTTS 2.5 de bilibili. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica principal de esta publicación es la paridad numérica lograda en la conversión: los tokens greedy son idénticos a los del modelo oficial y, con el mismo ruido en el decoder, la forma de onda queda entre 78 y 87 dB por debajo de la señal. Además, se reporta una velocidad de 2,39x en tiempo real frente a 1,18x de PyTorch sobre 20 líneas en un M3 Max, es decir, aproximadamente el doble de rápido en la GPU de Apple.

## Capacidades

- Síntesis de voz zero-shot a partir de una muestra de audio de referencia del hablante.
- Clonación de voz con control de emoción mediante un audio de entrega (`emo`), según el ejemplo de uso de la model card.
- Generación de audio en chino e inglés.
- Control de semilla (`seed`) para reproducibilidad de la generación.
- Ejecución sin PyTorch, íntegramente en MLX sobre Apple Silicon.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Clonación de voz para audiolibros: el modelo permite generar narraciones con la voz de un lector concreto a partir de una muestra breve, manteniendo el timbre en pasajes largos.
- Doblaje y localización de contenido: con soporte de chino e inglés, se puede generar pistas de voz en ambos idiomas usando una referencia del hablante original.
- Prototipado de asistentes de voz en macOS: al ejecutarse en MLX sin PyTorch, se integra en aplicaciones nativas de Apple Silicon con una latencia de 2,39x en tiempo real en un M3 Max.
- Generación de voces para videojuegos y animación: el control de emoción mediante audio de entrega permite variar la interpretación sin reentrenar el modelo.
- Accesibilidad: creación de voces personalizadas para usuarios que necesiten una voz sintética con características específicas, partiendo de una muestra de referencia.
- Investigación en TTS: la paridad numérica con la implementación oficial (logits dentro de 2,5e-5) permite usar esta conversión como referencia reproducible para experimentos en Apple Silicon.
- Generación de contenido educativo multilingüe: producción de material en chino e inglés con una voz consistente a partir de una única muestra.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Paridad de logits GPT vs. PyTorch oficial | Dentro de 2,5e-5 |
| Tokens greedy | Idénticos al modelo oficial |
| Diferencia de forma de onda (mismo ruido de decoder) | 78-87 dB por debajo de la señal |
| Velocidad en tiempo real (MLX, M3 Max, 20 líneas) | 2,39x |
| Velocidad en tiempo real (PyTorch, referencia) | 1,18x |

No se han publicado resultados de benchmarks estándar (MOS, WER, similitud de hablante) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 5,6 GB en float32; se requiere memoria unificada suficiente para cargar los pesos y el estado de inferencia, aunque no se especifica una cifra exacta.
- GPU recomendadas: Apple Silicon con GPU integrada; la model card reporta mediciones en un M3 Max.
- Cabe en hardware de consumo Apple (Mac con chip M-series); no está pensado para GPU NVIDIA.
- Opciones de despliegue: librería `speech-mlx` (instalación vía pip desde el repositorio de GitHub); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,39x en tiempo real sobre 20 líneas en un M3 Max, aproximadamente el doble que la implementación PyTorch (1,18x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndexTTS-2.5-mlx (este) | No disponible | No disponible | Chino, inglés | bilibili-model-license | MLX, Apple Silicon |
| IndexTeam/IndexTTS-2.5 (original) | No disponible | No disponible | Chino, inglés | bilibili-model-license | PyTorch |
| Otras alternativas TTS zero-shot | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos TTS de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: es una obra derivada bajo la Bilibili Model Use License Agreement, con restricciones de uso que deben revisarse antes de cualquier despliegue comercial.
- El titular original de los derechos no avala, garantiza ni respalda las modificaciones de esta obra derivada y declina toda responsabilidad sobre ella.
- Idiomas limitados a chino e inglés; no se documenta soporte para castellano.
- Solo funciona en Apple Silicon mediante MLX; no es desplegable en GPU NVIDIA ni en CPU convencional sin adaptación.
- Pesos en float32, lo que implica un consumo de memoria mayor que una versión cuantizada; no se ofrecen variantes cuantizadas.
- Riesgo de uso indebido en clonación de voz: la capacidad zero-shot de imitar hablantes exige controles de consentimiento y medidas éticas en producción.
- No se documentan sesgos específicos del modelo ni tasas de alucinación o artefactos de audio.
- Al ser una conversión reciente con 0 descargas y 0 likes, no hay evidencia de comunidad ni soporte más allá del repositorio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zealerx/IndexTTS-2.5-mlx
- Modelo base original: https://huggingface.co/IndexTeam/IndexTTS-2.5
- Repositorio speech-mlx: https://github.com/xiaozealer/speech-mlx
- Documentación de paridad: https://github.com/xiaozealer/speech-mlx/blob/main/docs/PARITY.md
