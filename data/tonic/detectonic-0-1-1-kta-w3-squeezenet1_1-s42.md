# Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s42

## Resumen

Detectonic 0.1.1 KTA w3 squeezenet1_1 s42 es un clasificador de audio especializado en la deteccion acustica de drones (C-UAS, counter-unmanned aircraft systems) y en la deteccion de activaciones de tipo wake. Lo publica el perfil Tonic bajo el paraguas del proyecto Detectonic, una familia de modelos de deteccion acustica orientada a despliegue en el borde (edge AI). La variante concreta que nos ocupa combina la base Detectonic 0.1.0 KTA con una arquitectura SqueezeNet 1.1 y un entrenamiento con semilla 42, empaquetada en formato ONNX para ejecucion con onnxruntime.

El modelo resuelve un problema muy concreto: distinguir la firma acustica de un dron frente a ruido de fondo y otras fuentes sonoras, con una ventana de analisis de 5 segundos, en escenarios de vigilancia o proteccion perimetral donde no hay capacidad de computo de datacenter. Su interes actual reside en que es un modelo pequeno, cuantizado y exportado a ONNX, pensado para integrarse en pipelines de inferencia de baja latencia sobre hardware modesto.

La informacion publica disponible es muy limitada: el repositorio ocupa 0.0 GB, no tiene descargas ni likes, y el acceso esta restringido (gated), por lo que hay que aceptar condiciones en Hugging Face para descargar los pesos. No se documentan idiomas soportados ni detalles del dataset mas alla de su identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SqueezeNet 1.1 (CNN ligera) sobre base Detectonic 0.1.0 KTA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de audio, ventana de 5 s) |
| Tipos de cuantizacion | modelo base cuantizado (tag `quantized`); variante w3 |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime: onnxruntime) |
| Tarea | audio-classification (deteccion de dron + wake) |
| Dataset de entrenamiento | Tonic/unified-drone-acoustic-cuas |
| Semilla | 42 |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura se apoya en SqueezeNet 1.1, una red neuronal convolucional disenada para minimizar el numero de parametros mediante modulos fire (convoluciones 1x1 seguidas de una mezcla de 1x1 y 3x3) y sin capas fully connected densas. Esta eleccion encaja con el objetivo de despliegue en el borde: el modelo procesa espectrogramas o representaciones acusticas de ventanas de 5 segundos y produce una clasificacion binaria o multiclase segun la configuracion de la cabeza. El sufijo `w3` sugiere una variante de configuracion de ventana o de ponderacion dentro del proyecto Detectonic, aunque no se detalla en la informacion disponible.

El entrenamiento parte del modelo base Tonic/detectonic-0.1.0-KTA, que se cuantiza y se reentrena o ajusta con semilla 42. El dataset declarado es Tonic/unified-drone-acoustic-cuas, un corpus unificado de audio orientado a sistemas C-UAS. No se especifican el numero de horas de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos, RLHF o ajuste fino supervisado mas alla de lo que indica la model card. Tampoco se documenta el proceso de cuantizacion (post-training quantization o quantization-aware training).

## Capacidades

- Clasificacion acustica de audio en ventanas de 5 segundos.
- Deteccion de presencia de dron (drone detection) frente a ruido de fondo.
- Deteccion de activaciones de tipo wake (wake detection) segun el esquema del proyecto Detectonic.
- Clasificacion de sonido asociada a la tarea de deteccion (segun la metrica "Drone wake detection + sound classification").
- Inferencia en el borde mediante onnxruntime, sin dependencia de frameworks pesados.
- Modelo cuantizado, orientado a reducir requisitos de memoria y latencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues, vision ni audio generativo.

## Casos de uso

- Proteccion perimetral de instalaciones criticas: el modelo se ejecuta sobre microfonos distribuidos y clasifica ventanas de 5 segundos para alertar de la presencia de drones en tiempo casi real, aprovechando su bajo coste computacional.
- Vigilancia de espacios aeroportuarios: integrado en un nodo edge junto a un microfono direccional, filtra el ruido ambiente y emite una senal de alerta cuando detecta la firma acustica de un dron.
- Sistemas C-UAS embarcados: al ser un modelo ONNX cuantizado, puede desplegarse en dispositivos de bajo consumo (Raspberry Pi, Jetson Nano) dentro de un pipeline de contramedidas.
- Monitorizacion de zonas urbanas o residenciales: deteccion temprana de vuelos no autorizados sobre comunidades, con registro de eventos para auditoria posterior.
- Investigacion en acustica de drones: sirve como baseline reproducible (semilla 42) para comparar tecnicas de deteccion acustica sobre el dataset unified-drone-acoustic-cuas.
- Prototipado rapido de pipelines de audio: al estar en ONNX, se integra en flujos de preprocesado de audio (extraccion de mel-espectrogramas) y se prueba con onnxruntime en portatiles sin GPU.
- Filtrado de falsos positivos en sistemas de seguridad: combinado con sensores de radiofrecuencia, el clasificador acustico aporta una segunda modalidad de confirmacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Verificado |
|---|---|---|
| unified_val_F1 | 0.9989 | No |
| wake_duty_cycle | 0.7725 | No |
| heldout_wake_F1 | 0.5 | No |

Dataset de evaluacion: Tonic/unified-drone-acoustic-cuas, split "windows_5s validation". La diferencia entre el F1 de validacion unificada (0.9989) y el F1 en el conjunto held-out de wake (0.5) sugiere una brecha de generalizacion en la tarea de wake que conviene tener en cuenta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano de SqueezeNet 1.1 y el formato cuantizado, se espera un consumo muy bajo (del orden de decenas o pocos cientos de MB), aunque no se publican cifras.
- GPU recomendadas: no disponible. Por la naturaleza del modelo, es viable en CPU y en GPU de gama baja.
- Cabe en GPU consumer: previsiblemente si (modelo cuantizado y ligero), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: onnxruntime (CPU/GPU), exportacion a otros runtimes compatibles con ONNX; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La familia Detectonic incluye variantes (por ejemplo, la base Detectonic 0.1.0 KTA), pero no se aportan sus especificaciones ni resultados para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Detectonic 0.1.1 KTA w3 squeezenet1_1 s42 | no disponible | no aplica | Apache 2.0 | gated |
| Detectonic 0.1.0 KTA (base) | no disponible | no aplica | no disponible | no disponible |
| Alternativas C-UAS acusticas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Brecha de generalizacion: el F1 en held-out wake (0.5) es muy inferior al de validacion unificada (0.9989), lo que indica que el rendimiento puede degradarse en condiciones no vistas.
- Resultados no verificados: las metricas del model-index estan marcadas como `verified: false`; deben tratarse como declaraciones del autor.
- Dataset opaco: no se detalla la composicion, tamano ni diversidad del corpus unified-drone-acoustic-cuas, lo que dificulta evaluar sesgos acusticos (tipos de dron, entornos, ruido).
- Especificidad de dominio: el modelo esta disenado para deteccion de drones y wake; no es un clasificador de audio general.
- Sin informacion sobre idiomas ni sobre robustez frente a ruido adverso, reverberacion o condiciones meteorologicas.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales de uso.
- No hay datos publicados de latencia, throughput ni consumo energetico, imprescindibles para validar su idoneidad en produccion edge.
- Riesgo de falsos positivos y negativos en entornos con ruido acustico similar (helicopteros, sirenas, maquinaria), no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s42
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web proporcionada.
