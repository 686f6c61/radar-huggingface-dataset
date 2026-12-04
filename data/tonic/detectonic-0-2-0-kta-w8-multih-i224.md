# Tonic/detectonic-0.2.0-KTA-w8-multih-i224

## Resumen

Detectonic 0.2.0 KTA w8 multih i224 es un clasificador de audio especializado en deteccion acustica de drones y en deteccion de palabras de activacion (wake words), desarrollado por Tonic dentro de su familia Detectonic orientada a sistemas C-UAS (counter-unmanned aircraft systems). El modelo parte de la version w7 del mismo pipeline y se distribuye como un artefacto cuantizado a 8 bits (w8) exportado a ONNX y TFLite, pensado para ejecucion en el borde (edge AI), incluyendo plataformas del tipo ESP32. La variante "multih" hace referencia a una configuracion multi-cabecera, y "i224" a una ventana de entrada de 224 muestras o unidades de analisis.

El modelo resuelve un problema concreto: clasificar fragmentos de audio para distinguir presencia de dron frente a ruido de fondo, ademas de un canal de activacion acustica que reduce el consumo energetico al mantener el sistema en modo escucha de bajo coste. Es relevante porque demuestra que tareas de vigilancia acustica pueden desplegarse en microcontroladores y dispositivos de bajo consumo, sin depender de GPUs ni de conectividad a la nube.

La informacion publica disponible es limitada: el repositorio figura con 0 GB de tamano declarado, sin descargas ni interacciones, acceso restringido (gated) y sin model card detallada mas alla del model-index de benchmarks. No se dispone de datos sobre arquitectura interna, numero de parametros ni composicion exacta del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio; inferencia via onnxruntime) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 5 s en validacion; entrada i224) |
| Tipos de cuantizacion | w8 (8 bits) como variante publicada; existe base w7 |
| Idiomas soportados | no disponible (modelo acustico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y TFLite (runtime onnxruntime) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna en la informacion disponible. Los metadatos indican un modelo de clasificacion de audio con multiples cabeceras ("multih"), entrenado sobre los datasets Tonic/unified-drone-acoustic-cuas-v2 y Tonic/unified-drone-acoustic-cuas-v2p1, y derivado del modelo Tonic/detectonic-0.2.0-KTA-w7-multih-i224 mediante cuantizacion a 8 bits. La validacion reportada se realiza sobre ventanas de 5 segundos del conjunto v2p1.

La innovacion principal declarada es la doble funcion: deteccion de dron y wake word acustica en un mismo artefacto, con una metrica explicita de ciclo de trabajo de activacion (wake_duty_cycle) que mide la fraccion de tiempo que el sistema permanece activo. El objetivo es habilitar despliegues en ESP32 y otros dispositivos de borde. No se especifican numero de tokens de audio, composicion del dataset, ni si hubo etapas de ajuste fino supervisado adicionales.

## Capacidades

- Clasificacion de audio binaria/multiclase para deteccion de presencia de dron en fragmentos de 5 segundos.
- Deteccion de palabra de activacion acustica (acoustic wake) como etapa previa de bajo consumo.
- Salida multi-cabecera ("multih"): varias cabezas de clasificacion sobre una misma representacion de entrada.
- Ejecucion en el borde: exportacion a ONNX y TFLite, compatible con onnxruntime y microcontroladores tipo ESP32.
- Operacion cuantizada a 8 bits para reducir huella de memoria y coste computacional.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling.
- No se documenta soporte multilingue (el modelo opera sobre senal acustica, no sobre texto).

## Casos de uso

- Vigilancia perimetral antridron en instalaciones criticas: el modelo clasifica ventanas de 5 s de audio de microfonos distribuidos y activa alertas cuando detecta firma acustica de dron, con la ventaja de funcionar en dispositivos de bajo consumo sin enviar audio a la nube.
- Nodos de sensores en ESP32 para redes de deteccion distribuida: al estar exportado a TFLite y cuantizado a 8 bits, puede ejecutarse en microcontroladores que alimentan una malla de sensores acusticos con consumo energetico minimo.
- Activacion por voz en dispositivos empotrados: la cabeza de wake word permite despertar el sistema solo ante una palabra clave, reduciendo el ciclo de trabajo (reportado en 0,6917) y el gasto de bateria.
- Monitorizacion de ruido en entornos urbanos o aeroportuarios: clasificacion continua de audio ambiental para detectar sobrevuelos no autorizados y generar registros temporales.
- Prototipado rapido en pipelines ONNX: integracion en servicios Python con onnxruntime para validar umbrales de deteccion antes de portar el modelo al hardware final.
- Investigacion en C-UAS acustico: uso como linea base reproducible (licencia Apache 2.0) para comparar tecnicas de deteccion de drones en entornos con ruido.
- Sistemas de seguridad en interiores con restricciones de privacidad: procesamiento local del audio sin transmision, adecuado para entornos donde no se permite enviar senal a servidores externos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente), sobre validacion de ventanas de 5 s del dataset Tonic/unified-drone-acoustic-cuas-v2p1:

| Metrica | Valor | Verificado |
|---|---|---|
| unified_val_F1 | 0,9977 | No |
| wake_duty_cycle | 0,6917 | No |
| heldout_wake_F1 | 0 | No |

El valor de heldout_wake_F1 igual a 0 es una senal de alarma: sugiere que la cabeza de wake word no generaliza al conjunto reservado, pese al alto F1 agregado. No se han publicado otros resultados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el formato (ONNX/TFLite, w8) el modelo esta disenado para ejecucion en CPU y microcontroladores, no para GPU.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU moderna puede ejecutar la version ONNX, pero no es el objetivo del artefacto.
- Compatibilidad con GPU de consumo: irrelevante para el diseno; el destino son dispositivos de borde como ESP32.
- Opciones de despliegue: onnxruntime (libreria declarada), TFLite (runtime de microcontroladores), y potencialmente conversiones a otros runtimes de borde.
- Latencia y throughput: no disponibles. El ciclo de trabajo de activacion reportado (0,6917) es la unica referencia energetica publicada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (deteccion acustica de drones en el borde) con parametros, contexto o licencia verificables. La busqueda web realizada no devolvio resultados relacionados con el modelo ni con alternativas tecnicas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- El repositorio declara 0 GB de tamano con 0 descargas y 0 likes, lo que impide verificar el contenido real de los artefactos.
- heldout_wake_F1 = 0: la cabeza de wake word parece no generalizar fuera del conjunto de validacion; no debe asumirse su fiabilidad en produccion sin validacion propia.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente.
- No hay model card detallada: se desconoce la composicion del dataset, los sesgos acusticos (tipos de dron, entornos, microfonos) y el dominio de entrenamiento.
- Riesgo de falsos positivos y negativos en entornos con ruido no representado en el dataset; se recomienda calibracion por emplazamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset subyacente limita la evaluacion de riesgos legales y de privacidad en grabacion de audio.
- No apto para tareas de texto, vision ni razonamiento; su uso esta acotado a clasificacion acustica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.2.0-KTA-w8-multih-i224
- Modelo base: https://huggingface.co/Tonic/detectonic-0.2.0-KTA-w7-multih-i224
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2
- Dataset de entrenamiento (v2p1): https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas-v2p1
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web realizada.
