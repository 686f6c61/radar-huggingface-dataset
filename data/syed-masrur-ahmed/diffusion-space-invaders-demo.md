# Syed-Masrur-Ahmed/diffusion-space-invaders-demo

## Resumen

Diffusion Space Invaders es un modelo de mundo (world model) generativo entrenado para predecir el siguiente fotograma del videojuego Atari Space Invaders a partir de los 8 fotogramas anteriores y la tecla pulsada por el jugador. Lo desarrollan Syed Masrur Ahmed, Aunonto Rahman y Michael Dai, y se publica bajo licencia MIT. Su interes no reside en el procesamiento de lenguaje, sino en demostrar que un modelo de difusion en espacio de pixeles puede sustituir por completo al motor del juego: ejecutado en bucle, genera una partida jugable sin codigo de juego.

Tecnicamente es una U-Net de difusion con formulacion EDM en espacio de pixeles, de 34,5 millones de parametros, que opera sobre fotogramas RGB de 84x84. Se entreno durante 5 millones de pasos con partidas de agente y juego aleatorio (200.000 pasos con 4 fotogramas de contexto y 40.000 adicionales con 8). En partidas no vistas alcanza 45,3 dB de PSNR al predecir el siguiente fotograma, frente a los 34,1 dB de copiar el ultimo fotograma, y se mantiene en 31,8 dB tras 50 fotogramas de rollout.

Es relevante ahora como referencia reproducible y ligera de modelos de mundo para investigacion en planificacion, simulacion y aprendizaje por refuerzo basado en modelos, ademas de como ejemplo de despliegue en navegador mediante un grafo ONNX en fp16 con un unico paso de muestreo por fotograma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion en espacio de pixeles (formulacion EDM) |
| Parametros totales | 34,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8 fotogramas de 84x84 RGB (24 canales apilados) |
| Tipos de cuantizacion | fp16 (version ONNX publicada); no se documentan otras |
| Idiomas soportados | no disponible (no aplica, modelo visual) |
| Licencia | MIT (codigo y pesos); Space Invaders y el juego de Atari 2600 no estan cubiertos |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx, fp16, un paso de muestreo) |

## Arquitectura y entrenamiento

El modelo es una U-Net de difusion que trabaja directamente sobre pixeles RGB de 84x84, sin tokenizador visual ni codificador latente. Emplea la formulacion EDM (Elucidating the Design Space of Diffusion-Based Generative Models), con prediccion del siguiente fotograma condicionada por el historial de 8 fotogramas y la accion del jugador. Las acciones se codifican como enteros (0 NOOP, 1 FIRE, 2 RIGHT, 3 LEFT, 4 RIGHTFIRE, 5 LEFTFIRE) y los pixeles se normalizan al rango [-1, 1] mediante `uint8 / 127.5 - 1`.

El entrenamiento cubre 5 millones de pasos sobre partidas generadas por agente y por juego aleatorio. La ventana de contexto se amplio de 4 a 8 fotogramas en una segunda fase (40.000 pasos adicionales tras los 200.000 iniciales con 4 fotogramas). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion practica es la exportacion a un grafo ONNX con un unico paso de muestreo en fp16 por fotograma, lo que permite ejecutar el bucle generativo en el navegador con latencia compatible con una partida interactiva.

## Capacidades

- Generacion del siguiente fotograma de Space Invaders condicionada por 8 fotogramas previos y la accion pulsada.
- Simulacion de una partida completa en bucle sin motor de juego: cada fotograma generado alimenta el siguiente contexto.
- Modelado de dinamica de juego: movimiento de la nave, proyectiles, formacion de alienigenas y efectos de disparo.
- Inferencia en navegador mediante ONNX Runtime con pesos fp16 y un solo paso de muestreo.
- API Python para inferencia por lotes: `WorldModel.from_checkpoint` y `model.predict_next(context, actions)` con tensores `(B,8,3,84,84)` y `(B,8)` que devuelven `(B,3,84,84)`.
- No soporta tool calling, function calling, agentes multi-paso, texto, vision general ni audio.

## Casos de uso

