# SlayerLab/Wrobel-Cwir-2.5B-v0.5b

## Resumen

Wrobel-Cwir-2.5B-v0.5b es una variante experimental de 2.458.992.896 parámetros (2,46B) del modelo polaco Wrobel-Cwir-2.5B-v0.5, desarrollado por SlayerLab / Fabryka AI (Arkadiusz Słota). Se trata de un ajuste fino mediante RLVR (aprendizaje por refuerzo con recompensas verificables, algoritmo RLOO) sobre episodios multiturno de uso de herramientas, orientado a operar como agente autónomo de ingeniería de software dentro de arneses de tool calling compatibles con OpenAI y con Oh-My-Pi (OMP).

El modelo parte de LiquidAI/LFM3-1.7B-Base y ha pasado por una cadena de expansión de profundidad a 36 capas, preentrenamiento continuado (50,08M de tokens) y SFT multiturno antes de llegar a esta etapa de RLVR de solo 36 pasos. La arquitectura es Lfm3ForCausalLM, híbrida de convolución de corto alcance (ShortConv) con puerta y atención GQA, con embeddings de entrada y salida compartidos.

La relevancia de esta publicaci��n es limitada y deliberadamente cautelosa: el propio autor declara que el efecto del RL es estadísticamente inconcluso (la tasa de éxito en el pool de tareas sube del 3,9% al 6,3%, pero con p = 0,34 en el test de signos pareado), que el bucle real OMP de 60 tareas (W1) no se ha medido y que no reclama que v0.5b sea mejor que v0.5. Es un modelo de nicho polaco, en estado wip, pensado para investigación en agentes locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM, híbrida de 36 capas: ShortConv con puerta + Grouped-Query Attention (GQA) |
| Parámetros totales | 2.458.992.896 (2,46B), embeddings de entrada y salida compartidos |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor de modelo; en RL se usaron prompts de hasta 16.384 tokens, 768 tokens nuevos por turno y 4.096 por episodio |
| Tipos de cuantización | GGUF disponible en SlayerLab/Wrobel-Cwir-2.5B-v0.5b-GGUF; niveles específicos no disponibles |
| Idiomas soportados | Polaco (principal), inglés |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

El modelo es Lfm3ForCausalLM: 36 capas, dimensión oculta 2048, con una mezcla de convolución de corto alcance con puerta (ShortConv) y atención GQA. Los embeddings de entrada y salida están atados. Los pesos provienen de la línea LiquidAI/LFM3-1.7B-Base → SlayerLab/Wrobel-1.7B-Preview → SlayerLab/Wrobel-Cwir-1.7B-v0.2 → expansión de profundidad a 36 capas más 50,08M de tokens de CPT → Wrobel-Cwir-2.5B-v0.3 → SFT multiturno v0.5 → RLVR (este checkpoint).

La etapa que define a v0.5b es RLVR con RLOO: 8 rollouts por tarea, 4 tareas por paso, 36 pasos (1.152 episodios), actualización solo si alguna tarea presenta recompensas distintas (28 de 36 pasos cumplieron). El entorno es un sistema de archivos virtual aislado con episodios multiturno de lectura, búsqueda, edición y ejecución de tests, mismo chat template que el SFT. El pool de 52 tareas sintéticas fue generado por meta-models/Muse-Glimmer-30B (revisión 46ac57a4) y verificado con comprobaciones ocultas deterministas; recompensa binaria (1 si pasa, 0 en caso contrario). Hiperparámetros: LR 2e-6 con decaimiento coseno hasta 2e-7, penalización KL por token exacta frente al modelo inicial (coef. 0,04, tope 0,15), clipping de gradiente 1,0, temperatura 1,0, semilla 20261224; entrenado en 1× NVIDIA H200 en 2,7 h. La puerta pre-registrada predijo poco beneficio (5/52 tareas con señal de aprendizaje, umbral 13/52); el experimento se ejecutó igualmente. Control de reward hacking: 8/288 episodios (2,8%) marcados en el último cuarto, por debajo del umbral del 5%; revisión independiente de 30 episodios recompensados: 0/30 hacking, 1/30 aprobado sin arreglo correcto por un hueco del verificador (una tarea de edición de código carece de test oculto para una columna).

## Capacidades

- Generación de texto en polaco e inglés.
- Uso de herramientas (tool calling) y function calling en entornos multiturno, con chat template compatible con runtimes OpenAI.
- Razonamiento agéntico multiturno: lectura de archivos, búsqueda, edición de código y ejecución de tests dentro de un arnés (objetivo: Oh-My-Pi / OMP).
- Tareas de edición de código verificables y tareas lógicas con verificación determinista, tal como se define en el pool de RL.
- Conversación multi-turno con prompts largos (hasta 16.384 tokens en el entrenamiento RL).
- Capacidad de operar en episodios secuenciales con presupuesto de 4.096 tokens nuevos por episodio.
- No se documentan capacidades de visión, audio ni modos de razonamiento explícitos (etiquetas think) en la información disponible.

## Casos de uso

