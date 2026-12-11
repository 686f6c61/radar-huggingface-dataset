# Stavion-Colquitt/DAW_Vocal_Denoiser_v1c

## Resumen

DAW Vocal Denoiser v1c es un modelo de reduccion de ruido y mejora de voz cantada disenado para produccion musical en estaciones de trabajo de audio digital (DAW). Lo desarrolla Stavion-Colquitt, un autor independiente, y se distribuye en formato ONNX con licencia MIT. El modelo resuelve el problema de eliminar ruido de fondo en tomas vocales manteniendo la naturalidad de la senal, con un enfoque causal y de baja latencia que permite su uso en tiempo real dentro de un flujo de produccion musical.

Tecnicamente es una red neuronal pequena (1,25 millones de parametros) que opera a 48 kHz en mono, con una latencia algoritmica de 10 ms gracias a ventanas de analisis de 32 ms y sintesis de 10 ms con salto de 5 ms. Su consumo en CPU es de aproximadamente 0,24 ms por bloque de 5 ms en ONNX Runtime sobre CPU de escritorio, lo que da un factor de tiempo real de 0,048. La version 1c se distingue de la v1 por un reentrenamiento con aproximadamente cuatro veces mas grabaciones vocales del propio autor, buscando especializarse en su voz, microfonos y salas.

