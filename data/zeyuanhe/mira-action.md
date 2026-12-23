# ZeyuanHE/Mira-Action

## Resumen

Mira Action es un modelo de generacion de video para robotica desarrollado por ZeyuanHE, publicado en Hugging Face bajo el identificador `ZeyuanHE/Mira-Action`. El modelo predice conjuntamente video RGB y mapas de coordenadas canonicas (CCM, *Canonical Coordinate Maps*) a partir de una instruccion en lenguaje natural, la imagen RGB actual y el CCM actual, generando ocho fotogramas futuros por modalidad. Su proposito es servir como *world model* para politicas de robotica: a partir de las predicciones visuales se derivan acciones del robot.

El repositorio contiene dos checkpoints principales: uno preentrenado (entrenado con datos de DROID, AgiBot World Beta, TableVerse Franka y TableVerse ALOHA) y uno ajustado para la politica de RoboTwin 2.0 (cinco epocas sobre 400 demostraciones limpias en ocho tareas). Ambos comparten el mismo transformador de difusion (DiT) de Mira Action, junto con un VAE, un codificador de texto y un tokenizador congelados, mas un decodificador neuronal opcional para convertir CCM en acciones.

Es relevante porque propone representar la escena mediante mapas de coordenadas canonicas en lugar de solo pixeles, lo que facilita la conversion de predicciones visuales en acciones roboticas controlables. El tamano del repositorio es de 54,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con VAE, codificador de texto y tokenizador congelados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (VAE y codificador de texto bajo Apache 2.0) |
| Formato de pesos | PyTorch (`.pt`) y safetensors (`.safetensors`) |

## Arquitectura y entrenamiento

Mira Action se basa en un transformador de difusion (DiT) que genera de forma conjunta video RGB y mapas de coordenadas canonicas (CCM) condicionado por una instruccion de lenguaje, la imagen RGB actual y el CCM actual. La prediccion cubre ocho fotogramas futuros por modalidad. El modelo reutiliza un VAE, un codificador de texto y un tokenizador congelados tanto en ajuste fino como en inferencia, lo que reduce el coste de adaptacion a nuevas tareas.

El checkpoint preentrenado se entreno con datos de DROID, AgiBot World Beta, TableVerse Franka y TableVerse ALOHA. El checkpoint de RoboTwin se obtuvo ajustando el preentrenado durante cinco epocas sobre 400 demostraciones limpias repartidas en ocho tareas. Para pasar de CCM a acciones del robot se emplea un solver o un decodificador neuronal (`neural_decoder.pt`). No se ha proporcionado informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video RGB condicionada por instruccion en lenguaje natural e imagen actual.
- Prediccion conjunta de mapas de coordenadas canonicas (CCM) como representacion intermedia de la escena.
- Generacion de ocho fotogramas futuros por modalidad (RGB y CCM).
- Conversion de CCM en acciones roboticas mediante solver o decodificador neuronal.
- Soporte de ajuste fino a partir del checkpoint preentrenado para nuevas tareas de robotica.
- Evaluacion como politica en el entorno RoboTwin 2.0 con el checkpoint ajustado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general ni audio.

## Casos de uso

- Planificacion de politicas en manipulacion robotica: el modelo predice RGB y CCM futuros a partir de una instruccion y el estado visual actual; el decodificador neuronal convierte esas predicciones en acciones ejecutables por el robot.
- Evaluacion en RoboTwin 2.0: el checkpoint `robotwin.pt` permite ejecutar directamente la politica ajustada en las ocho tareas del benchmark, sirviendo como referencia reproducible para comparar metodos.
- Ajuste fino para nuevas tareas: el checkpoint preentrenado (DROID, AgiBot World Beta, TableVerse) actua como inicializacion para entrenar politicas en dominios roboticos especificos con menos datos.
- Generacion de datos sinteticos de video para robotica: los ocho fotogramas futuros por modalidad pueden usarse para aumentar datasets de demostraciones o entrenar modelos de percepcion.
- Aprendizaje de representaciones espaciales: los CCM proporcionan una senal de coordenadas canonicas util para investigar world models roboticos y su correspondencia con acciones.
- Integracion en pipelines de investigacion sobre world models: el modelo combina generacion de video y prediccion de acciones en un mismo DiT, lo que facilita experimentos de planificacion basada en modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 54,8 GB, por lo que el almacenamiento necesario para descargar todos los checkpoints y componentes es de al menos esa cifra.
- VRAM estimada para inferencia: no disponible; depende del tamano real del DiT, que no se ha publicado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo se distribuye como pesos PyTorch/safetensors para uso con el codigo propio del proyecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia de categoria, Mira Action pertenece a la familia de world models roboticos basados en generacion de video, pero no se han encontrado datos suficientes para una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mira Action | no disponible | no disponible | no disponible | no disponible | Hugging Face (`ZeyuanHE/Mira-Action`) |
| Alternativas de world models roboticos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se ha publicado informacion sobre sesgos del modelo.
- Riesgo de alucinacion visual: al ser un modelo generativo de video, las predicciones de fotogramas futuros pueden divergir de la realidad fisica; no se documentan metricas de fidelidad.
- La licencia del modelo no esta disponible, lo que impide confirmar si se permite uso comercial; solo el VAE y el codificador de texto se distribuyen bajo Apache 2.0.
- No se documentan idiomas soportados ni limitaciones de contexto.
- El checkpoint de RoboTwin esta ajustado a ocho tareas concretas; su generalizacion fuera de ese entorno no esta documentada.
- El uso en produccion requiere el codigo de inferencia y el solver o decodificador neuronal, que no se incluyen como paquetes desplegables estandar.
- El tamano del repositorio (54,8 GB) supone un coste significativo de almacenamiento y descarga.

## Enlaces

- Hugging Face: https://huggingface.co/ZeyuanHE/Mira-Action
