# Vishwasaidev/hand-weights

## Resumen

Hand Weights es un modelo generativo de imagen a texto presentado por el autor independiente Vishwasaidev bajo el identificador `Vishwasaidev/hand-weights`. Su particularidad es que no ha sido entrenado: sus 204.969 parametros son pesos escritos a mano o derivados de forma determinista a partir de arte vectorial, sin dataset, sin descenso de gradiente ni ejecucion de entrenamiento alguna. El modelo dibuja escenas simples de libro infantil a partir de una frase en ingles y convierte un relato corto en una pagina por frase, manteniendo el color de cada personaje entre paginas.

La arquitectura no es un transformer: es un pipeline de etapas implementado en NumPy (embedding de 229 palabras a 94 dimensiones, un binder con recurrencia con puertas y dos registros, un decodificador de slots, un modulo de layout y un renderer por neuronas de semiplano con pooling min y composicion OR/AND-NOT). Los pesos reales en `weights.safetensors` suman 27.188 numeros; el resto son colores y flags por parte almacenados en metadatos, mas aproximadamente 177.000 parametros derivados de 48 animales convertidos desde Twemoji.

Es relevante ahora como pieza de interpretabilidad radical: cada numero del modelo se puede inspeccionar y explicar (una fila de un tensor de plano es literalmente el borde izquierdo de la oreja del gato). No compite en calidad de generacion con modelos de difusion, pero sirve como banco de pruebas educativo y como demostracion de que una red con estructura geometrica explicita puede producir imagenes coherentes sin aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline determinista en NumPy: embedding (229x94), binder con recurrencia con puertas, decodificador de slots, layout y renderer por neuronas de semiplano con min-pool y composicion OR / AND-NOT |
| Parametros totales | 204.969 (27.875 escritos a mano + ~177.000 derivados de arte vectorial) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa una frase o un relato corto por paginas, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos en coma flotante de NumPy; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible en la model card; el vocabulario de 229 palabras y los ejemplos estan en ingles |
| Licencia | MIT para el codigo; el arte de animales deriva de Twemoji bajo CC-BY 4.0 |
| Formato de pesos | safetensors (`weights.safetensors`) mas metadatos `renderer_structure` y `animals.json` |

## Arquitectura y entrenamiento

El modelo se organiza en etapas encadenadas. La primera es un embedding de 229 palabras a vectores de 94 dimensiones con slots dedicados a forma, pronombre, color, posicion, tamano, expresion, copula, conjuncion, cielo y suelo (`encoder.embedding`, 229x94). Le sigue un binder con recurrencia con puertas y sin pesos libres, basado en mascaras, que arrastra adjetivos al siguiente objeto, enlaza frases de posicion hacia atras y, tras una copula, vuelve a enlazar adjetivos. Despues, un decodificador de slots con capas lineales que recurre a colores, tamanos y alturas por defecto segun la forma, y un modulo de layout que reparte objetos no colocados y hace que un prop seguido de un personaje quede sujeto por este mediante un punto de agarre y un ancla en mano o pie.

El renderer trabaja en tres capas: la primera usa neuronas de semiplano por pixel con la forma `s·(d − nx·x − ny·y)`; la segunda aplica min-pool sobre los semiplanos de una hoja (AND exacto a cualquier escala) y compone hojas con neuronas OR, AND-NOT y AND para construir circulos, elipses, una estrella de cinco puntas o sonrisas; la tercera aplica sigmoide, una neurona lineal de sombreado y una puerta de composicion alfa. Los contornos de tinta son la misma forma con cada sesgo `d` incrementado unos 2,4 px, dibujada primero. No hay dataset ni RLHF ni DPO: los 48 animales adicionales provienen de arte vectorial plano de Twemoji convertido de forma exacta y determinista mediante simplificacion y triangulacion earcut en `vecdecoder/export_to_handweights.py`; el modo historia es codigo plano, no pesos.

## Capacidades

- Generacion de imagen a partir de una frase en ingles con escenas de libro infantil (personajes, props y paisaje).
- Modo historia: divide un relato en frases y genera una pagina por frase, resolviendo pronombres he/she/it/they contra los personajes de la pagina anterior.
- Persistencia de color por personaje a lo largo de la historia y continuidad de escena cuando una frase no nombra personaje.
- Cuatro personajes principales (gato, conejo, oso, nino) con 20 pilas de cara y cinco expresiones: feliz, triste (ceño, cejas, lagrima), somnoliento (ojos en arco cerrado y una Z), sorprendido y enfadado.
- 48 animales adicionales (perro, caballo, vaca, elefante, jirafa, tigre, ballena, dinosaurio, dragon, panda y sinonimos como puppy, pony, lamb o hen) que se sostienen sobre el suelo, sujetan globos, pelotas, flores o paraguas y conservan su color en la historia.
- Recoloreado por rol: "a pink fox" cambia el color del cuerpo, entendido como la forma mas grande del animal.
- Expresiones en 44 de los 48 animales; las cuatro excepciones (caracol, abeja, mariposa, mariquita) no tienen ojos dibujados y por tanto no cambian de expresion.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingues ni modo thinking; no es un modelo de lenguaje.

