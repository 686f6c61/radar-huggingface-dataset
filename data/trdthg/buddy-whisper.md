# trdthg/buddy-whisper

## Resumen

`trdthg/buddy-whisper` es un paquete de pesos de Whisper compilado de forma cruzada para la arquitectura RISC-V (riscv64) y empaquetado en formato `.rax` para su ejecución con el runtime `buddy-cli` del proyecto buddy-mlir. No se trata de un modelo entrenado por el autor del repositorio, sino de una distribución del modelo Whisper de OpenAI adaptada a un backend de compilación específico orientado a hardware RISC-V.

El repositorio contiene una única variante, `base`, correspondiente a Whisper base, el modelo de reconocimiento automático de voz (ASR) de OpenAI de tipo encoder-decoder transformer. El tamaño del repositorio es de 0,9 GB, coherente con los pesos de Whisper base en precisión completa o cuantización ligera, aunque el formato `.rax` no permite inspeccionar directamente el tipo de cuantización empleado.

Su relevancia es acotada pero específica: permite ejecutar un modelo ASR consolidado en plataformas RISC-V mediante el ecosistema buddy-mlir, lo que resulta útil para despliegues en hardware embebido o arquitecturas no x86/ARM. La información pública disponible es muy escasa (0 descargas, 0 likes, sin licencia declarada, sin idiomas declarados y sin pipeline asignado), por lo que muchos campos de esta ficha deben marcarse como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base de OpenAI), compilado a RISC-V |
| Parametros totales | no disponible en la información proporcionada (Whisper base tiene ~74 M de parámetros según la referencia original de OpenAI) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper base original: ventana de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (Whisper original: multilingüe, ~99 idiomas) |
| Licencia | no disponible |
| Formato de pesos | `.rax` (paquete compilado para el runtime `buddy-cli` de buddy-mlir) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper, un transformer encoder-decoder entrenado para transcripción de voz y traducción de voz a texto. El encoder procesa espectrogramas log-Mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. La variante incluida es `base`, la segunda más pequeña de la familia Whisper.

El repositorio no documenta ningún proceso de entrenamiento propio: se limita a distribuir los pesos compilados de forma cruzada para riscv64 mediante buddy-mlir, con el objetivo de que sean ejecutables por `buddy-cli`. No hay información sobre el dataset de entrenamiento original, el número de tokens, ni sobre ajustes posteriores (RLHF, DPO o fine-tuning). La innovación técnica del paquete es exclusivamente de despliegue: la compilación cruzada a RISC-V y el empaquetado en `.rax` para un runtime MLIR.

## Capacidades

- Reconocimiento automático de voz (ASR) a partir de audio, heredado de Whisper base.
- Transcripción de audio en múltiples idiomas, según las capacidades del Whisper original (no verificadas en este paquete).
- Traducción de voz a texto hacia inglés, según el modelo original.
- Ejecución en plataformas RISC-V mediante `buddy-cli`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio generativo o thinking mode: no disponibles.
- No se documentan capacidades adicionales específicas de este paquete.

## Casos de uso

- Transcripción de audio en dispositivos RISC-V: el paquete permite ejecutar Whisper base directamente sobre hardware riscv64 usando `buddy-cli`, útil para prototipos de asistentes de voz en placas de bajo consumo.
- Investigación en compilación MLIR para ASR: sirve como artefacto de referencia para estudiar cómo buddy-mlir baja un transformer encoder-decoder a RISC-V y comparar rendimiento con otras rutas de compilación.
- Pruebas de portabilidad de modelos de voz: permite validar pipelines de inferencia ASR en arquitecturas no convencionales antes de invertir en despliegues mayores.
- Evaluación de runtimes alternativos: útil para comparar `buddy-cli` frente a soluciones como llama.cpp u ONNX Runtime en tareas de transcripción.
- Docencia y experimentación con hardware abierto: adecuado para prácticas sobre RISC-V y modelos de voz en entornos académicos.
- Benchmarking de compiladores: permite medir latencia y consumo de un modelo ASR conocido en distintas configuraciones de compilación cruzada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,9 GB, lo que sugiere que el paquete completo cabe en memoria de sistemas embebidos con 1-2 GB de RAM.
- GPU recomendadas: no aplica de forma directa; el destino es CPU RISC-V con soporte del runtime `buddy-cli`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `buddy-cli` (runtime de buddy-mlir) sobre riscv64; no se documentan otras rutas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trdthg/buddy-whisper | no disponible (~74 M en Whisper base) | no disponible (30 s de audio en el original) | `.rax` para RISC-V | no disponible | Hugging Face |
| openai/whisper-base | ~74 M | 30 s de audio | PyTorch / safetensors | MIT (según OpenAI) | Hugging Face |
| whisper.cpp (ggml) | ~74 M en variante base | 30 s de audio | GGUF | MIT | GitHub |

La comparación se limita a la familia Whisper; no se dispone de datos de rendimiento del paquete RISC-V frente a las versiones PyTorch o GGUF.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio, lo que impide confirmar si el uso comercial es posible; debe verificarse con el autor antes de cualquier despliegue en producción.
- El formato `.rax` es específico del runtime `buddy-cli`; no es portable a otros frameworks sin reconversión.
- No se documentan los idiomas soportados ni la cuantización aplicada, lo que dificulta estimar la calidad de transcripción.
- Whisper base, en su versión original, presenta mayor tasa de error que variantes medium o large, especialmente en audio con ruido o acentos marcados.
- Riesgo de alucinación en segmentos de silencio o audio de baja calidad, comportamiento conocido en modelos Whisper.
- El repositorio no tiene descargas ni validación comunitaria, por lo que la integridad y el funcionamiento del paquete no están contrastados.
- No se dispone de información sobre sesgos específicos del paquete; los sesgos del Whisper original pueden persistir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/trdthg/buddy-whisper
- Proyecto buddy-mlir: https://github.com/buddy-compiler/buddy-mlir
- Modelo original Whisper (OpenAI): https://github.com/openai/whisper
- Whisper base en Hugging Face: https://huggingface.co/openai/whisper-base