La relevancia de esta ficha radica en que es un ejemplo de modelo de audio de dominio muy especifico, con evaluacion honesta de limitaciones (incluida una fuga de datos de entrenamiento documentada) y metricas objetivas publicadas (SI-SDR, SDR, PESQ-WB, ViSQOL, FAD-MERT). No es un modelo de lenguaje ni un modelo multimodal general, sino una herramienta de procesado de audio orientada a un caso de uso concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal causal para mejora de voz (detalle de capas no disponible; se menciona GRU en la version v1b) |
| Parametros totales | 1,25 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesado por bloques de 5 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (procesa audio, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (exportado desde PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red causal de mejora de voz que procesa audio a 48 kHz en mono con ventanas de analisis de 32 ms, sintesis de 10 ms y salto de 5 ms, lo que produce una latencia algoritmica de 10 ms. La model card menciona que la version v1b emplea una GRU de mayor tamano, lo que sugiere que la familia de modelos se basa en capas recurrentes, aunque la arquitectura exacta de v1c no se detalla en la informacion disponible. El modelo se exporta a ONNX con una paridad respecto a PyTorch de 113,6 dB.

El entrenamiento combino aproximadamente 39 minutos de tomas vocales propias del autor (8 canciones) con el dataset de canto VocalSet (CC BY 4.0), voz limpia y ruido del DNS Challenge, y simulacion de sangrado de auriculares. La version 1c anadio 1.246 tomas vocales propias adicionales (163,7 minutos de canto de 30 canciones), alcanzando unos 202 minutos de datos propios en 38 canciones. El entrenamiento total fue de 108.779 pasos (47.079 en la ejecucion principal mas 61.700 en una extension con recalentamiento a 3e-4 y decaimiento coseno hasta 1e-5) sobre una RTX 2060. No se menciona uso de RLHF ni DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Reduccion de ruido en tomas vocales cantadas, preservando la naturalidad de la voz.
- Procesado en tiempo real con latencia algoritmica de 10 ms.
- Funcionamiento causal, apto para integracion en cadenas de audio en vivo dentro de una DAW.
- Procesado a 48 kHz en mono.
- Pasa tomas limpias practicamente sin alteracion (SI-SDR de paso directo de 51,1 dB en v1c final).
- Exportacion a ONNX para despliegue en CPU de escritorio con bajo coste computacional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Limpieza de tomas vocales en produccion musical: el modelo elimina ruido de fondo de grabaciones de estudio o domésticas antes de la mezcla, con latencia de 10 ms que permite monitorizacion en tiempo real dentro de la DAW.
- Seguimiento en directo con monitoreo: al ser causal y consumir 0,24 ms por bloque de 5 ms, puede insertarse en una cadena de audio en vivo sin introducir latencia perceptible.
- Preprocesado antes de afinacion o compresion: una toma vocal ya limpia mejora la eficacia de procesos posteriores como autotune o dinamica.
- Restauracion de grabaciones con ruido de fondo: util para recuperar tomas antiguas o grabadas en entornos no tratados acusticamente.
- Reduccion de sangrado de auriculares: el entrenamiento incluye simulacion de bleed, por lo que puede atenuar la senal de monitores que se cuela en el microfono.
- Procesado por lotes en CPU: al ser un modelo pequeno en ONNX, puede ejecutarse en servidores sin GPU para limpiar bibliotecas de tomas vocales.
- Integracion en herramientas de codigo abierto: la licencia MIT permite incorporarlo en plugins o pipelines propios sin restricciones de uso comercial.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (180 clips ruidosos mas 20 clips limpios de paso directo), con mezcla de ruido del split de desarrollo a 0-40 dB SNR y semilla fija:

| Version | SI-SDR (dB) | SDR (dB) | PESQ-WB | ViSQOL | FAD-MERT (menor mejor) | Paso directo limpio SI-SDR (dB) |
|---|---|---|---|---|---|---|
| Entrada ruidosa | 19,04 | 19,02 | 2,37 | 3,53 | 1,732 | |
| v1 | 22,95 | 23,70 | 3,05 | 3,97 | 0,419 | 45,6 |
| v1c tras ejecucion principal (47k pasos) | 23,05 | 23,65 | 2,97 | 3,96 | 0,513 | 50,3 |
| v1c final (108.779 pasos) | 23,27 | 23,85 | 3,03 | 3,98 | 0,485 | 51,1 |

Comparacion por voz, v1c final frente a v1 (pareado, media mas menos IC del 95 por ciento):

| Voz | SI-SDR (dB) | SDR (dB) | PESQ-WB | ViSQOL |
|---|---|---|---|---|
| Voz del autor (86 clips) | +0,95 ± 0,67 | +0,62 ± 0,57 | +0,02 ± 0,02 | +0,03 ± 0,02 |
| Otras voces, VocalSet (94 clips) | -0,27 ± 0,27 | -0,29 ± 0,24 | -0,05 ± 0,02 | -0,02 ± 0,04 |

En el conjunto de desarrollo, v1c alcanza una ganancia de SI-SDR de +2,57 dB frente a +2,39 dB de v1, con el mismo numero de pasos. La model card advierte de una fuga de datos de entrenamiento detectada el 25 de noviembre de 2026: aproximadamente 334 de los 360 archivos de los dos cantantes de test de VocalSet acabaron en el lado de entrenamiento, por lo que la mitad VocalSet del test no era completamente no vista. Un reentrenamiento sin esa copia (v1_clean) mostro cambios de -0,15 ± 0,24 dB en SI-SDR, sin evidencia medible de inflacion de resultados, aunque solo se reentreno v1 y con una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU el modelo es muy pequeno (1,25 M de parametros) y cabe en cualquier GPU moderna, aunque no se publican requisitos especificos de VRAM.
- GPU recomendadas: el entrenamiento se realizo en una RTX 2060; para inferencia no se requiere GPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, aunque el despliegue recomendado es en CPU.
- Opciones de despliegue: ONNX Runtime en CPU de escritorio (0,24 ms por bloque de 5 ms, factor de tiempo real 0,048); el modelo se exporta desde PyTorch.
- Latencia y throughput: latencia algoritmica de 10 ms; factor de tiempo real de 0,048 en CPU de escritorio, lo que deja margen amplio para procesado en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DAW Vocal Denoiser v1c | 1,25 M | no aplica (audio por bloques) | MIT | Hugging Face, ONNX | Especializado en la voz del autor; mejor en sus tomas, ligeramente peor en otras voces |
| DAW Vocal Denoiser v1b | mayor que v1c (GRU mas grande) | no aplica | MIT | Hugging Face | Mejor precision segun la model card |
| DAW Vocal Denoiser v1d | no disponible | no aplica | MIT | Hugging Face | Lookahead de 5 ms, misma calidad con la mitad de CPU |
| DAW Vocal Denoiser v1 | 1,25 M | no aplica | MIT | Hugging Face, GitHub | Mejor opcion generalista para otras voces |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para una comparacion cuantitativa mas amplia.

## Limitaciones y advertencias

- Fuga de datos de entrenamiento documentada: parte de los cantantes de test de VocalSet estaban en el conjunto de entrenamiento, lo que afecta a la mitad VocalSet de la evaluacion; el autor la documenta y mitiga parcialmente con un reentrenamiento de control.
- Especializacion excesiva: v1c mejora en la voz del autor pero empeora ligeramente en otras voces (-0,27 dB de SI-SDR en VocalSet frente a v1), por lo que para uso generalista se recomienda v1.
- Riesgo de sobreajuste a microfonos, salas y estilo vocal concretos del autor.
- Solo procesa audio mono a 48 kHz; no soporta otros formatos o frecuencias de muestreo de forma nativa.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, codigo ni tool calling.
- La licencia MIT permite uso comercial sin restricciones, pero el dataset VocalSet subyacente tiene licencia CC BY 4.0 y debe respetarse si se redistribuyen datos derivados.
- La validacion se limita a un unico reentrenamiento y una sola semilla, por lo que no puede descartarse un efecto pequeno de la fuga.
- No se publican datos de cuantizacion ni de rendimiento en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1c
- Version v1b: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1b
- Version v1d: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1d
- Demo A/B en vivo: https://huggingface.co/spaces/Stavion-Colquitt/Realtime_Denoisers
- Repositorio GitHub: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser
- Codigo y metricas de v1c: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser/tree/main/versions/v1c
- Auditoria de la fuga de datos: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser#known-issue-a-training-data-leak-and-how-big-it-was
- Tablero del proyecto: https://github.com/users/Stavion-Colquitt/projects/2
