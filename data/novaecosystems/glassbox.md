# novaecosystems/Glassbox

## Resumen

Glass-Box World Model v0.3, distribuido en el repositorio `novaecosystems/Glassbox` bajo el identificador `brain_seed`, es un prototipo de investigacion de un modelo de mundo fisico online escrito integramente en Rust, sin dependencias externas y con un binario de 210,5 KB. No es una red neuronal ni un LLM: implementa regresion simbolica sobre un espacio de ecuaciones fisicas predefinido mediante minimos cuadrados recursivos (RLS) 2x2 con factor de olvido, reinicio de covarianza disparado por sorpresa y filtrado de confianza por consenso de mediana.

El sistema aprende ecuaciones legibles por humanos a partir de flujos de observaciones (posicion, velocidad, aceleracion) y detecta cambios de regimen fisico (por ejemplo, un salto de gravedad terrestre a marciana) sin reentrenamiento. Ademas incorpora un mecanismo de aislamiento de sensores comprometidos o con ruido extremo mediante un escudo de confianza multi-sensor, orientado a escenarios de edge computing y robotica con requisitos de interpretabilidad y cero GPU.

Su relevancia es acotada pero clara: demuestra que un modelo de mundo interpretable y auditable puede ejecutarse en CPU a mas de 100 millones de ticks por segundo con un binario de dos centenares de kilobytes, lo que lo convierte en una referencia reproducible para investigacion en sistemas fisicos embebidos, deteccion de anomalias en sensores y modelos de mundo simbolicos, no como alternativa a modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo simbolico online con regresion por minimos cuadrados recursivos (RLS 2x2) y factor de olvido; no es una red neuronal |
| Parametros totales | No disponible (no aplica; no hay pesos entrenados, el estado es un conjunto reducido de coeficientes RLS) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa flujos tick a tick; no hay ventana de contexto definida) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; las ecuaciones y salidas se expresan en notacion matematica y etiquetas en ingles) |
| Licencia | MIT |
| Formato de pesos | No aplica; el artefacto distribuible es un binario Rust compilado (`brain_seed`) y codigo fuente |

## Arquitectura y entrenamiento

La arquitectura se basa en un estimador RLS 2x2 con factor de olvido que ajusta online los coeficientes de una base de dos terminos predefinida (`[1, -v|v|]`) para modelar aceleracion como combinacion de una constante (gravedad) y un termino cuadratico de arrastre aerodinamico. El aprendizaje es puramente online y sin gradientes: cada tick actualiza la covarianza y los coeficientes, y un mecanismo de sorpresa reinicia la covarianza cuando el error de prediccion supera un umbral, lo que permite detectar y adaptarse a cambios de regimen (por ejemplo, Earth a Mars en el benchmark 1).

El filtrado multi-sensor combina tres flujos ruidosos (Drone, Thermal, Radar) mediante consenso de mediana y asigna una puntuacion de confianza a cada sensor; cuando uno inyecta un sesgo sostenido (spoof de +25 m durante 31 ticks), su confianza cae a 0,13 y sus lecturas se aíslan durante 31 ticks, manteniendo el error de prediccion bajo (MAE 0,01053 m frente a 0,12523 m sin escudo). No hay datos de entrenamiento en el sentido habitual: los benchmarks se ejecutan sobre simuladores sinteticos 1D y 2D generados por el propio codigo. No se reporta uso de RLHF, DPO ni datasets publicos.

## Capacidades

- Descubrimiento online de leyes fisicas interpretables: identifica gravedad y arrastre cuadratico a partir de observaciones en streaming, partiendo de coeficientes iniciales a cero.
- Deteccion de cambios de regimen: reinicia la estimacion cuando la sorpresa supera un umbral y reaprende la nueva dinamica sin reentrenamiento (Earth a Mars en el benchmark 1).
- Aislamiento de sensores comprometidos: filtrado de confianza por consenso de mediana que degrada y excluye feeds con sesgo sostenido.
- Descubrimiento conjunto en 2D: estima simultaneamente viento cruzado y gravedad (`(2.40, -9.81) m/s²` en el benchmark 3).
- Rollouts de imaginacion a corto plazo: prediccion ciega a 25 pasos (H=25) con MAE de 0,00000 m en 1D y 0,00002 m en 2D.
- Procesamiento de CSV propio: modo `--csv` que acepta ficheros de 1 columna (`y`) o 3 columnas (`sensor1,sensor2,sensor3`) para descubrir ecuaciones, marcar cambios de regla y cuarentenar feeds.
- Ejecucion en CPU sin GPU ni dependencias externas, con throughput de 105.266.482 ticks/s en un nucleo.
- No soporta tool calling, agentes, razonamiento multi-paso general, vision, audio ni capacidades multilingues.

## Casos de uso

