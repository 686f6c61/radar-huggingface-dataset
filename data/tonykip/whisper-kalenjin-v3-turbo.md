# Tonykip/whisper-kalenjin-v3-turbo

## Resumen

Whisper Kalenjin v3 Turbo es un ajuste fino mediante LoRA del modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo`, desarrollado por Tony Kipkemboi (@Tonykip) para el idioma kalenjin, una lengua nilotica hablada por aproximadamente 6,3 millones de personas en Kenia. El modelo aborda un problema concreto: Whisper large-v3-turbo en modo zero-shot sobre audio kalenjin produce alucinaciones y bucles de repeticion, con un WER del 124% medido sobre 200 clips, lo que lo hace inutilizable en la practica para esta lengua de bajos recursos.

La solucion consiste en un adaptador LoRA (r=16, alpha=32) entrenado sobre los 41 fragmentos de audio de habla leida del split `train/scripted/` del dataset `Anv-ke/Kalenjin`, fusionado posteriormente en los pesos base. El resultado es un checkpoint completo de aproximadamente 1,6 GB y 808,9 millones de parametros, con licencia MIT, que reduce el WER al 65,56% en un conjunto de evaluacion de 198 clips de habla no leida, manteniendo el token de idioma anclado al suahili (`sw`) durante entrenamiento e inferencia.

El modelo es relevante porque demuestra que un adaptador LoRA de coste reducido (entrenado en una unica A100-40GB) puede convertir un modelo multilingue generico en un ASR funcional para una lengua africana de bajos recursos, con una brecha de dialectos minima entre kipsigis y nandi. No obstante, sus propios autores lo describen como un artefacto de investigacion, no como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con adaptador LoRA fusionado |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Campo receptivo de 30 segundos en el encoder de audio; audio largo mediante inferencia por fragmentos (chunking) |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors en bf16/fp32) |
| Idiomas soportados | Kalenjin (`kln`); token de idioma anclado a suahili (`sw`) |
| Licencia | MIT |
| Formato de pesos | safetensors (modelo completo fusionado) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con encoder de audio de campo receptivo de 30 segundos y decoder autoregresivo. Sobre esta base se aplico un ajuste fino con LoRA de rango 16 y alpha 32, dirigido a las proyecciones `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1` y `fc2`. El adaptador se fusiono posteriormente en los pesos base, de modo que el checkpoint publicado es un modelo completo y no un adaptador PEFT separado.

El entrenamiento uso AdamW con tasa de aprendizaje 1e-4, calentamiento de 50 pasos, precision mixta bf16 y 2 epocas sobre los 41 fragmentos de audio de habla leida (aproximadamente 29 GB) del split `train/scripted/` del dataset `Anv-ke/Kalenjin`. Se ejecuto en una unica GPU A100-40GB en Modal. No se menciona uso de RLHF ni DPO. Una innovacion practica destacable es la receta de decodificacion recomendada: fragmentacion con `chunk_length_s=30` y `stride_length_s=(5,5)`, busqueda por haces con `num_beams=5`, umbral de ratio de compresion 1.35, `no_repeat_ngram_size=3`, penalizacion de repeticion 1.15 y fallback de temperatura, que combate el modo de fallo clasico de Whisper de cola repetitiva. Segun el autor, el beam=5 por si solo reduce el WER en unos 17 puntos frente a decodificacion greedy.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) de audio en kalenjin, con marcas de tiempo opcionales (`return_timestamps=True`).
- Transcripcion de audio largo mediante inferencia por fragmentos con solapamiento.
- Manejo de dos variedades dialectales principales: kipsigis y nandi.
- Mitigacion de alucinaciones y bucles de repeticion mediante argumentos de decodificacion especificos.
- No soporta tool calling ni function calling (es un modelo puramente ASR).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada: el modelo esta especializado en kalenjin; conserva cierta capacidad residual en ingles, pero con regresion de aproximadamente 5 puntos de WER respecto a la base.
- No dispone de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion por lotes de grabaciones de habla leida en kalenjin: el modelo esta entrenado especificamente sobre habla scripted, por lo que es adecuado para digitalizar dictados, lecturas de textos y material educativo grabado, usando beam=5 y fragmentacion para maximizar calidad.
- Documentacion de lenguas de bajos recursos: investigadores y linguistas pueden transcribir corpus orales kipsigis y nandi para construir datasets anotados, aprovechando que la brecha entre ambos dialectos es de solo -0,57 puntos de WER.
- Subtitulado de contenido audiovisual en kalenjin: con `return_timestamps=True` y fragmentacion de 30 segundos, se pueden generar subtitulos alineados temporalmente para videos, aunque la calidad en audio conversacional sera inferior a la de dictado.
- Archivado y preservacion cultural: transcripcion de grabaciones de tradicion oral, historias y testimonios en kipsigis y nandi para su indexacion y busqueda textual, aceptando la necesidad de revision humana dado el WER del 65,56%.
- Evaluacion comparativa de ASR para lenguas africanas: sirve como linea base reproducible (con metricas WER y CER publicadas) para investigar tecnicas de adaptacion LoRA en lenguas de bajos recursos.
- Prototipado de asistentes de voz para comunidades kalenjin-parlantes: integrable mediante `transformers.pipeline` para experimentar con interfaces de dictado, siempre con validacion humana y sin uso en tareas criticas de seguridad.
- Investigacion sobre decodificacion: el modelo documenta el impacto cuantificado de beam search frente a greedy (17 puntos de WER), lo que lo hace util para estudiar estrategias de decodificacion en ASR de bajos recursos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de desarrollo `dev_test` de 198 clips de habla no leida, con la receta recomendada (fragmentacion, beam=5, fallback de temperatura y protecciones contra alucinacion). Normalizacion: minusculas, eliminacion de `[cs]`/`[pause]` y colapso de puntuacion.

| Metrica | Valor |
|---|---|
| WER global normalizado | 65,56% |
| CER global normalizado | 21,10% |
| Cobertura media | 0,913 |

Comparativa de estrategias de decodificacion sobre los mismos clips:

| Estrategia | WER | CER |
|---|---|---|
| Receta recomendada (beam=5 + protecciones) | 65,56% | 21,10% |
| Greedy (mejor token por paso) | 82,79% | 33,88% |

Desglose por dialecto con la receta recomendada:

| Dialecto | n | WER | CER |
|---|---|---|---|
| Kipsigis | 156 | 65,51% | 21,40% |
| Nandi | 42 | 66,08% | 20,21% |

Referencias adicionales aportadas por el autor: Whisper large-v3-turbo zero-shot sobre kalenjin alcanza un WER del 124% (medido sobre 200 clips de habla leida), y este ajuste fino es aproximadamente 5 puntos de WER peor que Whisper base en LibriSpeech en ingles, casi todo por deriva de puntuacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa aproximadamente 1,6 GB en safetensors; en bf16 requiere del orden de 1,6-2 GB de VRAM solo para pesos, mas memoria para activaciones y decodificacion por haces (beam=5 multiplica el coste respecto a greedy). No se publican cifras exactas de VRAM.
- GPU recomendadas: el entrenamiento se realizo en 1x A100-40GB; para inferencia basta con GPUs mucho menores, aunque no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: por tamano de pesos (menos de 1.000 millones de parametros) es previsible que quepa en GPUs de consumo con 6-8 GB o mas, aunque no se confirma en la model card.
- Opciones de despliegue: `transformers.pipeline` con tarea `automatic-speech-recognition` (receta oficial); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no se publican cifras. El autor advierte que beam=5 es aproximadamente 5 veces mas lento por fragmento que greedy, lo que es relevante para aplicaciones sensibles a latencia como el dictado en vivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Kalenjin v3 Turbo (este) | 808,9 M | 30 s por fragmento | LoRA fusionado sobre Whisper turbo, especializado en kalenjin | MIT | Hugging Face |
| openai/whisper-large-v3-turbo (base) | 808,9 M | 30 s por fragmento | ASR multilingue generico | MIT | Hugging Face |
| Whisper large-v3 (no turbo) | 1.550 M aproximadamente | 30 s por fragmento | ASR multilingue generico de mayor tamano | MIT | Hugging Face |

Frente a la base, este modelo reduce el WER en kalenjin del 124% (zero-shot) al 65,56% con la receta recomendada, a costa de una regresion de aproximadamente 5 puntos de WER en ingles. No se dispone de datos de benchmarks de otros modelos ASR especificos para kalenjin en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance de estilo de habla: entrenado sobre habla leida (scripted); el habla espontanea no leida transcribe notablemente peor (aproximadamente 66% de WER normalizado y 21% de CER en el conjunto de evaluacion).
- Alcance de subetnias: "kalenjin" agrupa unas 9 subetnias; el dataset solo etiqueta KIPSIGIS y NANDI. Es probable que hablantes de Pokot, Sabaot, Terik y Sengwer esten ausentes del entrenamiento y obtengan una precision notablemente peor que la reportada.
- Audio largo: el encoder de Whisper tiene un campo receptivo de 30 segundos; sin fragmentacion solo se transcribira el primer fragmento de 30 segundos.
- Compromiso latencia-calidad: beam=5 mejora el WER en unos 17 puntos pero es aproximadamente 5 veces mas lento que greedy; para dictado en vivo puede ser necesario usar greedy.
- Regresion en ingles: aproximadamente 5 puntos de WER peor que Whisper base, principalmente por puntuacion; para audio en ingles conviene usar Whisper base.
- Riesgo de alucinacion: aunque la receta recomendada mitiga el modo de fallo de repeticion, el modelo sigue siendo un ASR generativo y puede producir texto no presente en el audio, especialmente en dominios alejados del entrenamiento.
- Sesgos: no se documentan sesgos especificos mas alla de la cobertura dialectal y de subetnias descrita.
- Licencia MIT: permite uso comercial, pero el autor declara explicitamente que es un artefacto de investigacion sin SLA ni garantia; no debe desplegarse en tareas de voz criticas para la seguridad (medico, legal, emergencias) sin evaluacion adicional en el dominio concreto.
- Contexto e idioma: el token de idioma se ancla a suahili, lo que puede afectar a la estabilidad en variedades no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonykip/whisper-kalenjin-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/Anv-ke/Kalenjin
- Perfil del autor: https://huggingface.co/Tonykip
- Referencia arXiv citada en los tags: arxiv:2604.08448 (no verificada en la informacion disponible)
