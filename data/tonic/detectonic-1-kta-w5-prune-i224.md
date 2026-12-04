# Tonic/detectonic-1-KTA-w5-prune-i224

## Resumen

detectonic-1-KTA-w5-prune-i224 es un modelo de clasificación de audio orientado a la detección acústica de drones (C-UAS, counter-unmanned aircraft systems) y a la activación por palabra clave acústica (acoustic wake). Lo publica el usuario Tonic en Hugging Face y deriva del modelo base Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7, del que hereda la arquitectura tipo SqueezeNet adaptada a espectrogramas de audio. La variante w5 hace referencia a ventanas de 5 segundos, prune indica poda de la red e i224 sugiere una entrada de 224 píxeles en la dimensión espectral o temporal.

El modelo está pensado para despliegue en el extremo (edge AI), con exportaciones a ONNX, ONNX Runtime y TFLite, y con menciones explícitas a ESP32 entre sus etiquetas. Su función es doble: detectar la firma acústica de un dron en una ventana de audio y actuar como wake word que despierte un pipeline de procesamiento mayor, reduciendo el consumo energético en dispositivos con recursos limitados.

Es relevante porque aborda un problema de seguridad con restricciones de hardware muy severas (sensores acústicos de bajo coste, microcontroladores) y porque publica métricas específicas de eficiencia energética, como el ciclo de trabajo de activación (wake duty cycle), además del F1 de clasificación. El acceso está restringido en Hugging Face y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo SqueezeNet adaptada a clasificación de audio sobre espectrogramas (heredada del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 segundos (w5) |
| Tipos de cuantizacion | pesos podados (prune); cuantizacion concreta no disponible |
| Idiomas soportados | no disponible (modelo acústico, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX, ONNX Runtime, TFLite |

## Arquitectura y entrenamiento

El modelo se basa en una red convolucional del linaje SqueezeNet, una arquitectura diseñada para minimizar el número de parámetros mediante módulos fire (convoluciones 1x1 seguidas de expansión 1x1 y 3x3). Sobre esa base, la variante KTA incorpora un módulo de activación por palabra clave (key trigger activation) que permite al modelo decidir si merece la pena procesar una ventana de audio completa, lo que explica la métrica de ciclo de trabajo de activación.

El entrenamiento se realizó sobre el dataset Tonic/unified-drone-acoustic-cuas, un corpus unificado de audio acústico de drones para aplicaciones C-UAS. El identificador prune indica que el modelo ha sido sometido a poda de pesos, presumiblemente para reducir tamaño y latencia de cara al despliegue en microcontroladores. No se dispone de información sobre el número de tokens o muestras de audio de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado adicionales. La ventana de 5 segundos (w5) y la entrada de 224 (i224) definen el preprocesado esperado: espectrogramas de 224x224 generados a partir de fragmentos de 5 segundos.

## Capacidades

- Clasificación de audio binaria o multiclase para detección de drones a partir de firma acústica.
- Activación por palabra clave acústica (acoustic wake): decide cuándo activar el pipeline completo para ahorrar energía.
- Funcionamiento en ventanas de 5 segundos con entrada tipo imagen de 224x224 (espectrograma).
- Exportación a ONNX y TFLite, lo que permite inferencia en CPU, DSP y microcontroladores.
- Orientado a despliegue en ESP32 y dispositivos de borde con memoria y cómputo muy limitados.
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales más allá del audio.
- No se documentan capacidades multilingües ni de razonamiento simbólico.

## Casos de uso

- Vigilancia perimetral antídronos en infraestructuras críticas: el modelo analiza audio ambiente en ventanas de 5 segundos y emite una alerta cuando detecta la firma acústica de un dron, con un F1 declarado de 0,996 en validación.
- Sensores de bajo consumo en campo: gracias al mecanismo de wake, el dispositivo solo activa el procesamiento completo cuando el modelo detecta un posible evento, reduciendo el ciclo de trabajo al 65 % según la métrica declarada.
- Nodos de detección en ESP32: la exportación a TFLite y la poda permiten ejecutar la inferencia en microcontroladores conectados a micrófonos MEMS, sin necesidad de GPU.
- Redes distribuidas de sensores acústicos: múltiples nodos desplegados en un perímetro envían solo las ventanas positivas a un servidor central, lo que reduce el ancho de banda y el consumo.
- Prototipado rápido de sistemas C-UAS: al estar en ONNX Runtime, se puede integrar en pipelines de Python o C++ para validar la detección antes de portar el modelo al hardware final.
- Investigación en clasificación de audio: sirve como baseline ligero para comparar técnicas de poda y cuantización en tareas de detección acústica de drones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| F1 unificado de validación (unified_val_F1) | Tonic/unified-drone-acoustic-cuas, windows_5s validation | 0,996 |
| Ciclo de trabajo de activación (wake_duty_cycle) | Tonic/unified-drone-acoustic-cuas, windows_5s validation | 0,6502 |
| F1 en wake retenido (heldout_wake_F1) | Tonic/unified-drone-acoustic-cuas, windows_5s validation | 0 |

El valor 0 en heldout_wake_F1 es especialmente relevante: indica que el modelo no generaliza la detección de activación a datos retenidos, pese al alto F1 de clasificación. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el linaje SqueezeNet y la poda, el modelo es muy ligero y probablemente se ejecute en CPU sin GPU.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU consumer (RTX 3060 o superior) podría ejecutarlo con holgura si se despliega en servidor.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el tamaño reducido del linaje SqueezeNet; el dato exacto de parámetros no está disponible.
- Despliegue: ONNX Runtime, TFLite, y potencialmente TensorFlow Lite Micro para ESP32; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el ciclo de trabajo de activación del 65 % sugiere que el modelo evita procesar aproximadamente un tercio de las ventanas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el propio modelo base Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7 es la alternativa más directa, con ventana de 3 segundos y menor poda, pero no se han publicado sus métricas en esta ficha. No disponible para el resto de comparaciones.

## Limitaciones y advertencias

- El F1 en wake retenido (heldout_wake_F1) es 0, lo que indica una generalización nula del mecanismo de activación a datos no vistos; no debe asumirse que el wake funcione fuera del conjunto de validación.
- El F1 de 0,996 está declarado por el autor y marcado como no verificado; conviene reproducirlo antes de usarlo en producción.
- El modelo está entrenado sobre un dataset concreto de audio de drones; su comportamiento ante otros tipos de dron, ruido ambiental o condiciones meteorológicas distintas no está documentado.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la auditoría independiente.
- La licencia apache-2.0 permite uso comercial, pero al derivar de un modelo base conviene revisar las condiciones del modelo original.
- No se documentan sesgos, pero al ser un modelo acústico pueden existir sesgos hacia las condiciones de grabación del dataset de entrenamiento.
- Riesgo de falsos positivos y negativos en entornos con ruido acústico intenso; el ciclo de trabajo del 65 % implica que un 35 % de las ventanas no se procesan, lo que puede suponer eventos perdidos.
- No apto para tareas de texto, razonamiento, código ni visión; su alcance es exclusivamente la clasificación de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-1-KTA-w5-prune-i224
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-squeezenet1_1-s7
- Dataset: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web realizada.
