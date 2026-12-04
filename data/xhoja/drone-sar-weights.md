# xhoja/drone-sar-weights

## Resumen

`xhoja/drone-sar-weights` es un conjunto de pesos entrenados para un proyecto de fin de master (MSc en Deep Learning y Reinforcement Learning) sobre busqueda y rescate con drones (search-and-rescue, SAR). No es un modelo de lenguaje: agrupa 15 detectores de celda basados en ResNet-18, 15 priors de vista general basados en ConvNeXt-T y 317 agentes de busqueda (270 MaskablePPO de Stable-Baselines3 y 47 politicas REINFORCE o destiladas en PyTorch), organizados en una rejilla de 8x6 celdas sobre fotografias aereas del dataset HERIDAL.

El problema que aborda es la planificacion de la trayectoria de un dron para localizar a una persona extraviada en un entorno aereo. El agente recibe informacion de un detector de celdas y de un prior de vista general, y decide donde mirar a continuacion. El repositorio incluye un manifiesto con checksums SHA-256 de cada fichero y un script de reproduccion que reconstruye las tablas del informe sin GPU ni dataset.

Es relevante ahora por su caracter reproducible y por servir como material docente: los pesos estan versionados por fold y semilla, se documenta la perdida y reentrenamiento de ocho checkpoints del prior, y se demuestra que su impacto en el resultado final de PPO es como maximo de 0,008. La licencia es exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble heterogeneo: ResNet-18 (detector de celdas), ConvNeXt-T (prior de vista general), MaskablePPO y REINFORCE (agentes de busqueda) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de rejilla 8x6 celdas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | research-only (research and teaching only) |
| Formato de pesos | `.pt` (checkpoints PyTorch) y `.zip` (Stable-Baselines3) |

## Arquitectura y entrenamiento

El sistema combina tres componentes. El detector de celdas es un ResNet-18 con una instancia por fold externo (5 folds), y existe una variante afinada sobre SARD (notebook 11), tambien con 5 folds. El prior de vista general es un ConvNeXt-T entrenado en un ensemble de 15 modelos (3 semillas x 5 folds). Los agentes de busqueda son MaskablePPO de Stable-Baselines3, con una instancia por combinacion de fold y semilla (270 en total), mas 47 politicas REINFORCE y destiladas guardadas como state dicts de PyTorch.

El entrenamiento se realizo sobre fotografias aereas del dataset HERIDAL (Universidad de Split), discretizadas en una rejilla de 8x6 celdas. Ocho checkpoints del prior (`ov25_cnx_s1` folds 2-4 y `ov25_cnx_s2` folds 0-4) se perdieron y se reentrenaron con la receta y semillas originales; sus predicciones out-of-fold coinciden bit a bit con las originales. El prior de test bloqueado promedia los 7 modelos originales, y ejecutar el test con los 15 (`scripts/test_full_prior.py`) desplaza PPO como maximo 0,008. El repositorio incluye `MANIFEST.sha256` con checksum, tamano y ruta de cada fichero.

## Capacidades

- Deteccion de celdas con presencia de persona sobre imagenes aereas (ResNet-18 por fold).
- Prior de vista general sobre el mapa de celdas (ConvNeXt-T en ensemble de 15 modelos).
- Planificacion de trayectoria de busqueda con acciones enmascaradas (MaskablePPO) sobre rejilla 8x6.
- Politicas REINFORCE y politicas destiladas como alternativas a PPO.
- Reproduccion completa de las tablas del informe a partir de episodios registrados, sin GPU ni dataset.
- Verificacion de integridad de los pesos mediante checksums SHA-256.
- No soporta tool calling, agentes conversacionales, vision general ni capacidades multilingues: es un sistema especifico de RL para SAR.

## Casos de uso

- Investigacion en RL aplicado a busqueda y rescate: permite reutilizar los agentes PPO y las politicas destiladas como linea base en experimentos de planificacion de trayectorias sobre rejilla.
- Docencia en deep learning y reinforcement learning: el paquete incluye detectores, priors y agentes versionados por fold y semilla, adecuados para practicas de evaluacion cruzada y analisis de varianza.
- Reproducibilidad de resultados cientificos: `scripts/reproduce.py` reconstruye las 90 cifras de la tabla de busqueda, las 54 de las estrategias manuales y reproduce los 69 agentes guardados episodio a episodio en CPU.
- Comparacion de algoritmos de RL: los 270 MaskablePPO y los 47 REINFORCE o destilados permiten contrastar PPO frente a REINFORCE y frente a destilacion en el mismo entorno.
- Estudio de ensembles de detectores: los 15 detectores ResNet-18 (5 folds x variante base y SARD) permiten analizar el efecto del afinado sobre SARD en la deteccion de celdas.
- Auditoria de integridad de artefactos: el manifiesto SHA-256 y el script de verificacion sirven como ejemplo de empaquetado reproducible de pesos para publicaciones.
- Prototipado de pipelines SAR en simulacion: el prior ConvNeXt-T y el detector pueden combinarse con el agente PPO para evaluar estrategias de cobertura antes de desplegar en un dron real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta que el reentrenamiento de ocho checkpoints del prior mantiene las predicciones out-of-fold identicas y que el uso de los 15 modelos frente a los 7 originales desplaza PPO como maximo 0,008.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,3 GB e incluye 15 detectores ResNet-18, 15 priors ConvNeXt-T y 317 agentes; la inferencia de un unico agente y su detector asociado es ligera, pero no se publican cifras.
- GPU recomendadas: no disponible. El script de reproduccion funciona en CPU en unos 5 minutos para tablas, reglas, agentes y analisis.
- Cabe en GPU de consumo: previsiblemente si para inferencia de un detector y un agente individuales, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: Stable-Baselines3 y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Se trata de un paquete de pesos especifico de un proyecto academico de RL para SAR, sin equivalentes publicos documentados en la ficha.

## Limitaciones y advertencias

- Licencia research-only: uso restringido a investigacion y docencia; no se autoriza uso comercial.
- Entrenado exclusivamente sobre HERIDAL (Universidad de Split) y una rejilla de 8x6 celdas; la generalizacion a otros entornos, sensores o resoluciones no esta validada.
- No es un modelo de lenguaje ni un sistema multimodal general: no dispone de tool calling, agentes conversacionales ni capacidades multilingues.
- Ocho checkpoints del prior fueron reentrenados tras perderse; aunque las predicciones out-of-fold coinciden bit a bit, conviene verificar los checksums con `MANIFEST.sha256` antes de usar.
- El prior de test bloqueado promedia 7 modelos, no los 15; usar los 15 altera PPO hasta 0,008, un caveat a tener en cuenta al comparar con resultados publicados.
- Riesgo de sobreajuste a los folds y semillas concretos: los resultados deben interpretarse dentro del protocolo de validacion cruzada del proyecto.
- No se documentan sesgos especificos, pero el dataset HERIDAL condiciona la distribucion de escenarios y la apariencia de las personas buscadas.
- No se dispone de informacion sobre latencia, throughput ni requisitos de VRAM, lo que limita la planificacion de un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/xhoja/drone-sar-weights
- Codigo del proyecto: https://github.com/xhoja/drone-sar-rl
- Dataset HERIDAL (Universidad de Split): no disponible en la informacion proporcionada
- Paper o blog del proyecto: no disponible en la informacion proporcionada
