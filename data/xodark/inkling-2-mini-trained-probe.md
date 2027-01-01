# Xodark/inkling-2-mini-trained-probe

## Resumen

Inkling 2 Mini trained probe es un conjunto de pesos auxiliares (no un modelo de lenguaje en si) desarrollado por el usuario Xodark para el Looped Lens Challenge. Se trata de sondas de baja rango (low-rank probes) que, aplicadas sobre los estados ocultos de un transformer con bucles como `thinkingmachines/Inkling-2-Mini`, mejoran la lectura de predicciones intermedias mediante decodificacion tipo logit lens. El repositorio tiene 0,1 GB y contiene tensores en float16 para visitas concretas de capas (24, 34, 35, 36, 43, 44, 45, 46 y 47).

El modelo subyacente, Inkling 2 Mini, ejecuta las capas 6 a 17 tres veces, lo que genera 48 visitas de capa. Sobre esas visitas, la sonda escala los estados a raiz cuadrada media unitaria y decodifica con el `lm_head` del modelo base tras aplicar una transformacion de baja rango que combina el estado actual `h` con estados previos `b_1..b_4` reservados por bloques anteriores. El objetivo es obtener una lectura mas fiable de lo que el modelo "piensa" en tokens intermedios, especialmente en tareas con palabras ocultas, errores ortograficos y sumas simples.

