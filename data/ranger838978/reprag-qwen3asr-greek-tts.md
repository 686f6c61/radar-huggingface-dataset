# Ranger838978/reprag-qwen3asr-greek-tts

## Resumen

RepRAG knowledge pack · Qwen3-ASR-1.7B × Greek (text → TTS) es un paquete de conocimiento (knowledge pack) para el sistema RepRAG (Retrieved Interventions) aplicado al modelo de reconocimiento de voz Qwen3-ASR-1.7B de Qwen. No se trata de un modelo de pesos nuevos, sino de un artefacto de intervención sobre representaciones internas que corrige el bajo rendimiento del modelo base en griego sin modificar ninguno de sus pesos. Lo desarrolla el autor identificado como Ranger838978 (Jing Zhang en la cita académica) y se publica bajo licencia CC-BY-4.0.

El problema que resuelve es concreto: Qwen3-ASR-1.7B declara soporte de griego pero transcribe con un 30,1 % de WER en FLEURS, pese a que en el 92 % de sus tokens erróneos la palabra correcta ya está en su top-5. El pack almacena, para cada frame de audio, la activación de la capa 13 como clave y la edición residual que hace que el modelo congelado emita la referencia como valor. Al adjuntarlo, el WER griego baja del 30,1 % al 9,9 % en 300 utterances de FLEURS, sin reentrenamiento.

Es relevante porque demuestra una vía de adaptación lingüística de coste muy bajo (0,9 GB de artefacto, sin pesos nuevos) frente al fine-tuning convencional, y porque el propio autor documenta el contraste con el prompting: meter las frases correctas en el prompt funciona (9,0 % WER) pero se degrada hasta el 49,2 % en cuanto se añaden 19 frases distractoras, mientras que la recuperación a nivel de frame se mantiene estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Intervención sobre activaciones (activation steering) sobre el transformer Qwen3-ASR-1.7B; recuperación a nivel de frame en la capa 13 |
| Parametros totales | 1,7 B en el modelo base (el pack no añade parámetros al modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el store se distribuye en fp16) |
| Idiomas soportados | griego (el); el modelo base soporta varios idiomas, pero el pack solo cubre griego |
| Licencia | CC-BY-4.0 |
| Formato de pesos | store.pt (PyTorch, fp16) y clips.jsonl (transcripciones y metadatos); no incluye pesos del modelo base |

## Arquitectura y entrenamiento

El pack no entrena pesos: opera sobre el modelo Qwen3-ASR-1.7B congelado mediante retrieved interventions. Para cada frame de audio se almacena una entrada con clave igual a la activación de la capa 13 y valor igual a δ*, la edición residual que fuerza al modelo a emitir el texto de referencia. En inferencia, un inyector recupera las k entradas más cercanas (k=8 en el ejemplo de uso), las pondera con λ=2,0 y umbral τ=0,05, y aplica la edición sobre la activación de la capa 13 antes de continuar la decodificación.

Los datos del pack se construyeron a partir de las transcripciones del split de test de FLEURS en griego (300 utterances), renderizadas a audio únicamente desde texto con el sintetizador VoxCPM2 de OpenBMB, usando voces de referencia del split de train de FLEURS. Se generaron tres voces por transcripción. El autor lo describe explícitamente como un validation pack en configuración de documento oro de RAG: no se usó audio real de test, sino que se demuestra que el modelo congelado puede recuperar y usar el documento correcto a partir del habla.

## Capacidades

- Transcripción de voz en griego con corrección de errores a nivel de activación, sin modificar los pesos del modelo base.
- Recuperación de intervenciones a nivel de frame en una capa concreta (capa 13) con parámetros ajustables de k, λ y τ.
- Reducción del WER en griego del 30,1 % al 9,9 % en FLEURS (300 utterances) con λ=2.
- Mantenimiento del rendimiento en inglés como control: 3,3 % → 3,2 % de WER.
- Robustez frente a distractores en comparación con el prompting: el pack no se degrada al añadir documentos irrelevantes, a diferencia de meter las frases en el prompt.
- Barrido de λ reproducible mediante el script lam_sweep.py incluido en el repositorio del proyecto.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de audio en griego en producción: adjuntar el pack a una instancia de Qwen3-ASR-1.7B para reducir el WER del 30 % al 10 % en dominios similares a FLEURS, sin necesidad de reentrenar ni de servir un segundo modelo.
- Adaptación lingüística de bajo coste: usar el patrón de retrieved interventions para corregir un idioma concreto de un modelo ASR congelado cuando no hay presupuesto para fine-tuning, ya que el artefacto ocupa 0,9 GB y no altera los pesos.
- Investigación en representation engineering: emplear el pack y el script de barrido de λ como caso de estudio reproducible de activation steering sobre modelos de habla, con métricas de WER antes y después.
- Sistemas RAG sobre audio: sustituir el enfoque de inyectar transcripciones candidatas en el prompt (que cae al 49,2 % de WER con 19 distractores) por la recuperación a nivel de frame, que mantiene la precisión con documentos irrelevantes presentes.
- Evaluación comparativa de métodos de adaptación: usar el par modelo base + pack como línea base frente a fine-tuning completo o prompting en pruebas de ASR multilingüe, dado que el autor publica los números de FLEURS griego e inglés.
- Prototipado de asistentes de voz en griego: integrar el adaptador en un pipeline de reconocimiento de habla para demos y pruebas internas donde el WER del 10 % sea aceptable y se priorice el coste de despliegue.

## Benchmarks y rendimiento

| Configuracion | FLEURS griego WER (300 utt.) | FLEURS ingles WER (control) |
|---|---|---|
| Qwen3-ASR-1.7B | 30,1 | 3,3 |
| + este pack, λ = 2 | 9,9 | 3,2 |
| Frase correcta en el prompt | 9,0 | no disponible |
| Frase correcta + 19 frases distractoras en el prompt | 49,2 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el artefacto es específico de ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base de 1,7 B en fp16 requiere aproximadamente 3,4 GB solo para pesos, más el store de 0,9 GB y el coste de la recuperación.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo base cabe en GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 1,7 B, aunque no se confirma en la documentación.
- Opciones de despliegue: librería reprag (adaptador qwen3asr, Injector y Store); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER griego (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B (base) | 1,7 B | no disponible | 30,1 % | no disponible en esta ficha | Hugging Face |
| Qwen3-ASR-1.7B + este pack | 1,7 B (sin cambios) | no disponible | 9,9 % | CC-BY-4.0 (pack) | Hugging Face |
| Otros ASR multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos ASR alternativos en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El pack es un validation pack construido con audio sintetizado desde texto (VoxCPM2), no con audio real de test; el rendimiento en habla real puede diferir del 9,9 % reportado.
- Solo cubre griego; no aporta mejoras en otros idiomas y el control en inglés se mantiene, no mejora.
- Depende de la capa 13 y de los hiperparámetros k, λ y τ; un cambio de modelo base o de capa invalida el store.
- No modifica los pesos: la corrección es una intervención en inferencia y requiere el adaptador e inyector de RepRAG en el pipeline de despliegue.
- No se documentan sesgos específicos del pack ni tasas de alucinación; al ser ASR, el riesgo principal es la sustitución errónea de tokens, mitigada pero no eliminada.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar la licencia del modelo base Qwen3-ASR-1.7B, no disponible en esta ficha.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Ranger838978/reprag-qwen3asr-greek-tts
- Repositorio RepRAG: https://github.com/HenryZ838978/RepRAG
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24672318
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- VoxCPM (OpenBMB): https://github.com/OpenBMB/VoxCPM
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
