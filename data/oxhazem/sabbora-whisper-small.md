# OxHazem/sabbora-whisper-small

## Resumen

Sabbora-whisper-small es un ajuste fino (fine-tune) del modelo de reconocimiento automatico del habla openai/whisper-small, publicado por el usuario OxHazem en Hugging Face. Su proposito declarado es la transcripcion de audio con cambio de codigo (code-switching) entre arabe egipcio e ingles, un escenario frecuente en habla coloquial de Egipto donde los hablantes alternan entre dialecto arabe local y terminos en ingles dentro de la misma frase. El modelo se distribuye con pesos en formato safetensors y un total de 241.734.912 parametros, coherente con el tamano del Whisper small original.

La relevancia de este modelo radica en su especializacion: frente al Whisper-small multilingue generico, este ajuste se orienta a un dominio linguistico concreto (arabe egipcio coloquial con inserciones en ingles) que los sistemas ASR generalistas suelen transcribir con errores por la mezcla de idiomas y por la diferencia entre arabe estandar y dialectal. Al derivar de Whisper-small, hereda una arquitectura encoder-decoder transformer compacta y una ventana de contexto de audio de 30 segundos, lo que lo hace ligero para despliegue.

No obstante, la informacion publica disponible es muy limitada: el repositorio no incluye model card detallada, no declara licencia y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face. Tampoco se han publicado resultados de benchmarks ni detalles sobre el dataset de ajuste. Esta ficha refleja exclusivamente los datos verificables del repositorio y las caracteristicas conocidas de la arquitectura base Whisper-small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino de openai/whisper-small |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (heredado de Whisper-small); contexto de texto no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (los pesos se ofrecen en safetensors; la cuantizacion a GGUF/INT8 requeriria conversion externa) |
| Idiomas soportados | arabe (egipcio) e ingles; cambio de codigo arabe-ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.0 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint openai/whisper-small, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El encoder procesa espectrogramas de audio en ventanas de 30 segundos y el decoder genera la transcripcion de forma autorregresiva. Con 241.734.912 parametros, corresponde a la variante "small" de la familia Whisper, que en su version original maneja multiples idiomas y tareas (transcripcion y traduccion) mediante tokens de tarea e idioma.

No se dispone de informacion publica sobre el proceso de entrenamiento de este ajuste: no se detalla el numero de horas de audio, la composicion del dataset de code-switching arabe egipcio-ingles, ni si se aplicaron tecnicas de aumentacion, regularizacion o ajuste con datos sinteticos. Tampoco se documentan hiperparametros, regimen de entrenamiento ni evaluaciones intermedias. La unica innovacion tecnica atribuible es la especializacion en un fenomeno linguistico concreto (code-switching dialectal), que en la arquitectura base no esta explicitamente optimizado.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio en arabe egipcio coloquial.
- Transcripcion con cambio de codigo (code-switching) entre arabe egipcio e ingles en una misma emision.
- Generacion de transcripciones de audio en ventanas de hasta 30 segundos, con posibilidad de segmentacion para audio mas largo.
- Soporte de los dos idiomas declarados en las etiquetas del repositorio: ar y en.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de ese tipo).
- No se documenta modo "thinking", vision ni audio mas alla de la propia entrada de audio para ASR.
- Capacidad multilingue limitada a los idiomas declarados; no se garantiza comportamiento en otros idiomas.

## Casos de uso

