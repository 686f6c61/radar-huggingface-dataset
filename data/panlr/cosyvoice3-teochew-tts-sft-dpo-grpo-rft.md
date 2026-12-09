# panlr/CosyVoice3-Teochew-TTS-SFT-DPO-GRPO-RFT

## Resumen

CosyVoice3-Teochew-TTS-SFT-DPO-GRPO-RFT es un modelo de sintesis de voz (text-to-speech) especializado en teochew (dialecto min nan meridional hablado en la region de Chaoshan, China, y por comunidades de la diaspora). Lo desarrolla el usuario panlr a partir del modelo base FunAudioLLM/Fun-CosyVoice3-0.5B-2512, un transformer de aproximadamente 0,5 mil millones de parametros publicado por FunAudioLLM (equipo de Alibaba). El modelo resuelve el problema de la sintesis de voz en una lengua de bajos recursos para la que los TTS generalistas no ofrecen cobertura fiable.

La relevancia del modelo reside en su pipeline de ajuste en tres etapas encadenadas: SFT (supervised fine-tuning), DPO (direct preference optimization) y GRPO/RFT (reinforcement fine-tuning con group relative policy optimization). Este esquema busca alinear la salida acustica con preferencias humanas y mejorar la inteligencia de la prosodia y la naturalidad mas alla del simple ajuste supervisado, algo poco habitual en TTS de dialectos minoritarios.

El repositorio ocupa 7,5 GB e incluye pesos en safetensors y exportaciones ONNX, lo que facilita el despliegue en entornos sin GPU dedicada. Tiene acceso restringido (gated) y licencia CC-BY-4.0, y esta etiquetado como modelo en chino (zh), aunque su dominio real es el dialecto teochew.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (CosyVoice3, basado en Fun-CosyVoice3-0.5B-2512) |
| Parametros totales | aproximadamente 0,5 mil millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (incluye exportaciones ONNX; no se detallan variantes de cuantizacion) |
| Idiomas soportados | zh (etiqueta); dominio efectivo: teochew |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de CosyVoice3 (familia Fun-CosyVoice3), un sistema TTS neural de aproximadamente 0,5 B de parametros que combina un modelo de lenguaje acustico con un decoder vocoder para generar waveform a partir de texto. No se dispone de detalles publicos sobre la composicion exacta de capas, atencion o mecanismo de tokenizacion acustica en la informacion proporcionada.

El entrenamiento se realizo en tres fases sobre el modelo base: primero un ajuste supervisado (SFT) con datos de teochew; despues DPO para alinear las muestras generadas con preferencias; y finalmente GRPO/RFT (reinforcement fine-tuning) para refinar la politica de generacion. Este encadenamiento SFT a DPO a GRPO es la innovacion tecnica destacable del modelo. No se especifican el numero de tokens de audio, la composicion del dataset ni el volumen de pares de preferencia empleados.

## Capacidades

- Sintesis de voz (text-to-speech) en teochew a partir de texto de entrada.
- Generacion de audio con prosodia ajustada mediante preferencias humanas (DPO) y refuerzo (GRPO/RFT).
- Exportacion ONNX para inferencia en CPU o entornos sin CUDA.
- Pesos en safetensors para carga con la libreria cosyvoice.
- Capacidad multilingue limitada: la etiqueta oficial es zh y el dominio entrenado es teochew.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento explicito.

## Casos de uso

- Locucion de contenidos en teochew para medios de la diaspora: el modelo genera voz sintetica a partir de guiones de texto, cubriendo un idioma sin cobertura en TTS comerciales.
- Audiolibros y narracion de documentos en teochew: se puede procesar texto largo por fragmentos y concatenar el audio resultante.
- Accesibilidad para hablantes de teochew con discapacidad visual: lectura de pantalla con voz en su lengua materna.
- Preservacion linguistica: generacion de corpus de audio sintetico para documentacion y ensenanza del dialecto.
- Asistentes de voz locales: integracion en dispositivos con ONNX para respuestas habladas en teochew sin depender de la nube.
- Doblaje y localizacion de contenido educativo: sintesis de lecciones o tutoriales para comunidades teochew-hablantes.
- Prototipado de interfaces conversacionales: el tamano de 0,5 B y la exportacion ONNX permiten iterar rapidamente en entornos de desarrollo modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 0,5 B de parametros en fp16 el peso ronda 1 GB, por lo que la inferencia cabe en GPUs consumer de 4-8 GB, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible; por tamano, una RTX 3060/4060 o superior seria suficiente, y A100/H100 no son necesarias.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo base; sin confirmacion oficial.
- Opciones de despliegue: libreria cosyvoice, runtime ONNX; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (son motores orientados a LLM de texto, no a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| CosyVoice3-Teochew-TTS-SFT-DPO-GRPO-RFT | aproximadamente 0,5 B | no disponible | zh / teochew | cc-by-4.0 | gated |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 (base) | aproximadamente 0,5 B | no disponible | zh y multilingue (segun modelo base) | no disponible | no disponible |
| Otros TTS de dialectos min nan | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.
- Cobertura limitada al teochew y al chino; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion acustica: pronunciacion incorrecta de tonos o fonemas propios del dialecto, especialmente en textos con caracteres poco frecuentes.
- Sesgos potenciales derivados del dataset de entrenamiento (voces, genero, registro), no documentados.
- Sin benchmarks publicados: la calidad real frente al modelo base no esta cuantificada.
- Uso comercial permitido por CC-BY-4.0 con atribucion, pero conviene verificar las condiciones del modelo base Fun-CosyVoice3, que pueden imponer restricciones adicionales.
- El pipeline SFT/DPO/GRPO no esta documentado en detalle; la reproducibilidad es limitada.
- No apto para clonacion de voz sin consentimiento explicito de la persona cuya voz se imita.

## Enlaces

- Hugging Face: https://huggingface.co/panlr/CosyVoice3-Teochew-TTS-SFT-DPO-GRPO-RFT
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Repositorio CosyVoice (FunAudioLLM): https://github.com/FunAudioLLM/CosyVoice
