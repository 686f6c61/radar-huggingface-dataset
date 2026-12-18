# ZuhalSicim/tunnel-taught-lfm3-designer

## Resumen

tunnel-taught-lfm3-designer es un adaptador LoRA (PEFT) sobre el modelo base LiquidAI/LFM3-1.7B, publicado por ZuhalSicim, que enseña a un modelo de lenguaje pequeño a disenar formas aerodinamicas de bajo arrastre. El modelo recibe un enunciado tipo examen (geometria del tunel, carga redonda, numero de Reynolds y limites de la caja de construccion) y responde con un poligono cerrado en JSON que debe contener la carga; un tunel de viento 2D de lattice Boltzmann mide el arrastre del cuerpo resultante.

El autor lo presenta como un experimento de "tunel como unico maestro": no se usaron textos de aerodinamica ni formas dibujadas por humanos, solo senales de recompensa verificables procedentes de la simulacion. El entrenamiento combina SFT sobre las mejores formas halladas por un optimizador CMA-ES y una etapa posterior de GRPO con el arrastre simulado como unica recompensa. El modelo resultante obtiene una mediana de arrastre oficial de 1.103 frente a 1.509 de la carga desnuda, aunque con caveats importantes de generalizacion que el propio autor senala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32, alpha 64, dropout 0) sobre todas las capas lineales de LiquidAI/LFM3-1.7B; no se especifica la arquitectura interna del modelo base |
| Parametros totales | No disponible (el adaptador se aplica sobre un modelo base de 1.7B; el repo ocupa 0.3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores en bf16; la cuantizacion dependeria del modelo base) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | lfm1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA; requiere cargar y fusionar el modelo base) |

## Arquitectura y entrenamiento

El artefacto publicado son dos adaptadores LoRA para LiquidAI/LFM3-1.7B en la revision `f382538cba9c99c6706a608e91c567c7b530b751`, con rango 32, alpha 64, dropout 0 y precision bf16. La carpeta `sft-adapter` contiene el ajuste supervisado y `grpo-adapter` el refinamiento por refuerzo, que solo funciona fusionado sobre el anterior.

La etapa SFT uso 864 lecciones derivadas de 54 tareas (de 64 generadas, con 8 reservadas para medicion y 2 duplicados descartados). Las formas objetivo provenian de un optimizador CMA-ES sobre los doce parametros de la familia de formas del proyecto: 16 generaciones de 16 contornos por tarea, 16.384 ejecuciones en dos T4 de Kaggle, de las que 11.088 dieron arrastre valido. La mejor forma de cada tarea reduce una mediana del 19 % del arrastre de la carga desnuda (rango 1,7 % a 37,6 %). Se entreno con TRL `SFTTrainer` durante 2 epocas (108 pasos), learning rate 2e-4 con schedule coseno y 5 % de warm-up, batch 8 con 2 pasos de acumulacion, semilla 18, en 24 minutos.

La etapa GRPO uso TRL `GRPOTrainer` con un LoRA nuevo sobre el modelo supervisado: seis prompts por tarea, ocho respuestas por prompt evaluadas por el juez de practica, con recompensa igual a la fraccion de arrastre eliminada, -1 si la respuesta no es un contorno legible y -0.5 si la forma es rechazada o inestable. Learning rate 2e-5, batch 8 con 8 pasos de acumulacion, hasta 512 tokens de completion, temperatura 1. Se planificaron 300 pasos y se detuvo por limite de tiempo a los 202 pasos (212 minutos). Todo el computo (ambas etapas, mediciones y los treinta intentos del examen) corrio en una NVIDIA A10 en Modal durante 4 horas y 32 minutos.

## Capacidades

- Generacion de texto estructurado: produce un poligono cerrado en JSON con el formato `{"points": [[x, y], ...]}` que debe contener toda la carga.
- Diseno de formas aerodinamicas: genera contornos de carenado (fairing) para minimizar el arrastre alrededor de una carga redonda.
- Razonamiento iterativo con retroalimentacion: la model card indica que el modelo fue entrenado para mejorar su respuesta tras recibir intentos previos y el feedback del examen.
- Interpretacion de enunciados tecnicos: procesa descripciones de tunel, numero de Reynolds, caja de construccion y limites.
- Sin soporte declarado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no disponible; la model card solo declara ingles.

## Casos de uso

