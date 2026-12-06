# vedalken/monoG_altar_tron

## Resumen

Altar Tron es una política neuronal de tama�o minúsculo (121.986 parámetros) desarrollada por el usuario vedalken que juega el combo Pauper "Altar Tron" en un motor de reglas real de Magic: The Gathering, Argentum. No es un modelo de lenguaje: es un transformer de 3 capas y anchura 64 (4 cabezas de atención) entrenado mediante clonación supervisada de un oráculo de reglas y dos ciclos de expert iteration, cuyo único objetivo es matar a un rival pasivo (goldfish con 60 Islands) en el menor número de turnos posible.

El modelo resulta relevante como ejemplo de aplicación de aprendizaje por refuerzo a dominios de reglas complejas con un presupuesto de cómputo mínimo: demuestra que una red de ~122.000 parámetros puede resolver un combo de múltiples pasos (montar las tres tierras de Urza, ensamblar Ashnod's Altar con dos Myr Retrievers, generar contadores en Golem Foundry y atacar con Golems) tomando 11,11 decisiones reales por turno, la cifra más alta de cualquier baraja del proyecto. Sobre 1000 partidas de test (semillas 10000–10999) logra un turno medio de victoria de 7,823 y una tasa de victoria del 98,1%.

El repositorio incluye además una variante con reglas alternativas (`extra/`) y un scorer de mulligan independiente (MLP) que estima el turno medio de muerte de una mano. La licencia es MIT y el formato de pesos es safetensors, lo que facilita su reutilización e inspección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 3 capas, anchura 64, 4 cabezas de atencion (politica de seleccion sobre opciones legales) |
| Parametros totales | 121.986 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia por decision: 1 token global + tokens por carta visible + tokens por opcion legal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, tambien en `extra/`) |

## Arquitectura y entrenamiento

Cada decision que solicita el motor de reglas se convierte en una secuencia de tokens: un token global (turno, vida, tierras, cartas robadas y hechizos lanzados en el turno, tipo de decision, fase, biblioteca), un token por cada carta visible con su zona y un token por cada opcion legal. Un transformer de 3 capas con anchura 64 y 4 cabezas puntua los tokens de opcion y aplica softmax unicamente sobre las opciones legales. Altar Tron anade cinco tipos de decision a los compartidos: `target`, `search` (Expedition Map, Myr Kinsmith), `color`, `sacrifice` (que se sacrifica en el Altar) y `scry`.

El entrenamiento parte de un oraculo de reglas construido a mano (prioridad de Tron, luego Foundry, Altar, Retrievers y Kinsmith; iniciar el bucle con ambos Retrievers en juego; usar Expedition Map para la tierra de Tron que falte), probado con 28 ideas de reglas sobre partidas de validacion emparejadas y conservando solo las que aceleraban la victoria. Sobre ese oraculo se hace clonacion supervisada (4000 partidas) y dos ciclos de expert iteration (3 rondas de 480 partidas cada uno, con reetiquetado intermedio del scorer de mulligan), eligiendo el checkpoint sobre 1000 partidas de validacion. En cada partida se exploran hasta 8 decisiones no obvias probando cada opcion legal sobre 4 futuros rebarajados terminados por el modelo; el mas rapido se convierte en etiqueta. Las partidas no ganadas en el turno 12 cuentan como 13.

## Capacidades

- Seleccion de acciones legales en un motor de reglas de Magic: The Gathering (Argentum) para la baraja Pauper Altar Tron.
- Razonamiento multi-paso sobre el combo: montaje de Tron, bucle Altar + dos Myr Retrievers, contadores en Golem Foundry y ataque con Golems.
- Decisiones especializadas: objetivos (`target`), busquedas en biblioteca (`search`), eleccion de color (`color`), sacrificios (`sacrifice`) y scry.
- Evaluacion de manos iniciales mediante un scorer de mulligan separado (MLP) que predice el turno medio de muerte.
- No soporta tool calling, function calling, agentes generales, vision, audio ni capacidades multilingues: es una politica especifica de dominio.
- No elige ataques, pagos de mana ni respuestas si/no: esos aspectos los guioniza el puente (bridge) del motor.

## Casos de uso

