# X-Zhang/StreamTalk

## Resumen

StreamTalk es un modelo de generación de gestos co-hablados (co-speech gesture generation) en tiempo real y en streaming, desarrollado por Xiangyue Zhang, Jianfang Li, Jiaxu Zhang, Kaixing Yang y Steven Hoi, y presentado en ECCV 2026. El modelo aborda el problema de generar movimiento corporal de acompañamiento al habla de forma continua y de largo horizonte, algo que los enfoques de difusión por ventanas deslizantes suelen resolver con artefactos de discontinuidad y latencia acumulada. La innovación central es el "key-pose anchoring", un mecanismo de anclaje de poses clave que permite generar gestos en bucle cerrado sin depender de una ventana completa de futuro.

Los checkpoints publicados en este repositorio son los oficiales con entrenamiento de classifier-free guidance (CFG), redistribuidos como state dictionaries FP32 de PyTorch para el módulo `DiffusionDITNetPartsFixedExpressions2PostNormInteraction2`. El generador contiene 71.167.501 parámetros en 407 tensores. El modelo se entrenó sobre BEAT2 en inglés y produce movimiento en formato SMPL-X. No es un modelo de lenguaje: es un generador de movimiento condicionado por audio, por lo que su evaluación se realiza con métricas de calidad de gesto (FGD, BC, DIV) y no con benchmarks de texto.

