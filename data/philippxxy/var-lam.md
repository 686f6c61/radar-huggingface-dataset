# PhilippXXY/var-lam

## Resumen

VAR-LAM (Variable-Array Reconstruction for Latent Acoustic Mapping) es un modelo de investigación desarrollado por PhilippXXY, asociado a la Queen Mary University of London (QMUL), orientado a la localización de fuentes sonoras y a la reconstrucción de mapas acústicos latentes a partir de audio multicanal. No es un modelo de lenguaje: es un sistema de audio que predice matrices de coespectrales complejas (CSM, cross-spectral matrices) a partir de señales de micrófono, combinando un codificador STFT aprendido, cuantización vectorial residual (RVQ), razonamiento entre pares de micrófonos, un transformer factorizado y un decodificador de matriz de direccionamiento (steering matrix) de estilo LAM.

El repositorio público de Hugging Face (18,1 GB) contiene checkpoints de línea base, ablaciones, variantes de rejilla de direcciones y modelos de sobremuestreo de 4 a 32 canales, organizados por mapeo de canales (32ch-to-32ch, 4ch-to-32ch, 4ch-to-4ch). El código fuente, la configuración de entrenamiento y las instrucciones de inferencia se mantienen en GitHub, mientras que este repositorio actúa como almacén de pesos con punteros JSON que el cargador descarga y cachea.

Es relevante para investigadores en procesamiento de audio, array processing y aprendizaje profundo aplicado a acústica, ya que aborda el problema de reconstruir mapas acústicos con configuraciones variables de micrófonos, incluyendo escenarios de sobremuestreo de canales. La información disponible no detalla parámetros totales, contexto ni idiomas, por lo que muchos campos de esta ficha quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador STFT aprendido, cuantización vectorial residual (RVQ), razonamiento entre pares de micrófonos, transformer factorizado y decodificador de steering matrix estilo LAM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | RVQ (cuantización vectorial residual) con múltiples configuraciones: q2-k1024, q4-k1024, q4-k4096, q8-k64, q8-k256, q8-k512, q8-k2048, q12-k16, q16-k1024 |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | checkpoints en `.pt` (PyTorch); punteros JSON en el repositorio fuente |
| Tamano del repositorio | 18,1 GB |
| Canales de entrada/salida | 32ch-to-32ch, 4ch-to-32ch, 4ch-to-4ch |
| Tarea | Localización de fuentes sonoras y reconstrucción de mapas acústicos latentes |

## Arquitectura y entrenamiento

VAR-LAM combina varios componentes en un pipeline de audio. Un codificador STFT aprendido transforma el audio multicanal en una representación tiempo-frecuencia; a continuación, un módulo de cuantización vectorial residual (RVQ) discretiza esa representación con distintas configuraciones de libros de códigos (desde 2 niveles con 1024 entradas hasta 16 niveles con 1024 entradas). Sobre esa base, un módulo de razonamiento entre pares de micrófonos modela las relaciones entre canales, seguido de un transformer factorizado que separa la atención en ejes de banda y de par de micrófonos. Finalmente, un decodificador de steering matrix de estilo LAM reconstruye las matrices de coespectrales complejas (CSM) y el mapa acústico.

El repositorio incluye numerosas ablaciones que permiten aislar el efecto de cada componente: desactivación del transformer, del LSTM, de la atención temporal, de la comparación de tokens, de la atención entre canales, así como variantes de atención del transformer (band-only, pair-only), de rejilla de direcciones (64 a 8192 puntos), de representación de entrada (magnitude-STFT, partial-PHAT-STFT, PHAT-STFT) y de disposición de micrófonos (horizontal, vertical-front, random). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; el entrenamiento se documenta en el repositorio de GitHub.

## Capacidades

- Predicción de matrices de coespectrales complejas (CSM) a partir de audio multicanal.
- Localización de fuentes sonoras (sound source localisation) mediante mapas acústicos latentes.
- Reconstrucción de mapas acústicos con rejillas de direcciones configurables (64 a 8192 puntos).
- Sobremuestreo de canales: modelos de 4 a 32 canales que reconstruyen mapas a partir de configuraciones reducidas de micrófonos.
- Robustez ante distintas disposiciones de micrófonos (horizontal, vertical-front, aleatoria).
- Distintas representaciones de entrada: magnitud STFT, PHAT-STFT parcial y PHAT-STFT.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes; es un modelo específico de audio.

## Casos de uso

- Localización de fuentes sonoras en arrays de micrófonos: el modelo predice la CSM y el mapa acústico para identificar la dirección de llegada de fuentes, adecuado en investigación acústica y robótica.
- Sobremuestreo de arrays reducidos: los checkpoints 4ch-to-32ch permiten reconstruir mapas acústicos de 32 canales a partir de solo 4 micrófonos, útil en despliegues con hardware limitado.
- Evaluación comparativa de arquitecturas de audio: las ablaciones publicadas (transformer-off, rvq, input-representation) permiten reproducir experimentos y comparar componentes en pipelines de investigación.
- Procesamiento en entornos con disposiciones de micrófonos variables: las variantes de layout (horizontal, vertical, random) facilitan adaptar el modelo a configuraciones físicas distintas.
- Análisis acústico en tiempo real con hardware de consumo: al ser un modelo de audio de tamaño moderado, puede desplegarse en GPU de consumo para tareas de localización en interiores.
- Investigación en representaciones latentes de audio: el uso de RVQ y transformer factorizado sirve como base para estudiar cuantización y atención en señales multicanal.
- Reproducibilidad de experimentos académicos: los checkpoints y configuraciones permiten replicar resultados en datasets como LOCATA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del checkpoint concreto y del número de canales. El repositorio completo ocupa 18,1 GB, pero cada checkpoint individual es menor.
- GPU recomendadas: no disponible. El ejemplo de inferencia del autor usa `--device cuda`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: probablemente sí para checkpoints individuales, aunque no se confirma en la información disponible.
- Opciones de despliegue: inferencia mediante el repositorio fuente (`uv run src/infer.py`) con PyTorch y CUDA; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de localización de fuentes sonoras ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un modelo de investigación, no un producto listo para producción; el autor no publica garantías de robustez fuera de los datasets de evaluación.
- No se especifica la licencia, por lo que el uso comercial queda sin clarificar y requiere contactar con el autor.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica el concepto de alucinación de texto, pero sí posibles errores de localización en condiciones acústicas adversas).
- Dependencia del repositorio fuente y de punteros JSON para cargar los checkpoints; el flujo de inferencia requiere clonar el código de GitHub.
- El rendimiento puede degradarse con disposiciones de micrófonos distintas a las de entrenamiento o con ruido y reverberación no representados en los datos.
- No se dispone de información sobre el dataset de entrenamiento ni sobre el número de tokens, lo que limita la evaluación de su generalización.
- La fecha de creación indicada (2026) y la ausencia de descargas y likes sugieren un modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/PhilippXXY/var-lam
- Documentación: https://philippxxy.github.io/var-lam/
- Código fuente: https://github.com/PhilippXXY/var-lam
- Releases: https://github.com/PhilippXXY/var-lam/releases
