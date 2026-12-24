# snow884/forbidden-peach-harley-quinn

## Resumen

`forbidden-peach-harley-quinn` es un adaptador LoRA publicado por el usuario de Hugging Face `snow884` sobre el modelo de generacion de video texto-a-video Wan-AI/Wan2.2-T2V-A14B. Su proposito es especializar el modelo base en la generacion de imagenes y clips de video centrados en una representacion concreta de un personaje tipo Harley Quinn (mujer de mediana edad, complexion pesada, coletas rosas y negras y traje de arlequin azul y blanco), manteniendo la identidad del sujeto entre tomas y planos.

El repositorio ocupa 0,6 GB, lo que corresponde al peso tipico de un conjunto de pesos LoRA y no a un modelo completo. El modelo base, Wan2.2-T2V-A14B, es un difusor texto-a-video de aproximadamente 14 mil millones de parametros, por lo que el adaptador hereda de el su arquitectura, su longitud de contexto y sus capacidades de generacion audiovisual.

La relevancia de esta ficha es limitada: se trata de un adaptador muy reciente (creado el 19 de diciembre de 2026) con cero descargas y cero "likes", sin documentacion tecnica sobre el proceso de entrenamiento ni datos de evaluacion. Resulta util para quien quiera reproducir o auditar adaptadores LoRA de personajes en modelos de video, pero no debe considerarse una pieza lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusor texto-a-video Wan2.2-T2V-A14B |
| Parametros totales | No disponible (0,6 GB de pesos del adaptador; el modelo base tiene ~14B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | other |
| Formato de pesos | No disponible (repo de 0,6 GB; se asume safetensors, no confirmado) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base Wan-AI/Wan2.2-T2V-A14B para ajustar su comportamiento sin reentrenar los pesos originales. El modelo base es un difusor texto-a-video de gran tamano (la nomenclatura A14B sugiere del orden de 14 mil millones de parametros), orientado a la generacion de clips de video a partir de descripciones textuales y, segun los ejemplos de la model card, tambien a la generacion de imagenes fijas condicionadas por una imagen de referencia.

No se ha publicado informacion sobre el dataset de entrenamiento, el numero de pasos, la tasa de aprendizaje, la composicion de las imagenes o videos utilizados, ni sobre si hubo etapas de refinamiento por preferencias humanas (RLHF/DPO). Tampoco se documenta ninguna innovacion tecnica adicional. La unica evidencia funcional son los prompts de ejemplo incluidos en la model card, que muestran instrucciones en ingles para fijar la identidad del sujeto y evitar que el modelo sustituya la figura por un paisaje o anada personas adicionales.

## Capacidades

- Generacion de imagenes fijas y clips de video a partir de prompts textuales en ingles, heredadas del modelo base Wan2.2-T2V-A14B.
- Generacion condicionada por una imagen de referencia ("image 1"), con instrucciones para preservar la identidad, los rasgos faciales, el peinado, las proporciones corporales, los colores y la vestimenta del sujeto.
- Control de encuadre y pose mediante lenguaje natural: los ejemplos cubren vistas de tres cuartos, perfiles izquierdo y derecho, vista trasera de tres cuartos, planos medios, planos de cuerpo entero y primeros planos.
- Control de iluminacion y ambiente descrito en texto: luz dorada de hora dorada, luz difusa, luz de ventana interior, luz tungsteno, iluminacion cinematografica lateral y fondos desenfocados.
- Consistencia de personaje entre tomas, guiada por instrucciones explicitas de conservacion de identidad.
- No se documentan capacidades de generacion de codigo, matematicas, razonamiento textual, tool calling, agentes, audio ni soporte multilingue.

## Casos de uso

- Creacion de hojas de personaje (character sheets) para produccion audiovisual: los prompts de ejemplo generan vistas frontales, de tres cuartos, perfiles y planos de espalda del mismo sujeto, lo que permite construir una referencia visual coherente antes de rodar o animar.
- Previsualizacion de vestuario y maquillaje: el adaptador puede generar imagenes de un personaje concreto en distintos planos e iluminaciones para validar decisiones de diseno sin sesion de fotografia.
- Generacion de clips cortos para prototipado de guion: los ejemplos incluyen una escena de video ("Harley Quinn is very fat locked in jail eating a gigantic cake"), util para ilustrar una secuencia antes de invertir en produccion.
- Pruebas de consistencia de personaje en pipelines de investigacion: el adaptador sirve como caso de estudio para medir la deriva de identidad entre tomas con distintos encuadres e iluminaciones.
- Aumento de datos sinteticos para entrenamiento de modelos de vision: las variaciones controladas de pose e iluminacion permiten generar conjuntos de imagenes etiquetadas de un mismo sujeto.
- Experimentacion academica con LoRA sobre difusores de video: el repositorio, de solo 0,6 GB, es ligero de descargar y permite reproducir el flujo de aplicacion de un adaptador sobre Wan2.2-T2V-A14B en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB, pero la inferencia exige cargar el modelo base Wan-AI/Wan2.2-T2V-A14B, de aproximadamente 14 mil millones de parametros.
- VRAM estimada para el modelo base en precision completa: no disponible con exactitud, pero por tamano parametrico se situa en el orden de decenas de gigabytes; con cuantizacion de 8 o 4 bits se reduce de forma sustancial. No se documentan cuantizaciones oficiales.
- GPU recomendadas para el modelo base: no disponible en la informacion proporcionada; por tamano, se requiere hardware de gama profesional (A100, H100 o similares) o configuraciones multi-GPU.
- Viabilidad en GPU de consumo: no confirmada; un difusor de ~14B no cabe en una RTX 4090 de 24 GB sin cuantizacion agresiva u offloading, y no hay documentacion que lo acredite.
- Opciones de despliegue: no disponibles en el repositorio; al ser un LoRA sobre un difusor de video, el despliegue depende de las herramientas compatibles con Wan2.2-T2V-A14B (vLLM, llama.cpp, Ollama y TGI no son aplicables a difusores de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `snow884/forbidden-peach-harley-quinn` | LoRA sobre Wan2.2-T2V-A14B | Adaptador de 0,6 GB; base ~14B | No disponible | other | Publico en Hugging Face, 0 descargas |
| Wan-AI/Wan2.2-T2V-A14B | Difusor texto-a-video base | ~14B | No disponible | No disponible en esta ficha | Publico en Hugging Face |
| Otros LoRA de personaje sobre Wan2.2 | Adaptadores LoRA | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento ni de modelos alternativos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy reciente (creado el 19 de diciembre de 2026) con cero descargas y cero "likes": no hay evidencia comunitaria de calidad ni de estabilidad.
- Licencia "other" sin texto explicito en la informacion disponible: es imprescindible revisar los terminos completos antes de cualquier uso comercial.
- El adaptador esta entrenado para un personaje concreto de ficcion; su uso puede implicar cuestiones de propiedad intelectual y de derechos de imagen del personaje representado.
- Los prompts de ejemplo describen un personaje con sobrepeso y una escena carcelaria; conviene evaluar el riesgo de sesgo y de representaciones estereotipadas antes de publicar resultados.
- No hay documentacion sobre sesgos, tasa de alucinacion visual ni fidelidad de identidad entre tomas; la consistencia depende de instrucciones explicitas en el prompt.
- Los prompts de ejemplo estan en ingles; no se confirma soporte de otros idiomas.
- No se documentan cuantizaciones ni requisitos de hardware oficiales, lo que complica la reproduccion en entornos limitados.
- Al ser un LoRA, cualquier cambio en el modelo base Wan2.2-T2V-A14B puede afectar a la compatibilidad y al comportamiento del adaptador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/snow884/forbidden-peach-harley-quinn
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
