# Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s7

## Resumen

detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s7 es un clasificador de audio para deteccion de drones y wake acustico, publicado por el autor Tonic en Hugging Face. Pertenece a la familia Detectonic, orientada a sistemas C-UAS (counter-unmanned aerial systems) y a la deteccion de drones en el borde (edge AI). El modelo se distribuye en formato ONNX para ejecucion con onnxruntime, lo que lo hace apto para despliegues ligeros en dispositivos con recursos limitados.

La nomenclatura del identificador indica una variante con backbone MobileNetV2 con factor de anchura 0,5 (x0_5), cuantizacion de pesos de 4 bits (w4), ventana de audio de 5 segundos (s7) y un esquema de inferencia con compuerta (gated) para la funcion de wake. Deriva del modelo Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, lo que sugiere una iteracion de la familia con cambios de backbone y de cuantizacion.

El modelo es relevante para pipelines de vigilancia acustica de bajo consumo, donde interesa un clasificador binario o multiclase que discrimine presencia de dron frente a ruido de fondo, con una etapa de wake que active el resto del pipeline solo cuando hay indicios. La licencia es Apache 2.0, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (backbone MobileNetV2 con factor de anchura 0,5) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 segundos (s7) |
| Tipos de cuantizacion | pesos de 4 bits (w4) segun el identificador del modelo |
| Idiomas soportados | no disponible (clasificacion acustica, no depende de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecucion con onnxruntime) |

## Arquitectura y entrenamiento

El modelo es un clasificador de audio basado en una red convolucional con backbone MobileNetV2 de anchura reducida (x0_5), pensado para inferencia en el borde. La exportacion a ONNX y la cuantizacion a 4 bits de pesos apuntan a un despliegue con onnxruntime en CPU o aceleradores ligeros. La variante incorpora un esquema "gated" (wake) que separa una etapa de activacion (wake) de la clasificacion de sonido propiamente dicha, segun se deduce de las metricas declaradas wake_duty_cycle y heldout_wake_F1.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino especificas. El modelo base declarado es Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, y el dataset asociado es Tonic/unified-drone-acoustic-cuas. No se detallan innovaciones tecnicas adicionales mas alla de la cuantizacion w4 y el esquema de compuerta.

## Capacidades

- Clasificacion de audio para deteccion de drones (drone detection) en ventanas de 5 segundos.
- Deteccion de wake acustico (acoustic wake) con esquema gated.
- Clasificacion de sonido en el contexto C-UAS (counter-UAS).
- Inferencia en el borde mediante ONNX Runtime.
- Modelo ligero con cuantizacion de pesos de 4 bits.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision ni tool calling.
- No se documenta soporte multilingue (no aplica a clasificacion acustica).
- No se documenta modo thinking ni capacidades de agente.

## Casos de uso

- Vigilancia acustica perimetral: desplegar el modelo en nodos de sensores para detectar la presencia de drones a partir de audio ambiental, usando la etapa de wake para reducir el consumo energetico y activar la clasificacion completa solo cuando hay indicios.
- Sistemas C-UAS en infraestructuras criticas: integrar el clasificador en un pipeline que combine audio con otros sensores (radar, RF) para confirmar detecciones de drones en aeropuertos, plantas industriales o recintos penitenciarios.
- Dispositivos de borde con recursos limitados: al estar cuantizado a 4 bits y exportado a ONNX, puede ejecutarse en placas embebidas o mini-PC sin GPU dedicada, con onnxruntime como runtime.
- Monitorizacion de ruido urbano con filtrado de eventos: usar la etapa de wake para discriminar eventos acusticos anomales (drones) del ruido de fondo en estaciones de medida distribuidas.
- Prototipado rapido de soluciones acusticas: al ser un modelo ONNX pequeno, sirve como base para experimentar con umbrales de wake y ventanas de 5 segundos antes de entrenar variantes propias.
- Investigacion en deteccion acustica de UAV: emplear el modelo y su dataset asociado como referencia para comparar arquitecturas ligeras (MobileNetV2, SqueezeNet) en tareas de clasificacion de audio C-UAS.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation (Tonic/unified-drone-acoustic-cuas) | 0,9983 |
| wake_duty_cycle | windows_5s validation | 0,6488 |
| heldout_wake_F1 | windows_5s validation | 0 |

El valor de heldout_wake_F1 igual a 0 es especialmente relevante: indica que la etapa de wake no generaliza en el conjunto held-out segun los datos declarados, por lo que debe interpretarse con cautela. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX cuantizado a 4 bits con backbone MobileNetV2 x0_5, la huella es muy reducida y cabe en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para onnxruntime, por lo que puede ejecutarse en CPU, GPU integrada o aceleradores ligeros.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no se aportan cifras de memoria.
- Opciones de despliegue: ONNX Runtime (principal), potencialmente integrable en pipelines con otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Cuantizacion | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s7 | MobileNetV2 x0_5 | w4 | ONNX | Apache 2.0 | Restringido (gated) |
| detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 (modelo base) | SqueezeNet 1.1 | w3 | no disponible | no disponible | no disponible |
| Otros clasificadores acusticos de drones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria mas alla del modelo base declarado.

## Limitaciones y advertencias

- El valor heldout_wake_F1 = 0 declarado por el autor sugiere que la etapa de wake no generaliza fuera del conjunto de validacion; no debe asumirse un rendimiento equivalente en produccion.
- Las metricas declaradas no estan verificadas (verified: false) y proceden del propio autor.
- El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- No se documentan sesgos especificos, pero al ser un clasificador acustico puede verse afectado por el dominio de grabacion (microfonos, entorno, ruido) y por la composicion del dataset de entrenamiento.
- Riesgo de falsos positivos y negativos en entornos acusticos distintos al de entrenamiento; el wake_duty_cycle de 0,6488 indica que la compuerta se activa en una fraccion considerable de ventanas.
- No se especifican idiomas ni capacidades multilingues (no aplica), pero tampoco se detalla la cobertura de tipos de dron ni de condiciones ambientales.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de acceso gated y de las normativas locales sobre vigilancia acustica y privacidad.
- No se documentan requisitos de calibracion de umbrales para el esquema gated en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.2-KTA-w4-mobilenet_v2_x0_5-s7
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset asociado: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios o demos adicionales en la busqueda web realizada.