Su relevancia es de investigacion en interpretabilidad: no es un modelo generativo para produccion, sino una herramienta para auditar representaciones internas de transformers con bucles. La licencia MIT facilita su reutilizacion en experimentos academicos, aunque su utilidad practica queda restringida al modelo base concreto y a las visitas entrenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales de baja rango sobre un transformer con bucles (modelo base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | No disponible (pesos de sonda: U de 11520x32 y V de 2304x32 por visita, mas coeficientes A de tamano 4) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (todos los tensores en float16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

La sonda actua en visitas concretas del transformer con bucles: en la visita `v` toma el estado corriente `h` y los estados `b_1..b_4` apartados por bloques anteriores (rellenados con ceros si hay menos), los normaliza a raiz cuadrada media unitaria y decodifica con:

`lm_head(norm(h + sum_i A_i b_i + V (U^T [h, b_1, .., b_4])))`

Las visitas cubiertas en el probe principal son 24, 34, 35, 36, 43, 44, 45, 46 y 47, con tensores `v{visit}.A` (tamano 4), `v{visit}.U` (11520x32) y `v{visit}.V` (2304x32), todos en float16. Ademas, el repositorio incluye `text_and_patch_lens*.safetensors` con dos lentes de baja rango por visita (24, 34, 36, 40 y 42 a 47), una para posiciones de texto y otra para parches de imagen, con nombres `text.<visit>.<A|U|V|bias>` e `img.<visit>.<A|U|V|bias>`.

El entrenamiento del probe principal uso aproximadamente 4.800 preguntas y textos cortos, cada uno con una palabra oculta que el lector debe adivinar: escenas, finales de frase, preguntas directas y de dos pasos, palabras mal escritas y sumas pequenas. La mayoria fueron escritas por un modelo de lenguaje para este proposito. La funcion de perdida es entropia cruzada sobre la palabra oculta en el ultimo token, con una penalizacion por el tamano de la edicion. Las palabras ocultas de los conjuntos de test se excluyeron del entrenamiento (excepto los digitos en las sumas) y no se uso ninguna pregunta del leaderboard.

Para el text and patch lens se usaron unas 32.000 preguntas cortas, sumas, errores ortograficos y escenas (unas 2.500 procedentes de `prajvalrasik/looped-lens-experiments`, MIT) y unos 20.500 parches de 1.869 fotos de ADE20K y COCO. La regla de color de parche sigue la entrada de `miscv32/looped-lens-challenge` (MIT). Tampoco se uso ninguna pregunta puntuada.

## Capacidades

- Lectura interpretativa de estados ocultos intermedios en transformers con bucles mediante logit lens mejorado.
- Mejora de la decodificacion de palabras ocultas en tareas de preguntas cortas, escenas y finales de frase.
- Deteccion y lectura de palabras mal escritas (donde se concentra la mayor parte de la mejora frente al logit lens clasico).
- Soporte de sumas pequenas con digitos ocultos.
- Lens especifica para posiciones de texto y para parches de imagen (text and patch lens), con deteccion de parche cuando la norma del primer estado de bloque es inferior a 25.
- No es un modelo generativo: no produce texto nuevo ni soporta tool calling, agentes, vision generativa ni capacidades multilingues declaradas.

## Casos de uso

- Auditoria de interpretabilidad en investigacion: aplicar la sonda sobre Inkling 2 Mini para inspeccionar que representaciones internas en visitas concretas (24, 34-36, 43-47) estan alineadas con palabras candidatas, como evidencia en estudios de mecanistica.
- Evaluacion de transformers con bucles: comparar el logit lens clasico frente a la sonda en tareas de palabras ocultas y medir si el estado reutilizado en visitas tardias conserva informacion semantica.
- Analisis de errores ortograficos: usar la sonda en tareas de palabras mal escritas, donde el autor reporta 84 aciertos frente a 65 del logit lens sobre 96 preguntas, para diagnosticar como el modelo corrige o preserva grafias.
- Deteccion de representaciones multimodales: emplear el text and patch lens para clasificar posiciones como texto o parche de imagen y leer predicciones en cada modalidad por separado.
- Formacion y docencia: usar el repositorio como ejemplo reproducible de como entrenar sondas de baja rango sobre estados intermedios de un transformer con bucles, con perdida de entropia cruzada y penalizacion de edicion.
- Validacion de pipelines de interpretabilidad: integrar la sonda en un flujo de evaluacion automatica que compare lecturas intermedias con la salida final del modelo base en conjuntos de preguntas cortas.

## Benchmarks y rendimiento

El autor reporta resultados en conjuntos de test propios (tasa de acierto, coincidencia exacta, un voto por visita, media de diez conjuntos pequenos, 719 preguntas):

| Lens | Media | Palabras mal escritas (96) | Media sin palabras mal escritas |
|---|---|---|---|
| Logit lens | 0,581 | 65 aciertos | 0,571 |
| This probe | 0,613 | 84 aciertos | 0,584 |

La mayor parte de la ganancia se concentra en palabras mal escritas; en el resto de conjuntos la diferencia queda dentro del ruido. El autor advierte que estos conjuntos se usaron para decidir los siguientes pasos, por lo que la media puede ser ligeramente optimista. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el repositorio ocupa 0,1 GB y los tensores estan en float16. El coste real depende del modelo base Inkling 2 Mini, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. La sonda es ligera (matrices U de 11520x32 y V de 2304x32 por visita), por lo que la carga dominante es la del modelo base.
- Cabe en GPU consumer: la sonda en si cabe en cualquier GPU con al menos unos cientos de MB libres; el modelo base condiciona el requisito real.
- Opciones de despliegue: no se especifican en la model card; al ser safetensors float16, se puede cargar con PyTorch o safetensors en un script de analisis. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling 2 Mini trained probe (este) | Sonda de baja rango sobre transformer con bucles | U 11520x32, V 2304x32 por visita; A de 4 | No disponible | 0,613 de media en test propio (719 preguntas) | MIT | Hugging Face, repo de 0,1 GB |
| Logit lens clasico | Metodo sin entrenamiento | 0 (usa lm_head del modelo base) | Igual que el modelo base | 0,581 de media en el mismo test | No aplica | Implementacion estandar en librerias de interpretabilidad |
| prajvalrasik/looped-lens-experiments | Conjunto de datos y experimentos de referencia | No disponible | No disponible | No disponible | MIT | GitHub |
| miscv32/looped-lens-challenge | Entrada de referencia del challenge | No disponible | No disponible | No disponible | MIT | GitHub |

## Limitaciones y advertencias

- La sonda puede colocar una palabra entrenada donde el modelo no la esta representando: una lectura es evidencia, no prueba, de lo que el modelo computa.
- Los resultados se han medido en conjuntos de test propios que se usaron para iterar, por lo que la media reportada puede ser optimista.
- La ganancia frente al logit lens clasico se concentra en palabras mal escritas; en el resto de tareas la diferencia esta dentro del ruido.
- Solo cubre visitas concretas (24, 34-36, 43-47 en el probe principal; 24, 34, 36, 40 y 42-47 en el text and patch lens), no todas las visitas del modelo base.
- Esta ligada al modelo base `thinkingmachines/Inkling-2-Mini`; no es portable a otras arquitecturas sin reentrenamiento.
- No es un modelo generativo ni un chatbot: no ofrece tool calling, agentes ni capacidades multilingues declaradas.
- El modelo base puede tener sus propias restricciones de licencia y uso que no se detallan en esta ficha.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin senales de adopcion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Xodark/inkling-2-mini-trained-probe
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de datos y experimentos de referencia: https://github.com/prajvalrasik/looped-lens-experiments
- Entrada del challenge de referencia: https://github.com/miscv32/looped-lens-challenge