- Optimizacion preliminar de carenados en diseno conceptual: dado un enunciado con Reynolds y limites geometricos, el modelo propone un contorno inicial que luego se valida con un solver CFD o un tunel de lattice Boltzmann, reduciendo el numero de iteraciones manuales de partida.
- Generacion de candidatos para optimizacion evolutiva: el modelo puede actuar como generador de poblacion inicial en un bucle CMA-ES o genetico, aportando formas razonables antes de que el optimizador refine parametros.
- Docencia e investigacion en IA para ciencia: sirve como caso reproducible de entrenamiento con recompensas verificables (simulacion como juez) para estudiar SFT + GRPO en dominios fisicos.
- Prototipado de pipelines de diseno generativo: integrable como componente de un flujo que parsea el JSON de puntos, lo rasteriza y lo pasa a un simulador, con el modelo como generador de hipotesis.
- Evaluacion de metodos de RL con recompensa simulada: el par de adaptadores SFT y GRPO permite comparar el efecto del refuerzo frente al ajuste supervisado en una tarea con metrica objetiva.
- Generacion de formas bajo restricciones geometricas: util para explorar contornos que respeten una caja de construccion y contengan un obstaculo circular, tarea comun en diseno de conductos y carenados.
- Benchmark de agentes de diseno: el examen Tunnel-Taught (42 disenadores, 38 filas puntuadas) ofrece un banco de pruebas para comparar modelos frontera frente a modelos pequenos ajustados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Metrica | Valor |
|---|---|---|
| Tunnel-Taught exam, task 0 (arrastre de un carenado alrededor de carga redonda, Re 100) | Mediana del arrastre oficial de 10 intentos (menor es mejor; carga desnuda 1.509) | 1.103 |

Segun la model card, el modelo base sin ajustar puntuo 3 de 10 intentos y no elimino arrastre (mediana 1.523). El autor compara con 1.105 en 25,7 minutos del mejor modelo frontera sin ajustar citado (Claude Fable) y con 1.2 minutos por intento y 5,82 USD de computo pagado para este adaptador.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un adaptador sobre un modelo de 1.7B, la inferencia en bf16 requiere aproximadamente 4-5 GB de VRAM (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A10; el optimizador CMA-ES corrio en dos T4 de Kaggle.
- GPU de consumo: un modelo base de 1.7B en bf16 o cuantizado a 8/4 bits cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores; no hay datos oficiales de despliegue en consumer.
- Opciones de despliegue: no disponibles en la model card; al ser PEFT/LoRA, requiere cargar LiquidAI/LFM3-1.7B y fusionar los adaptadores antes de servir con frameworks estandar.
- Latencia y throughput: no disponibles; la model card reporta 1.2 minutos por intento en el examen, incluyendo la evaluacion en el tunel de viento, no solo la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Tunnel-Taught | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tunnel-taught-lfm3-designer | 1.7B (base) + LoRA | No disponible | Mediana de arrastre 1.103 (10 intentos) | lfm1.0 | Hugging Face (adaptador PEFT) |
| LiquidAI/LFM3-1.7B (base sin ajustar) | 1.7B | No disponible | Mediana 1.523, 3 de 10 intentos validos | lfm1.0 | Hugging Face |
| Claude Fable (modelo frontera citado por el autor) | No disponible | No disponible | Mediana 1.105 en 25,7 minutos | Propietaria | API comercial |

No se dispone de comparativas con otros modelos ajustados para diseno aerodinamico en la informacion proporcionada.

## Limitaciones y advertencias

- Caveat de generalizacion: el autor advierte que el modelo fue entrenado con el mismo tunel y disposicion de carga que el examen, aunque a otros numeros de Reynolds; la ventaja sobre modelos frontera debe leerse junto a este caveat de "fair retrain".
- Riesgo de sobreajuste al juez de practica: el entrenamiento uso el juez rapido de rejilla gruesa (12 celdas por diametro) mientras la evaluacion oficial usa 24 celdas por diametro con paredes curvas Bouzidi y rechaza puntuaciones con mas del 5 % de discrepancia.
- Salidas no siempre validas: el modelo puede producir JSON no interpretable como contorno (recompensa -1 en entrenamiento) o formas rechazadas/inestables (-0.5).
- Dependencia del modelo base: los adaptadores no son pesos completos; requieren LiquidAI/LFM3-1.7B en la revision exacta `f382538cba9c99c6706a608e91c567c7b530b751` y el adaptador GRPO solo funciona fusionado sobre el SFT.
- Idioma: solo se declara ingles; no hay datos de capacidades multilingues.
- Licencia: lfm1.0 (etiquetada como "other"); deben revisarse las restricciones de uso comercial del modelo base y del adaptador antes de produccion.
- Alcance muy especifico: el modelo esta ajustado a una tarea concreta (contornos poligonales en un tunel 2D a Re 100); no es un asistente general ni un generador de texto versatil.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Los resultados de benchmark son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false`).

## Enlaces

- Hugging Face: https://huggingface.co/ZuhalSicim/tunnel-taught-lfm3-designer
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Demo Space: https://huggingface.co/spaces/ZuhalSicim/tunnel-taught-designer-demo
- Tunel de viento WebGPU y tablero: https://zuhalsicimkaradavut.com/tunnel-taught/
- Space del tunel: https://huggingface.co/spaces/ZuhalSicim/tunnel-taught
- Codigo, datos y PDF del paper: https://github.com/zuhalsicim/tunnel-taught
- Archivo Zenodo: https://doi.org/10.5281/zenodo.24893080
