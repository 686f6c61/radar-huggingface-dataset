# vifhlab/distilcamembert-ha-intents-fr

## Resumen

distilcamembert-ha-intents-fr es un clasificador de intenciones en francés desarrollado por vifhlab, especializado en comandos de domótica para Home Assistant. El modelo recibe una frase corta en francés y la asigna a una de 53 intenciones predefinidas (encender, apagar, cerrar, consultar temperatura, etc.), devolviendo además una puntuación de confianza entre 0 y 1. Está pensado para ejecutarse en CPU sin dependencia de servicios en la nube ni de modelos de lenguaje grandes.

El modelo parte de cmarkea/distilcamembert-base (68,1 millones de parámetros, 6 capas) y ha sido afinado específicamente para clasificación de frases. Su relevancia radica en que permite integrar comprensión de lenguaje natural en instalaciones domóticas locales y con recursos limitados (incluido Raspberry Pi), con latencias de 2 a 6 milisegundos por frase en servidores x86. La versión actual v1.1 fue publicada el 26 de diciembre de 2026 y mejora la distinción de matices como incrementos porcentuales frente a valores absolutos, alarmas con nombre y consultas de tiempo restante de temporizadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo CamemBERT destilado (6 capas), tarea de clasificación de secuencias |
| Parametros totales | 68.135.477 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; los ejemplos de uso truncan a 64 tokens |
| Tipos de cuantizacion | fp32, fp16 (ONNX) y una versión int8 en un repositorio aparte para ONNX Runtime |
| Idiomas soportados | Francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX (fp32, fp16, int8) |

## Arquitectura y entrenamiento

El modelo se basa en distilcamembert-base, una versión destilada de CamemBERT con 68,1 millones de parámetros y 6 capas. Sobre esa base se ha realizado un ajuste fino para una tarea de clasificación de secuencias con 53 etiquetas de intención. El modelo produce una única intención por frase, más un score de confianza mediante softmax sobre los logits.

El conjunto de datos de ajuste es vifhlab/ha-intents-fr. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; la información disponible indica únicamente que se realizaron cinco entrenamientos hasta llegar a la versión v1.1, con mejoras progresivas en la distinción de intenciones como `increase` frente a valores absolutos, alarmas con nombre, modos y escenas, tiempo restante de temporizador y temperatura exterior.

## Capacidades

- Clasificación de intenciones en francés entre 53 categorías relacionadas con domótica (encender, apagar, abrir, cerrar, consultar temperatura, activar alarmas, lanzar escenas, etc.).
- Salida de puntuación de confianza por intención (softmax entre 0 y 1).
- Inferencia en CPU sin GPU ni servicios en la nube.
- Ejecución mediante Transformers, ONNX Runtime o Text Embeddings Inference.
- Sin soporte de tool calling, agents ni razonamiento multi-paso: el modelo solo clasifica texto.
- No extrae dispositivos, habitaciones ni valores numéricos de la frase; esa tarea recae en el programa que lo invoca.
- No procesa peticiones múltiples en una sola frase.

## Casos de uso

- Control por voz o texto de Home Assistant: el modelo clasifica la frase del usuario y devuelve una intención que el sistema domótico traduce en una acción concreta sobre entidades.
- Asistente local sin nube en Raspberry Pi: al ejecutarse en CPU y admitir ONNX int8, puede desplegarse en dispositivos de borde para automatización del hogar con latencias de decenas de milisegundos.
- Enrutado de comandos en pasarelas IoT: integrado en un servicio que escucha entradas de texto y decide qué handler invocar según la intención detectada.
- Sistemas de accesibilidad para usuarios con movilidad reducida: permite dictar comandos domésticos y traducirlos a acciones en el hogar.
- Automatización industrial ligera en francés: cualquier escenario donde se requiera clasificar peticiones cortas de operación en un vocabulario cerrado de 53 categorías.
- Sustitución de motores NLU en la nube por alternativas gratuitas y privadas: al correr 100 % en local con licencia MIT, elimina costes de API y problemas de privacidad de datos del hogar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Valor | Dataset |
|---|---|---|
| Exactitud | 98,49 % | ha-intents-fr (8 conjuntos de test, 5 163 frases) |
| F1 macro (53 intenciones) | 98,69 % | ha-intents-fr (8 conjuntos de test, 5 163 frases) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (68 millones de parámetros ocupan unos 272 MB de pesos); en fp16 o int8, considerablemente menos.
- GPU recomendadas: no requiere GPU; el modelo está orientado a CPU. Funciona en cualquier x86 o ARM con ONNX Runtime.
- Cabe holgadamente en cualquier GPU consumer, aunque su despliegue típico es en CPU.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime (fp32, fp16, int8), Text Embeddings Inference y endpoints compatibles de Hugging Face.
- Latencia declarada: 2 a 6 ms por frase en servidor x86 según versión; algunas decenas de milisegundos por estimación en Raspberry Pi.
- Al clasificar en lote es necesario usar máscaras de atención con 0 en el padding para evitar cambios en las respuestas.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría o tamaño en la información disponible.

## Limitaciones y advertencias

- El modelo clasifica frases, no decide acciones: puede equivocarse con alta confianza, incluso hacia acciones sensibles como armar una alarma. El programa que lo usa debe añadir sus propias comprobaciones de seguridad.
- Solo soporta francés; no hay capacidades multilingües.
- Una frase recibe una sola intención; no descompone peticiones múltiples.
- No extrae qué dispositivo, habitación ni valor aparece en la frase: eso es responsabilidad del código cliente.
- Riesgo de alucinación de intención: el softmax siempre devolverá una de las 53 etiquetas aunque la frase esté fuera del dominio (ejemplo: los temporizadores se clasifican como `unknown`).
- Requiere enmascarado correcto del padding al procesar lotes; de lo contrario, las predicciones varían.
- Licencia MIT: permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de copyright.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/vifhlab/ha-intents-fr-demo
- Integración Assist FR hors ligne (GitHub): https://github.com/vifhlab/assist-fr-offline
- Modelo base: https://huggingface.co/cmarkea/distilcamembert-base
- Home Assistant: https://www.home-assistant.io/
- Apoyo al autor: https://ko-fi.com/vifhlab