- Investigacion en modelos de mundo: servir como banco de pruebas reproducible y ligero (34,5 M de parametros, 0,3 GB de repo) para estudiar coherencia de rollouts y deriva acumulada en simulaciones generativas.
- Aprendizaje por refuerzo basado en modelo: usar el modelo como simulador aprendido para entrenar o evaluar politicas en Space Invaders sin invocar el emulador de Atari, reduciendo coste computacional.
- Planificacion y busqueda: evaluar trayectorias de acciones generando futuros hipoteticos con `predict_next` y comparando recompensas estimadas sobre los fotogramas sintetizados.
- Demostracion educativa de difusion: ejemplo autocontenido para explicar difusion en espacio de pixeles, formulacion EDM y exportacion a ONNX en cursos y talleres.
- Benchmark de despliegue web: referencia para medir latencia y throughput de un bucle de difusion en el navegador con ONNX Runtime y fp16.
- Estudio de artefactos en modelos generativos de video: analizar la desaparicion de alienigenas o la perdida de proyectiles en rollouts largos como caso de estudio de acumulacion de error.

## Benchmarks y rendimiento

| Metrica | Diffusion Space Invaders | Baseline: copiar ultimo fotograma |
|---|---|---|
| PSNR al predecir el siguiente fotograma (partidas no vistas) | 45,3 dB | 34,1 dB |
| PSNR tras 50 fotogramas de rollout | 31,8 dB | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni metricas de lenguaje, ya que el modelo no procesa texto. La evaluacion completa esta en `docs/results.md` del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para el grafo ONNX con lote 1; el checkpoint PyTorch completo ocupa aproximadamente 0,3 GB de repositorio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU y en navegador via WebGPU/WASM con ONNX Runtime.
- Cabe holgadamente en GPU consumer e incluso en dispositivos de gama baja; no requiere A100 ni H100.
- Opciones de despliegue: ONNX Runtime (navegador y servidor), PyTorch con el paquete `wm` del repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; el diseno de un paso de muestreo por fotograma en fp16 apunta a inferencia interactiva en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diffusion Space Invaders | 34,5 M | 8 fotogramas 84x84 | Modelo de mundo Atari Space Invaders | MIT | Hugging Face + demo web |
| GameNGen (Google) | no disponible en la informacion | no disponible | Modelo de mundo para DOOM | no disponible en la informacion | paper, sin pesos publicos conocidos |
| DIAMOND (Mirage) | no disponible en la informacion | no disponible | Modelo de mundo para Atari/CS:GO | no disponible en la informacion | codigo y pesos publicos |

La comparacion cuantitativa con GameNGen y DIAMOND no esta disponible en la informacion proporcionada; se citan como alternativas de la misma categoria (modelos de mundo generativos para videojuegos) sin datos verificados de parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- El modelo rara vez elimina al jugador, por lo que la dinamica de dificultad y muerte no es fiel al juego original.
- En rollouts largos los alienigenas pueden desaparecer o aparecer de la nada y los proyectiles pueden perderse, por acumulacion de error generativo.
- Solo conoce el modo de juego por defecto de Space Invaders; no generaliza a otras variantes ni a otros juegos de Atari.
- No procesa texto ni lenguaje: no es adecuado para tareas de NLP, codigo o razonamiento simbolico.
- La licencia MIT cubre codigo y pesos, pero no Space Invaders ni el juego de Atari 2600, cuyos derechos pertenecen a sus titulares; el uso comercial del entorno o de los fotogramas generados requiere revision legal independiente.
- Riesgo de alucinacion visual: los fotogramas generados pueden ser plausibles pero fisicamente inconsistentes con las reglas del juego.
- No se documentan sesgos demograficos ni de otro tipo, dado que el dominio es un videojuego con graficos abstractos.

## Enlaces

- Hugging Face: https://huggingface.co/Syed-Masrur-Ahmed/diffusion-space-invaders-demo
- Demo jugable en navegador: https://syed-masrur-ahmed.github.io/Diffusion-Space-Invaders/
- Codigo y resultados (GitHub): https://github.com/Syed-Masrur-Ahmed/Diffusion-Space-Invaders
- Evaluacion completa: https://github.com/Syed-Masrur-Ahmed/Diffusion-Space-Invaders/blob/main/docs/results.md