- Investigacion en RL aplicado a juegos de reglas complejas: sirve como banco de pruebas reproducible (semillas fijas, 1000 partidas de test) para comparar tecnicas de expert iteration con presupuestos minimos de computo.
- Generacion de datos de entrenamiento para agentes mayores: las trayectorias y etiquetas del oraculo y del expert iteration pueden alimentar modelos de mayor capacidad en el mismo dominio.
- Evaluacion de motores de reglas: al jugar contra un goldfish determinista, permite detectar regresiones en Argentum (errores de legalidad, fases, contadores) de forma automatizada.
- Benchmark de eficiencia de politicas: con 121.986 parametros y 11,11 decisiones por turno, es un caso de referencia para medir coste por decision en CPU frente a modelos mas grandes.
- Estudio de mulligan: el scorer MLP asociado permite analizar el valor esperado de mantener o descartar manos en funcion del turno objetivo.
- Demostracion interactiva: integrado en el Space `pauper_goldfish`, permite visualizar partidas de distintas barajas y comparar estrategias sin infraestructura GPU.
- Analisis de variantes de reglas: la version `extra/` (con `COMBO_WIN=1` para Weather the Storm) sirve para estudiar como cambia la politica cuando la condicion de victoria se redefine.

## Benchmarks y rendimiento

| Metrica | Estandar (`/`) | Extra (`extra/`) |
|---|---|---|
| Turno medio de muerte | 7,823 | 7,376 |
| Victorias en turno 4 o antes | 0,1% | 1,7% |
| Victorias en turno 5 o antes | 3,5% | 10,3% |
| Tasa de victoria | 98,1% | 99,1% |
| Decisiones reales por turno | 11,11 | 9,83 |

Datos sobre 1000 partidas de test (semillas 10000–10999, ejecucion unica). El expert iteration aporta solo ~0,05 turnos sobre el oraculo; la busqueda de rollout de un paso en tiempo de juego con la misma red es ~0,5 turnos mas rapida pero cuesta ~30 minutos de CPU por partida. El scorer de mulligan estima que descartar vale turno 8,40 a seis cartas, 8,88 a cinco y 9,63 a cuatro.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (121.986 parametros en safetensors); cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; el cuello de botella es el motor de reglas, no la red.
- Cabe en GPU consumer: si, en cualquier modelo (RTX 4090, RTX 3060, integradas).
- Opciones de despliegue: PyTorch con `safetensors.torch.load_file` y el codigo `model.py` del repo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles de forma agregada; la busqueda de rollout de un paso cuesta ~30 minutos de CPU por partida, mientras que la inferencia directa de la politica es de coste despreciable frente al motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Altar Tron (vedalken) | 121.986 | no disponible | Turno 7,823; 98,1% victorias | MIT | Hugging Face |
| Otras politicas del proyecto Pauper Goldfish (vedalken) | no disponible | no disponible | Por baraja | no disponible | Hugging Face (Space `pauper_goldfish`) |
| Alternativas de RL para MTG | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente contra un goldfish: ignora criaturas y removal del oponente, por lo que no es valido para partidas reales.
- Una sola lista de baraja (`deck.dck`, solo mazo principal), maximo de 12 turnos y como mucho 100 hechizos por turno (el bucle gratuito no puede ejecutarse indefinidamente).
- Los ataques, el pago de mana y las respuestas si/no estan guionizados por el puente, no los decide el modelo.
- El expert iteration aporta una mejora marginal (~0,05 turnos); muchas etiquetas reetiquetadas a 4 rebarajados resultaron ser ruido.
- La variante `extra/` usa reglas distintas (`COMBO_WIN=1`) y sus numeros solo son comparables entre si.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto libre), pero si puede elegir opciones legales suboptimas fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados; la politica esta sesgada hacia la linea de combo de la baraja.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo depende del motor Argentum y de las reglas de Magic, cuyo uso puede estar sujeto a las politicas de Wizards of the Coast.
- Para produccion: no usar como agente general ni como modelo de lenguaje; su alcance es exclusivamente la baraja Altar Tron en el entorno descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vedalken/monoG_altar_tron
- Space de demostracion (goldfish player): https://huggingface.co/spaces/vedalken/pauper_goldfish
- Motor de reglas Argentum: https://github.com/wingedsheep/argentum-engine
