# tarat122/spiking-timestral

## Resumen

Spiking Timestral es una conversión del modelo de series temporales Timestral-28M de Mistral AI en una red neuronal spiking (SNN) con neuronas de acumulación de carga, orientada a inferencia de bajo consumo en FPGA. El autor es tarat122 y el checkpoint conserva los 28,09 M de parámetros del modelo original, pero sustituye las activaciones SwiGLU por una ReLU con umbral aprendido y añade acumuladores integra-and-fire en las proyecciones de atención y en la entrada del MLP.

El problema que aborda es el coste energético de la inferencia densa en forecasting de series temporales: al explotar la dispersión (aproximadamente el 81% de las neuronas ocultas del MLP son exactamente cero) y los eventos graduados, reduce un 34% las multiplicaciones-suma y un 28% el tráfico DDR3 frente a un gemelo denso ejecutado en el mismo motor. Sobre una Sipeed Tang Primer 20K (Gowin GW2A-18, 48 multiplicadores hardware, 128 MB DDR3) logra 414/414 series exactas bit a bit frente a la referencia entera, con una mediana de 363 ms por actualización.

Es relevante ahora porque demuestra que un modelo fundacional de series temporales puede ejecutarse de forma bit-exacta en hardware de unos 30 dólares con un consumo estimado de 0,8 W, abriendo la puerta a forecasting en el borde sin GPU. El contexto está limitado a 1.024 puntos y el modelo es de un solo flujo: la ventaja desaparece al batchear muchas series.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención softmax y MLP disperso (ReLU con umbral aprendido) más neuronas de carga integra-and-fire; conversión del modelo Timestral-28M |
| Parametros totales | 28,09 M |
| Parametros activos | No aplica (no es MoE); ~19% de neuronas ocultas del MLP activas, ~60% de neuronas emiten por actualización |
| Longitud de contexto | 1.024 puntos (K/V cache acotada a ese contexto) |
| Tipos de cuantizacion | 10 bits en valores, 8 bits en pesos, calibrados sin entrenamiento; por debajo de 8 bits (4, 5, 6) se pierde precisión |
| Idiomas soportados | No disponible (modelo de series temporales, no lingüístico) |
| Licencia | Modified MIT de Mistral AI (modified-mit-mistral), con restricción de ingresos y aviso de atribución "2026 - Mistral AI" |
| Formato de pesos | `.pt` y `.safetensors` (mismos tensores, pronósticos idénticos) |

## Arquitectura y entrenamiento

El modelo parte de Timestral-28M y se convierte en una SNN real mediante destilación: el SwiGLU original se reemplaza por una compuerta con umbral aprendido de la forma `gate · ReLU(up − τ)`, lo que deja aproximadamente el 81% de las neuronas ocultas del MLP en cero exacto y evita la lectura de sus pesos. Sobre las proyecciones de atención y la entrada del MLP se colocan neuronas de carga (acumuladores integra-and-fire) con umbrales aprendidos: los cambios subumbral se acumulan y disparan al cruzar el umbral, de modo que no se pierde información en series lentas o repetitivas. Cada neurona emite como máximo un evento por actualización con su cambio de 10 bits, y el replay de eventos es bit-exacto con la referencia entera.

El checkpoint contiene los pesos del MLP disperso, los pasos de entrada de 10 bits y los pasos de pesos de 8 bits de las 69 matrices de pesos interiores, además de 57 umbrales de carga aprendidos. La calibración de cuantización se realiza sin entrenamiento. La atención es softmax con caché K/V acotada a los 1.024 puntos de contexto. El autor no detalla en la información disponible el volumen de tokens ni la composición exacta del dataset de destilación; el repositorio remite a `docs/TRAINING.md` para la receta completa. La imagen de FPGA se compiló con el compilador propio `snn2chip` (no liberado) y Gowin EDA.

## Capacidades

