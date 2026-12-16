# zd1949/ZoeInside-WM

## Resumen

ZoeInside-WM es un modelo del mundo (world model) de video condicionado por geometria y guiado por acciones, disenado para manipulacion bimanual en robotica. Lo publica el usuario zd1949 en Hugging Face bajo el identificador `zd1949/ZoeInside-WM`, y se presenta como el componente de prediccion utilizado en el sistema WorldOracle. El modelo genera rollouts de video a partir de observaciones iniciales y acciones, lo que permite predecir la evolucion visual de una escena robotica antes de ejecutar un movimiento real.

La release publica unicamente pesos de inferencia a escala 2B (variante EMA) en formato PyTorch, pensados para evaluacion offline. No es un pipeline autonomo: requiere la arquitectura personalizada Cosmos-Predict2.5-2B, normalizacion de acciones, geometria del robot, calibracion de camaras y encoders auxiliares. Se distribuyen tres checkpoints orientados a dos plataformas roboticas (AgiBot G2 y YAM).

Su relevancia radica en el creciente interes por world models aplicados a robotica: en lugar de entrenar politicas directamente sobre el robot fisico, se usa un modelo generativo de video para simular y evaluar acciones, reduciendo costes y riesgos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos-Predict2.5-2B (modelo generativo de video condicionado por geometria y acciones; detalles internos no disponibles) |
| Parametros totales | 2B (escala indicada por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de 81 fotogramas por ventana) |
| Tipos de cuantizacion | no disponible (pesos en precision EMA, sin cuantizaciones publicadas) |
| Idiomas soportados | en (segun metadatos) |
| Licencia | no disponible |
| Formato de pesos | state dictionaries de PyTorch (`.pt`) |

## Arquitectura y entrenamiento

ZoeInside-WM se construye sobre la arquitectura Cosmos-Predict2.5-2B, un modelo generativo de video de 2B parametros adaptado aqui para prediccion condicionada por geometria y acciones en escenarios de manipulacion bimanual. Los checkpoints publicados son pesos EMA (media movil exponencial) de inferencia, lo que sugiere un entrenamiento con actualizacion EMA de parametros, practica habitual en modelos generativos para estabilizar la generacion.

El autor no detalla en la model card el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la innovacion arquitectonica concreta mas alla de la condicion de geometria y accion. Los rollouts se generan con ventanas de 81 fotogramas, una observacion inicial, cinco fotogramas de historial en ventanas posteriores, 35 pasos de muestreo y semilla base 17. Los checkpoints se diferencian por robot y configuracion de camaras: `agibot/sv5k_ema.pt` (camara principal, entrada 640 x 400), `agibot/mv11k_ema.pt` (prediccion conjunta de tres camaras, tiles de 512 x 432 con padding) y `yam/mv5k50_6k50_ema.pt` (tres camaras, 512 x 384 por vista, mezcla a pesos iguales de parametros EMA de 5k y 6k).

## Capacidades

- Generacion de video condicionada por acciones para manipulacion bimanual.
- Prediccion de contactos y movimiento de objetos en escenas roboticas.
- Condicionamiento por geometria y calibracion de camaras (multiples vistas: hasta tres camaras).
- Rollouts multi-fotograma (ventanas de 81 fotogramas) con historial de cinco fotogramas.
- Soporte de dos plataformas roboticas: AgiBot G2 y YAM.
- Evaluacion offline de acciones antes de su ejecucion fisica.
- No se documentan capacidades de tool calling, agentes, razonamiento simbolico, vision general ni audio.

## Casos de uso

- Evaluacion de politicas roboticas antes de despliegue: el modelo permite simular visualmente el resultado de una secuencia de acciones sobre la escena observada, reduciendo el riesgo de probar movimientos peligrosos en el robot fisico.
- Planificacion de manipulacion bimanual: dado un estado inicial y una trayectoria de acciones, el world model genera el video previsto para comprobar si el objeto se agarra y transporta correctamente.
- Generacion de datos sinteticos para entrenamiento: los rollouts pueden usarse como datos aumentados para entrenar politicas o modelos de percepcion en escenarios controlados.
- Benchmarking de world models: el autor menciona TriWorldBench como referencia de evaluacion, de modo que el modelo sirve como baseline para comparar calidad de prediccion entre arquitecturas.
- Analisis de fallos en entornos de laboratorio: al generar predicciones sobre contactos y movimientos, se pueden identificar casos donde la politica produce colisiones o trayectorias invalidas antes de ejecutarlas.
- Investigacion en world models condicionados por geometria: el modelo es un punto de partida para estudiar el efecto de la condicion geometrica y de la calibracion de camaras en la fidelidad de la prediccion.
- Desarrollo de gemelos digitales de celulas roboticas: integrado con la arquitectura Cosmos-Predict2.5-2B y los encoders auxiliares, puede alimentar simulaciones visuales de una celda de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona TriWorldBench como marco de evaluacion, pero no se incluyen metricas numericas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 2B en precision completa (FP16/BF16), se requieren del orden de 4-6 GB solo para pesos, mas memoria para activaciones y el pipeline de video multi-camara, que puede elevar el consumo significativamente.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer de gama alta (RTX 4090, 24 GB) y en GPUs de datacenter (A100, H100) para lotes mayores o resoluciones mas altas.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 y similares, aunque no confirmado por el autor.
- Opciones de despliegue: no se publica runtime de inferencia; requiere la arquitectura personalizada Cosmos-Predict2.5-2B y encoders auxiliares. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los rollouts usan 35 pasos de muestreo por ventana de 81 fotogramas, lo que implica un coste computacional considerable por prediccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZoeInside-WM | 2B | no disponible | World model de video para robotica bimanual | no disponible | Pesos de inferencia en HF |
| Cosmos-Predict2.5-2B (base) | 2B | no disponible | Generacion de video | no disponible | Referenciado como arquitectura requerida |
| Alternativas de world models roboticos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. La unica referencia directa es la arquitectura base Cosmos-Predict2.5-2B, sobre la que se construye este modelo.

## Limitaciones y advertencias

- Los contactos generados y los movimientos de objetos pueden ser inexactos, especialmente en rollouts largos.
- Las predicciones no garantizan que una accion sea segura de ejecutar en un robot fisico; el modelo es para evaluacion offline.
- La release contiene solo pesos de inferencia: no incluye estados de optimizador, datasets de entrenamiento, runtime de inferencia ni pesos separados de TriWorldBench.
- No es un pipeline autonomo: requiere arquitectura Cosmos-Predict2.5-2B, normalizacion de acciones, geometria del robot, calibracion de camaras y encoders auxiliares.
- Licencia no disponible, lo que impide confirmar si el uso comercial esta permitido.
- Solo se declara soporte de ingles en los metadatos; no se documentan capacidades multilingues.
- No hay datos publicados de benchmarks, latencia ni requisitos de hardware.
- El modelo esta especializado en dos plataformas roboticas concretas (AgiBot G2 y YAM); su generalizacion a otros robots no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/zd1949/ZoeInside-WM
- Repositorio del proyecto e informe tecnico: https://github.com/zhudongwork/ZoeInside-WM
