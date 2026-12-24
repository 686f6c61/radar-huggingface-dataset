# Thox-ai/ThoxWork-Agent-8B

## Resumen

ThoxWork-Agent-8B es un modelo de generación de texto publicado por Thox-ai, un empaquetado de Qwen/Qwen3-8B con cuantización Q4_K_M de 5,23 GB orientado a despliegue local y ejecución en dispositivos de borde. Se presenta como el modelo agente de THOX Work para sitios MeshGroup, con un perfil de sistema propio y un Knowledge Pack versionado del fabricante. Thox-ai indica explícitamente que no ha entrenado los pesos: se trata de configuración y empaquetado sobre el modelo base de Qwen.

El problema que aborda es el de disponer de un agente de 8B parámetros, ejecutable en hardware modesto (placas con SoC Allwinner A733 y 12 GB de RAM), con soporte de llamadas a herramientas y contexto de 32.768 tokens. Es relevante por su enfoque local-first y su distribución mediante Ollama y llama.cpp, que evita depender de API externas para tareas de oficina.

Los datos técnicos provienen del empaquetado sobre Qwen3-8B; las cifras de evaluación publicadas (GSM8K 89,3 %, MATH L1-4 73,3 %, ARC-Challenge 92,7 %) se midieron el 3 de diciembre de 2026 sobre 150 ítems por conjunto y con el modo de razonamiento activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B); no disponible detalle interno del empaquetado |
| Parametros totales | 8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en las variantes para dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 5,23 GB) |
| Idiomas soportados | Ingles (segun tags de la model card) |
| Licencia | Apache-2.0 (heredada de Qwen3-8B) |
| Formato de pesos | GGUF para llama.cpp y Ollama; Modelfile de Ollama para el empaquetado |

## Arquitectura y entrenamiento

El modelo no introduce una arquitectura propia: reutiliza los pesos de Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parámetros. Thox-ai añade un perfil de sistema (prompt y ajustes del Model Kit de THOX Work) y un Knowledge Pack versionado que, segun la card, proporciona anclaje en dominios de oficina (medida de anclaje 8/8 en la evaluación citada, aunque esa cifra no se ha vuelto a medir para esta página).

No se documenta entrenamiento adicional por parte de Thox-ai; la card califica el paquete como "configuration-derived". Tampoco se especifican en la información disponible el número de tokens de preentrenamiento, la composición del dataset, ni procesos de RLHF o DPO del modelo base. Las etiquetas de razonamiento (think) de Qwen3 permanecen activas: la evaluación se ejecutó con el razonamiento activado y con un prompt de sistema plano.

## Capacidades

- Generación de texto y razonamiento de varios pasos con etiquetas think activadas.
- Resolución de problemas matemáticos: GSM8K 89,3 % y MATH niveles 1-4 73,3 %.
- Razonamiento de sentido común y científico: ARC-Challenge 92,7 %.
- Llamadas a herramientas y function calling: 100 % de probabilidad de emitir una llamada nativa cuando se ofrecen herramientas; 52,7 % de coincidencia exacta en el argumento o la llamada.
- Abstención ante herramientas no aplicables: 100 % de no-llamada en 100 ítems sin herramienta relevante.
- Soporte de contexto largo de hasta 32.768 tokens.
- Capacidades multilingües limitadas en la información disponible al inglés.
- Empaquetado orientado a despliegue local-first con Ollama y llama.cpp.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Atención al cliente en oficina: con 32.768 tokens de contexto, el modelo mantiene conversaciones multi-turno largas y puede consultar herramientas internas (sistemas de tickets, base de conocimiento) en una única ventana.
- Agentes de gestión de correo y tareas: el modelo emite llamadas nativas a funciones en el 100 % de las evaluaciones cuando se ofrecen herramientas, lo que permite orquestar acciones de calendario, correo o CRM sin capas de enrutamiento adicionales.
- Ejecución en dispositivos de borde: el empaquetado está probado en placas Allwinner A733 con 12 GB de RAM (ThoxMini, ThoxClip) con un pico medido de 10.028 MB, por lo que sirve para asistentes locales en kioscos, terminales industriales o portátiles sin GPU.
- Automatización de documentación de oficina: el Knowledge Pack y el perfil de sistema están pensados para generar resúmenes, redacciones y respuestas con anclaje en material corporativo.
- Razonamiento matemático y financiero en local: con GSM8K del 89,3 % y MATH L1-4 del 73,3 %, puede resolver cálculos de precios, conciliaciones y problemas tipo libro de texto en entornos sin salida a internet.
- Pipelines de agentes en entornos aislados: la compatibilidad con Ollama y llama.cpp permite integrarlo en flujos internos con control de red y sin dependencia de API de terceros.
- Prototipado rápido de asistentes de código o razonamiento: aunque no hay benchmarks de código en la información disponible, el modelo base Qwen3-8B es idóneo para tareas de generación de código en local.

