# Satorinrin/satori-600-private-gguf

## Resumen

Satori 600 es un modelo de síntesis de voz (text-to-speech) en japonés derivado de Aratako/Irodori-TTS-v5-Small, publicado por el usuario Satorinrin. Se trata de un ajuste mediante LoRA durante 600 pasos sobre voz sintética generada por el propio Irodori-TTS, integrado posteriormente en el modelo base y convertido a GGUF en cuantización Q8_0 para inferencia en CPU. El resultado es una voz personalizada de carácter experimental, orientada a la generación de habla japonesa con un timbre concreto definido por un archivo de voz de referencia.

El modelo cuenta con aproximadamente 1.279 millones de parámetros y un repositorio de 1,7 GB que incluye tanto los pesos del modelo como el archivo de voz de referencia necesario para condicionar la inferencia. Su relevancia radica en que demuestra un flujo completo de personalización de TTS en un modelo pequeño que puede ejecutarse en CPU mediante la herramienta irodori-cpu, sin necesidad de GPU dedicada.

La licencia es MIT y el modelo base también es MIT, lo que facilita su reutilización, aunque el propio autor advierte de que se trata de una voz sintética personal y no de una réplica de voces reales ni de personajes con derechos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Irodori-TTS v5 Small, modelo de síntesis de voz; el repositorio base emplea Semantic-DACVAE-Japanese-32dim como codificador semántico) |
| Parámetros totales | 1.279.598.980 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (GGUF) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Aratako/Irodori-TTS-v5-Small, un sistema de text-to-speech japonés que emplea Semantic-DACVAE-Japanese-32dim como representación semántica del audio. Sobre ese modelo base se aplicó un ajuste LoRA que continuaba una experimentación previa de 300 pasos, alcanzando los 600 pasos en esta versión. El adaptador LoRA se fusionó con el modelo base y el resultado se convirtió a GGUF en cuantización Q8_0 para permitir la inferencia en CPU con la herramienta irodori-cpu.

Los datos de entrenamiento consisten en 45 clips de audio sintético generados por Irodori-TTS y segmentados, es decir, no se emplearon grabaciones humanas reales. La inferencia requiere un archivo de voz de referencia (satori-reference.voice.gguf) que actúa como condición de hablante; este archivo se construyó a partir de la voz sintética usada en las pruebas de escucha. El autor no documenta el número de tokens de audio, la composición detallada del dataset ni si hubo etapas de refuerzo o preferencia, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Síntesis de voz en japonés a partir de texto, con control de la voz mediante un archivo de referencia de hablante.
- Generación de audio condicionada por número de pasos de muestreo (por ejemplo, `--steps 24`) y semilla (`--seed`), lo que permite reproducibilidad y ajuste de calidad frente a velocidad.
- Ejecución en CPU mediante la herramienta irodori-cpu, sin requerir GPU.
- Exportación de audio a WAV (fichero de salida configurable con `-o`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; el modelo es exclusivamente text-to-speech.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Generación de avisos y locuciones en japonés para aplicaciones locales: el modelo puede sintetizar frases cortas en CPU con irodori-cpu, útil para prototipos de asistentes o sistemas de megafonía en entornos sin GPU.
- Pruebas de integración de TTS en pipelines de CI: al ser un GGUF Q8_0 de 1,66 GB ejecutable en CPU, permite validar la cadena texto-a-audio en servidores de integración continua sin depender de hardware acelerado.
- Personalización de voz para proyectos personales: el archivo de referencia permite fijar un timbre concreto, adecuado para demos, maquetas o contenido amateur donde se requiera una voz consistente entre generaciones.
- Evaluación de técnicas de ajuste LoRA en TTS: el repositorio documenta el paso de 300 a 600 pasos y la fusión del adaptador, lo que lo convierte en un caso de estudio reproducible para investigadores que experimentan con personalización de modelos de voz pequeños.
- Generación de audio de prueba para validar herramientas de despliegue: el comando de ejemplo con `--steps 24 --seed 42` produce un WAV determinista que sirve para comprobar instalaciones de irodori-cpu en Windows o en máquinas virtuales.
- Integración en asistentes conversacionales de nicho en japonés: aunque no hay evaluación sistemática de frases largas, el modelo puede emplearse para respuestas breves en un asistente local que combine un LLM con este TTS en el mismo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha realizado una evaluación sistemática de la reproducibilidad en frases largas, pronunciación ni susurros o voces suaves.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado, ya que el modelo está pensado para ejecutarse en CPU con la cuantización Q8_0 (aproximadamente 1,66 GB de pesos).
- GPU recomendadas: no disponibles; el repositorio no documenta requisitos de GPU ni pruebas en aceleradores.
- Cabe en GPU de consumo: no hay datos publicados; el tamaño de pesos (1,66 GB en Q8_0) es compatible con GPUs de consumo, pero no se ha verificado su ejecución en ellas.
- Opciones de despliegue: irodori-cpu (herramienta oficial de nyosegawa) en local y en máquinas virtuales tipo Muse; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El único dato operativo es que se ha verificado la generación de un WAV corto en Windows con irodori-cpu y en la VM de Muse.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Satori 600 (este modelo) | 1.279.598.980 | No disponible | Sin benchmarks publicados | MIT | GGUF Q8_0 en Hugging Face |
| Aratako/Irodori-TTS-v5-Small | No disponible en la información | No disponible | No disponible | MIT | Modelo base en Hugging Face |
| Semantic-DACVAE-Japanese-32dim | No disponible en la información | No disponible | No disponible | MIT | Codificador semántico en Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a licencia, disponibilidad y relación de dependencia (Satori 600 deriva de Irodori-TTS v5 Small, que a su vez emplea Semantic-DACVAE-Japanese-32dim).

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como una versión de prueba con 600 pasos de LoRA, sin evaluación sistemática de calidad.
- Datos de entrenamiento limitados: solo 45 clips de audio sintético, lo que restringe la cobertura de entonaciones, velocidades y estilos.
- Sin evaluación de frases largas, pronunciación ni susurros: el comportamiento en esos casos es desconocido.
- Solo japonés: no se documenta soporte para otros idiomas.
- Voz sintética personal: no está destinado a imitar voces reales ni personajes con derechos; el autor pide no usarlo para suplantar a personas sin consentimiento.
- Restricciones éticas de uso: aunque la licencia es MIT, el autor advierte contra la imitación de voces sin consentimiento y contra usos engañosos.
- Dependencia de un archivo de voz de referencia: la inferencia requiere satori-reference.voice.gguf, por lo que el resultado está condicionado a ese fichero.
- Sin soporte documentado en frameworks estándar de inferencia (vLLM, llama.cpp, Ollama): el único camino verificado es irodori-cpu.
- Riesgo de alucinación en el sentido de artefactos de audio o pronunciaciones incorrectas: no se ha medido, pero es esperable en un modelo pequeño ajustado con datos sintéticos escasos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Satorinrin/satori-600-private-gguf
- Pesos GGUF Q8_0: https://huggingface.co/Satorinrin/satori-600-private-gguf/resolve/main/satori-600-v5-Q8_0.gguf
- Archivo de voz de referencia: https://huggingface.co/Satorinrin/satori-600-private-gguf/resolve/main/satori-reference.voice.gguf
- Modelo base Irodori-TTS v5 Small: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Codificador semántico Semantic-DACVAE-Japanese-32dim: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Herramienta irodori-cpu: https://github.com/nyosegawa/irodori-cpu