El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, con un tamaño de 0,6 GB. Su relevancia actual radica en que ofrece una implementación de referencia para generación de gestos en streaming con pesos abiertos bajo licencia MIT, algo poco habitual en este subcampo, donde predominan los modelos offline por ventana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiffusionDiT (Diffusion Transformer) para generación de movimiento, con acondicionamiento por audio y anclaje de poses clave; módulo `DiffusionDITNetPartsFixedExpressions2PostNormInteraction2` |
| Parametros totales | 71.167.501 (407 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generación en streaming, sin ventana de contexto fija documentada) |
| Tipos de cuantizacion | no disponible (checkpoints publicados en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (entrenado sobre BEAT2 English) |
| Licencia | MIT |
| Formato de pesos | state dictionaries de PyTorch (`.pt`, FP32, serializados con pickle) |

## Arquitectura y entrenamiento

StreamTalk se basa en un Diffusion Transformer que genera secuencias de pose SMPL-X condicionadas por representaciones de audio. La entrada de audio se procesa con WavLM Large, y el modelo incorpora un módulo `SimpleSpeechModel` empaquetado, junto con SMPL-X neutral y la base de datos de recuperación de BEAT2 como activos de runtime independientes del checkpoint del generador. El mecanismo de key-pose anchoring sustituye la generación por ventana completa por un esquema de bucle cerrado que ancla la generación en poses clave, lo que permite mantener coherencia temporal en horizontes largos sin recalcular toda la secuencia.

El entrenamiento se realizó sobre BEAT2 en inglés con classifier-free condition dropout, y los checkpoints publicados se seleccionaron mediante una implementación acelerada en H200 del procedimiento de generación de StreamTalk, evaluada con la métrica FGD AESK oficial de EMAGE/PantoMatrix. La selección combinada usa la puntuación `max(Speaker2 FGD / 0.383, All FGD / 0.293)`. Los checkpoints se entrenaron con infraestructura H200, BF16, CUDA Graphs y ejecución en cuatro GPU, pero esas elecciones no están codificadas en los ficheros: los pesos son FP32 y agnósticos al hardware. No se documenta en la información disponible el número de tokens de audio ni la composición detallada del dataset más allá de BEAT2 English.

## Capacidades

- Generación de gestos co-hablados en streaming: produce movimiento corporal sincronizado con audio de forma continua, sin requerir la ventana completa de audio por adelantado.
- Generación de largo horizonte: el anclaje de poses clave está diseñado para mantener coherencia en secuencias prolongadas, evitando la deriva típica de los esquemas por ventanas deslizantes.
- Salida en formato SMPL-X: el movimiento generado es compatible con el estándar SMPL-X, lo que facilita su integración en pipelines de animación y avatares.
- Acondicionamiento por audio con WavLM Large: extrae representaciones del habla para condicionar la generación.
- Soporte multi-hablante: los checkpoints publicados cubren Speaker2 y el conjunto de todos los hablantes de BEAT2.
- Inferencia en tiempo real: el método está planteado como generación en streaming, con evaluación acelerada en H200.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: no es un modelo de lenguaje.
- No dispone de visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Avatares conversacionales en tiempo real: el modelo genera gestos sincronizados con el habla mientras el audio se produce, lo que permite animar un avatar SMPL-X en una videollamada o un asistente virtual sin esperar a que termine la frase.
- Agentes virtuales en atención al cliente: integrado en un pipeline de TTS más generación de gestos, permite que un agente visual acompañe sus respuestas con movimiento corporal coherente durante conversaciones multi-turno.
- Producción de vídeo con avatares: para generar clips de un presentador virtual a partir de una pista de audio, con la ventaja de que el streaming evita generar la secuencia completa antes de renderizar.
- Investigación en generación de movimiento: sirve como referencia reproducible para comparar métodos de streaming frente a métodos offline por ventana, con pesos FP32 y métrica FGD documentada.
- Telepresencia y realidad virtual: animación de un avatar personal en tiempo real a partir de la voz del usuario, con latencia compatible con la conversación.
- Doctrina y formación con instructores virtuales: generación de gestos de acompañamiento para explicaciones largas, donde el largo horizonte y la coherencia temporal son críticos.
- Prototipado de interfaces humano-máquina: evaluación de la percepción de naturalidad de gestos generados en estudios de usuario, usando los checkpoints como línea base.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas FGD (Fréchet Gesture Distance) con la implementación AESK de EMAGE/PantoMatrix, medidas en modo acelerado y no como oráculo exacto del paper.

| Checkpoint | Epoca | CFG | FGD Speaker2 | FGD All |
|---|---:|---:|---:|---:|
| `streamtalk_speaker2_combined_e0946_cfg3.pt` | 946 | 3 | 0.378879 | 0.250287 |
| `streamtalk_speaker_all_e0940_cfg3.pt` | 940 | 3 | 0.424477 | 0.217672 |

El re-scoring independiente de los NPZ de inferencia publicados con el scorer oficial (batch de métrica 16) dio Speaker 2 `0.3788789702354345` y todos los hablantes `0.21764184426140076`, con diferencias de aproximadamente `7e-15` y `2.97e-5` respecto a los valores de selección. No se han publicado resultados de BC ni DIV para estos checkpoints reentrenados, ni comparaciones con MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 71,2 M de parámetros en FP32, el generador ocupa aproximadamente 285 MB, pero el pipeline completo requiere además WavLM Large, `SimpleSpeechModel`, SMPL-X neutral y la base de datos de recuperación de BEAT2, que dominan el consumo.
- GPU recomendadas: la evaluación se realizó en H200; no se documentan requisitos mínimos.
- GPU de consumo: el generador por sí solo cabría en cualquier GPU consumer moderna, pero el pipeline completo (WavLM Large incluido) no está validado en ese entorno en la información disponible.
- Opciones de despliegue: inferencia con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un generador de movimiento.
- Latencia y throughput: no disponibles; el método está diseñado para streaming en tiempo real, pero no se publican cifras de latencia por fotograma.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StreamTalk | 71,2 M (generador) | Difusión DiT en streaming con key-pose anchoring | Largo horizonte en bucle cerrado | MIT | Pesos abiertos en HF |
| EMAGE | no disponible | Generación de gestos con espacio expresivo | Por secuencia | no disponible | Código y pesos según release |
| PantoMatrix | no disponible | Framework de evaluación y generación de gestos | Por secuencia | no disponible | Código disponible |
| Modelos de difusión por ventana deslizante | variable | Difusión offline por ventanas | Ventana fija | variable | variable |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los valores FGD de StreamTalk no se acompañan de resultados de los modelos comparados en este repositorio.

## Limitaciones y advertencias

- Entrenado únicamente sobre BEAT2 English: el soporte multilingüe y la generalización a otros idiomas no están documentados.
- Los valores FGD reportados son mediciones aceleradas, no oráculo exacto del paper; existe una tolerancia de reporte de 1e-3 y los valores finales con CFG=3 no se han aceptado contra un oráculo directo B=1/M=1/ventana completa.
- BC y DIV no se han reevaluado para estos checkpoints reentrenados, por lo que la evaluación de calidad es parcial.
- Los checkpoints usan pickle internamente: solo deben cargarse ficheros descargados del release oficial y verificados con los SHA256 publicados.
- El pipeline completo depende de activos externos (WavLM Large, `SimpleSpeechModel`, SMPL-X neutral, base de datos BEAT2) que no están incluidos en el repositorio.
- Riesgo de sesgo hacia los hablantes y estilos de gesto presentes en BEAT2; no se documentan análisis de sesgo.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; cualquier expectativa en ese sentido es un error de uso.
- Licencia MIT permite uso comercial, pero la licencia de los activos de runtime (WavLM, SMPL-X, BEAT2) debe verificarse por separado.
- El repositorio tiene 0 descargas y 2 likes: no hay evidencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/X-Zhang/StreamTalk
- Paper en arXiv: https://arxiv.org/abs/2608.01643
- Página del proyecto: https://xiangyuezhang.com/StreamTalk/
- Código: https://github.com/Xiangyue-Zhang/StreamTalk
- Datos de inferencia generados: https://huggingface.co/datasets/X-Zhang/StreamTalk-Inference-Data
- Dataset BEAT2: https://huggingface.co/datasets/H-Liu1997/BEAT2