- Forecasting de series temporales multivariantes: salida de cuantiles con forma `[series, variates, horizonte, 21 niveles de cuantil]`.
- Predicción probabilística mediante 21 niveles de cuantil por paso y variate.
- Ejecución en streaming con neuronas de carga, con replay de eventos bit-exacto frente a la referencia entera.
- Inferencia de bajo consumo en FPGA (Sipeed Tang Primer 20K) además de ejecución en CPU en punto flotante con los códigos enteros.
- Dispersión explotable: omisión de lecturas de pesos de neuronas inactivas (aproximadamente el 61% de lecturas interiores frente al denso).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo especializado en series temporales, no un LLM de propósito general.
- Capacidades multilingües: no disponibles (no procesa texto).

## Casos de uso

- Monitorización industrial en el borde: desplegar el modelo en una FPGA de bajo coste junto a sensores para predecir variables de proceso con 1.024 puntos de histórico y un consumo estimado de 0,8 W, sin depender de conectividad ni de GPU.
- Predicción de demanda energética por serie: usar la salida de 21 cuantiles para dimensionar intervalos de confianza en la planificación de carga, ejecutando una serie cada vez en el hardware embebido.
- Mantenimiento predictivo de maquinaria: ingerir series de vibración o temperatura y pronosticar el horizonte con cuantiles para disparar alertas tempranas en el propio dispositivo.
- Forecasting financiero de alta frecuencia en un solo flujo: la ventana de 1.024 puntos y la latencia mediana de 363 ms por actualización encajan en actualizaciones periódicas de una serie concreta.
- Investigación en computación neuromórfica: servir como banco de pruebas reproducible de conversión de transformers a SNN con neuronas de carga, comparando el gemelo denso y el spiking sobre el mismo motor.
- Agricultura y medio ambiente: predicción de variables meteorológicas o de humedad de suelo en estaciones remotas alimentadas por batería o panel solar, donde el consumo por pronóstico es el factor limitante.
- Prototipado de aceleradores: usar el modelo y sus logs de placa como referencia para validar compiladores de SNN a FPGA y comparar exactitud bit a bit frente a la implementación entera.

## Benchmarks y rendimiento

| Metrica | Timestral-28M original | Spiking Timestral |
|---|---|---|
| `fev-bench` (100 tareas), skill / rank de 53 | 0,484 / 12º | 0,474 / 18º |
| Neuronas ocultas del MLP activas | 100% | ~19% |
| Lecturas de pesos interiores por actualización | 75,6 M | 46,1 M (~61%) |
| Neuronas que emiten por actualización | 100% | ~60% |
| M4-hourly, 414 series, error vs original | 1,00 | 1,067 (todo entero: 1,069) |
| Dev set, 7 tareas, error vs original | 1,00 | 1,034 |
| Energía por actualización (estimación a 45 nm) | 12,2 mJ | 7,5 mJ |

| Metrica en Tang Primer 20K | Gemelo denso (sim.) | Spiking (sim.) | Spiking (placa) |
|---|---|---|---|
| Tiempo de chip por actualización en caliente | 487,8 ms | 378,1 ms (1,29×) | 363 ms mediana (2.898 actualizaciones) |
| Tiempo de chip, percentil 5-95 | — | — | 354-370 ms |
| Tiempo total con UART a 3 Mbaud | — | — | 397-398 ms mediana |
| Multiplicaciones-suma interiores por actualización | 151,3 M | 100,6 M (−34%) | — |
| Lectura DDR3 por actualización | 180,1 MB | 129,4 MB (−28%) | — |
| Exactitud M4-hourly | — | — | 414/414, 0 bytes discrepantes |

