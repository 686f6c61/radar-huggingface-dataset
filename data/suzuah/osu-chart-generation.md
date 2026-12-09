# suzuah/osu-chart-generation

## Resumen

osu-chart-generation es un conjunto de pesos entrenados para la generacion automatica de mapas (charts) del juego de ritmo osu! a partir de audio musical. Lo desarrolla un equipo academico formado por Sojeong An, Nathan Pruyne, Chris Donahue y Dasaem Jeong, vinculado al MALerLab, y acompana al articulo "Transfer Learning for Rhythm Game Chart Generation from Music Transcription and Across Games" (arXiv:2610.14955). El repositorio agrupa multiples ejecuciones del mismo marco experimental, no un unico modelo.

El objetivo del trabajo es la transcripcion musica a mapa jugable: dado un fichero de audio, el sistema predice la secuencia de notas (objetos) de osu! en sus modos standard, taiko y mania, condicionada por el star rating (dificultad). La contribucion principal del articulo es estudiar el transfer learning desde modelos de transcripcion musical y entre distintos juegos de ritmo, comparando encoders entrenados desde cero con encoders preentrenados congelados (YourMT3+, MuScriptor, MERT).

El repositorio ocupa 4,2 GB e incluye checkpoints en formato safetensors, ficheros de configuracion y estadisticas de normalizacion mel. No se trata de un modelo de lenguaje: es un sistema de generacion simbolica de secuencias condicionado por audio, por lo que sus especificaciones (parametros, contexto, idiomas) difieren de las de un LLM convencional y buena parte de los datos habituales no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: C-LSTM (desde cero) y Transformer (desde cero), ademas de cabezas sobre encoders congelados YourMT3+, MuScriptor y MERT |
| Parametros totales | Variable por run; el run `standard_clstm_wide` tiene 11,4 M. Resto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | No aplica; la entrada es audio musical, no texto |
| Licencia | MIT |
| Formato de pesos | safetensors (`best.safetensors`) mas `config.yaml` y `mel_stats.npz` |

## Arquitectura y entrenamiento

El repositorio contiene trece carpetas, cada una correspondiente a una ejecucion del articulo. Se dividen en tres familias. La primera entrena el encoder desde cero, con una C-LSTM o un Transformer, para los modos standard y taiko. La segunda congela encoders de transcripcion musical preentrenados (YourMT3+, MuScriptor) o de representacion musical (MERT) y entrena solo la cabeza generadora. La tercera aborda el modo mania y experimentos de transferencia entre juegos, incluyendo un entrenamiento conjunto de mania, standard y taiko (`joint`) y una variante que incorpora Clone Hero (`mania_clonehero`).

La innovacion central es el uso de transfer learning desde transcripcion musical: los encoders congelados aportan representaciones musicales aprendidas en tareas afines (deteccion de notas, instrumentos, estructura) y la cabeza aprende a mapearlas a objetos de osu! condicionados por star rating. El articulo tambien explora el escalado de pasos de entrenamiento (`mania_800k`, 800 000 pasos) y el ancho del modelo (`standard_clstm_wide`, 11,4 M de parametros). Los pesos de los encoders congelados no se incluyen en el repositorio y deben descargarse de sus publicaciones originales. No se detalla en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de mapas de osu! en modo standard a partir de audio.
- Generacion de mapas de osu! en modo taiko a partir de audio.
- Generacion de mapas de osu! en modo mania a partir de audio.
- Condicionamiento por star rating: el mapa generado se ajusta a una dificultad objetivo.
- Transferencia entre juegos de ritmo (osu! mania y Clone Hero).
- Aprovechamiento de representaciones de transcripcion musical mediante encoders congelados (YourMT3+, MuScriptor, MERT).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingues ni de vision, audio-texto o thinking mode.

## Casos de uso

- Generacion asistida de mapas para mappers de osu!: un creador puede partir de un borrador automatico en modo standard y refinarlo manualmente, reduciendo el tiempo de mapeo inicial de una cancion.
- Prototipado rapido de dificultades: dado un audio, generar variantes condicionadas por distintos star ratings para evaluar curvas de dificultad antes de mapear a mano.
- Investigacion en generacion musical condicionada: el conjunto de runs permite reproducir los experimentos del articulo y comparar encoders desde cero frente a preentrenados congelados.
- Estudio de transferencia entre juegos: usar `mania_clonehero` y `joint` para analizar como se transfiere el conocimiento de un juego de ritmo a otro.
- Creacion de contenido para comunidades de ritmo: generar mapas de taiko o mania para tracks sin chart oficial, con revision humana posterior.
- Docencia y experimentacion en modelos secuencia-a-secuencia sobre audio: los checkpoints y configuraciones sirven como base para cursos o trabajos fin de master sobre transcripcion y generacion simbolica.
- Benchmarking de encoders musicales: evaluar el valor de YourMT3+, MuScriptor y MERT como extractores de caracteristicas para una tarea generativa concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas 2 y 3 del articulo (arXiv:2610.14955) para los resultados comparativos, pero no incluye las cifras.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al tratarse de modelos pequenos (11,4 M en la variante ancha de C-LSTM) y encoders congelados, la huella es moderada, pero no se especifica.
- GPU recomendadas: no disponibles; por el tamano, una GPU consumer moderna seria suficiente en principio, aunque no hay datos oficiales.
- Cabe en GPU consumer: probablemente si para las variantes C-LSTM y Transformer pequenas, pero no confirmado en la informacion disponible.
- Opciones de despliegue: inferencia via el codigo del repositorio (`python -m osu_chart_gen.infer`), con descarga de checkpoints mediante `hf download`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de generacion de mapas de osu! ni de otros juegos de ritmo con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto ni responde a prompts conversacionales; cualquier uso fuera de generacion de mapas de ritmo no esta soportado.
- Los pesos de los encoders congelados (YourMT3+, MuScriptor, MERT) no se incluyen y deben obtenerse por separado, con sus propias licencias y condiciones.
- El repositorio agrupa multiples runs; es necesario seleccionar la carpeta correcta y su `config.yaml` para cada modo y encoder.
- Los mapas generados requieren revision humana: la calidad jugable y el ajuste al star rating no estan garantizados sin validacion.
- Riesgo de sesgo hacia el estilo de mapeo presente en los datos de entrenamiento del articulo, cuya composicion no se detalla.
- No hay datos publicados sobre alucinacion en sentido estricto, pero si sobre posibles artefactos en la generacion de notas; no disponible su magnitud.
- Licencia MIT para los pesos, lo que permite uso comercial, pero conviene verificar las licencias de los encoders externos y de los datos de audio utilizados.
- Sin benchmarks publicados en la informacion disponible, no es posible estimar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/suzuah/osu-chart-generation
- Articulo: https://arxiv.org/abs/2610.14955
- Codigo: https://github.com/MALerLab/osu-chart-generation
