# snow884/forbidden-peach-anna-maria

## Resumen

`snow884/forbidden-peach-anna-maria` es un adaptador LoRA publicado en Hugging Face el 19 de diciembre de 2026 por el usuario `snow884`. No es un modelo independiente: se trata de un ajuste fino de bajo rango (Low-Rank Adaptation) pensado para aplicarse sobre el checkpoint base `Wan-AI/Wan2.2-T2V-A14B`, un modelo de generacion de video texto-a-video de la familia Wan 2.2. La funcion del adaptador es fijar la identidad visual de un personaje concreto, denominado "Anna Maria" en la documentacion del repositorio: una mujer rubia de unos treinta y tantos anos, con tiara y vestido largo de seda, segun los ejemplos que acompanan a la ficha.

El repositorio ocupa aproximadamente 0,6 GB, un tamano coherente con pesos de adaptador y no con el modelo base completo. La model card incluye varios ejemplos de prompts con resultados declarados (un retrato, un video y una serie de imagenes fijas con distintas angulaciones) que muestran un uso orientado a la consistencia de personaje en generacion de imagen y video.

Su relevancia practica es limitada pero especifica: para quien necesite reproducir un personaje concreto de forma consistente a traves de varias generaciones sobre Wan 2.2, un adaptador LoRA de este tipo evita reentrenar el modelo base y reduce los requisitos de almacenamiento y despliegue. No obstante, el repositorio no publica metricas, dataset de entrenamiento, hiperparametros ni informacion de licencia detallada, por lo que cualquier evaluacion seria debe hacerse con pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo base texto-a-video (Wan 2.2 T2V A14B); la arquitectura interna del adaptador no esta detallada |
| Parametros totales | No disponible el numero de parametros del adaptador; el modelo base es Wan-AI/Wan2.2-T2V-A14B (tamano de repo: 0,6 GB) |
| Parametros activos | No disponible (el modelo base es de tipo MoE de 14B activos segun su nomenclatura, aunque la informacion proporcionada no lo detalla) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | No disponible (repo de 0,6 GB, compatible con el flujo de LoRA de Wan, sin detalle en la informacion) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, es decir, una capa de pesos de bajo rango que se injerta en el modelo base `Wan-AI/Wan2.2-T2V-A14B` para modificar su comportamiento sin alterar ni duplicar el conjunto completo de pesos. La etiqueta `lora` y la referencia `base_model` del repositorio confirman esta naturaleza. El modelo base pertenece a la familia Wan 2.2, orientada a generacion de video a partir de texto, con una variante denominada T2V de clase A14B.

La informacion disponible no indica el rango, los modulos objetivo, la tasa de aprendizaje, el numero de pasos, el dataset de imagenes o videos empleado, ni si hubo una etapa de seleccion de checkpoints o refinamiento. Tampoco se documenta si el adaptador se entreno solo para generacion de imagen fija o tambien para video; los ejemplos de la ficha mezclan un retrato, un video (fichero `disgusting-homeless-man-shocks-a-rich-woman.mp4`) y un conjunto de imagenes fijas con encuadres de tres cuartos, perfiles y cuerpo entero. No hay informacion sobre uso de tecnicas como decodificacion especulativa, atencion lineal o destilacion.

Los ejemplos de prompt de la model card comparten una misma estructura de control de identidad: instrucciones explicitas de preservar rasgos faciales, peinado, proporciones y ropa de una imagen de referencia, con prohibicion de sustituir al sujeto o anadir personas adicionales. Esto sugiere que el adaptador se ha orientado a reforzar la consistencia de un personaje en tareas de imagen-a-imagen o imagen-a-video con imagen de referencia, aunque no se documenta la pipeline real.

## Capacidades

