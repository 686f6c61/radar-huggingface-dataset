# zealerx/UTMOS22-strong-mlx

## Resumen

UTMOS22 strong for MLX es una conversión del predictor de calidad de voz UTMOS22 (strong learner) al framework MLX de Apple, empaquetado originalmente por SpeechMOS v1.2.0 de tarepan. El modelo estima la puntuación MOS (Mean Opinion Score) de un clip de audio en una escala de 1 a 5, una métrica subjetiva de calidad percibida de la voz que tradicionalmente requiere paneles humanos de evaluación. Resulta relevante para pipelines de síntesis de voz (TTS), evaluación automática de datasets de audio y control de calidad en sistemas de generación de habla.

La aportación principal de esta versión no es el modelo en sí, sino su reimplementación en MLX, que permite ejecutarlo en Apple Silicon sin depender de PyTorch. El autor reporta una paridad numérica con el modelo original de PyTorch dentro de un margen de 8,1e-6 en la puntuación MOS, lo que lo hace prácticamente indistinguible del original para uso práctico. El repositorio ocupa 0,4 GB y se distribuye bajo licencia MIT.

Se trata de un modelo especializado y de nicho: no genera texto ni código, sino que clasifica audio y devuelve una puntuación escalar. Su utilidad encaja en la evaluación automática de calidad de voz dentro de flujos de trabajo en macOS con chip Apple Silicon.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (predictor MOS basado en el strong learner de UTMOS22, reimplementado en MLX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de audio, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo acústico independiente del idioma en la práctica, sin datos declarados) |
| Licencia | MIT |
| Formato de pesos | pesos MLX (repositorio de 0,4 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo original ni del convertido. Se sabe que UTMOS22 strong es un predictor de MOS procedente del sistema UTMOS (versión 2022), empaquetado por SpeechMOS v1.2.0 de tarepan, y que esta versión es una conversión a MLX realizada con la herramienta speech-mlx del autor. No se proporcionan datos sobre el corpus de entrenamiento, el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de ajuste fino o RLHF (no aplicable en un modelo de regresión de calidad).

La innovación técnica destacable es la reimplementación completa en MLX sin dependencia de PyTorch, con verificación de paridad numérica frente al modelo original (diferencia máxima de 8,1e-6 en la salida MOS). No se mencionan técnicas como decodificación especulativa ni atención lineal, que no aplican a este tipo de modelo.

## Capacidades

- Predicción de MOS (calidad percibida de voz) en escala de 1 a 5 a partir de un clip de audio.
- Clasificación de audio orientada a calidad de habla (pipeline `audio-classification`).
- Ejecución nativa en Apple Silicon mediante MLX, sin PyTorch.
- Interfaz de alto nivel vía `speech_mlx.utmos.UTMOS`, con método `score()` sobre ficheros WAV (se muestra un clip a 16 kHz en el ejemplo).
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües explícitas.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Evaluación automática de sistemas TTS: puntuar cada clip generado por un sintetizador y filtrar o comparar configuraciones de voz sin recurrir a evaluaciones humanas, gracias a la correlación del MOS predicho con la calidad percibida.
- Control de calidad de datasets de voz: detectar clips degradados, ruidosos o con artefactos antes de usarlos en entrenamiento, asignando una puntuación MOS a cada muestra.
- Selección de la mejor variante en pipelines de clonación de voz: generar varias tomas y elegir la de mayor MOS predicho como salida final.
- Monitorización en producción de servicios de voz: medir de forma continua la calidad de las llamadas o audios servidos y disparar alertas cuando el MOS cae por debajo de un umbral.
- Investigación en evaluación de habla: sustituir el modelo PyTorch por la versión MLX en experimentos sobre Mac para reducir dependencias y aprovechar la GPU unificada de Apple Silicon.
- Herramientas locales de edición de audio en macOS: integrar la puntuación de calidad en aplicaciones nativas sin empaquetar el stack de PyTorch.
- Comparación de modelos acústicos o vocoders: usar el MOS predicho como métrica objetiva complementaria en ablaciones de arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la paridad con el modelo original de PyTorch: diferencia máxima de 8,1e-6 en la puntuación MOS.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,4 GB, por lo que el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: cualquier chip Apple Silicon (serie M1 en adelante) con soporte MLX; no está pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en el sentido de que se ejecuta en la GPU integrada de los Mac con Apple Silicon; no se distribuye para GPU discretas de consumo.
- Opciones de despliegue: MLX a través de la librería speech-mlx (`pip install "speech-mlx[indextts,dots] @ git+https://github.com/xiaozealer/speech-mlx"`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Framework | Paridad con original | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UTMOS22 strong for MLX (este) | Predictor MOS | MLX | 8,1e-6 frente a PyTorch | MIT | Hugging Face |
| UTMOS22 strong (SpeechMOS v1.2.0, tarepan) | Predictor MOS | PyTorch | Referencia | Según modelo original | PyPI / Hugging Face |
| UTMOS original (2022) | Predictor MOS | PyTorch | no disponible | no disponible | Repositorio académico |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo predice MOS de voz; no sirve para tareas de texto, código o razonamiento.
- Sin datos publicados sobre sesgos del predictor: el MOS puede infravalorar o sobrevalorar voces con acentos, ruido de fondo o características fuera de la distribución de entrenamiento del original.
- Riesgo de alucinación no aplicable en el sentido habitual, pero la puntuación es una estimación automática que puede divergir de la opinión humana en casos límite.
- La model card no declara idiomas soportados; el comportamiento en lenguas distintas a las del entrenamiento original es incierto.
- Dependencia exclusiva de Apple Silicon y MLX: no ejecutable en GPU NVIDIA, AMD ni CPU convencional sin adaptación.
- La licencia MIT del repositorio convive con la licencia del modelo original, que según la model card también aplica; conviene revisar el fichero de licencia incluido antes de uso comercial.
- Sin mantenimiento ni comunidad constatable: 24 descargas y 0 likes en el momento de la consulta, lo que implica escaso soporte.
- No se documentan requisitos de formato de audio más allá del ejemplo a 16 kHz; otros formatos o frecuencias de muestreo pueden requerir preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zealerx/UTMOS22-strong-mlx
- Repositorio speech-mlx: https://github.com/xiaozealer/speech-mlx
- Documentación de paridad: https://github.com/xiaozealer/speech-mlx/blob/main/docs/PARITY.md
