# Riksrevisjonen/nb-whisper-large-mlx-fp32

## Resumen

El modelo `Riksrevisjonen/nb-whisper-large-mlx-fp32` es una conversión al formato MLX (Apple Machine Learning framework) en precisión fp32 de un modelo de la familia Whisper, orientado presumiblemente a reconocimiento automático de voz (ASR) en noruego bokmål, a juzgar por el prefijo `nb-whisper` del identificador. Lo publica la organización `Riksrevisjonen`, que corresponde a la Oficina del Auditor General de Noruega, un organismo público que no es un laboratorio de IA, lo que sugiere que se trata de una conversión interna o de un artefacto derivado más que de un modelo entrenado desde cero.

La información disponible es extremadamente escasa: la model card solo contiene la declaración de licencia Apache 2.0, sin descripción técnica, sin datos de entrenamiento, sin benchmarks y sin indicación explícita de idiomas. El repositorio no registra descargas ni interacciones, y no consta pipeline declarado. Todo apunta a un artefacto recién creado y sin documentación asociada.

Por tanto, esta ficha se limita a describir lo que puede inferirse del identificador y del formato, marcando explícitamente como "no disponible" cualquier dato que no consta en la información proporcionada. No debe interpretarse como una evaluación funcional del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (inferido del nombre; no confirmado en la model card) |
| Parametros totales | no disponible (la variante "large" de Whisper suele rondar los 1550 M, pero no se confirma) |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (Whisper trabaja con ventanas de audio de 30 s por defecto, pero no se confirma) |
| Tipos de cuantizacion | fp32 (indicado en el nombre del repositorio); otras variantes no disponibles |
| Idiomas soportados | no disponible (el prefijo "nb" sugiere noruego bokmål, sin confirmacion) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (formato nativo de Apple MLX); safetensors u otros no disponibles |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura interna, el proceso de entrenamiento, el volumen de datos, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO. El nombre del repositorio indica una conversión a MLX en fp32, lo que implica que los pesos originales probablemente provenían de otro formato (posiblemente PyTorch o safetensors) y fueron transformados para su ejecución en hardware Apple (chips M-series) mediante el framework MLX.

Dado el prefijo `nb-whisper`, es plausible que derive de un modelo Whisper ajustado o adaptado al noruego, pero no se dispone de evidencia documental en la información proporcionada. Cualquier afirmación sobre datos de entrenamiento, número de tokens o innovaciones técnicas sería especulativa y no se incluye.

## Capacidades

- Reconocimiento automático de voz (ASR): capacidad inferida del nombre "whisper"; no confirmada en la model card.
- Traducción de voz a texto: no disponible.
- Diarización de hablantes: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el prefijo "nb" sugiere foco en noruego bokmål.
- Modo thinking, visión o audio más allá de ASR: no disponible.

## Casos de uso

- Transcripción de audio en noruego bokmål: uso principal inferido del identificador; adecuado si el modelo efectivamente está ajustado a ese idioma, aunque no hay confirmación documental.
- Ejecución local en Mac con chip Apple Silicon: al estar en formato MLX, puede cargarse con el framework MLX de Apple para inferencia en hardware M1/M2/M3/M4 sin GPU dedicada.
- Prototipado de pipelines ASR en entornos de desarrollo con macOS: útil para pruebas rápidas antes de desplegar en servidores Linux con otros formatos.
- Subtitulado automático de material audiovisual interno: siempre que se valide la calidad real del modelo, no documentada.
- Investigación sobre conversión de formatos: el artefacto sirve como ejemplo de conversión Whisper a MLX fp32 para estudiar el proceso.
- Auditoría o archivo institucional de audio: coherente con el perfil del publicador (Riksrevisjonen), aunque sin garantías de rendimiento.

En todos los casos, la ausencia de benchmarks y de documentación obliga a validar el modelo con datos propios antes de cualquier uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; en fp32 un Whisper large ronda los 6 GB de pesos, pero no se confirma el tamaño real del modelo.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (M1/M2/M3/M4) con memoria unificada.
- ¿Cabe en GPU consumer? Probablemente sí en GPUs con 8 GB o más si el tamaño es comparable a Whisper large, pero no confirmado.
- Opciones de despliegue: MLX (framework nativo); vLLM, llama.cpp, Ollama o TGI no son compatibles directamente con pesos MLX salvo conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Riksrevisjonen/nb-whisper-large-mlx-fp32 | no disponible | no disponible | apache-2.0 | MLX fp32 | Hugging Face |
| openai/whisper-large-v3 | ~1550 M | 30 s por ventana | MIT | PyTorch/safetensors | Hugging Face |
| NB-Whisper (Nasjonalbiblioteket) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |

La comparativa es orientativa: no se dispone de datos verificados del modelo evaluado ni de sus alternativas en la información proporcionada, por lo que no se pueden establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no hay información sobre entrenamiento, evaluación ni idiomas, lo que impide garantizar su comportamiento.
- Riesgo de alucinación en transcripciones: inherente a los modelos ASR tipo Whisper, especialmente con audio ruidoso o acentos no vistos en entrenamiento.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no pueden evaluarse sesgos de género, dialecto o dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el publicador no ofrece garantías ni soporte; conviene verificar la licencia del modelo base del que deriva.
- Compatibilidad limitada: los pesos MLX no se cargan directamente en frameworks habituales de servidor (vLLM, TGI); requiere conversión.
- Sin mantenimiento aparente: cero descargas y cero interacciones; no hay evidencia de que el repositorio vaya a actualizarse.
- No usar en producción sin validación previa con datos propios y sin confirmar el idioma y dominio reales del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Riksrevisjonen/nb-whisper-large-mlx-fp32
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
