# SilenceKatharos/pianohear

## Resumen

pianohear es un sistema de transcripcion y deteccion de notas de piano en tiempo real que escucha las teclas pulsadas a traves de un unico microfono. Lo desarrolla el autor independiente SilenceKatharos y se publica bajo licencia MIT en Hugging Face, con dos variantes: `standard` (version 2.1.0, 271.492 parametros) y `small` (version 2.0.0, 31.492 parametros).

El modelo esta orientado a una tarea de clasificacion de audio (deteccion de onsets y notas) y se distribuye en formato ONNX con pesos de 1,1 MB (`standard`) y 0,13 MB (`small`), lo que permite ejecucion local en dispositivo sin servidor. Segun la model card, `standard` alcanza un F1 en directo de 90,4 frente a 88,1 de `small`, y una latencia habitual de 0,09 s en grabaciones limpia de piano real. La relevancia actual radica en que compite con transcritores establecidos (ByteDance, Transkun, Basic Pitch) con un modelo de tamanio inferior a 300.000 parametros, apto para aplicaciones interactivas de bajo coste.

No se especifican detalles de longitud de contexto, idiomas ni arquitectura interna en la informacion disponible; la model card se centra en metricas de acierto por tipo de evento musical y en comparativas de rendimiento en directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal para deteccion de onsets/notas de piano; formato de despliegue ONNX) |
| Parametros totales | 271.492 (`standard`, v2.1.0); 31.492 (`small`, v2.0.0) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; pesos de 1,1 MB y 0,13 MB) |
| Idiomas soportados | no disponibles (entrada de audio musical; no aplica idioma natural) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura concreta del modelo (tipo de red, capas, mecanismo de atencion o procesado de audio). Se sabe que se despliega en formato ONNX, que recibe audio de un microfono y devuelve las notas pulsadas a partir de la senal waveform, y que implementa dos modos de operacion: "listening freely" (sin partitura) y "score known" (con indicacion previa de las notas esperadas).

Sobre el entrenamiento, la model card indica que las metricas se midieron en dos pianos nunca vistos en entrenamiento, a traves de salas y microfonos simulados, lo que implica algun grado de aumento de datos acusticos y validacion con dominios nuevos. La ficha de Hugging Face declara `openslr/librispeech_asr` y `facebook/multilingual_librispeech` como datasets asociados, aunque no se detalla la composicion ni el numero de tokens/ejemplos usados. No se menciona RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Deteccion de notas individuales de piano: 99,5% en `standard` y 98,8% en `small` escuchando libremente.
- Deteccion de acordes de dos y tres notas: 99,4% y 97,2% (`standard`) respectivamente.
- Deteccion de acordes de cuatro notas: 64,5% en `standard` y 58,1% en `small` en modo libre; 85,3% y 81,0% con partitura conocida.
- Deteccion con dos manos (una nota o acorde en la izquierda, una nota en la derecha): 87,7% (`standard`) y 77,2% (`small`) en modo libre.
- Deteccion de notas incorrectas: 98,1% (`standard`) y 93,9% (`small`) en modo libre.
- Modo "score known", en el que la aplicacion indica las notas esperadas para mejorar el reconocimiento.
- Baja tasa de falsos positivos: 1,3% (`standard`) y 2,6% (`small`) en modo libre; 0,2% en ambos con partitura.
- Ejecucion local sin servidor y baja latencia (0,09 s habitual en piano real bien grabado).
- No dispone de generacion de texto, codigo, tool calling, capacidades de agentes, vision ni audio de habla, segun la informacion disponible.

## Casos de uso

- Práctica de piano en tiempo real: el modelo escucha al instrumentista por un unico microfono y detecta las notas para evaluar aciertos y errores con 98,1% de deteccion de fallos en `standard`; su latencia de 0,09 s permite retroalimentacion inmediata sin servidor.
- Aplicacion de seguimiento de partitura: el modo "score known" usa las notas esperadas para subir el acierto de acordes de cuatro notas del 64,5% al 85,3%, util en aplicaciones que muestran la partitura y validan cada compas.
- Tutor de lectura musical a dos manos: el modelo cubre escenarios de mano izquierda mas derecha con 87,7% (`standard`), lo que permite senalar los pasajes problematicos en ejercicios de piano a dos manos.
- Transmision de partituras a partir de sesiones de piano: en modo libre el modelo detecta notas individuales con 99,5% y acordes de dos con 99,4%, suficiente para capturar digitalmente interpretaciones informales en aplicaciones de notacion.
- Control de aplicaciones musicales en dispositivo: los pesos ocupan 1,1 MB en ONNX, por lo que puede integrarse en aplicaciones de musica para movil o escritorio que convierten pulsaciones de piano en eventos MIDI o disparan sonidos sin conexión.
- Analisis de grabaciones de aula o conservatorio: el modelo fue medido con salas y microfonos simulados y pianos no vistos, lo que sugiere robustez razonable frente a variaciones acusticas en entornos de practica.
- Sistemas de gamificacion musical: el modelo reporta notas acierto/fallo y la tasa de falsos positivos (1,3%), datos directos para puntuar ejercicios e incentivar la practica.

