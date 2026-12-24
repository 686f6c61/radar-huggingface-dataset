# Pietje/living-net

## Resumen

living-net es una red recurrente pequena (nucleo GRU) con sensores propios (vista, oido, boca, mano y sentidos corporales) que "vive" de forma simulada en un hogar habitado por una familia parlante. No se entrena con un dataset convencional: cada dia interactua con el entorno y por la noche aprende de su propio diario de experiencias, en un ciclo de aprendizaje continuo. El repositorio alberga los pesos de distintos "selves" (una red en una edad concreta) y las piezas semilla (ojo, oido, voz) desde las que arranca cada vida.

El proyecto lo desarrolla Wesley van der Stoep (ORCID 0009-0006-4074-5295) y se enmarca en robotica del desarrollo, aprendizaje encarnado y adquisicion del lenguaje. Su relevancia radica en la propuesta metodologica: un agente unico que aprende a lo largo de una vida en lugar de entrenarse por lotes sobre corpus estaticos, con capacidades emergentes de nombrar objetos, habitaciones, profundidad o pedir ayuda evaluadas periodicamente con controles (self aleatorio, self no entrenado, tres semillas).

El modelo usa una arquitectura recurrente con estado oculto H=512, percepcion visual de 64 px con ojo infrarrojo para la oscuridad, dos oidos a 16 kHz y un decodificador de voz. El repositorio tiene 1.6 GB y el pipeline declarado es reinforcement-learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente con nucleo GRU y modulos sensoriales (ojo convolucional, oido, voz); estado oculto H=512 |
| Parametros totales | No disponible (el repositorio de 1.6 GB contiene pesos de varios selves y piezas semilla, no un unico checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (por diseno, memoria episodica en `diary` y estado recurrente, sin ventana de contexto en tokens) |
| Tipos de cuantizacion | No disponible (pesos en formato PyTorch `torch.save`, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (palabras aprendidas de una familia sintetica; `V` contiene el vocabulario de cada self) |
| Licencia | MIT |
| Formato de pesos | `.pt` (diccionario `torch.save` con `weights`, `V`, `H`, `d_eye`, `age_days`, `nights`, `diary`, estado del optimizador y partes de lenguaje) |

## Arquitectura y entrenamiento

Cada self combina un nucleo recurrente GRU (H=512) con un ojo convolucional pequeno (64 px, mas ojo infrarrojo para condiciones de oscuridad), dos oidos a 16 kHz y un decodificador de voz que convierte representaciones tipo "imagen de sonido" en forma de onda. Las piezas sensoriales arrancan de semillas preentrenadas por separado: `seed/eye.pt` sobre las propias imagenes del hogar, `seed/ear.pt` para mapear sonidos a vectores y `seed/voice.pt` como boca inicial. El agente decide acciones de movimiento, presion, alcance, agarre y habla dentro del hogar simulado.

El entrenamiento es longitudinal y no supervisado por lotes: durante el dia el agente recibe estimulos y actua; por la noche aprende de su diario (prediccion de lo siguiente que vio, oyo o sintio, que palabra siguio y como se interpreto su propio sonido). Cada 4 dias se ejecuta una bateria de tests sobre una copia del self (nombrar, habitaciones, profundidad, interruptor de la luz, pedir ayuda, la palabra que tiene en la mano). La familia habla con voces sinteticas generadas con piper y con Speech Commands (CC-BY 4.0). El informe tecnico documenta las vidas 7C a 11 junto a controles (self aleatorio, self no entrenado, tres semillas).

## Capacidades

- Percepcion visual de baja resolucion (64 px) y vision infrarroja en la oscuridad.
- Percepcion auditiva binaural a 16 kHz y aprendizaje de palabras a partir de la voz de la familia.
- Sintesis de voz mediante decodificador (`voice`) entrenado para emitir sonidos/ palabras.
- Acciones motoras encarnadas: movimiento, presion, alcance y agarre de objetos.
- Aprendizaje continuo dia/noche a partir de su propio diario, sin dataset externo.
- Capacidades emergentes evaluadas: nombrar, reconocer habitaciones, estimar profundidad, accionar un interruptor, pedir ayuda y referir la palabra de un objeto en la mano.
- No dispone de tool calling, function calling, agentes multi-paso en el sentido de LLM, ni razonamiento simbolico general.
- No es un modelo multilingue en sentido convencional: el lenguaje se adquiere del entorno simulado.

## Casos de uso

- Investigacion en robotica del desarrollo: usar los selves como linea base reproducible para estudiar adquisicion de lenguaje y percepcion sin pretraining sobre corpus.
- Experimentos de aprendizaje a lo largo de la vida: comparar vida 9B (`life9b-last.pt`) y vida 10 dia 20 (`life10-day20.pt`) para analizar como evoluciona el conocimiento con la edad del agente.
- Evaluacion de controles y ablaciones: el paquete cientifico del autor incluye self aleatorio y no entrenado para medir contribucion del entrenamiento por diario.
- Simulacion de hogar accesible con agentes: probar politicas de pedir ayuda o manipular interruptores en entornos simulados.
- Sintesis y percepcion auditiva de bajos recursos: reutilizar `seed/ear.pt` y `seed/voice.pt` como modulos de entrada/salida audio en prototipos.
- Analisis de aprendizaje autonomo de vocabulario: inspeccionar `V` y `diary` de cada self para trazar que palabras adquirio y en que dia.
- Docencia en IA encarnada: demostrar la diferencia entre entrenamiento por lotes y aprendizaje continuo con un modelo ejecutable localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor refiere un informe tecnico (`lab/science/REPORT.md` en GitHub) con los resultados de las vidas 7C a 11 y sus controles, pero las cifras concretas no estan incluidas en la informacion proporcionada.

## Requisitos de hardware

- Los pesos repartidos suman 1.6 GB en el repositorio; un self individual es mas pequeno (H=512 y modulos sensoriales pequenos), pero el tamano exacto por self no esta disponible.
- Inferencia en CPU es viable por el tamano reducido del nucleo GRU y los modulos sensoriales; no se publica latencia ni throughput.
- GPU consumer (RTX 4090, RTX 3080 y similares) es mas que suficiente para cargar un self dado el tamano del nucleo.
- A100/H100 no son necesarias para inferencia; su uso solo se justificaria para entrenamiento longitudinal de muchas vidas en paralelo.
- Opciones de despliegue: la carga se hace con `LivingNet5.load_self(path)` desde el codigo del repositorio GitHub (`living-net10/livingnet/net5.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo en formato GGUF ni de un transformer de servidor.

## Comparativa con modelos similares

No disponible. living-net no pertenece a la categoria de LLM con ventana de contexto; sus referentes mas cercanos (agentes recurrentes con aprendizaje continuo en entornos simulados) no presentan una comparativa directa con cifras publicas en la informacion disponible.

## Limitaciones y advertencias

- Modelo experimental de investigacion: 0 descargas y 1 like en el momento de la consulta; no hay garantia de API estable ni mantenimiento.
- El agente solo aprende en su hogar simulado; no generaliza a tareas textuales, de codigo ni de vision general.
- El vocabulario y los idiomas dependen de la familia simulada; el autor indica que el self `life10-day20.pt` es "sound-only words", sin transcripcion textual documentada.
- No se publican las imagenes del ojo (datos del hogar del autor) ni grabaciones reales; las voces son sinteticas (piper) y Speech Commands (CC-BY 4.0).
- Licencia MIT en el repo, pero el uso comercial de los modulos de audio y vision heredados de conjuntos externos debe verificar sus licencias subyacentes (piper, Speech Commands CC-BY 4.0).
- Riesgo de sobreinterpretacion de resultados: las capacidades "emergentes" del informe son cualitativas y dependen de controles internos del autor.
- No hay certificacion de seguridad, moderacion de contenido ni filtros; no debe desplegarse en produccion sin capas adicionales.
- Al dia/fecha indicados (diciembre de 2026) el proyecto es reciente (creado el 2026-12-16) y el informe tecnico es un draft 1.

## Enlaces

- Hugging Face: https://huggingface.co/Pietje/living-net
- GitHub (codigo, notas de laboratorio, visor y report): https://github.com/Wvdstoep/living-net
- Informe tecnico (Zenodo, DOI): https://doi.org/10.5281/zenodo.25306997
- ORCID del autor: https://orcid.org/0009-0006-4074-5295
