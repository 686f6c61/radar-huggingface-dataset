# ruslanmv/autoteach-mujoco-pose

## Resumen

`ruslanmv/autoteach-mujoco-pose` es un clasificador de imágenes basado en PyTorch que determina el estado postural del robot humanoide de MuJoCo (entorno Gymnasium): `standing`, `falling` o `down`. Lo desarrolla el autor ruslanmv como parte del proyecto BOT-MMORPG-AI, dentro de su pipeline AutoTeach, y se distribuye como "mundo de prueba para desarrolladores" (dev-test-world) destinado a validar la herramienta, no como modelo recomendado para producción.

El modelo resuelve la tarea de etiquetado automático de estados físicos de un simulador sin anotación humana: las etiquetas provienen de la altura real del cuerpo en el simulador. El repositorio ocupa 0.0 GB y no contiene pesos publicados en la información disponible, por lo que su uso práctico queda limitado al ecosistema BOT-MMORPG-AI. Es relevante como ejemplo de supervisión automática generada por simulador (autoetiquetado) aplicada a visión por computador en entornos de física.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imágenes en PyTorch; backbone no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de una imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del clasificador: solo indica que se trata de un modelo de clasificación de imágenes implementado en PyTorch con pipeline `image-classification`. No se especifica el backbone (CNN, ViT u otro), el número de parámetros ni la resolución de entrada.

El entrenamiento se realizó con la herramienta Premium AutoTeach del proyecto BOT-MMORPG-AI. Las etiquetas no fueron anotadas por personas: se derivan directamente del simulador MuJoCo Humanoid de Gymnasium, utilizando la altura real del cuerpo en cada instante para asignar la clase (`standing`, `falling`, `down`). El autor reporta evaluación sobre 15 caídas nuevas no vistas durante el entrenamiento, con 1.022 de 1.125 aciertos (91 %) y macro-F1 de 0.88 frente a 0.27 de un clasificador aleatorio. No se indica el número de tokens, épocas, dataset de entrenamiento ni si hubo ajuste fino posterior.

## Capacidades

- Clasificación de una imagen del robot humanoide MuJoCo en tres clases: `standing`, `falling` y `down`.
- Inferencia sobre una única captura (no vídeo ni secuencias, según la model card: "from one picture").
- Etiquetado automático sin intervención humana, generado a partir del estado físico del simulador.
- Integración con el flujo de trabajo de BOT-MMORPG-AI (ModelHub → Download models → Test worlds).
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo, visión general ni modo de razonamiento.

## Casos de uso

- Validación del pipeline AutoTeach: usar el modelo como banco de pruebas para comprobar que el etiquetado automático por simulador produce clasificadores funcionales antes de aplicarlo a otros dominios.
- Monitorización de episodios de entrenamiento en MuJoCo: clasificar capturas periódicas del humanoide para detectar caídas durante una sesión de simulación y registrar el estado del agente sin instrumentar el simulador.
- Depuración de políticas de control: etiquetar automáticamente frames de rollouts para construir un conjunto de validación de estados posturales y medir la frecuencia de caídas de una política de RL.
- Generación de datasets etiquetados: producir pares imagen-etiqueta a partir de capturas del simulador para entrenar o comparar otros clasificadores de pose.
- Investigación en autoetiquetado: servir como referencia reproducible de supervisión derivada de un simulador físico, útil para estudiar el ruido de etiquetas en clases ambiguas como `falling`.
- Desarrollo de bots de juego: integrar la clasificación de estado en un agente de MMORPG o juego simulado que necesite saber si su avatar está de pie, cayendo o en el suelo.
- Pruebas de integración en BOT-MMORPG-AI: verificar el flujo de descarga, carga y prueba del modelo dentro de la aplicación antes de desplegar modelos propios.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 15 caídas nuevas no vistas:

| Clase | F1 |
|---|---|
| Standing | 0.97 |
| Down | 0.94 |
| Falling | 0.74 |
| Global | 1.022 / 1.125 aciertos (91 %), macro-F1 0.88 (azar: 0.27) |

El autor señala que la clase `falling` es la más difícil y que la mayoría de errores corresponden a cuerpos casi en el suelo clasificados como `falling` cuando ya están `down`. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica tamaño del modelo ni formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un clasificador de imágenes de tamaño desconocido, probablemente sea ligero, pero no hay datos que lo confirmen.
- Opciones de despliegue: no se documentan (no hay mención a vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante BOT-MMORPG-AI y PyTorch).
- Latencia y throughput: no disponibles.
- Requisitos adicionales: MuJoCo y Gymnasium (gratuitos y de código abierto, no incluidos en el repositorio) para reproducir el entorno.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. Se trata de un clasificador específico de un entorno de simulación concreto (MuJoCo Humanoid) y no de un modelo de propósito general; no hay datos de parámetros, contexto ni rendimiento de alternativas para establecer una comparación rigurosa.

## Limitaciones y advertencias

- El propio autor lo etiqueta como "developer test world": no es un modelo recomendado para uso en producción.
- Rendimiento débil en la clase `falling` (F1 0.74), con confusión sistemática entre `falling` y `down` cuando el cuerpo está cerca del suelo.
- Evaluación limitada a 15 caídas nuevas; la muestra es pequeña y no hay validación cruzada ni intervalos de confianza reportados.
- Entrenado exclusivamente sobre imágenes del MuJoCo Humanoid de Gymnasium; no se espera generalización a otros robots, entornos o dominios visuales.
- No hay información sobre sesgos, robustez a cambios de cámara, iluminación o resolución.
- El repositorio ocupa 0.0 GB y no se indican pesos descargables; la disponibilidad real del modelo no está confirmada en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo se distribuye sin garantías y con el aviso de que es un entorno de prueba.
- No se documentan idiomas, cuantizaciones ni formatos de pesos, lo que dificulta su despliegue fuera del ecosistema BOT-MMORPG-AI.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-mujoco-pose
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Entorno MuJoCo Humanoid (Gymnasium): https://gymnasium.farama.org/environments/mujoco/humanoid/
- Gymnasium: https://gymnasium.farama.org
- Vídeo de evidencia (referenciado en la model card como `evidence.mp4`): no disponible como URL directa en la información proporcionada.
