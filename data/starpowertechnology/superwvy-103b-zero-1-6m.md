# StarpowerTechnology/SuperWVY-103B-Zero-1.6M

## Resumen

SuperWVY-103B-Zero-1.6M es un modelo de generacion de texto publicado por StarpowerTechnology en Hugging Face, orientado especificamente a la generacion de escenas three.js y arte 3D dentro del estilo "WVY World Art". Su caracteristica mas singular es que, segun el autor, no ha sido entrenado: no hay funcion de perdida ni gradientes, y todos los pesos se calcularon a partir de reglas escritas. El modelo tiene realmente 1,6 millones de parametros activos (1.604.725), aunque el nombre comercial alude a 103B como referencia al numero de posiciones si se contaran todos los ceros de la matriz dispersa.

El modelo se presenta como una alternativa ligera que se ejecuta en el navegador (via wvyworld.com) para conversar y construir escenas 3D procedurales, con soporte de instrucciones sobre materiales, colores, iluminacion, camara y estados de animacion de personajes. Su relevancia actual es mas conceptual que practica: ilustra un enfoque de generacion determinista basada en reglas en lugar de aprendizaje estadistico.

Conviene senalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no dispone de licencia declarada y la model card no reporta datos de benchmark estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Propietaria WVY (sparse, descrita en `model.py`), 9 capas, 108 cabezas de atencion, 206.502 neuronas ReLU, `hidden_size` 164.775 |
| Parametros totales | 1.604.725 pesos activos (104.518.142.427 posiciones si se cuentan los ceros de la matriz dispersa); metadatos del Hub: 4.451.388 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 262.144 tokens (respuesta maxima: 56.000 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible (no declarada en el repositorio) |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `tokenizer.json` y `model.py` |

## Arquitectura y entrenamiento

La arquitectura es propia (etiquetada como "wvy" en los tags), implementada en PyTorch dentro de `model.py`, y consta de 9 capas, 108 cabezas de atencion y una anchura (`hidden_size`) de 164.775. El vocabulario es de 52.759 tokens y la longitud de contexto alcanza los 262.144 tokens, con un maximo de 56.000 tokens por respuesta. La matriz de pesos es dispersa: de las 104.518.142.427 posiciones posibles, solo 1.604.725 contienen pesos con efecto real.

El punto clave es que no hay entrenamiento en el sentido habitual: la model card indica explicitamente "None. No loss, no gradients". Los pesos se calcularon mediante reglas escritas a partir del estilo WVY World Art, con conocimiento y codigo de escena elaborados con Claude. El vocabulario se construyo a partir de dos fuentes externas: WordNet 3.0 (Princeton University, Copyright 2006) y wordfreq (Robyn Speer, CC BY-SA 4.0), usadas unicamente para la generacion de vocabulario. No se mencionan RLHF, DPO ni datos de entrenamiento en tokens.

## Capacidades

- Generacion de codigo three.js para escenas 3D (codigo de escena almacenado en los pesos, seleccionado, completado y combinado; no inventado).
- Asignacion correcta de colores y materiales a cada objeto en escenas con multiples elementos ("a red coat next to a chrome car by jade buildings").
- Composicion de escenas con personas, el vehiculo WVY, edificios, clima y alrededor de 100 objetos del estilo WVY World Art.
- Control dirigido por instrucciones: lente, apertura, contraste, numero de luces, direccion de la luz, angulo de camara y estados de animo como "lonely".
- Memoria conversacional de la ultima escena: responde a preguntas como "what did you just make", "what is the car made of" o "make the car chrome".
- Aritmetica basica hasta 99 (hasta 31 para multiplicar), segun el autor.
- Idioma: exclusivamente ingles.

## Casos de uso

- Prototipado rapido de escenas 3D en el navegador: el modelo genera codigo three.js que se ejecuta en una pestana del navegador (requiere conexion a internet porque carga three.js desde un CDN), lo que permite crear escenas de arte 3D sin instalar toolchain grafica.
- Generacion de arte procedural para demo reels: instrucciones como "a red coat next to a chrome car by jade buildings" producen escenas coherentes en cuanto a materiales y colores, utiles para previsualizaciones de estilo.
- Educacion y talleres sobre codigo three.js: al almacenar bloques de codigo y combinarlos, sirve como ejemplo de generacion de codigo estructurado y de arquitecturas deterministas sin entrenamiento.
- Exploracion de control de camara e iluminacion por lenguaje natural: el soporte de lente, apertura, contraste, numero de luces y angulo de camara lo hace adecuado para experimentar con interfaces de texto a render 3D.
- Integracion en herramientas ligeras de narrativa visual: permite generar una escena por turno ("one shot at a time, not a full story") para prototipos de storyboards o moodboards.
- Banco de pruebas para investigacion sobre modelos deterministas basados en reglas: el modelo sirve como caso de estudio de pesos calculados sin gradientes y de comparacion frente a modelos entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta pruebas propias:

| Test | Resultado |
|---|---|
| Asignar material o color al objeto correcto y peticiones simples de escena | 437 / 441 (pruebas usadas durante la construccion) |
| 20 formas distintas de pedir un coche con azulejos | 20 / 20 |
| Aritmetica hasta 99 (31 para multiplicar) | 60 / 60 en la version inmediatamente anterior |

Estos resultados no son comparables con benchmarks publicos, ya que las pruebas se disenaron especificamente para el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.604.725 pesos activos, el modelo es extremadamente pequeno; no se proporciona una cifra oficial de VRAM, pero los metadatos del Hub registran 4.451.388 parametros y el tamano del repositorio es practicamente 0,0 GB.
- GPU recomendadas: no disponible. El autor indica que las escenas se ejecutan en el navegador (via wvyworld.com) y que fueron comprobadas en una maquina sin tarjeta grafica, por lo que no se midio el frame rate.
- Cabe en cualquier GPU consumer e incluso en CPU; no se indica soporte para GPUs concretas (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el propio autor indica que el modelo necesita `model.py` por tener arquitectura propia, junto con `requirements.txt`, `config.json` y `tokenizer.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada; se trata de una arquitectura propietaria sin entrenamiento y orientada a un dominio muy especifico (escenas three.js WVY), por lo que no hay alternativas directas documentadas.

## Limitaciones y advertencias

- No es una IA general: fuera de su dominio, el modelo lo indica o da una respuesta solo vagamente relacionada.
- No inventa codigo: los bloques grandes estan almacenados en los pesos y el modelo los selecciona, completa y combina.
- Genera una escena por turno ("one shot at a time"), no una historia completa.
- Personajes limitados a estar de pie, caminar, correr o bailar; no pueden sentarse, hablar ni luchar.
- Animales y personas no pueden compartir escena por ahora.
- Idioma unico: ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion no evaluado y sesgos conocidos no disponibles.
- Licencia no declarada: no existe autorizacion explicita para uso comercial, por lo que debe tratarse como uso incierto hasta que el autor la especifique.
- Las escenas necesitan conexion a internet para cargar three.js desde un CDN.
- El propio autor advierte de que el tamano real es 1,6 millones de parametros y que no debe compararse con un modelo entrenado de 103B.
- Las puntuaciones reportadas (437/441, 20/20, 60/60) provienen de pruebas internas usadas en la construccion, no de evaluaciones independientes.
- El vocabulario depende de WordNet 3.0 (Copyright 2006, Princeton University) y wordfreq (CC BY-SA 4.0, Robyn Speer); conviene revisar las condiciones de atribucion.
- El autor atribuye la elaboracion de conocimiento, codigo de escena y pesos a Claude; los derivados podrian estar sujetos a condiciones adicionales no detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/StarpowerTechnology/SuperWVY-103B-Zero-1.6M
- Demo en navegador: https://wvyworld.com
- WordNet 3.0: https://wordnet.princeton.edu/
- wordfreq: https://github.com/rspeer/wordfreq