## Casos de uso

- Docencia de interpretabilidad: abrir `weights.safetensors` y explicar que hace cada numero, ya que una fila de un tensor de plano corresponde al borde de una oreja, lo que permite ensenar redes neuronales sin caja negra.
- Ilustracion automatizada de cuentos infantiles: pasar un relato corto en ingles al modo historia y obtener una pagina por frase con personajes de color consistente, util para prototipos editoriales.
- Pruebas de conceptos de renderizado neuronal: usar las capas de semiplano, min-pool y composicion OR/AND-NOT como referencia para estudiar representaciones geometricas explicitas frente a modelos de difusion.
- Generacion de material didactico en el navegador: la demo en Pyodide permite ejecutar el modelo sin instalacion, adecuada para talleres o aulas con recursos limitados.
- Investigacion sobre modelos sin entrenamiento: sirve como linea base para comparar cuanto rendimiento se obtiene solo con estructura y conocimiento codificado a mano frente a modelos entrenados.
- Extension controlada de vocabulario visual: el pipeline determinista de conversion desde arte vectorial permite anadir animales nuevos sin reentrenar, util para experimentos de derivacion de pesos desde arte.
- Prototipado rapido de escenas simples: con unos 1 s por animal en renderizado, permite iterar sobre composiciones de personajes y props en tareas de baja exigencia grafica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se ejecuta en NumPy puro, sin necesidad de GPU, lo que permite correrlo en cualquier maquina con Python.
- VRAM estimada: practicamente nula; los pesos ocupan 27.188 numeros en `weights.safetensors` y el resto son metadatos, con un repositorio de 0,0 GB.
- GPU recomendadas: no aplica; no requiere A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: irrelevante, ya que no usa aceleracion grafica.
- Opciones de despliegue: ejecucion directa con `python handweights.py`, aplicacion web en Heroku y demo en el navegador mediante Pyodide en el Space de Hugging Face.
- Latencia y throughput: aproximadamente 1 s por animal en renderizado; las formas originales son mas rapidas. No se documentan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hand Weights | 204.969 | no disponible | Ninguno (pesos a mano y derivados) | MIT (codigo), CC-BY 4.0 (arte) | Hugging Face, Space y Heroku |
| Stable Diffusion (familia) | cientos de millones a miles de millones | condicionado por prompt, no aplica | Entrenado con datasets masivos | CreativeML Open RAIL-M y variantes | Hugging Face y multiples integraciones |
| DALL-E (familia) | no disponible | no disponible | Entrenado con datos propietarios | Propietaria | API de OpenAI |

La comparacion es asimetrica: Hand Weights no busca calidad fotografica ni adherencia a prompts complejos, sino transparencia total de sus pesos y ejecucion sin entrenamiento. Frente a modelos de difusion, su ventaja es la interpretabilidad y el coste computacional nulo; su desventaja es el dominio cerrado de escenas infantiles y el vocabulario limitado a 229 palabras.

## Limitaciones y advertencias

- Dominio muy restringido: solo dibuja escenas de libro infantil con un vocabulario de 229 palabras y formas predefinidas; no generaliza a otros estilos ni a peticiones fuera de ese repertorio.
- Idioma: los ejemplos y el vocabulario estan en ingles; no se documenta soporte de otros idiomas.
- Sin entrenamiento: no hay aprendizaje de sesgos de datos, pero si sesgos de diseno derivados de las formas y colores elegidos a mano y del arte de Twemoji.
- Alucinacion en sentido estricto no aplica, pero el binder y el decodificador de slots pueden producir composiciones inesperadas con frases ambiguas o fuera de la gramatica soportada.
- Animales de perfil: los animales de vista lateral tienen ojos diminutos, de modo que las expresiones de sorpresa, sueno y tristeza se leen con claridad, pero las cejas de enfado son sutiles.
- Sin expresiones en caracol, abeja, mariposa y mariquita por carecer de ojos dibujados.
- Varios animales en una misma frase se reparten de forma uniforme y los grandes pueden solaparse.
- Dependencia de `animals.json`: si falta, el modelo recurre a las 18 formas originales y pierde los 48 animales adicionales.
- Licencia: el codigo es MIT, pero el arte derivado de Twemoji esta bajo CC-BY 4.0 y exige atribucion a Twitter, Inc y contribuidores; conviene revisar el cumplimiento en uso comercial.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishwasaidev/hand-weights
- Space con demo en Pyodide: https://huggingface.co/spaces/Vishwasaidev/hand-weights
- Aplicacion web en Heroku: https://hand-weights-2e9287e1a1d4.herokuapp.com/
- Arte de animales Twemoji: https://github.com/jdecked/twemoji
- Licencia CC-BY 4.0 del arte: https://creativecommons.org/licenses/by/4.0/