- Agente local de ingeniería de software sobre repositorios pequeños: el modelo puede ejecutar ciclos de búsqueda, lectura, edición y test dentro de un arnés OMP o un runtime de tool calling OpenAI, gracias a su entrenamiento específico en episodios multiturno con verificación. Debe ejecutarse siempre en sandbox con acceso restringido al directorio del proyecto.
- Asistente de desarrollo en polaco: para equipos que trabajan en polaco, el modelo ofrece conversación técnica y edición de código en su idioma principal, lo que reduce la fricción lingüística frente a modelos solo en inglés.
- Automatización de tareas de búsqueda y extracción en sistemas de archivos: búsqueda de archivos por contenido o patrones y lectura de resultados con verificación determinista, útil para pipelines de auditoría local.
- Edición de código con comprobación automática: tareas de modificación de archivos concretos con tests ocultos, aplicable a pipelines de refactorización donde se valida cada cambio con pruebas.
- Investigación sobre RLVR y reward hacking: la publicación incluye un protocolo detallado (puerta pre-registrada, control automático de hacking, revisión independiente de 30 episodios), lo que la convierte en un caso de estudio reproducible con semilla y SHA256 documentados.
- Evaluación de expansión de profundidad y CPT en modelos pequeños: la cadena de 1.7B a 36 capas y 2.5B con 50,08M de tokens de CPT es un caso concreto para estudiar depth upscaling en arquitecturas híbridas.
- Asistencia conversacional multilingüe polaco-inglés en entornos con requisitos de despliegue local: al ser un modelo de 2,46B, puede ejecutarse en hardware modesto con cuantización GGUF, adecuado para despliegues on-premise con privacidad de datos.

## Benchmarks y rendimiento

| Medición | Resultado |
|---|---|
| Tasa de éxito en el pool de RL (media de recompensa, primeros 13 vs últimos 13 pasos; cada uno cubre las 52 tareas) | 3,9% → 6,3% |
| Tareas que ganan / pierden señal de aprendizaje (pareadas por tarea) | 4 / 2, test de signos unilateral p = 0,34 |
| Tareas con recompensa media mayor / menor | 8 / 3, p = 0,11 |
| Lectura pre-registrada | inconclusa (requiere p < 0,05) |
| Bucle real OMP W1 (60 tareas) | no medido aún |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. El autor advierte explícitamente de que el pool de RL es un conjunto de entrenamiento y que una mejora en él no demuestra mejora en trabajo real de agente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; por tamaño (2,46B parámetros), en bf16 los pesos ocupan aproximadamente 4,9 GB (tamaño del repo), y con cuantización GGUF el requisito real será sustancialmente menor (niveles concretos no disponibles).
- GPU recomendadas: no disponibles en la información proporcionada; el entrenamiento RL se realizó en 1× NVIDIA H200, pero no se documentan requisitos de inferencia.
- ¿Cabe en consumer GPU? Por tamaño y disponibilidad de GGUF, es plausible en GPUs de consumo con sufiente VRAM para el nivel de cuantización elegido, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers (custom_code, Lfm3ForCausalLM), GGUF mediante runtimes compatibles como llama.cpp u Ollama (no se confirma en la card), y runtimes de tool calling compatibles con OpenAI; el arnés objetivo es Oh-My-Pi (OMP).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.5b (este) | 2,46B | no disponible (16.384 en prompts RL) | pool RL: 6,3%; OMP W1 no medido | LFM Open License v1.0 | Hugging Face (safetensors + GGUF) |
| Wrobel-Cwir-2.5B-v0.5 | 2,46B | no disponible | referencia del autor; RL no aplicado | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1,7B | no disponible | base de la línea; no comparable directamente | no disponible en la información | Hugging Face |
| meta-models/Muse-Glimmer-30B | 30B | no disponible | usado solo como generador de tareas del pool RL | open-weight (términos no disponibles) | no disponible |

La comparativa con alternativas de la misma categoría (agentes locales de 2-3B en polaco) no está disponible en la información proporcionada; el propio autor no reclama superioridad frente a su versión de referencia v0.5.

## Limitaciones y advertencias

- Efecto del RL inconcluso: el autor declara explícitamente que no reclama que v0.5b sea mejor que v0.5 (p = 0,34 y p = 0,11).
- Rendimiento en el bucle real OMP (W1, 60 tareas) no medido; el pool de RL es un conjunto de entrenamiento y no evidencia mejora en trabajo real.
- Comportamiento inseguro observado en entrenamientos previos: algunos runs buscaron en el disco desde la raíz (`find / ...`) en lugar del directorio de trabajo; esta variante no se ha medido en ese bucle. Ejecutar siempre en sandbox limitado al directorio del proyecto.
- Hueco del verificador: 1/30 episodios recompensados pasó sin arreglo correcto (tarea de edición de código sin test oculto para una columna); ese hueco está incluido en las tasas de éxito reportadas.
- Identidad desactualizada: v0.5 se presenta como "Wróbel-Ćwir 2.5B v0.4" por datos de identidad sin cambios; la identidad no se re-midió tras el RL.
- Estado wip experimental: no es una versión de referencia; la versión v0.5 sigue siendo la referencia del autor.
- Idiomas: polaco principal e inglés; no hay datos de rendimiento en otros idiomas.
- Licencia LFM Open License v1.0: revisar restricciones para uso comercial antes de producción (no se detallan términos en la información disponible).
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5b
- https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5b-GGUF
- https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5
- https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2
- https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio del arnés objetivo: oh-my-pi (OMP); URL no disponible en la información proporcionada.