## Benchmarks y rendimiento

Metricas declaradas en la model card (modo libre y con partitura conocida; porcentaje de acierto):

| Evento | Libre, `standard` | Libre, `small` | Partitura, `standard` | Partitura, `small` |
|---|---:|---:|---:|---:|
| Nota individual | 99,5% (5.739/5.769) | 98,8% (1.890/1.913) | 99,8% | 99,7% |
| Acorde de 2 notas | 99,4% (615/619) | 99,1% (211/213) | 100% | 100% |
| Acorde de 3 notas | 97,2% (950/977) | 97,2% (313/322) | 99,0% | 99,1% |
| Acorde de 4 notas | 64,5% (399/619) | 58,1% (122/210) | 85,3% | 81,0% |
| Dos manos | 87,7% (1.042/1.188) | 77,2% (308/399) | 92,9% | 86,5% |
| Todas los acordes y dos manos | 88,3% (3.006/3.403) | 83,4% (954/1.144) | 94,6% | 91,5% |
| Notas erróneas detectadas | 98,1% (527/537) | 93,9% (168/179) | 93,1% | 90,5% |
| Falsos positivos (menor es mejor) | 1,3% (116/9.172) | 2,6% (80/3.057) | 0,2% | 0,2% |

F1 en directo (frente a otros detectores): `standard` 90,4; `small` 88,1. La model card cita comparación con ByteDance, Transkun y Basic Pitch, pero no detalla sus cifras concretas en la informacion disponible. Latencia habitual en piano real bien grabado: 0,09 s. Validacion realizada en dos pianos no vistos en entrenamiento con salas y microfonos simulados (`small` medido en uno de cada tres escenarios).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por tamano (1,1 MB `standard`, 0,13 MB `small` en ONNX) el modelo cabe en cualquier CPU o GPU moderna.
- GPU recomendadas: no especificadas; no requiere GPU dedicada.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo; incluso en CPU y en dispositivos de borde, dado el tamano de los pesos.
- Opciones de despliegue: ONNX Runtime en local; la libreria declarada es `pianohear`, con despliegue en dispositivo sin servidor. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo de audio).
- Latencia y throughput estimados: 0,09 s de retardo habitual en piano real bien grabado (`standard`). No se proporciona throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | F1 en directo | Contexto/idiomas |
|---|---|---:|---|---:|---|
| pianohear `standard` | 271.492 | ONNX (1,1 MB) | MIT | 90,4 | no disponible |
| pianohear `small` | 31.492 | ONNX (0,13 MB) | MIT | 88,1 | no disponible |
| ByteDance | no disponible | no disponible | no disponible | inferior a `standard` (segun model card, sin cifra) | no disponible |
| Transkun | no disponible | no disponible | no disponible | inferior a `standard` (segun model card, sin cifra) | no disponible |
| Basic Pitch | no disponible | no disponible | no disponible | inferior a `standard` (segun model card, sin cifra) | no disponible |

Comparativa parcial basada unicamente en la declaracion de la model card de que `standard` queda por delante de ByteDance, Transkun y Basic Pitch en el F1 en directo; los datos cuantitativos de esos modelos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los acordes de cuatro notas son el punto debil: 64,5% (`standard`) y 58,1% (`small`) en modo libre, e incluso con partitura desciende al 85,3% y 81,0%.
- Regresiones respecto a versiones anteriores: con partitura, `standard` detecta menos notas erroneas (93,1% frente a 95,9%); en modo libre, `small` genera mas falsos positivos (2,6% frente a 1,2%) y detecta menos notas erroneas (93,9% frente a 96,1%).
- Validacion basada en pianos y salas/microfonos simulados; el rendimiento real puede variar en condiciones acusticas distintas.
- El modelo se centra en piano, no en otros instrumentos ni en reconocimiento de voz.
- Riesgo de alucinacion entendido como falsos positivos: 1,3% (`standard`) y 2,6% (`small`) en modo libre.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales en la informacion disponible.
- No se dispone de informacion sobre sesgos, idiomas ni datos de entrenamiento detallados.
- Uso previsto probablemente orientado a aplicaciones musicales interactivas; revisar el CHANGELOG del repositorio antes de actualizar versiones, dada la existencia de regresiones documentadas.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/SilenceKatharos/pianohear)
- [Repositorio GitHub (CHANGELOG y lista de versiones)](https://github.com/SilenceKatharos/pianohear/blob/main/CHANGELOG.md#models)
- [Dataset openslr/librispeech_asr](https://huggingface.co/datasets/openslr/librispeech_asr)
- [Dataset facebook/multilingual_librispeech](https://huggingface.co/datasets/facebook/multilingual_librispeech)