## Benchmarks y rendimiento

Evaluación estándar de THOX ejecutada el 3 de diciembre de 2026 sobre 150 ítems por conjunto, con Ollama 0.40.17, razonamiento activado y una semilla por ítem.

| Test | Base (Qwen3-8B) | ThoxWork-Agent-8B |
|---|---|---|
| GSM8K accuracy | no medida | 89,3 % |
| MATH L1-4 accuracy | no medida | 73,3 % |
| ARC-Challenge accuracy | no medida | 92,7 % |
| Tool calls: native call made | no medida | 100,0 % |
| Tool calls: exact match | no medida | 52,7 % |
| No call when no tool fits | no medida | 100,0 % |
| GSM8K median reply tokens | no medida | 1.032 |
| MATH median reply tokens | no medida | 1.826 |
| ARC median reply tokens | no medida | 525 |

Rendimiento adicional medido el 1 de noviembre de 2026 en CPU: 8,59 tok/s en generación de texto largo, con una huella de 6,68 GB. La propia card advierte que los conjuntos de 150 ítems tienen ±4 puntos de margen y los de 50 ítems, ±7, por lo que los valores próximos deben considerarse empates.

## Requisitos de hardware

- VRAM o RAM necesaria: con Q4_K_M (5,23 GB de archivo), el pico de memoria medido en dispositivos THOX es de 10.028 MB para contexto de 32.768.
- GPU recomendadas: no se especifican GPU dedicadas en la información disponible; el despliegue está pensado para CPU en placas Allwinner A733.
- Compatibilidad con GPU de consumo: no confirmada en la información; el paquete no publica pruebas en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxwork-agent-8b`), llama.cpp (pesos GGUF) y despliegues derivados de GGUF como TGI equivalente no documentado.
- Latencia y throughput estimados: 8,59 tok/s en texto largo sobre CPU (medido el 1 de noviembre de 2026).
- Requisito de plataforma: las versiones para dispositivos THOX se probaron con Ollama 0.40.17 en Allwinner A733 con 12 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| ThoxWork-Agent-8B | 8B | 32.768 | Apache-2.0 | Empaquetado THOX sobre Qwen3-8B | Evaluado en THOX; sin entrenamiento propio |
| Qwen/Qwen3-8B | 8B | no disponible en la información | Apache-2.0 | Modelo base | No evaluado en la card del empaquetado |
| Thox-ai/thoxmeshgroup-federated-8b | 8B | no disponible | Apache-2.0 | Mismo archivo de pesos que ThoxWork-Agent-8B | Comparte SHA256 (`a3de86cd1c132c82…`) |
| Otros modelos de 8B en Ollama | no disponible | no disponible | variable | no disponible | Sin datos comparativos en la información |

No se ofrecen comparativas cuantitativas con otros modelos de 8B en la información disponible; la única referencia interna es la existencia de otro empaquetado THOX con los mismos pesos.

## Limitaciones y advertencias

- Thox-ai declara explícitamente que no ha entrenado los pesos: el modelo es un empaquetado y configuración sobre Qwen3-8B.
- El conjunto de evaluación es pequeño (150 ítems por test; ±4 puntos de error), por lo que las cifras deben interpretarse con cautela.
- La exactitud en llamadas a herramientas es del 52,7 % en coincidencia exacta: el modelo llama a herramientas casi siempre, pero el ajuste fino de argumentos o herramienta elegida puede fallar en la mitad de los casos.
- La model card está mayoritariamente en inglés y solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está medido.
- El Knowledge Pack citado (anclaje 8/8) corresponde a una evaluación anterior que no se ha re-medido para esta versión.
- La evaluación de referencia se hizo con un prompt de sistema plano; el perfil de sistema propio de THOX no se ha evaluado en los mismos términos.
- Licencia Apache-2.0 heredada del modelo base: se debe conservar el aviso de Apache. Thox-ai reclama como propios el perfil de sistema, el Knowledge Pack y el empaquetado.
- No hay garantía de funcionamiento con contexto completo en todos los backends: el pico medido en THOX (10.028 MB) presupone una configuración de 32.768 tokens y hardware Allwinner A733, no todos los equipos.
- El uso de los modelos base Qwen3 requiere precaución con la emisión libre de etiquetas think, que puede afectar a la velocidad y a la longitud de las respuestas (1.032-1.826 tokens medianos en matemáticas).

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxWork-Agent-8B
- Modelo en Ollama: `ollama run Thox-ai/thoxwork-agent-8b` (tag `Thox-ai/thoxwork-agent-8b:latest`)
- Repositorio relacionado: https://huggingface.co/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Imágenes de la card: badges.png, stack.png, devices.png, thoxwork-agent-8b-accuracy.png, thoxwork-agent-8b-tools.png, thoxwork-agent-8b-tokens.png (bajo `https://huggingface.co/Thox-ai/ThoxWork-Agent-8B/resolve/main/assets/`)
