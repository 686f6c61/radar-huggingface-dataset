# snow884/forbidden-peach-pig

## Resumen

`forbidden-peach-pig` es un adaptador LoRA publicado por el usuario snow884 sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video de la familia Wan 2.2. El adaptador se distribuye como un repositorio de 0,6 GB con etiquetas que lo identifican como LoRA para Wan y con la tematica "forbidden-peach", sin que la model card documente de forma explicita el dataset, el procedimiento de entrenamiento ni los hiperparametros empleados.

El interes practico del repositorio esta en los ejemplos incluidos en la propia model card: prompts de generacion de video (un cerdo de granja fotorrealista, una escena narrativa con un personaje llamado Rufus) y una bateria de prompts de consistencia de sujeto orientados a generar "stills" en distintos angulos (frontal, tres cuartos izquierda y derecha, perfil, contrafrontal, primer plano, cuerpo entero). Esos ejemplos sugieren que el adaptador se ha ajustado para reforzar la coherencia de identidad del sujeto a lo largo de vistas y planos, una de las dificultades clasicas de los modelos texto-a-video.

No obstante, el repositorio presenta un perfil de uso muy bajo (0 descargas, 0 likes en el momento de la consulta) y la documentacion disponible es escasa: no se detallan parametros, contexto, idiomas ni resultados de benchmarks. Cualquier evaluacion en produccion deberia partir de una validacion propia sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan-AI/Wan2.2-T2V-A14B (modelo base de generacion texto-a-video) |
| Parametros totales | No disponible (el adaptador ocupa 0,6 GB; el modelo base tiene 14B segun su nomenclatura) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | other (sin especificar en la informacion disponible) |
| Formato de pesos | No disponible (repositorio de 0,6 GB; formato concreto no indicado) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se aplican sobre las capas del modelo base Wan-AI/Wan2.2-T2V-A14B sin modificar sus pesos originales. La arquitectura efectiva en inferencia es, por tanto, la del modelo base, que segun su nomenclatura corresponde a un modelo de 14B parametros de la familia Wan 2.2 orientado a generacion de video a partir de texto.

La informacion disponible no detalla el numero de tokens o clips de entrenamiento, la composicion del dataset, el rango del LoRA, la tasa de aprendizaje ni si se emplearon tecnicas de ajuste adicionales. Tampoco se documentan innovaciones tecnicas propias. Los ejemplos de la model card apuntan a un entrenamiento centrado en dos ejes: la generacion de escenas de tematica concreta (granja, cerdos, personajes caracterizados) y el mantenimiento de la consistencia de identidad del sujeto entre vistas, con prompts que instruyen explicitamente a preservar "identity, facial features, hair, body proportions, colors, and clothing" de una imagen de referencia.

## Capacidades

- Generacion de video a partir de texto (texto-a-video) heredada del modelo base Wan2.2-T2V-A14B, condicionada por el adaptador LoRA.
- Generacion de imagenes fijas ("stills") en multiples angulos de un mismo sujeto: frontal, tres cuartos a izquierda y derecha, perfil izquierdo y derecho, tres cuartos trasero, primer plano y cuerpo entero.
- Consistencia de identidad del sujeto entre planos, con prompts de ejemplo que exigen preservar rasgos faciales, peinado, proporciones, colores y vestuario a partir de una imagen de referencia.
- Control de encuadre y pose mediante instrucciones en lenguaje natural (plano medio, perfil, contrapicado leve, plano de cuerpo entero).
- Control de iluminacion y escenario mediante prompt (luz de estudio, hora dorada, luz tungsteno, exterior nublado, patio de piedra, sendero arbolado).
- Soporte de prompts narrativos multiaccion para escenas de video con progresion argumental (ejemplo de Rufus en la granja).
- Capacidades de tool calling, agentes, razonamiento, codigo, matematicas, vision o audio: no disponibles o no aplicables a este tipo de modelo.
- Capacidades multilingues: no documentadas; todos los ejemplos estan en ingles.

## Casos de uso

