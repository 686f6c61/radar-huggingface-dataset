# Tonic/detectonic-0.1.2-KTA-w4-ds-squeezenet1_1-s7

## Resumen

Detectonic 0.1.2 (variante KTA-w4-ds-squeezenet1_1-s7) es un clasificador de audio especializado en deteccion de drones y activacion acustica (acoustic wake) para sistemas C-UAS (counter-unmanned aerial systems). Lo desarrolla Tonic y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face. El modelo parte de la version 0.1.1-KTA-w3-squeezenet1_1-s7 y aplica una cuantizacion a 4 bits (w4) sobre una arquitectura base SqueezeNet 1.1, pensada para despliegue en dispositivos de borde (edge AI) mediante ONNX Runtime.

El modelo resuelve un problema muy concreto: detectar la firma acustica de un dron y clasificar el tipo de sonido en ventanas de audio, manteniendo un ciclo de trabajo de activacion (wake duty cycle) bajo para minimizar el consumo energetico en hardware embebido. No es un modelo de lenguaje ni un transformer generativo: es una red convolucional ligera de clasificacion de audio, por lo que sus casos de uso, requisitos de hardware y benchmarks no son comparables con los de los LLM.

La relevancia actual del modelo radica en su orientacion a sistemas de vigilancia acustica de bajo coste y bajo consumo, donde el despliegue en microcontroladores o SBCs con aceleracion ONNX es mas importante que la precision bruta. El repositorio es de tamano practicamente nulo (0.0 GB), lo que confirma su naturaleza de modelo compacto para inferencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN SqueezeNet 1.1 (base), cuantizada a 4 bits (w4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de audio por ventanas de 5 s) |
| Tipos de cuantizacion | w4 (4 bits); version base en w3 |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime: onnxruntime) |

## Arquitectura y entrenamiento

La arquitectura se basa en SqueezeNet 1.1, una CNN compacta disenada originalmente para vision y reutilizada aqui para clasificacion de audio (probablemente sobre representaciones espectrales tipo mel-espectrograma, aunque la informacion proporcionada no lo confirma). Sobre esta base se aplica una cuantizacion a 4 bits (w4) con el objetivo de reducir el tamano y el coste computacional para inferencia en el borde. El modelo deriva de la version 0.1.1-KTA-w3-squeezenet1_1-s7, que empleaba cuantizacion a 3 bits; esta version w4-ds introduce una variante de cuantizacion con "ds" (probablemente data-scaling o dynamic scaling, no confirmado en la informacion disponible).

El entrenamiento se realizo sobre el dataset Tonic/unified-drone-acoustic-cuas, con validacion sobre ventanas de 5 segundos ("windows_5s validation"). No se dispone de informacion sobre el numero de horas de audio, la composicion del dataset, el uso de aumento de datos ni si hubo etapas de ajuste fino especificas. La model card no detalla innovaciones tecnicas adicionales mas alla de la cuantizacion y el enfoque de activacion (wake) con ciclo de trabajo controlado.

## Capacidades

- Clasificacion de audio para deteccion de drones (drone detection) en ventanas de 5 segundos.
- Deteccion de activacion acustica (acoustic wake) con ciclo de trabajo (wake duty cycle) medido, orientado a bajo consumo.
- Clasificacion de tipos de sonido dentro del dominio C-UAS (counter-unmanned aerial systems).
- Inferencia via ONNX Runtime, lo que permite despliegue en CPU, GPU y aceleradores compatibles con ONNX.
- Modelo ligero apto para edge AI y dispositivos con recursos limitados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo).
- No dispone de capacidades multilingues ni de vision/audio generativo; su unica modalidad de entrada es audio.

## Casos de uso

- Vigilancia acustica perimetral en instalaciones criticas: el modelo se integra en nodos de sensores acusticos que clasifican ventanas de 5 s y activan alertas cuando detecta firma de dron, aprovechando su bajo ciclo de trabajo para operar con bateria.
- Deteccion temprana en entornos aeroportuarios: despliegue en matrices de microfonos distribuidas que ejecutan el modelo en ONNX Runtime sobre SBCs, enviando solo eventos positivos al backend para reducir ancho de banda.
- Proteccion de infraestructuras energeticas: monitorizacion continua de subestaciones y parques solares con dispositivos de borde que usan la cuantizacion w4 para minimizar memoria y consumo.
- Sistemas C-UAS integrados: el modelo actua como etapa de wake-up que despierta sensores mas costosos (radar, camara) solo cuando hay indicios acusticos de dron, reduciendo el consumo global del sistema.
- Investigacion en acustica de drones: reproduccion de experimentos sobre el dataset unified-drone-acoustic-cuas y comparacion de variantes de cuantizacion (w3 vs w4) para estudiar el compromiso precision/eficiencia.
- Despliegue en drones interceptores o plataformas moviles: inferencia a bordo con ONNX Runtime en hardware embebido para clasificacion local sin dependencia de conectividad.
- Monitorizacion de ruido urbano con filtrado de eventos: clasificacion de sonidos ambientales con deteccion especifica de drones para estudios de contaminacion acustica y seguridad ciudadana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation | 0.9835 |
| wake_duty_cycle | windows_5s validation | 0.6673 |
| heldout_wake_F1 | windows_5s validation | 0 |

El valor de `heldout_wake_F1` igual a 0 es especialmente relevante: indica que el modelo no generaliza la deteccion de activacion a datos no vistos en el conjunto held-out, lo que supone una limitacion critica para produccion. El `wake_duty_cycle` de 0.6673 sugiere que el modelo permanece activo aproximadamente dos tercios del tiempo, un valor alto para un esquema de wake de bajo consumo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0.0 GB) y la arquitectura SqueezeNet 1.1 cuantizada a 4 bits, se espera un consumo de memoria muy bajo (del orden de decenas de MB), aunque no hay cifra oficial.
- GPU recomendadas: no disponible. Por su naturaleza edge, el modelo esta pensado para CPU y aceleradores embebidos; GPUs de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: previsiblemente si, en cualquier GPU consumer moderna, aunque no se dispone de confirmacion oficial.
- Opciones de despliegue: ONNX Runtime (runtime declarado), con posibilidad de exportacion a otros runtimes compatibles con ONNX (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La comparativa con alternativas de deteccion acustica de drones (por ejemplo, variantes de la propia familia detectonic u otros clasificadores de audio C-UAS) no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| detectonic-0.1.2-KTA-w4-ds | no disponible | no aplica | F1 0.9835 (val) | Apache 2.0 | gated |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El valor `heldout_wake_F1 = 0` indica fallo total de generalizacion en la tarea de wake sobre datos held-out; no debe asumirse que el modelo funciona en dominios distintos al de validacion.
- El `wake_duty_cycle` de 0.6673 implica que el modelo esta activo dos tercios del tiempo, lo que puede comprometer el objetivo de bajo consumo en despliegues con bateria.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tratarse con cautela.
- El acceso al modelo es restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- No hay informacion sobre sesgos, composicion del dataset ni condiciones de captura (ruido ambiental, tipos de dron, distancias), lo que impide evaluar su robustez fuera del dominio de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset subyacente impide verificar posibles restricciones adicionales.
- No es un modelo generativo: no soporta texto, codigo, vision ni razonamiento; cualquier uso fuera de clasificacion de audio es inadecuado.
- La cuantizacion a 4 bits puede degradar la precision frente a la version sin cuantizar; no se proporcionan metricas comparativas entre variantes.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-ds-squeezenet1_1-s7
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios o demos adicionales en la busqueda web proporcionada.
