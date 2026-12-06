# SubMaroon/Boulesis-v2.1-26B-A4B-HeadTune

## Resumen

Boulesis-v2.1-26B-A4B-HeadTune es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el usuario SubMaroon, construido a partir de Gemma 4 y orientado especificamente a roleplay y generacion creativa de ficcion. Se trata de un merge experimental que combina dos linajes: el fine-tune sin censura coder3101/gemma-4-26B-A4B-it-heretic y el modelo de razonamiento Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2. El resultado es un modelo afinado para conversaciones multi-turno largas, con capacidad de razonamiento explicito y un estilo de escritura marcadamente literario.

La innovacion principal de esta variante "HeadTune" reside en la sustitucion de la cabeza de lenguaje (`lm_head`) por una entrenada por el propio autor sobre su dataset, en lugar de reutilizar la de StyleTune-V2. El autor lo describe como una version "muy experimental" y la situa como una alternativa estilistica: frente a v2.1, que prioriza concision y coherencia, esta variante produce un registro mas descriptivo y recargado, con abundantes giros retoricos.

El modelo cuenta con 26.544.133.710 parametros totales (segun los pesos en safetensors), una arquitectura MoE con aproximadamente 4B de parametros activos por token, licencia Apache 2.0 y soporte declarado unicamente para ingles. Su relevancia actual es de nicho: cubre la demanda de modelos abiertos sin censura para narrativa interactiva y sesiones de rol complejas con varios personajes, un segmento donde los modelos alineados comercialmente suelen rechazar contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Gemma 4 |
| Parametros totales | 26.544.133.710 |
| Parametros activos | Aproximadamente 4B (segun la nomenclatura A4B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el autor menciona una version GGUF para KoboldCPP |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors; existe una version GGUF referenciada por el autor |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura Gemma 4 en configuracion MoE, con 26.500 millones de parametros totales y alrededor de 4.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Sobre esa base se aplica una tecnica de merge denominada por el autor "QK task arithmetic", que actua sobre las proyecciones de query y key de la atencion para combinar comportamientos de los dos modelos de origen, junto con una LoRA fusionada. La aportacion diferencial es una cabeza de lenguaje (`lm_head`) entrenada por el autor sobre su propio dataset, que sustituye a la de StyleTune-V2 y modula el estilo de generacion hacia un registro literario y descriptivo.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO. El modelo base Pantheon-Reasoning aporta capacidades de razonamiento con etiquetas think, mientras que el fine-tune heretic aporta el comportamiento sin censura. El autor advierte que se trata de un merge experimental probado con un conjunto reducido de tarjetas de personaje propias, por lo que la cobertura de evaluacion es limitada.

## Capacidades

- Generacion de texto narrativo y dialogos de personaje con estilo literario y descriptivo.
- Razonamiento explicito mediante etiquetas think, heredado de Pantheon-Reasoning.
- Roleplay multi-turno y multi-personaje, con enfasis declarado en la memoria de contexto y en el seguimiento de posiciones y destinatarios en escenas complejas.
- Escritura creativa de ficcion: descripcion de escenarios, accion y voz de personaje.
- Comportamiento sin censura (heretic), orientado a contenido que los modelos alineados suelen rechazar.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso fuera del modo de pensamiento.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta vision ni audio, pese a que algunos modelos Gemma 4 son multimodales.

## Casos de uso

- Sesiones de rol prolongadas con varios personajes: el autor situa la memoria de contexto y el seguimiento de quien habla a quien como la mejora principal de la rama v2.1, lo que encaja con partidas largas en SillyTavern donde la coherencia entre turnos es critica.
- Escritura asistida de ficcion literaria: la cabeza entrenada especificamente produce un registro descriptivo con abundantes giros, util para autores que buscan borradores con voz estilizada que luego revisaran manualmente.
- Generacion de dialogos para videojuegos narrativos: el modelo puede producir variantes de linea para arboles de dialogo, manteniendo la voz de cada personaje a lo largo de ramas extensas.
- Prototipado de personajes conversacionales: con ajustes de muestreo documentados (temperatura 1.0, top-k 64, top-p 0.95, penalizacion de repeticion 1.05-1.1), sirve para iterar rapidamente sobre personalidad y tono antes de fijar un personaje.
- Investigacion sobre merges de modelos: la combinacion de task arithmetic en QK, LoRA fusionada y cabeza reentrenada es un caso de estudio reproducible para quienes investigan tecnicas de composicion de pesos.
- Despliegue local en entornos de escritorio: al ser un MoE de 26B con unos 4B activos, la version GGUF puede ejecutarse en KoboldCPP sobre hardware de consumo, lo que lo hace viable para aficionados al rol sin infraestructura de servidor.
- Generacion de escenas de continuacion en proyectos de escritura colaborativa, donde el estilo recargado de esta variante aporta material de partida que el editor recorta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, 26.500 millones de parametros en FP16 requieren unos 53 GB (coincide con el tamano del repo); en cuantizacion de 8 bits, alrededor de 27 GB; en 4 bits, alrededor de 14-16 GB.
- GPU recomendadas: para FP16, A100 80 GB o H100; para 8 bits, A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo en cuantizaciones de 4 bits, y potencialmente en 8 bits con 24 GB usando offload parcial de capas.
- Opciones de despliegue: llama.cpp y KoboldCPP con la version GGUF (el autor documenta explicitamente la configuracion para KoboldCPP), ademas de SillyTavern como frontend. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles. Al ser MoE con unos 4B activos, el coste por token deberia aproximarse al de un modelo denso de 4B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Boulesis-v2.1-26B-A4B-HeadTune | 26,5B | ~4B | No disponible | Apache 2.0 | Roleplay literario sin censura |
| Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2 | 26,5B | ~4B | No disponible | No disponible | Razonamiento con etiquetas think |
| coder3101/gemma-4-26B-A4B-it-heretic | 26,5B | ~4B | No disponible | No disponible | Fine-tune sin censura de Gemma 4 |
| Boulesis v2.1 (sin HeadTune) | 26,5B | ~4B | No disponible | Apache 2.0 | Roleplay conciso y coherente |

Los tres primeros comparten la base Gemma 4 MoE de 26B, por lo que la comparacion relevante es de comportamiento y no de escala. Frente a Pantheon-Reasoning, esta variante anade el componente sin censura y el estilo literario; frente al fine-tune heretic, incorpora el razonamiento y el merge de QK. No se dispone de datos de rendimiento cuantitativos para establecer una comparacion objetiva.

## Limitaciones y advertencias

- Modelo marcadamente experimental: el autor lo declara como tal y reconoce que su evaluacion se limita a sus propias tarjetas de personaje.
- Estilo polarizante: el propio autor afirma que no le gusta el registro de esta variante, lo que sugiere que puede resultar excesivamente recargado para usos no literarios.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual; en tareas de recuperacion de datos o codigo no debe asumirse precision.
- Sin censura: el fine-tune heretic elimina las barreras de rechazo, lo que implica riesgo de generar contenido inapropiado y responsabilidad plena del operador en produccion.
- Idioma: solo se declara ingles; el rendimiento en castellano es incierto y no esta evaluado.
- Longitud de contexto no documentada: no puede planificarse su uso en escenarios que dependan de ventanas muy largas sin verificacion empirica.
- Sin soporte documentado de tool calling ni de agentes, lo que lo descarta para pipelines de automatizacion con herramientas.
- Aunque la licencia es Apache 2.0, los modelos de origen pueden tener condiciones adicionales; conviene revisar las licencias de Pantheon-Reasoning y del fine-tune heretic antes de un uso comercial.
- Adopcion muy baja (85 descargas, 7 likes en la fecha de consulta), lo que reduce la probabilidad de que los fallos esten documentados por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SubMaroon/Boulesis-v2.1-26B-A4B-HeadTune
- Modelo base de razonamiento: https://huggingface.co/Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2
- Modelo base sin censura: https://huggingface.co/coder3101/gemma-4-26B-A4B-it-heretic
- Perfil del autor: https://huggingface.co/SubMaroon
- Perfil de Naphula (creditos): https://huggingface.co/Naphula
- Perfil de redaihf (creditos): https://huggingface.co/redaihf
- Perfil de Vortex5 (creditos): https://huggingface.co/Vortex5
- Hilo de Reddit sobre ajustes de muestreo citado por el autor: https://www.reddit.com/r/SillyTavernAI/comments/1w9abpf/comment/p8b064y/
