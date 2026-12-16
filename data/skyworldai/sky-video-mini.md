# SkyWorldAI/Sky-Video-Mini

## Resumen

Sky-Video-Mini es un adaptador LoRA de generacion de video texto-a-video publicado por SkyWorldAI, construido sobre el modelo base Wan-AI/Wan2.1-T2V-1.3B. Su proposito es aplicar un estilo visual concreto (denominado "skyvid style": nubes luminosas, cielo estrellado azul marino y escenas suenas y tiernas) mediante un trigger textual, manteniendo el requisito de hardware por debajo del de Sky Video v1, la version de mayor tamano del mismo autor.

El modelo se distribuye bajo licencia Apache 2.0 y se integra en el ecosistema Wan, por lo que hereda la arquitectura y el pipeline text-to-video del modelo base de 1.3B parametros. La model card indica explicitamente que el entrenamiento sigue en curso ("training in progress") y que los pesos y las muestras se publicaran mas adelante, por lo que a fecha de la informacion disponible no hay artefactos descargables ni resultados de calidad verificables.

Su relevancia actual es limitada pero practica: ofrece una via de bajo coste para generar clips cortos con una estetica consistente en GPUs de gama media, y sirve como ejemplo de adaptacion LoRA sobre un modelo de video abierto. El propio autor advierte de que se trata de un modelo pequeno, de clips cortos y que no alcanza el nivel de sistemas frontera como Veo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Wan-AI/Wan2.1-T2V-1.3B (text-to-video); arquitectura interna del base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (modelo base de 1.3B; el LoRA anade parametros adicionales no cuantificados en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (la model card indica que el archivo del modelo aun no se ha publicado) |

## Arquitectura y entrenamiento

Sky-Video-Mini no es un modelo entrenado desde cero, sino un adaptador LoRA sobre Wan2.1-T2V-1.3B, el modelo texto-a-video de 1.3B parametros de Wan-AI. El entrenamiento se orienta a inyectar un estilo visual especifico activado por el trigger "skyvid style", que produce nubes luminosas, cielos estrellados azul marino y escenas de tono sonado. Al apoyarse en el modelo base, hereda su arquitectura de difusion para video y su pipeline text-to-video, aunque la ficha no detalla la arquitectura interna del base (tipo de backbone, mecanismo de atencion o representacion temporal).

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de pasos, la resolucion o la duracion de los clips usados durante el ajuste. Tampoco se indica si hubo tecnicas de refinamiento adicionales. La model card senala que el entrenamiento esta en curso y que los archivos y muestras se publicaran en el repositorio, de modo que los detalles tecnicos definitivos podrian aparecer mas adelante. Un detalle operativo relevante: el modelo genera video sin audio, y el autor propone anadir sonido mediante el modulo MMAudio del repositorio Sky-Video-v1 (nodos de ComfyUI).

## Capacidades

- Generacion de video a partir de texto (pipeline text-to-video) con el estilo "skyvid style" activado por trigger.
- Produccion de clips cortos, segun la propia model card.
- Aplicacion de una estetica concreta: nubes luminosas, cielo estrellado azul marino y escenas sonadas.
- Compatibilidad con el ecosistema Wan y con flujos de ComfyUI (el autor referencia nodos de ComfyUI para el modulo de audio).
- Generacion de video silencioso; el audio se anade de forma externa con MMAudio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni modo de pensamiento.

## Casos de uso

- Generacion de clips atmosfericos para fondos de videojuegos o experiencias interactivas: el trigger de estilo permite producir cielos estrellados y nubes luminosas de forma consistente en clips cortos, utiles como material de relleno o transiciones.
- Prototipado rapido de storyboards con estetica sonada: al requerir menos VRAM que Sky Video v1, se puede iterar sobre ideas visuales en una GPU de gama media antes de pasar a un modelo mayor.
- Creacion de contenido para redes sociales con identidad visual fija: el estilo "skyvid style" actua como firma visual repetible en piezas breves, y el audio se incorpora despues con MMAudio en ComfyUI.
- Pruebas de concepto de pipelines texto-a-video en entornos academicos o de investigacion: el modelo base de 1.3B y la licencia Apache 2.0 facilitan experimentar con adaptadores LoRA y comparar estilos sin coste de licencia.
- Integracion en flujos ComfyUI para artistas tecnicos: al ser un LoRA sobre Wan, puede cargarse en los nodos existentes de Wan y combinarse con el modulo de audio del repositorio Sky-Video-v1.
- Generacion de material de ambientacion para presentaciones o demos internas: clips cortos de cielo nocturno y nubes luminosas que no requieren calidad cinematografica pero si una estetica coherente.
- Base para ajustes de estilo derivados: al ser un adaptador LoRA, otros desarrolladores pueden estudiar o reentrenar variantes del trigger sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al derivar de un modelo base de 1.3B parametros, el consumo sera inferior al de Sky Video v1, pero no se especifican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: la model card afirma que "runs on smaller GPUs than Sky Video v1", pero no concreta modelos ni VRAM minima.
- Opciones de despliegue: no se documentan explicitamente; el autor menciona ComfyUI (nodos de ComfyUI para MMAudio) y el ecosistema Wan, lo que sugiere despliegue via ComfyUI o los runners habituales de Wan. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, que ademas no son herramientas orientadas a difusion de video.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sky-Video-Mini | LoRA sobre base de 1.3B | No disponible (clips cortos segun el autor) | Sin benchmarks publicados | Apache 2.0 | Pesos aun no publicados (entrenamiento en curso) |
| Wan-AI/Wan2.1-T2V-1.3B | 1.3B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Publicado en Hugging Face |
| Sky Video v1 | No disponible | No disponible | No disponible | No disponible | Referenciado por el autor (repo Sky-Video-v1) |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se han podido contrastar cifras de rendimiento ni de contexto con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo pequeno y orientado a clips cortos; el propio autor indica que no alcanza el nivel de Veo ni de modelos frontera.
- Entrenamiento en curso: los archivos del modelo y las muestras aun no estan publicados, por lo que no es desplegable a fecha de la informacion disponible.
- Genera video sin audio; el sonido requiere un modulo externo (MMAudio en ComfyUI).
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- No hay benchmarks ni evaluaciones de calidad publicadas, lo que impide estimar su rendimiento real frente al modelo base.
- Al ser un LoRA sobre Wan2.1-T2V-1.3B, su uso esta condicionado a la disponibilidad y a los terminos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Wan2.1 antes de produccion.
- Riesgo de alucinacion visual y de artefactos temporal propio de los modelos de difusion de video de baja escala; no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SkyWorldAI/Sky-Video-Mini
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Repositorio Sky-Video-v1 (referenciado por el autor para el modulo MMAudio y nodos de ComfyUI): no se proporciona URL en la informacion disponible.
