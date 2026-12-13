# zeyadhost/errata-14m

## Resumen

Errata-14M es un modelo de generación musical simbólica desarrollado por zeyadhost que convierte una partitura de piano (en formato MIDI o MusicXML) en una interpretación expresiva humana, prediciendo para cada nota el ataque, la duración, la velocidad y el pedal de resonancia. Forma parte del proyecto Errata, que incluye además un benchmark de siete pruebas para evaluar interpretaciones expresivas y un canal de errores humanos. El modelo es relevante porque aborda una tarea poco cubierta en la IA musical: no la generación de notas, sino la renderización expresiva condicionada por emoción y texto.

Con 14.092.037 parámetros, es la escala superior del modelo Errata-1.3M (1.328.837 parámetros) y el checkpoint con mejor puntuación hasta la fecha sobre el split de test congelado de ASAP. La arquitectura es un transformer de flow matching condicional con 6 capas, dimensión 384 y 6 cabezas de atención, que integra 18 características de partitura, 5 objetivos continuos, un embedding de texto de 384 dimensiones y un vector de emoción de 3 dimensiones.

El modelo se distribuye con licencia MIT y está pensado para ejecutarse en hardware modesto: el checkpoint ocupa aproximadamente 57 MB y fue entrenado en una única GPU T4 con fp16 y gradient scaling, sin pérdidas NaN. La documentación del proyecto incluye correcciones metodológicas sobre el cálculo de los suelos humanos de referencia, lo que aporta transparencia poco habitual en modelos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching condicional (Stage2CFMModel) con ODE Euler |
| Parametros totales | 14.092.037 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 128 con stride de 96 (sobre eventos de partitura) |
| Tipos de cuantizacion | No disponible (checkpoint en fp16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Inglés (condición de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es un transformer de flow matching condicional con 6 capas, `d_model` de 384, 6 cabezas de atención, `dim_ff` de 960 y dropout de 0,1. Procesa la partitura mediante una ventana deslizante de 128 eventos con stride de 96 y genera la interpretación resolviendo una ODE de Euler con 12 pasos. La entrada combina 18 características de partitura, un embedding de texto de 384 dimensiones y un vector de emoción tridimensional (valencia, arousal, tensión); la salida son 5 objetivos continuos por nota (ataque, duración, velocidad y parámetros de pedal). El checkpoint incorpora sus ajustes de inferencia: `cfg 1.60`, `sigma0 1.0`, `steps 12`, `seed 42`, con `domain id 0` en inferencia.

El entrenamiento se realizó en una única GPU T4 con precisión fp16 y gradient scaling, sin pérdidas NaN, alcanzando la mejor época en la décima. La evaluación se realizó sobre un split de test congelado y a nivel de pieza de ASAP, con métricas de divergencia Jensen-Shannon (JSD) para expresividad, velocidad, duración e intervalos entre ataques (IOI), además de métricas de pedal. La documentación incluye una corrección metodológica de los suelos humanos: el suelo de referencia por pares iguales se sustituye por un suelo leave-one-performance-out emparejado, que eleva el JSD expresivo medio de 0,0483 a 0,0591. También se corrige la hipótesis sobre el error de pedal: entre las capturas activas no hay interpretaciones binarias estrictas de solo endpoint (0 de 1020 en ASAP y 0 de 1250 en MAESTRO), por lo que el problema no era la mezcla de capturas continuas y binarias.

## Capacidades

- Generación de interpretaciones expresivas de piano a partir de una partitura simbólica (MIDI o MusicXML), prediciendo ataque, duración, velocidad y pedal por nota.
- Condicionamiento emocional mediante un vector de valencia, arousal y tensión.
- Condicionamiento opcional por texto en inglés.
- Modelado explícito del pedal como segmentos con beat de inicio, longitud y profundidad, en lugar de un escalar suavizado por nota.
- Generación de variaciones de interpretación controladas por semilla y escala de classifier-free guidance.
- Canal de errores humanos que introduce notas incorrectas, octavas erróneas y deslizamientos temporales a tasas humanas.
- Ejecución en CPU en segundos para el modelo pequeño (1,3M); el de 14M está pensado para GPU modesta.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso; es un modelo especializado de dominio musical.

## Casos de uso

- Renderización expresiva de partituras: dado un MIDI de una partitura, el modelo genera una interpretación con dinámica y pedal humanos, útil para producción musical asistida y maquetas.
- Exploración interpretativa condicionada por emoción: un mismo pasaje puede renderizarse con distinta valencia o tensión para comparar lecturas expresivas en docencia pianística.
- Generación de datos aumentados para entrenamiento: el canal de errores humanos permite crear interpretaciones con fallos plausibles (notas y octavas erróneas, deslizamientos temporales) para robustecer sistemas de transcripción o evaluación.
- Evaluación de sistemas musicales: el benchmark de siete pruebas asociado permite puntuar interpretaciones simbólicas contra interpretaciones humanas de referencia.
- Investigación en modelado de expresión musical: la corrección de suelos y la métrica de pedal por segmentos ofrecen una base metodológica reproducible para comparar modelos.
- Prototipado en CPU o GPU de gama baja: el checkpoint de 57 MB y el modelo de 1,3M permiten iterar rápidamente en entornos sin aceleradores dedicados.
- Herramienta educativa de análisis interpretativo: comparar la salida del modelo con la interpretación de un estudiante sobre la misma pieza para discutir decisiones de dinámica y pedal.

## Benchmarks y rendimiento

Los datos disponibles corresponden al split de test congelado de ASAP. No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Resultado del modelo | Suelo humano emparejado | Notas |
|---|---|---|---|
| JSD expresivo medio (backbone publicado) | 0,1111 | 0,0591 | 1,88x el suelo corregido |
| JSD de profundidad de pedal (solo activos) | 0,1745 | 0,1426 | 1,22x; pasa una regla de 1,25x |
| JSD de duración de pedal | 0,2496 | 0,2394 | 1,04x; pasa |
| IoU de intervalos de pedal | 0,6558 | 0,6744 | 97,2% del suelo; pasa |
| Error de límites inicio/fin de pedal | 0,9620 / 0,9779 | 1,0466 / 1,0593 | Mejor que el suelo |

La comparación humano-a-media-de-pieza frente a modelo-a-media-de-pieza en profundidad de pedal es 0,1749 frente a 0,2952, situando la media del modelo en el percentil 95 de la dispersión humana por pieza.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el checkpoint de 14M en fp16 (57 MB de pesos más activaciones de la ventana de 128 eventos); no se documentan requisitos oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una T4.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1050 o superior, RTX 20/30/40, etc.).
- Opciones de despliegue: el repositorio oficial proporciona `infer.py` sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: el modelo de 1,3M se ejecuta en CPU en segundos; para el de 14M no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Errata-14M | 14.092.037 | Ventana 128 / stride 96 | Partitura a interpretación expresiva | MIT | Hugging Face |
| Errata-1.3M | 1.328.837 | Ventana 128 / stride 96 | Partitura a interpretación expresiva | MIT | Hugging Face |
| Modelos de generación simbólica generalistas | No disponible | No disponible | Generación de notas, no renderización expresiva | No disponible | No disponible |

No se dispone en la información proporcionada de comparaciones cuantitativas con otros modelos de renderización expresiva de piano.

## Limitaciones y advertencias

- Dominio restringido: solo piano solista y música simbólica; no procesa audio ni otros instrumentos.
- Condición de texto únicamente en inglés.
- Riesgo de alucinación no aplica en el sentido de texto, pero el modelo puede generar interpretaciones poco plausibles en pasajes fuera de la distribución de ASAP o MAESTRO.
- El suelo humano de referencia fue corregido; comparaciones con la cifra publicada anteriormente (0,0499) no son válidas.
- La variante de estado afectivo fue construida pero no se recomienda, y el bucle de auto-evolución se probó sin éxito, según la documentación del autor.
- El error de profundidad de pedal (0,1745) supera el umbral absoluto de 0,16 fijado antes de conocer el error de ponderación del suelo, aunque pasa la regla relativa de 1,25x.
- Licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y con documentación de investigación; validar en producción antes de integrarlo.
- No se documentan sesgos demográficos ni de estilo más allá de la dependencia del corpus ASAP/MAESTRO.

## Enlaces

- Hugging Face: https://huggingface.co/zeyadhost/errata-14m
- Modelo pequeño: https://huggingface.co/zeyadhost/errata-1.3m
- Código, benchmark y paper: https://github.com/zeyadhost/errata-piano
- Demo interactiva: https://zeyadhost-errata-demo.static.hf.space/
