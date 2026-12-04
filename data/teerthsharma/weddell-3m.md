# teerthsharma/weddell-3m

## Resumen

Weddell 3M es un transformer causal de 3.157.077 parametros desarrollado por Teerth Sharma (teerthsharma) que sugiere uno de 21 movimientos de gobierno para navegacion submarina. Esta escrito y entrenado en Rust con el framework Burn, y se publica como modelo de investigacion para robotica y simulacion. No es un modelo de lenguaje: no procesa ni genera texto, sino que mapea secuencias de observaciones de navegacion a una accion discreta de timon.

El modelo aborda el problema de la seleccion de acciones en un vehiculo submarino simulado (REMUS-100) a partir de un historial de 32 pasos. Su relevancia es metodologica: el autor publica cinco semillas de entrenamiento completas y compara de forma honesta el rendimiento offline frente al bucle cerrado, mostrando que la ventaja offline sobre un MLP no se traslada a la simulacion en bucle cerrado. Es, por tanto, un artefacto de evaluacion y reproducibilidad mas que un componente listo para produccion.

El repositorio ocupa 0,1 GB y contiene pesos en formato burnpack (`.bpk`), junto con los de las lineas base MLP y lineal. La licencia es MIT. No se declaran idiomas soportados ni existe publicacion de benchmarks estandar de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con ventana de historial de 32 pasos |
| Parametros totales | 3.157.077 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 pasos de historial (secuencia de observaciones) |
| Tipos de cuantizacion | no disponible (pesos en formato burnpack) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | burnpack (`.bpk`), un fichero `model.bpk` por semilla y checkpoint |

## Arquitectura y entrenamiento

Se trata de un transformer causal de aproximadamente 3,16 millones de parametros que consume una secuencia de 32 pasos de observaciones de navegacion y emite una distribucion sobre 21 acciones de gobierno discretas. El modelo se implemento y entreno integramente en Rust con Burn, lo que lo convierte en una pieza poco habitual dentro del ecosistema de aprendizaje profundo, dominado por Python y PyTorch. No se especifica en la informacion disponible el numero de capas, dimensiones ocultas ni cabezas de atencion.

El entrenamiento utilizo 1.893.266 pasos simulados generados con un modelo del vehiculo REMUS-100 portado a Rust desde PythonVehicleSimulator. Se publican cinco semillas (`seed0` a `seed4`), cada una con checkpoints `last` y `best`; los resultados offline se calculan con `last` y la evaluacion en bucle cerrado con `best`. No se menciona uso de RLHF, DPO ni ajuste por preferencias. La regla de parada temprana emplea Aether, un lenguaje creado por el propio autor, cuya licencia se incluye como `LICENSE-AETHER.md`.

## Capacidades

- Seleccion de accion de gobierno: dado un historial de 32 pasos, elige una de 21 acciones discretas de navegacion submarina.
- Prediccion de un solo paso: optimizado para minimizar el arrepentimiento (regret) de la siguiente accion frente a la politica de referencia.
- Modelado de secuencias largas relativas a la linea base: procesa 8 veces mas historial que el MLP comparado (32 frente a 4 pasos).
- Inferencia en Rust: ejecutable dentro del ecosistema Burn sin dependencias de Python.
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Investigacion en planificacion submarina simulada: sirve como punto de comparacion reproducible frente a planificadores escritos a mano y lineas base neuronales en entornos de simulacion.
- Estudio de la brecha offline/bucle cerrado: permite analizar por que una menor perdida de un paso no se traduce en mejor conduccion sostenida, usando los datos publicados de las cinco semillas.
- Reproduccion de experimentos en Rust: el codigo de carga y puntuacion esta en el repositorio de GitHub, lo que facilita replicar los resultados sin salir del ecosistema Burn.
- Docencia en aprendizaje por imitacion: el paquete incluye modelos lineal, MLP y transformer con curvas de rendimiento comparables, util para ilustrar el efecto del tamano y del historial.
- Evaluacion de frameworks: caso de prueba para medir la madurez de Burn en entrenamiento e inferencia de transformers pequenos.
- Generacion de datos sinteticos de navegacion: el simulador y los pesos permiten producir trayectorias etiquetadas para entrenar otros modelos de investigacion.
- No debe emplearse para controlar vehiculos reales ni como sistema de seguridad o de evitacion de colisiones.

