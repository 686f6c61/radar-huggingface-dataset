# Tonic/detectonic-0.1.1-KTA-w3-ghostnet_050-s42

## Resumen

Detectonic 0.1.1 KTA w3 ghostnet_050 s42 es un modelo de clasificación de audio especializado en la detección acústica de drones en el contexto de sistemas contra-UAS (counter-UAS, c-UAS). Lo desarrolla el usuario Tonic y se distribuye como un artefacto ONNX pensado para inferencia en el borde (edge AI), no como un modelo generativo de lenguaje. Su función es doble: por un lado, actúa como "wake" o disparador acústico que decide cuándo hay presencia de dron en una ventana de audio; por otro, clasifica el sonido dentro de esa ventana.

El modelo se presenta como una revisión (0.1.1) del checkpoint base Tonic/detectonic-0.1.0-KTA, sobre el que se aplica cuantización y un ajuste específico identificado por el sufijo "w3-ghostnet_050-s42". El nombre sugiere una variante con backbone GhostNet, factor de ancho 0.50 y una semilla 42, aunque la model card no detalla la arquitectura interna. Está etiquetado con los identificadores KTA y w3, que apuntan a una configuración concreta de entrenamiento dentro de la familia Detectonic.

La relevancia de este modelo es acotada pero clara: cubre un nicho de seguridad (detección de drones por audio) con un artefacto ligero, exportado a ONNX y ejecutable con onnxruntime, lo que facilita su integración en dispositivos con recursos limitados. No es un modelo de propósito general ni compite con LLM; su interés está en pipelines de vigilancia y monitorización acústica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas sugieren backbone GhostNet con factor de ancho 0.50; sin confirmar en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de audio; trabaja sobre ventanas de 5 s según el dataset de validación) |
| Tipos de cuantizacion | No disponible (el sufijo "w3" y la referencia a "quantized" en los tags sugieren algún tipo de cuantización, sin detallar) |
| Idiomas soportados | No disponible (no es un modelo de texto; el audio de entrada no se describe por idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento. Los tags del repositorio apuntan a un modelo base Tonic/detectonic-0.1.0-KTA sobre el que se ha aplicado una cuantizacion (tag "base_model:quantized") y una configuracion identificada como "w3-ghostnet_050-s42". El sufijo "ghostnet_050" sugiere el uso de un backbone de la familia GhostNet con factor de ancho 0.50, una eleccion coherente con el objetivo de despliegue en el borde, pero la model card no lo confirma explicitamente.

El dataset declarado para la evaluacion es Tonic/unified-drone-acoustic-cuas, con una particion de validacion denominada "windows_5s", lo que indica que el modelo opera sobre ventanas de audio de 5 segundos. No se especifican el numero de horas de audio, la composicion del dataset, ni si hubo etapas de aumento de datos o ajuste fino especifico. Tampoco se documenta el uso de tecnicas como destilacion, pruning o entrenamiento contrastivo.

## Capacidades

- Deteccion acustica de presencia de drones ("wake") sobre ventanas de audio de 5 segundos.
- Clasificacion de sonido dentro de la ventana evaluada, segun la tarea declarada "Drone wake detection + sound classification".
- Inferencia en el borde mediante ONNX y onnxruntime, sin dependencia de frameworks de deep learning pesados.
- Orientado a sistemas c-UAS (counter-UAS), es decir, a la deteccion y monitorizacion de aeronaves no tripuladas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo thinking.
- No se documentan capacidades multilingues ni procesamiento de texto.

## Casos de uso

- Vigilancia perimetral acustica: el modelo se ejecuta sobre microfonos distribuidos en el perimetro de una instalacion y activa una alerta cuando detecta patrones acusticos compatibles con un dron, reduciendo el consumo energetico al no requerir analisis continuo de alta carga.
- Activacion de sensores secundarios: al funcionar como "wake", puede disparar camaras, radar o sistemas de radiofrecuencia solo cuando hay indicios acusticos, lo que ahorra ancho de banda y energia en despliegues con bateria.
- Monitorizacion en infraestructuras criticas: aeropuertos, subestaciones electricas o plantas industriales donde se quiere detectar intrusiones de drones sin desplegar equipos de radiofrecuencia costosos.
- Seguridad en eventos masivos: despliegue en nodos de borde con microfonos para detectar aproximaciones de drones en recintos temporales, con clasificacion local y sin enviar audio a la nube.
- Investigacion en bioacustica y ruido ambiental: el pipeline de clasificacion de audio puede reutilizarse para distinguir fuentes sonoras en grabaciones de campo, con el modelo como extractor o clasificador de referencia.
- Prototipado de sistemas c-UAS: al ser un artefacto ONNX ligero, sirve como bloque base en pruebas de concepto de deteccion acustica antes de invertir en modelos propietarios o hardware especializado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation (Tonic/unified-drone-acoustic-cuas) | 0.9969 |
| wake_duty_cycle | windows_5s validation (Tonic/unified-drone-acoustic-cuas) | 0.7778 |
| heldout_wake_F1 | windows_5s validation (Tonic/unified-drone-acoustic-cuas) | 0.5 |

El F1 de validacion unificada es muy alto (0.9969), pero el F1 en el conjunto heldout de wake cae a 0.5, lo que sugiere una brecha notable entre validacion y generalizacion en la tarea de disparo. El wake_duty_cycle de 0.7778 indica la proporcion de tiempo o ventanas en las que el wake se activa. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por el tamano del repositorio (0.0 GB) y el uso de ONNX con backbone ligero, se espera un consumo muy bajo, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles. El modelo esta pensado para CPU y aceleradores de borde; no se documentan requisitos de GPU dedicada.
- Cabe en GPU consumer: previsiblemente si, dado el formato ONNX y el backbone ligero, aunque no se confirma en la model card.
- Opciones de despliegue: onnxruntime (libreria declarada), con posibilidad de ejecucion en CPU, GPU o aceleradores compatibles con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion acustica de drones ni resultados de terceros que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El acceso al modelo es restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargarlo.
- El F1 en el conjunto heldout de wake (0.5) es notablemente inferior al de validacion (0.9969), lo que indica riesgo de sobreajuste o de mala generalizacion a condiciones acusticas no vistas.
- No se documentan sesgos, pero al ser un modelo de audio entrenado sobre un dataset concreto (Tonic/unified-drone-acoustic-cuas), su rendimiento puede degradarse ante ruidos de fondo, condiciones meteorologicas o tipos de dron no representados.
- No se especifican limitaciones de idioma porque no procesa texto; sin embargo, la variabilidad de entornos acusticos entre regiones y despliegues es un factor de riesgo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de acceso gated y las posibles restricciones adicionales del autor.
- El modelo no es generativo ni conversacional; no debe emplearse para tareas de texto, razonamiento o codigo.
- No hay informacion sobre calibracion de umbrales, tasas de falsos positivos ni pruebas en campo, datos criticos para produccion en seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-ghostnet_050-s42
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset de evaluacion: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web proporcionada.