El motor corre a 66 MHz, el controlador DDR3 a 96,75 MHz y la E/S DDR3 a 387 MHz. La energía de placa (≈0,8 W, unas 19× menos energía por pronóstico en streaming que una RTX 2080 Ti con batch 1) es una estimación a partir del informe de potencia de Gowin y la hoja de datos de la DDR3, no una medida con vatímetro.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,2 GB en el repositorio; en CPU o FPGA no requiere VRAM. En GPU, el modelo cabe holgadamente en cualquier tarjeta con más de 1 GB, aunque el autor advierte que un GPU gana en velocidad y energía por pronóstico cuando se batchean series.
- GPU recomendadas: no hay requisitos publicados; el modelo está pensado para CPU y FPGA. Para ejecución en GPU, cualquier tarjeta moderna (RTX 4090, A100, H100) es sobredimensionada para 28 M de parámetros.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual; también en CPU.
- FPGA validada: Sipeed Tang Primer 20K (Gowin GW2A-18, 48 multiplicadores hardware, 128 MB DDR3), con imagen compilada mediante Gowin EDA y el compilador `snn2chip` (no liberado).
- Opciones de despliegue: ejecución en CPU vía el paquete `timestral` y `load_student` (Python ≥ 3.12); streaming con neuronas de carga y referencia entera (`sf.f28`) documentados en el repositorio; imagen de FPGA no publicada.
- Latencia y throughput: 363 ms de mediana por actualización en caliente en placa (354-370 ms entre percentiles 5 y 95), 397-398 ms incluyendo UART a 3 Mbaud; 1,29× más rápido que el gemelo denso en simulación. Un solo flujo a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spiking Timestral (este) | 28,09 M | 1.024 puntos | SNN con neuronas de carga, 10/8 bits, FPGA | Modified MIT de Mistral | Pesos en HF; compilador e imagen FPGA no liberados |
| Timestral-28M (Mistral AI) | 28 M | 1.024 puntos | Transformer denso de series temporales | Modified MIT de Mistral | Pesos en HF |
| Gemelo denso del autor (sim.) | 28,09 M | 1.024 puntos | Mismo motor, sin dispersión | No aplica | Solo simulación, no distribuido |

No se dispone en la información proporcionada de otros modelos fundacionales de series temporales comparables con datos verificables; la comparación se limita al modelo base y al gemelo denso del propio autor.

## Limitaciones y advertencias

- La energía de placa es una estimación a partir del informe de potencia de Gowin y la hoja de datos de la DDR3; no se midió con vatímetro.
- Un solo flujo a la vez: los ahorros provienen de omitir trabajo dentro de una única serie; al batchear muchas series casi todas las columnas de pesos son necesarias y un GPU gana en velocidad y energía por pronóstico.
- La imagen verificada en placa se compila con Gowin EDA (gratuito pero no open source); el compilador `snn2chip` y la imagen de FPGA no se han liberado.
- Las series largas y muy suaves son el caso más débil: en M4-hourly las series largas alcanzan aproximadamente 1,10× el error del original.
- La puntuación de `fev-bench` corresponde al modelo sin umbrales de carga, que solo actúan al hacer streaming de pronósticos como actualizaciones.
- Pesos por debajo de 8 bits (4, 5, 6) pierden precisión.
- Licencia derivada de Timestral-28M bajo la Modified MIT de Mistral AI, con restricción de ingresos y obligación de atribución ("2026 - Mistral AI"); revisar el archivo LICENSE antes de uso comercial.
- Riesgo de alucinación y sesgos: no aplica en el sentido lingüístico, pero el error frente al original crece un 6,7% en M4-hourly y un 3,4% en el dev set de 7 tareas, por lo que las predicciones no son idénticas al modelo denso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tarat122/spiking-timestral
- Modelo base: https://huggingface.co/mistralai/Timestral-28M
- Repositorio de código, receta de entrenamiento, evaluación y logs de placa: https://github.com/TarunTomar122/spiking-timestral
- Resumen de una página: https://taruntomar122.github.io/spiking-timestral/
- Documentación de entrenamiento y especificación entera: `docs/TRAINING.md` y `docs/INTEGER_SPEC.md` en el repositorio
- Licencia: archivo `LICENSE` en el repositorio del modelo