- Generacion de hojas de personaje (character sheets) consistentes: usando los prompts de vista multiple de la model card se puede producir un conjunto de imagenes de un mismo personaje en frontal, perfiles, tres cuartos y cuerpo entero, util como material de preproduccion para animacion, storyboards o diseno de videojuegos.
- Prototipado rapido de escenas narrativas: los prompts narrativos de la model card (la historia de Rufus en la granja) permiten generar clips cortos de prueba para validar guiones o ideas antes de una produccion mayor.
- Previsualizacion de vestuario y caracterizacion: los prompts que exigen preservar "clothing" y "body proportions" permiten generar vistas de un mismo sujeto con el mismo vestuario bajo distintas condiciones de luz, util para direccion de arte.
- Generacion de material de referencia para modelos de imagen: los stills en angulos controlados sirven como dataset de referencia para entrenar otros adaptadores o para alimentar pipelines de consistencia de personaje.
- Creacion de contenido tematico de granja y animales: el adaptador parece ajustado a esa tematica concreta (prompts de cerdo, corral, granja), por lo que puede usarse para generar material ilustrativo de esa tematica con menor necesidad de prompt engineering.
- Experimentacion e investigacion sobre LoRA en modelos de video: el repositorio es un caso de estudio de adaptacion de bajo rango sobre Wan2.2-T2V-A14B, util para investigar como se comportan los adaptadores en tareas de consistencia de sujeto.
- Pruebas de evaluacion de coherencia de identidad: la bateria de prompts de la model card puede reutilizarse como suite de evaluacion cualitativa para medir deriva de identidad entre planos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB, pero la inferencia requiere cargar el modelo base Wan-AI/Wan2.2-T2V-A14B, de 14B parametros; el requisito real de VRAM viene determinado por el modelo base y no por el LoRA.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general de la categoria, un modelo de 14B en precision completa requiere del orden de 28 GB solo para pesos, y menos con cuantizacion; no se dispone de datos especificos del modelo base en esta ficha.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabe esperar la necesidad de GPUs de gama alta (A100, H100 o similares) o configuraciones multi-GPU, pero no hay datos confirmados en la informacion disponible.
- Compatibilidad con GPU de consumo (RTX 4090 y similares): no disponible.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni ningun runtime concreto para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia estructural, este adaptador se apoya en Wan-AI/Wan2.2-T2V-A14B, que es el unico modelo con el que guarda relacion documentada en la model card.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snow884/forbidden-peach-pig | LoRA sobre Wan2.2-T2V-A14B | No disponible (adaptador de 0,6 GB) | No disponible | other | Hugging Face, 0 descargas, 0 likes |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base texto-a-video | 14B (segun nomenclatura) | No disponible | No disponible en esta info | Modelo base referenciado |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Documentacion muy escasa: no se detallan parametros, contexto, dataset de entrenamiento, hiperparametros del LoRA ni formato de pesos, lo que dificulta reproducir o auditar el ajuste.
- Licencia "other" sin texto especificado en la informacion disponible: antes de cualquier uso comercial hay que consultar los terminos exactos del repositorio y, en su caso, la licencia del modelo base Wan-AI/Wan2.2-T2V-A14B.
- El adaptador esta especializado en una tematica concreta ("forbidden-peach-pig", escenas de granja y cerdos) y en consistencia de sujeto; su comportamiento fuera de esos dominios no esta documentado.
- Riesgo de deriva de identidad: los propios prompts de ejemplo insisten en "preserve the exact identity, facial features, hair, body proportions, colors, and clothing", lo que sugiere que sin instrucciones explicitas el modelo puede alterar el sujeto entre planos.
- Riesgo de alucinacion visual y artefactos propios de los modelos texto-a-video (manos, rostros, coherencia temporal), no evaluado en la informacion disponible.
- Idiomas soportados no documentados; los ejemplos estan en ingles y no hay evidencia de buen rendimiento en castellano.
- Perfil de uso nulo (0 descargas, 0 likes) y actualizacion reciente (diciembre de 2026): no hay evidencia de comunidad, mantenimiento ni soporte.
- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que cualquier decision de produccion debe basarse en pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-pig
- Modelo base referenciado: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
