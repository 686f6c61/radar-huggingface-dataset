# ruslanmv/autoteach-nethack-neighbours

## Resumen

AutoTeach · NetHack: what is next to me? (test world) es un modelo de clasificación de imágenes desarrollado por el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI. Su tarea es estrictamente acotada: dado un fotograma del mapa de NetHack representado como terminal en color, con el héroe `@` en el centro, clasifica qué hay inmediatamente a la derecha del héroe en una de tres categorías: `creature` (monstruo o mascota), `doorway` (puerta) u `open` (suelo transitable). No es un agente jugador ni un modelo de lenguaje: es un clasificador visual auxiliar pensado para depurar la cadena de entrenamiento de BOT-MMORPG-AI.

El modelo emplea una arquitectura MobileNetV3 con entrada RGB de 189×182 píxeles, que corresponde a una ventana de 13×27 celdas del mapa de NetHack. Se entrenó sobre datos generados con el NetHack Learning Environment (NLE) de Meta AI Research, con un héroe errante y un dungeon nuevo cada 500 pasos, y las etiquetas se extraen directamente del mapa interno del juego.

Es relevante únicamente como pieza de investigación y como ejemplo reproducible de cómo construir un clasificador de estado de juego a partir de un entorno de aprendizaje por refuerzo. El autor lo etiqueta explícitamente como "developer test world": funciona, pero está pensado para desarrolladores, no para jugar. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere que los pesos no están publicados o el repositorio está vacío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (librería pytorch; el autor menciona `torch.load(weights_only=True)`) |
| Entrada | imagen RGB 189×182 (ventana de 13×27 celdas del mapa) |
| Clases de salida | 3 (`creature`, `doorway`, `open`) |
| Tamaño del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en MobileNetV3, una red convolucional ligera diseñada para inferencia eficiente en dispositivos con recursos limitados. La entrada es un recorte RGB de 189×182 píxeles que representa una ventana de 13×27 celdas del mapa de NetHack renderizado como terminal en color, con el héroe `@` en el centro. La salida es una distribución sobre tres clases que describen la celda inmediatamente a la derecha del héroe.

Los datos proceden del NetHack Learning Environment (NLE): un héroe que deambula por el dungeon, con un dungeon nuevo generado cada 500 pasos. Las etiquetas se obtienen del propio mapa interno del juego, lo que garantiza supervisión exacta. El autor señala que las puertas sin puerta visible se descartaron del conjunto de entrenamiento porque se confunden visualmente con suelo. El modelo se generó con la factoría de modelos de BOT-MMORPG-AI mediante el comando `factory.py make nethack`. No se documenta el número de tokens ni de muestras de entrenamiento, ni si hubo ajuste fino posterior, RLHF o DPO (no aplica en un clasificador visual).

## Capacidades

- Clasificación visual de la celda adyacente al héroe en tres categorías: `creature`, `doorway` y `open`.
- Procesamiento de fotogramas de NetHack renderizados como terminal en color.
- Integración como componente de percepción dentro de pipelines de agentes de juego (BOT-MMORPG-AI).
- Carga segura de pesos mediante `torch.load(weights_only=True)` con verificación de hash.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades multilingües ni de generación de texto.
- No procesa audio, vídeo ni imágenes fuera del dominio de NetHack.

## Casos de uso

- Depuración de pipelines de percepción en agentes de juego: el modelo sirve como prueba de humo para verificar que la cadena de captura de pantalla, recorte y clasificación funciona antes de escalar a tareas más complejas.
- Etiquetado automático de estados de juego: dado un flujo de fotogramas de NetHack, clasifica la celda adyacente al héroe para construir datasets de entrenamiento de agentes de refuerzo.
- Componente de un agente jerárquico: la salida `creature`/`doorway`/`open` puede alimentar una política de alto nivel que decida si atacar, abrir una puerta o avanzar.
- Validación de entornos NLE: permite comprobar que la representación visual del mapa coincide con el estado interno del juego, detectando desajustes de renderizado.
- Docencia e investigación en IA para videojuegos: ejemplo mínimo y reproducible de cómo extraer etiquetas del estado del juego y entrenar un clasificador visual con MobileNetV3.
- Pruebas de regresión en la factoría de modelos de BOT-MMORPG-AI: el comando `factory.py make nethack` genera este modelo como caso de test, de modo que sirve para verificar que la factoría sigue produciendo artefactos válidos.
- Base para experimentos de aumento de datos: al ser un clasificador pequeño, es adecuado para probar técnicas de data augmentation sobre mapas de terminal sin coste computacional elevado.

## Benchmarks y rendimiento

| Test | Aciertos | Precision |
|---|---|---|
| Imágenes reservadas de los dungeons de entrenamiento | 757 / 780 | 97,1 % |
| Dungeons nuevos, grabados con otra semilla | 3384 / 3473 | 97,4 % |
| Línea base (adivinar siempre `open`) | 1926 / 3473 | 55,5 % |

El autor indica que `doorway` es la clase más débil, con F1 de 0,85, porque las puertas son marcas naranjas pequeñas y mucho más raras que el suelo abierto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para MobileNetV3 con entrada 189×182; no disponible la cifra exacta publicada por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en cualquier GPU consumer y en Raspberry Pi o dispositivos embebidos con PyTorch.
- Opciones de despliegue: PyTorch nativo (`torch.load`), exportación a TorchScript u ONNX no documentada por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a un clasificador visual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoTeach NetHack neighbours (este modelo) | Clasificación de celda adyacente en NetHack | no disponible (MobileNetV3) | no aplica | MIT | Hugging Face, 0 descargas |
| MobileNetV3 (Google) | Clasificación de imágenes genérica (ImageNet) | 1,5–5,4 M según variante | no aplica | Apache 2.0 | Ampliamente disponible |
| NetHack Learning Environment (NLE) | Entorno de RL para NetHack | no aplica | no aplica | MIT | GitHub, pip |
| BOT-MMORPG-AI (modelos base) | Agentes de juego por imitación | no disponible | no aplica | no disponible | Repositorio del autor |

No se dispone de comparativas publicadas con otros clasificadores específicos de NetHack en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo clasifica la celda inmediatamente a la derecha del héroe en NetHack y solo en tres clases.
- Clase `doorway` con F1 de 0,85: las puertas pequeñas y poco frecuentes se confunden con suelo abierto.
- Se descartaron del entrenamiento las puertas sin marca visible, lo que puede sesgar el modelo hacia `open` en esos casos.
- No es un agente jugador: no genera acciones ni planifica; solo etiqueta un fotograma.
- El autor lo describe como "developer test world", no apto para uso en producción ni para jugar.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas porque no procesa texto ni lenguaje natural.
- Licencia MIT permite uso comercial, pero el modelo depende de NetHack (NetHack General Public License) y de NLE (MIT); el autor aclara que no se incluyen archivos del juego.
- Repositorio con 0 descargas y 0 likes y tamaño de 0.0 GB: los pesos podrían no estar efectivamente publicados; conviene verificar antes de integrarlo.
- Sin información sobre cuantización, formato de pesos ni latencia, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-nethack-neighbours
- NetHack oficial: https://www.nethack.org/
- NetHack Learning Environment (NLE): https://github.com/heiner/nle
- Instalación de NLE: `pip install nle`
- BOT-MMORPG-AI (proyecto del autor): no disponible en la información proporcionada
- Paper de NLE (Meta AI Research): no disponible en la información proporcionada
