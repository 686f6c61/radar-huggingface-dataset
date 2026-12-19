# ruslanmv/autoteach-flightgear-bank

## Resumen

`ruslanmv/autoteach-flightgear-bank` es un clasificador de imágenes basado en MobileNetV3 entrenado para interpretar el estado de alabeo (roll) de un Cessna 172P en el simulador de vuelo libre FlightGear, visto desde la cámara de persecución (chase view). El modelo devuelve una de tres etiquetas: `bank_left`, `level` o `bank_right`, a partir de capturas RGB de 224×126 píxeles. Lo desarrolla ruslanmv mediante el sistema AutoTeach de su proyecto BOT-MMORPG-AI, orientado a generar agentes de IA para videojuegos a partir de datos capturados del propio juego.

El modelo es relevante como ejemplo de pipeline completo de "autoenseñanza" en videojuegos: las etiquetas no se anotan a mano, sino que se leen directamente del árbol de propiedades de FlightGear (el ángulo de roll real de la aeronave), lo que permite generar datasets supervisados de forma automática. Con 1.200 imágenes de entrenamiento y un backbone ligero (~7 ms por imagen en CPU), demuestra que es posible obtener un clasificador funcional con recursos mínimos.

Su alcance es deliberadamente acotado: es una pieza de investigación y aprendizaje sobre FlightGear, no un sistema de navegación ni una herramienta para aviación real. La licencia GPL-2.0 se hereda del propio simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224×126 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión; etiquetas en inglés: `bank_left`, `level`, `bank_right`) |
| Licencia | GPL-2.0 |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`, hash verificado) |

## Arquitectura y entrenamiento

El modelo emplea un backbone MobileNetV3 configurado para recibir imágenes RGB de 224×126 píxeles y producir una clasificación en tres clases. La inferencia tarda aproximadamente 7 ms por imagen en CPU, lo que confirma que se trata de una red convolucional compacta pensada para ejecutarse en hardware modesto.

El entrenamiento se realizó con el "model factory" de BOT-MMORPG-AI sobre 1.200 capturas de 800×450 tomadas en FlightGear 2020.3 sobre la zona de la bahía de San Francisco. La aeronave se pilotó deliberadamente a ángulos de alabeo seleccionados y las etiquetas se obtuvieron leyendo el ángulo de roll directamente del property tree de FlightGear, sin anotación manual. La definición operativa de las clases es: `bank` implica más de 15° de roll, `level` menos de 5°, y los ángulos intermedios se excluyeron de la evaluación. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Clasificación de imágenes en tres clases (`bank_left`, `level`, `bank_right`) a partir de la vista de persecución de un Cessna 172P en FlightGear.
- Inferencia rápida en CPU (~7 ms por imagen), adecuada para bucles de control en tiempo real dentro del simulador.
- Carga segura de pesos mediante `torch.load(weights_only=True)` con verificación de hash.
- Integración con el CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict --bundle autoteach-flightgear-bank ...`).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo: es exclusivamente un clasificador visual de una tarea concreta.

## Casos de uso

- Control de bucle cerrado en el simulador: el modelo puede alimentar un agente que ajuste el alerón para mantener el vuelo nivelado, usando la salida de tres clases como señal de realimentación a ~7 ms por fotograma en CPU.
- Automatización de vuelo en línea recta: combinado con un controlador PID sobre la salida `level`, permite mantener rumbo estable en vuelos de crucero dentro de FlightGear sin intervención humana.
- Generación de datasets etiquetados automáticamente: el mismo enfoque (leer el roll del property tree) sirve de plantilla para crear clasificadores de otras variables de vuelo (cabeceo, guiñada, altitud) con BOT-MMORPG-AI.
- Investigación en aprendizaje por imitación en videojuegos: sirve como caso de estudio reproducible de cómo obtener supervisión densa y gratuita desde el estado interno del simulador.
- Docencia y divulgación de visión por computador: el modelo y su pipeline (captura, etiquetado automático, entrenamiento MobileNetV3, evaluación en aeropuertos no vistos) son un ejemplo didáctico completo y de bajo coste.
- Evaluación de robustez ante cambio de dominio: el conjunto de test en aeropuertos y horas del día distintos (Half Moon Bay, Palo Alto, Concord; atardecer, tarde y mañana) permite estudiar la generalización de clasificadores visuales entrenados en un único escenario.
- Prototipado de asistentes de vuelo en simuladores: como componente de un bot más amplio que detecte maniobras anómalas (alabeo excesivo) y emita alertas durante sesiones de entrenamiento simulado.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| Imágenes reservadas de los vuelos de entrenamiento | 99,5 % de acierto (macro-F1 0,995) |
| Otros aeropuertos y horas del día, grabados después (test honesto) | 391 / 427 (92 %) |
| Línea base "siempre la clase más frecuente" | 180 / 427 (42 %) |

El error más frecuente documentado es clasificar un alabeo suave a la derecha como `level` (26 veces). Los ángulos de roll entre 5° y 15° se excluyeron de las puntuaciones.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para ejecutarse en CPU (~7 ms por imagen), por lo que no requiere GPU.
- GPU recomendadas: no disponible; cualquier GPU con PyTorch funcionaría, pero no es necesaria.
- Cabe en cualquier equipo consumer: el backbone MobileNetV3 es lo suficientemente ligero para CPU de portátil.
- Opciones de despliegue: PyTorch nativo y el CLI de BOT-MMORPG-AI; no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador visual de este tipo).
- Latencia y throughput: ~7 ms por imagen en CPU según la model card.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (clasificadores de estado de vuelo en FlightGear entrenados con AutoTeach). Como referencia genérica de backbone, MobileNetV3 es una arquitectura estándar de clasificación de imágenes de bajo coste, pero no se dispone de datos de comparación con alternativas concretas en este dominio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autoteach-flightgear-bank | no disponible (MobileNetV3) | no aplica | 92 % en test cruzado (391/427) | GPL-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo funciona con el Cessna 172P en vista de persecución dentro de FlightGear; no es transferible a otras aeronaves, cámaras o simuladores sin reentrenamiento.
- Sesgo geográfico y temporal: el entrenamiento se hizo en la bahía de San Francisco (San Francisco, Oakland, San José, Livermore) y el rendimiento cae del 99,5 % al 92 % en aeropuertos y horas del día no vistos.
- Confusión documentada: tiende a etiquetar alabeos suaves a la derecha como `level` (26 casos en el test).
- Zona ciega: los ángulos de roll entre 5° y 15° quedan fuera de la definición de clases y no se evalúan; el modelo puede comportarse de forma impredecible en ese rango.
- Riesgo de alucinación de clase: como todo clasificador de tres clases, siempre devuelve una etiqueta aunque la imagen no corresponda a ninguna (por ejemplo, otra vista o escena).
- Licencia GPL-2.0: cualquier uso o redistribución debe cumplir las obligaciones copyleft de la GPL; conviene revisar implicaciones si se integra en productos propietarios.
- No apto para aviación real: la propia model card indica explícitamente que es para investigación y aprendizaje en FlightGear, no para volar de verdad.
- Sin datos de cuantización ni de exportación a formatos de despliegue en producción (ONNX, TensorRT, etc.).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-flightgear-bank
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Vídeo de demostración (un minuto de vuelo): https://github.com/ruslanmv/BOT-MMORPG-AI/blob/ultimate/docs/videos/flightgear-demo.mp4
- Vídeo de evidencia en dataset: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-flightgear-bank.mp4
- FlightGear: https://www.flightgear.org/