- Deteccion de anomalias en flotas de drones: el escudo de confianza permite integrar feeds de IMU, radar y telemetria y aislar un sensor que empiece a inyectar sesgo sostenido, manteniendo la prediccion de trayectoria con MAE de orden centimetros.
- Navegacion y control en edge computing: con un binario de 210,5 KB y 105 millones de ticks/s en CPU, puede embeberse en microcontroladores o sistemas de bajo consumo donde no hay GPU disponible.
- Simulacion fisica ligera para videojuegos o gemelos digitales: el modelo descubre gravedad y arrastre a partir de logs y permite rollouts de 25 pasos con error sub-milimetrico en los benchmarks sinteticos.
- Analisis forense de logs de sensores: el modo `--csv` procesa series de 1 o 3 columnas para identificar cambios de regimen y feeds manipulados, util en auditoria de datos de vuelo o de laboratorio.
- Investigacion en modelos de mundo simbolicos: sirve como baseline reproducible y auditable frente a enfoques neuronales, con codigo Rust sin dependencias y suite de benchmarks integrada.
- Educacion y prototipado en fisica computacional: las ecuaciones descubiertas se imprimen en notacion legible (`a = -9.81 - 0.080 * v|v|`), lo que facilita su inspeccion y validacion frente a valores teoricos.
- Validacion de pipelines de calibracion de sensores: el reinicio de covarianza por sorpresa permite detectar cuando una plataforma cambia de entorno fisico (por ejemplo, tras un transporte) y recalibrar sin reentrenar.

## Benchmarks y rendimiento

Los resultados publicados en la model card provienen de simuladores sinteticos ejecutados con `cargo run --release`:

Bench 1: arrastre cuadratico oculto en 1D y cambio de planeta Earth a Mars.

| Modelo | MAE a 1 paso (m) | MAE imaginacion H=25 (m) |
|---|---|---|
| Baseline ingenuo | 0,24227 | no disponible |
| Lineal (velocidad constante) | 0,01818 | no disponible |
| Solo gravedad (v0.1) | 0,00775 | 0,01446 |
| Glass-Box v0.3 | 0,00645 | 0,00000 |

Ecuaciones descubiertas: Earth en tick 80, `a = -9.81 - 0.080 * v|v|` (verdadero: -9,81 y 0,080); Mars en tick 140, `a = -3.71 - 0.015 * v|v|`, `e = 0.80` (verdadero: -3,71, 0,015 y 0,80).

Bench 2: tres feeds ruidosos con ataque de spoof de +25 m en Drone durante los ticks 30 a 60.

| Modelo | MAE (m) | Confianza Drone al final | Ticks aislados |
|---|---|---|---|
| Media sin escudo | 0,12523 | no disponible | 0 |
| Trust-Shielded v0.3 | 0,01053 | 0,13 | 31 |

Bench 3: proyectil o dron en 2D con viento cruzado (+2,40), gravedad (-9,81) y arrastre (0,04).

| Modelo | MAE 2D a 1 paso (m) | MAE imaginacion H=25 (m) |
|---|---|---|
| Lineal 2D | 0,01582 | 0,28502 |
| Glass-Box v0.3 | 0,00001 | 0,00002 |

Valores descubiertos de `(wind, g)`: `(2.40, -9.81) m/s²`, coincidentes con los verdaderos. Throughput medido con `std::hint::black_box`: 105.266.482 ticks/s en un nucleo de CPU, sin GPU ni crates externos.

## Requisitos de hardware

- VRAM: no aplica; la ejecucion es exclusivamente en CPU.
- GPU recomendadas: ninguna; el modelo no usa aceleracion grafica.
- Cabe en cualquier CPU consumer moderna; el binario ocupa 210,5 KB y el estado en memoria es un conjunto reducido de coeficientes RLS y buffers de sensores.
- Despliegue: binario nativo Rust compilado con `cargo build --release`; no hay integracion con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 105.266.482 ticks/s en un nucleo en el benchmark de velocidad incluido; en modo `--csv` el rendimiento depende del tamano del fichero y de la frecuencia de muestreo asumida (dt fijo de 0,05 s).

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (modelos de mundo simbolicos online con aislamiento de sensores en Rust). Las alternativas habituales serian filtros de Kalman o estimadores RLS clasicos, pero no se aportan datos comparativos.

## Limitaciones y advertencias

- Base de ecuaciones fija y especificada a mano (`[1, -v|v|]`); el descubrimiento automatico de la base es trabajo futuro segun el autor.
- Validado unicamente sobre simuladores sinteticos 1D y 2D; no hay validacion publicada sobre logs reales de vuelo o IMU.
- En modo `--csv` asume un `dt` fijo de 0,05 s; con ruido de alta frecuencia conviene suavizar antes de calcular la aceleracion por diferencias finitas.
- No es un LLM ni un reemplazo de AGI; el propio autor lo describe como prototipo de investigacion temprano y benchmark reproducible de edge computing.
- No hay informacion sobre sesgos, alucinacion en sentido linguistico ni cobertura idiomatica porque el sistema no genera lenguaje natural.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/novaecosystems/Glassbox
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