- Generacion y manipulacion de imagenes y video condicionadas por texto, aplicando el adaptador sobre Wan-AI/Wan2.2-T2V-A14B.
- Consistencia de identidad de un personaje concreto ("Anna Maria") a traves de distintos encuadres: tres cuartos, perfil, espalda, primer plano y cuerpo entero.
- Control mediante prompts muy detallados de atributos fisicos (cabello, tiara, vestido, tacones, paraguas) y de condiciones de iluminacion.
- Instrucciones negativas orientadas a mantener al sujeto en cuadro y no sustituirlo por paisajes o salas.
- Generacion de video a partir de texto con una narrativa corta, segun el ejemplo de la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision-analisis, audio, modo de pensamiento ni capacidades multilingues.

## Casos de uso

- Series de personaje consistente: generar varias imagenes fijas del mismo personaje en diferentes angulos y localizaciones aplicando el adaptador sobre Wan 2.2, util para preproduccion de videojuegos, expansion de guiones o diseno de vestuario.
- Prototipado de escenas de video texto-a-video: producir clips cortos con un personaje definido por texto e imagen de referencia, sin tener que reentrenar el modelo base en cada iteracion.
- Diseno de storyboards y previsualizacion: crear secuencias de encuadres (perfil izquierdo, tres cuartos, cuerpo entero) que comparten identidad para presentar a un cliente antes de producir material final.
- Investigacion sobre LoRA en modelos texto-a-video: usar el adaptador como caso de estudio para medir hasta que punto un LoRA pequeno mantiene coherencia de identidad en toda la ventana generativa del modelo base.
- Generacion de material visual de bajo coste: al requerir solo el adaptador (0,6 GB) junto al base, es viable en entornos donde no se puede almacenar o servir un checkpoint adicional completo.
- Evaluacion de estabilidad de identidad entre tareas: comparar los resultados de imagen fija y de video del mismo personaje para detectar deriva visual, un analisis habitual antes de desplegar adaptadores de personaje en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas cuantitativas (FID, CLIP-score, consistencia de identidad, PSVD, etc.) ni comparaciones numericas con otros adaptadores o con el modelo base sin adaptar.

## Requisitos de hardware

- El adaptador ocupa 0,6 GB, pero la inferencia exige cargar el modelo base `Wan-AI/Wan2.2-T2V-A14B`; la VRAM necesaria vendra determinada por ese modelo base y por la cuantizacion elegida, no por el LoRA.
- No se dispone en la informacion proporcionada de cifras de VRAM para inferencia del modelo base ni del adaptador.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) ni si el conjunto cabe en GPU de consumo.
- No se documentan opciones de despliegue concretas (vLLM, llama.cpp, Ollama, TGI u otras); al tratarse de un adaptador LoRA para un modelo texto-a-video, el despliegue debe hacerse con la pipeline que soporte Wan 2.2.
- No hay datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA de la familia Wan 2.2 ni datos comparables de rendimiento para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar posibles sesgos de composicion, representacion de genero, etnia o edad derivados de las imagenes usadas.
- Riesgo alto de alucinacion visual y deriva de identidad: al ser un adaptador LoRA sobre un modelo de video, la coherencia del personaje puede degradarse en planos dificiles (movimiento rapido, iluminacion extrema, multiples sujetos).
- Los ejemplos de la ficha presentan al personaje en situaciones narrativas controvertidas (reacciones de asco hacia una persona sin hogar), lo que debe tenerse en cuenta al reutilizar el adaptador en produccion por el riesgo reputacional y de sesgo social.
- Licencia `other`: no se detallan los terminos de uso comercial ni las restricciones; es imprescindible consultar la licencia del modelo base Wan-AI/Wan2.2-T2V-A14B antes de desplegar.
- Repositorio sin descargas ni "likes" al momento de la consulta y sin `pipeline` declarada: no hay garantia de mantenimiento, soporte ni calidad de los pesos.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento con prompts en castellano.
- La mayoria de los campos tecnicos (contexto, cuantizaciones, formato de pesos) estan sin documentar, lo que dificulta la reproducion exacta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/snow884/forbidden-peach-anna-maria
- Modelo base en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
