# wwqcleverghost/junimo-kart-ppo

## Resumen

Junimo Kart PPO es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO de Stable-Baselines3 para jugar a Junimo Kart, el minijuego de carrito minero de la taberna de Stardew Valley. Lo desarrolla el usuario wwqcleverghost y se distribuye como un repositorio de 16,8 GB en Hugging Face, con el codigo de entrenamiento y el mod SMAPI que expone el minijuego mediante un puente TCP/JSON local.

El agente observa el estado del minijuego a traves de ese puente y decide cada 3 fotogramas si mantiene pulsado o suelta el boton de salto. El entrenamiento acumula 295,15 millones de pasos de entorno, con checkpoints intermedios evaluados y curvas de entrenamiento publicadas en W&B. No es un modelo de lenguaje ni una red neuronal generativa: es una politica de control para una tarea concreta, y su relevancia radica en ser un ejemplo reproducible de RL aplicado a un videojuego real con evaluacion exhaustiva por nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (PPO, Stable-Baselines3); topologia de red no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; decision cada 3 fotogramas sobre observacion del minijuego |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de Stable-Baselines3, 16,8 GB) |

## Arquitectura y entrenamiento

El modelo es un agente PPO implementado con Stable-Baselines3, entrenado durante 295,15 millones de pasos de entorno. La interaccion con el juego se realiza mediante un mod de SMAPI que expone Junimo Kart a traves de un puente TCP/JSON local, de modo que el agente recibe el estado del minijuego y emite una accion binaria (mantener o soltar el salto) cada 3 fotogramas. No se detalla en la informacion disponible la topologia exacta de la red (capas, dimensiones de la observacion, funcion de recompensa ni hiperparametros del PPO).

El entrenamiento se documento con checkpoints intermedios evaluados a 41,95M, 56,25M, 150,05M, 199,95M y 295,15M de pasos, con curvas registradas en W&B. La evaluacion se realizo bajo las reglas reales del minijuego (3 vidas extra, game over en la cuarta muerte, desde el inicio del nivel), con 32 episodios por celda y acciones muestreadas como en entrenamiento, ademas de una variante con la accion mas probable.

## Capacidades

- Control de un videojuego concreto: Junimo Kart de Stardew Valley, mediante acciones binarias de salto cada 3 fotogramas.
- Toma de decisiones en tiempo real a partir de observaciones del estado del minijuego obtenidas por el puente TCP/JSON.
- Generalizacion entre niveles: se evaluan 9 niveles (brown, frost, water, dark, lava, heavenly, sunset, bonus y mushroom) con tasas de finalizacion distintas.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el agente y su codigo sirven como caso de estudio reproducible de PPO aplicado a un entorno de juego real con evaluacion por nivel y checkpoints intermedios.
- Desarrollo de mods y puentes de interaccion: el mod SMAPI y el puente TCP/JSON pueden reutilizarse para exponer otros minijuegos de Stardew Valley a agentes externos.
- Benchmarking de algoritmos RL: las tasas de finalizacion por nivel y las curvas de entrenamiento permiten comparar variantes de PPO, funciones de recompensa o representaciones de observacion.
- Automatizacion de pruebas de juego: el agente puede ejecutar partidas repetidas para detectar fallos de colisiones, fisicas o logica en el minijuego bajo condiciones controladas.
- Educacion y divulgacion: el repositorio incluye videos de episodios y graficas de tasa de muerte, utiles para explicar conceptos de RL (recompensa, politica, evaluacion estadistica).
- Analisis de robustez: la diferencia entre acciones muestreadas y accion mas probable por nivel permite estudiar la sensibilidad de la politica a la estocasticidad en la seleccion de acciones.

## Benchmarks y rendimiento

Tasas de finalizacion por nivel bajo las reglas reales (3 vidas extra, 32 episodios por celda, acciones muestreadas salvo en la ultima columna):

| Nivel (tema) | 56,25M | 199,95M | 295,15M | 295,15M, accion mas probable |
|---|---|---|---|---|
| 0 brown (minas) | 56% | 69% | 88% | 78% |
| 1 frost (hielo) | 62% | 91% | 91% | 88% |
| 2 water (mar) | 41% | 41% | 50% | 75% |
| 3 dark (fantasma) | 6% | 22% | 34% | 22% |
| 4 lava (lava) | 75% | 78% | 84% | 69% |
| 5 heavenly (slime) | 44% | 75% | 84% | 81% |
| 6 sunset (atardecer) | 0% | 41% | 41% | 62% |
| 8 bonus (bonus) | 84% | 91% | 100% | 97% |
| 9 mushroom (setas) | 22% | 53% | 53% | 66% |

El autor advierte que con 32 episodios por celda la incertidumbre es de hasta ±17 puntos porcentuales (intervalo del 95%), por lo que debe leerse la tendencia y no un valor aislado. La probabilidad estimada de completar los 8 niveles en una sola partida con el modelo final es de 1 entre 48 con acciones muestreadas y 1 entre 39 con la accion mas probable; es el producto de las tasas por nivel y no se registro ninguna partida completa de 8 niveles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 16,8 GB, pero no se desglosa el tamano de los pesos de la politica.
- GPU recomendadas: no disponibles; no se especifican requisitos de GPU para entrenamiento ni inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el agente se ejecuta con Stable-Baselines3 y requiere el mod SMAPI y el puente TCP/JSON local para interactuar con Stardew Valley; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la politica decide cada 3 fotogramas del juego.

## Comparativa con modelos similares

No se han publicado comparativas con otros agentes de RL para Junimo Kart en la informacion disponible. Como referencia de categoria, se trata de un agente PPO de Stable-Baselines3 para una tarea de control concreta, no comparable en parametros, contexto ni licencia con modelos de lenguaje.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Junimo Kart PPO | No disponible | No aplica | Tasas por nivel de 34% a 100% (295,15M pasos) | No disponible | Hugging Face, 172.002 descargas |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un agente de RL, su comportamiento esta limitado al entorno de entrenamiento y a la distribucion de niveles evaluada.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la politica puede fallar en niveles con baja tasa de finalizacion (dark 34%, sunset 41%, water 50%, mushroom 53%).
- Limitaciones de contexto o idioma: no aplica; el agente solo opera sobre Junimo Kart a traves del puente TCP/JSON.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para produccion: la evaluacion usa 32 episodios por celda (±17 puntos porcentuales al 95%), no se registro ninguna partida completa de 8 niveles y la probabilidad estimada de completar el juego es de 1 entre 39 y 1 entre 48.
- Dependencia externa: requiere Stardew Valley, SMAPI y el mod/puente TCP/JSON del repositorio de GitHub para funcionar.
- El repositorio es de gran tamano (16,8 GB) y no se detalla que parte corresponde a pesos, videos u otros artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/wwqcleverghost/junimo-kart-ppo
- Codigo (mod y entrenamiento): https://github.com/wwqcleverghost/junimo-kart-ppo
- Curvas de entrenamiento (W&B): https://forge.coreweave.com/wandb/wwqcleverghost/junimo-kart-ppo
