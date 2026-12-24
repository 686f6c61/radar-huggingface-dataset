# snow884/forbidden-peach-cassandra

## Resumen

`snow884/forbidden-peach-cassandra` es un adaptador LoRA publicado el 19 de diciembre de 2026 por el usuario `snow884` sobre el modelo base `Wan-AI/Wan2.2-T2V-A14B`, un modelo de generacion de video texto-a-video de la familia Wan 2.2. El repositorio ocupa 0,6 GB, un tamano coherente con pesos de adaptador (no con el modelo base completo) y la model card lo etiqueta explicitamente como `lora`, `wan` y `forbidden-peach`.

El adaptador esta orientado a la generacion de imagenes o fotogramas con consistencia de identidad: todos los ejemplos de la model card describen a un unico personaje (mujer joven de pelo rojo, ojos verdes, capa oscura con cierres de plata y varita de madera) y encadenan variaciones de encuadre (tres cuartos, perfil, plano cercano, cuerpo entero, vista trasera) manteniendo la identidad facial y el vestuario. Es relevante porque ejemplifica un caso de uso muy demandado en produccion audiovisual generativa: el "character lock", es decir, fijar un personaje coherente a lo largo de multiples planos y angulos sin reentrenar el modelo base.

No obstante, la informacion disponible es muy escasa: no se documentan datos de entrenamiento, hiperparametros, rango del LoRA, dataset, benchmarks, idiomas ni pipeline. Las etiquetas y el contenido de la model card son la unica fuente tecnica, por lo que los campos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base de generacion de video texto-a-video (Wan2.2-T2V-A14B); arquitectura interna del adaptador no disponible |
| Parametros totales | No disponible (el repo ocupa 0,6 GB, correspondiente a pesos del adaptador) |
| Parametros activos | No disponible (el modelo base Wan2.2-T2V-A14B es presumiblemente Mixture of Experts, aunque no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los prompts de ejemplo estan en ingles) |
| Licencia | `other` (licencia no estandar; condiciones no detalladas en la model card) |
| Formato de pesos | No disponible (el repo contiene 0,6 GB de pesos, formato concreto no especificado; probablemente safetensors de LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre `Wan-AI/Wan2.2-T2V-A14B`, un modelo difusion de generacion de video a partir de texto con aproximadamente 14.000 millones de parametros (segun la nomenclatura del base). La model card no especifica el rango del LoRA, las capas objetivo ni la configuracion de entrenamiento, por lo que no es posible detallar la composicion interna del adaptador.

El contenido de la model card sugiere que el entrenamiento se ha centrado en un unico sujeto "forbidden-peach" (un personaje femenino concreto definido por atributos fisicos y de vestuario muy especificos) y en la preservacion de su identidad a traves de cambios de camara e iluminacion. Los prompts de ejemplo insisten de forma repetida en instrucciones restrictivas del tipo "no reemplaces al sujeto", "no anadas otras personas" y "preserva la identidad, los rasgos faciales, el pelo, las proporciones y la ropa", lo que indica que el adaptador se ha ajustado para reforzar el anclaje de identidad y evitar el colapso hacia escenas vacias o personajes genericos. No se ha publicado informacion sobre el dataset, el numero de pasos, el uso de RLHF/DPO ni innovaciones tecnicas.

## Capacidades

- Generacion de imagenes o fotogramas de un personaje femenino concreto a partir de descripciones textuales detalladas.
- Consistencia de identidad entre planos: mantiene rasgos faciales, color de pelo, ojos, tono de piel y vestuario a lo largo de variaciones de encuadre.
- Variacion controlada de camara: tres cuartos izquierda y derecha, perfil izquierdo y derecho, vista trasera, plano cercano de rostro, plano medio sentado, contrapicado suave y cuerpo entero.
- Control de iluminacion y entorno mediante prompt: luz dorada de atardecer, luz nublada, luz de ventana interior, luz de tungsteno, luz de estudio neutra, luz dappled entre arboles.
- Generacion de expresiones: sonrisa segura, expresion concentrada, risa genuina, expresion decidida.
- Prompts de tipo negativo integrados en el texto (restricciones para no anadir personas ni sustituir al sujeto por paisajes).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matematicas, codigo, audio ni vision analitica: al tratarse de un adaptador generativo visual, estas capacidades no aplican.

## Casos de uso

- Preproduccion de personajes para cine o videojuego: el adaptador permite generar una hoja de personaje coherente con multiple angulos (frontal, perfiles, trasera, planos cercanos) usando el mismo prompt base, lo que acelera el diseno de referencias sin reentrenar el modelo.
- Storyboards y animaticos: se pueden generar fotogramas clave de un personaje en localizaciones distintas (parque, calle urbana, cafeteria) manteniendo la continuidad visual entre escenas.
- Avatares y presencia digital en redes: generacion de variaciones de retrato del mismo personaje con iluminaciones y expresiones diferentes, utiles para cuentas gestionadas por un unico personaje virtual.
- Prototipado rapido de personajes para prototipos de animacion: los prompts de la model card cubren poses estaticas y de caminar, lo que sirve para validar el diseno de vestuario y silueta antes de produccion.
- Finetuning de identidad en pipelines propios: al ser un LoRA, puede combinarse o sustituirse sobre el base Wan2.2-T2V-A14B en un flujo de difusion de video para generar clips con el mismo personaje.
- Pruebas de evaluacion de consistencia de identidad: investigadores pueden utilizar el adaptador como caso de prueba controlado para medir deriva de identidad entre planos y angulos generados por el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador. Al aplicarse sobre Wan2.2-T2V-A14B (aproximadamente 14.000 millones de parametros en el base), la VRAM necesaria vendra determinada por el modelo base y no por el LoRA de 0,6 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base Wan2.2 de 14B requiere en la practica GPUs de gama alta con amplia memoria (clase H100/A100 o superiores) para generacion de video, aunque no se detalla en los datos.
- Cabeza en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; por tratarse de un LoRA de difusion, el despliegue tipico requeriria el framework de difusion original compatible con Wan).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado modelos comparables documentados en la informacion proporcionada. El adaptador pertenece a la categoria de LoRA de identidad sobre modelos de video texto-a-video de la familia Wan2.2, pero no hay datos de otros adaptadores equivalentes en el material recibido.

## Limitaciones y advertencias

- La licencia es `other`, con condiciones no detalladas en la model card: es necesario revisar el repositorio y, en su caso, la licencia del modelo base Wan2.2-T2V-A14B antes de cualquier uso comercial.
- No se han documentado sesgos, pero al tratar un unico sujeto de apariencia muy concreta, el adaptador esta sesgado hacia ese personaje y puede degradar la generacion de otros sujetos o entornos.
- Riesgo de alucinacion visual: los prompts de la model card incluyen restricciones repetidas para evitar que el sujeto desaparezca o se sustituya por paisajes, lo que sugiere que este fallo es frecuente sin esas instrucciones.
- No se especifican idiomas: los ejemplos estan en ingles y no hay evidencia de soporte de prompts en castellano.
- No se documenta el rango del LoRA ni las capas entrenadas, lo que dificulta reproducir el ajuste o combinarlo con otros adaptadores.
- No hay benchmarks ni evaluaciones cuantitativas: el rendimiento en consistencia de identidad no puede verificarse a partir de la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion por parte de la comunidad.
- No se especifica la longitud de contexto de video ni la resolucion de salida.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-cassandra
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