## Benchmarks y rendimiento

Resultados offline sobre 96.164 pasos de validacion, media de 5 semillas (menor es mejor):

| Modelo | Parametros | Historial | Regret de un paso | EE entre semillas | Filas dificiles |
|---|---|---|---|---|---|
| Siempre recto | 0 | ninguno | 0,092293 | - | 1,271 |
| Lineal | 26.901 | 1 paso | 0,088936 | 0,002002 | 0,778 |
| MLP | 674.709 | 4 pasos | 0,041982 | 0,001622 | 0,321 |
| Weddell 3M | 3.157.077 | 32 pasos | 0,030329 | 0,000449 | 0,239 |

Mejora emparejada frente al MLP: 0,012066 (EE 0,001312 entre semillas; 0,000810 entre mapas).

Bucle cerrado en 100 mapas simulados y 5 semillas (valores positivos favorecen al 3M):

| Comparacion | Ganancia | EE entre semillas | EE entre mapas | Supera el umbral (> 2 EE) |
|---|---|---|---|---|
| Frente a planificador manual | -0,0698 | 0,0133 | 0,0362 | No (el 3M es peor) |
| Frente a MLP | +0,0307 | 0,0200 | 0,0262 | No |
| Frente a lineal | +1,8622 | 0,0812 | 0,1612 | Si |

Proporcion de episodios devueltos al humano (menor es mejor): planificador manual 0,335; MLP 0,355; 3M 0,386; lineal 0,534.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 3,16 millones de parametros (unos 12,6 MB en FP32).
- GPU recomendadas: cualquier GPU moderna; el modelo cabe sobradamente en tarjetas de consumo como RTX 3060, RTX 4060 o superiores. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, sin restricciones practicas de memoria.
- Opciones de despliegue: el runtime nativo es Burn (Rust) con pesos burnpack; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Historial | Regret offline | Bucle cerrado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Weddell 3M | 3.157.077 | 32 pasos | 0,030329 | Peor que planificador manual | MIT | Pesos y codigo publicos |
| MLP (linea base del autor) | 674.709 | 4 pasos | 0,041982 | Sin diferencia significativa frente al 3M | MIT | Pesos publicos |
| Lineal (linea base del autor) | 26.901 | 1 paso | 0,088936 | Peor que el 3M | MIT | Pesos publicos |
| Planificador manual | 0 | no aplica | no disponible | Mejor que el 3M | no disponible | Referencia en el codigo |

No se dispone de comparaciones con otros modelos publicos de navegacion submarina en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion, probado solo en simulacion; no se ha ejecutado en un vehiculo real.
- No es un sistema de seguridad ni garantiza la evitacion de colisiones; no debe usarse para controlar hardware.
- La ventaja offline sobre el MLP no supera el test en bucle cerrado, y el modelo rinde peor que un planificador escrito a mano.
- El modelo tiene unas 4,7 veces mas parametros y 8 veces mas historial que el MLP, por lo que la mejora offline no puede atribuirse al tamano, al historial ni a la arquitectura; no es evidencia de que escalar ayude.
- Los dos modelos usaron rejillas de tasa de aprendizaje distintas y los mapas de validacion se emplearon tambien para elegir la tasa, lo que introduce sesgo de seleccion.
- Un regret offline bajo no implica buena conduccion: cerca del 87 % del regret de la linea base "siempre recto" se concentra en aproximadamente el 6 % de las filas.
- El modelo no contiene componente topologico alguno.
- Todos los datos son simulados (1.893.266 pasos de entrenamiento); no hay evidencia de comportamiento en agua real.
- No se declaran idiomas ni sesgos sociales, al no ser un modelo linguistico.
- La licencia MIT permite uso comercial, pero el aviso del autor restringe de facto el uso sobre hardware real; la regla de parada temprana depende de Aether, con licencia incluida en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teerthsharma/weddell-3m
- Codigo y evaluacion: https://github.com/teerthsharma/weddell
- Aether-Lang: https://github.com/teerthsharma/Aether-Lang
- Contacto del autor: teerth@evilseal.si
