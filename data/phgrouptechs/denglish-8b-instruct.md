# phgrouptechs/Denglish-8B-Instruct

## Resumen

Denglish-8B-Instruct es un adaptador LoRA de PEFT publicado por phgrouptechs, entrenado sobre el modelo base unsloth/llama-3-8b-Instruct para tareas de tutoría lingüística: explicaciones en vietnamita de ejercicios de aprendizaje de inglés y alemán. No es un checkpoint autónomo de 8B, sino un adaptador que requiere cargar el modelo base y aplicar la LoRA mediante PEFT.

El adaptador se entrenó con 4-bit NF4 QLoRA, rango LoRA 16, alpha 32, dropout 0,05, sobre todas las capas lineales, 2 épocas y longitud máxima de secuencia 2048. El conjunto de entrenamiento registrado es de 384 ejemplos y el de evaluación de 43, cifras que el propio autor advierte que no constituyen un benchmark de calidad.

Su relevancia es limitada pero específica: cubre un nicho poco atendido (corrección y explicación de inglés y alemán en vietnamita) y se distribuye con licencia Llama 3, lo que condiciona su uso comercial. El repositorio ocupa 30,2 GB e incluye también un artefacto GGUF separado, según indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3 (transformer decoder-only) como base; artefacto PEFT LoRA |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no se especifica en número de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (la del modelo base no se indica en la información) |
| Tipos de cuantizacion | 4-bit NF4 QLoRA durante el entrenamiento; se menciona un artefacto GGUF separado sin detallar cuantizaciones |
| Idiomas soportados | vietnamita (vi), inglés (en), alemán (de) |
| Licencia | llama3 (Meta Llama 3 license) |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (artefacto separado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3 8B Instruct. El entrenamiento registrado para esta subida emplea QLoRA en 4 bits con cuantización NF4, rango LoRA 16, alpha 32, dropout 0,05, aplicado a todas las capas lineales, durante 2 épocas y con longitud máxima de secuencia de 2048 tokens. El autor advierte que adaptadores anteriores pueden haber usado configuraciones distintas y recomienda inspeccionar `adapter_config.json` y `training_manifest.json` antes de atribuir estos hiperparámetros a una subida concreta.

Los conjuntos registrados son 384 ejemplos de entrenamiento y 43 de evaluación. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales más allá del propio esquema QLoRA.

## Capacidades

- Generación de texto conversacional orientada a tutoría lingüística.
- Corrección de frases en inglés y alemán con explicación en vietnamita.
- Explicaciones gramaticales y de vocabulario en vietnamita.
- Soporte de conversaciones multi-turno mediante la plantilla de chat del tokenizador del modelo base.
- Soporte multilingüe limitado a vi, en y de.
- No soporta visión, OCR, reconocimiento de voz, síntesis de voz ni evaluación de pronunciación: el autor indica explícitamente que esas funciones requieren componentes separados.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Corrección de redacción en inglés para estudiantes vietnamitas: el adaptador recibe una frase con errores y devuelve la corrección con explicación en vietnamita, usando la plantilla de chat del modelo base.
- Práctica de alemán con explicaciones en vietnamita: útil en academias o apps de idiomas que necesitan justificar reglas gramaticales en la lengua materna del alumno.
- Asistente de refuerzo en plataformas de e-learning: integrado como endpoint de generación de texto para responder dudas gramaticales concretas dentro de un flujo de ejercicios.
- Generación de feedback formativo en tareas de escritura: el modelo produce comentarios preliminares que un docente revisa antes de entregar al alumno, dado que el autor advierte que las correcciones y puntuaciones generadas requieren revisión.
- Prototipado de tutores conversacionales multi-turno: con contexto de 2048 tokens puede mantener sesiones cortas de preguntas y respuestas sobre un mismo ejercicio.
- Evaluación interna de pipelines de LoRA en producción: sirve como ejemplo reproducible de adaptador QLoRA con manifiesto de entrenamiento y splits documentados para validar infraestructura de despliegue PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los tamaños de los splits (384 de entrenamiento, 43 de evaluación) no constituyen un benchmark de calidad.

## Requisitos de hardware

- El adaptador LoRA no puede ejecutarse de forma aislada: requiere cargar el modelo base unsloth/llama-3-8b-Instruct (8B parámetros).
- VRAM estimada para el modelo base en inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 8B, la carga en FP16 rondaría los 16 GB y en cuantizaciones de 4 bits los 5-6 GB, pero estas cifras no proceden de la documentación del modelo.
- GPU recomendadas: no disponible. La información no especifica GPU concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible en la documentación; depende del modelo base y de la cuantización elegida.
- Opciones de despliegue: carga mediante transformers y PEFT según el ejemplo de la model card; se menciona un artefacto GGUF separado, lo que permitiría despliegue con llama.cpp u Ollama, aunque no se detallan las cuantizaciones publicadas. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el adaptador se apoya en unsloth/llama-3-8b-Instruct (8B, licencia Llama 3), pero no se han encontrado en la información disponible adaptadores de tutoría lingüística vi/en/de con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un checkpoint autónomo: debe cargarse el modelo base y aplicar la LoRA con PEFT; el acceso al modelo base y la licencia Llama 3 aplican.
- El adaptador solo acepta texto: no ve, no oye, no habla ni mide pronunciación. OCR, ASR, TTS y evaluación de pronunciación requieren componentes separados.
- Las correcciones y puntuaciones generadas necesitan revisión humana, especialmente en escritura a mano, acentos y evaluaciones de alto impacto.
- Los splits de entrenamiento (384) y evaluación (43) son pequeños y no miden calidad; el riesgo de sobreajuste y de alucinación en correcciones gramaticales es relevante.
- La licencia Llama 3 impone restricciones para uso comercial que deben revisarse antes de desplegar en producción.
- El contexto de entrenamiento es de 2048 tokens, lo que limita sesiones largas de tutoría.
- Los hiperparámetros pueden variar entre subidas del adaptador; hay que inspeccionar `adapter_config.json` y `training_manifest.json`.
- El repositorio ocupa 30,2 GB, un tamaño elevado para un adaptador LoRA, probablemente por incluir artefactos adicionales como el GGUF; conviene revisar qué se descarga.
- No se documenta soporte de tool calling ni de razonamiento agéntico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phgrouptechs/Denglish-8B-Instruct
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-Instruct
- Licencia Meta Llama 3: https://llama.meta.com/llama3/license/