- Transcripcion de reuniones y llamadas en entornos egipcios: el modelo puede convertir audio de conversaciones donde los participantes alternan arabe egipcio e ingles (habitual en equipos tecnicos y de negocio) en texto, aprovechando su ajuste especifico al code-switching.
- Subtitulado de contenido audiovisual egipcio: series, podcasts o videos de YouTube donde los hablantes mezclan dialecto arabe con terminos ingleses, un escenario donde los ASR genericos fallan con frecuencia.
- Atencion al cliente y centros de llamadas: transcripcion de grabaciones de soporte telefonico en Egipto para analitica, control de calidad y busqueda, con la ventaja de manejar el habla coloquial real de los clientes.
- Documentacion de reuniones tecnicas: en equipos de desarrollo en Egipto es comun usar terminos tecnicos en ingles dentro de frases en arabe; el modelo esta orientado a ese registro hibrido.
- Investigacion linguistica y sociolinguistica: generacion de transcripciones anotadas para estudiar patrones de code-switching arabe-ingles en corpus de habla egipcia.
- Prototipado de asistentes de voz locales: al ser un modelo pequeno (241 M de parametros), puede desplegarse en infraestructura modesta para experimentar con pipelines de voz a texto en dialecto egipcio antes de escalar a modelos mayores.
- Accesibilidad: transcripcion de audio a texto para personas con discapacidad auditiva en contenido en arabe egipcio con inserciones en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de WER (word error rate), evaluaciones comparativas ni resultados en conjuntos de test de code-switching arabe-ingles.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los pesos (241 M de parametros), mas memoria para activaciones y buffers de audio; en la practica, menos de 2 GB.
- VRAM estimada en FP16/BF16: alrededor de 0,5 GB para los pesos, con overhead adicional; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para audio de duracion moderada. Para lotes grandes, una A100 o H100 no es necesaria pero acelera el throughput.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2-4 GB de VRAM; tambien en CPU y en dispositivos edge.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), faster-whisper (si se convierte a CTranslate2), whisper.cpp (previa conversion a GGML/GGUF), vLLM no aplica de forma estandar para Whisper, y servidores de inferencia basados en transformers.
- Latencia y throughput estimados: no disponibles; al ser un modelo small, la latencia por ventana de 30 segundos es baja en GPU (del orden de decimas de segundo a pocos segundos), pero no se han publicado mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OxHazem/sabbora-whisper-small | 241,7 M | 30 s por ventana | ar (egipcio), en | no disponible | gated en Hugging Face |
| openai/whisper-small | 244 M | 30 s por ventana | multilingue (99 idiomas) | MIT (version original) | publico |
| openai/whisper-base | 74 M | 30 s por ventana | multilingue | MIT (version original) | publico |
| openai/whisper-medium | 769 M | 30 s por ventana | multilingue | MIT (version original) | publico |

La comparativa se limita a la familia Whisper porque no se dispone de informacion sobre otros ajustes especificos de code-switching arabe-ingles comparables en el repositorio. El modelo de Sabbora se distingue por su especializacion dialectal, pero carece de la documentacion y licencia clara de los checkpoints originales de OpenAI.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican terminos de uso comercial, lo que supone un riesgo juridico para produccion; es necesario contactar con el autor o asumir que no hay permiso explicito.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para despliegues automatizados y reproducibilidad.
- Falta de documentacion: no hay model card detallada, ni descripcion del dataset, ni hiperparametros, lo que impide evaluar la calidad y los sesgos del ajuste.
- Riesgo de alucinacion en ASR: como todo modelo Whisper, puede generar texto plausible que no corresponde al audio, especialmente en segmentos con ruido, silencios o habla solapada.
- Limitacion de contexto de audio: ventanas de 30 segundos; audio mas largo requiere segmentacion, con riesgo de cortes en frases y perdida de contexto entre segmentos.
- Cobertura linguistica limitada: solo se declaran arabe e ingles; no se garantiza el rendimiento en otros dialectos arabes ni en arabe estandar formal.
- Sesgos potenciales: al estar ajustado a un dominio concreto (habla egipcia coloquial), puede tener sesgos hacia ese registro y peor rendimiento con otros acentos o registros.
- Sin benchmarks publicados: no es posible comparar su calidad de forma objetiva con otros modelos; se recomienda evaluacion propia antes de usarlo en produccion.
- Tamano pequeno: al derivar de Whisper-small, su precision en condiciones acusticas dificiles sera inferior a la de modelos mayores (medium, large).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OxHazem/sabbora-whisper-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en GitHub: https://github.com/openai/whisper
- faster-whisper (implementacion optimizada): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp (implementacion en C/C++): https://github.com/ggerganov/whisper.cpp
