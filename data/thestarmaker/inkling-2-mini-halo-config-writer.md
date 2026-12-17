# thestarmaker/inkling-2-mini-halo-config-writer

## Resumen

Inkling 2 Mini Halo config writer es un adaptador LoRA (PEFT) publicado por el usuario thestarmaker sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su tarea es muy concreta: recibe una descripcion en ingles de un entrenamiento (fine-tuning) y devuelve el fichero YAML de configuracion que espera el comando `halo launch sft` de Halo, una herramienta de entrenamiento open source. El adaptador se entrena con SFT sobre un bucle en el que el propio parser de Halo actua como arbitro: una respuesta solo cuenta como resuelta si el parser acepta el YAML completo y todos los pares clave-valor solicitados son correctos.

El modelo se publica en el contexto de la White Circle Halo Competition (track `ft-inkling`) y su relevancia es acotada pero clara: demuestra un caso de uso de generacion de configuraciones estructuradas validada por un parser, con un salto medido de 0,0 a 74,3 sobre 240 peticiones retenidas frente al modelo base sin adaptar. El repo ocupa 0,1 GB y se distribuye con licencia Apache 2.0. No es un modelo generalista, sino un especialista de dominio que se apoya en las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; rango 64, alpha 128, aplicado a la atencion de la torre de texto |
| Parametros totales | No disponible (el adaptador pesa 0,1 GB; los parametros del modelo base no se detallan en la informacion) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (el entrenamiento usa filas empaquetadas de 4.096 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles unicamente (las peticiones en ingles son el unico caso soportado segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado a las capas de atencion de la torre de texto del modelo base Inkling 2 Mini. El entrenamiento se realizo con Halo SFT, learning rate 1e-4 con decaimiento coseno, 3 epocas, filas empaquetadas de 4.096 tokens, una sola GPU y semilla 1. La receta esta en `loop_memory/configs/writer-final.yaml` y los datos en `thestarmaker/halo-config-writer-data`.

El dataset se construye en un bucle iterativo donde Halo califica cada paso: peticiones de practica redactadas a partir del manual de Halo y de configuraciones de ejemplo del repositorio (generadas por el Inkling 2 Mini sin adaptar y por Claude con acceso solo al manual y a los ejemplos), configuraciones rechazadas por Halo completadas a partir del mensaje de error real de Halo, filas de reparacion que emparejan una configuracion incorrecta con el error real, y ajustes practicados junto al ajuste del que dependen. En la ultima ronda, el modelo entrenado intento 2.000 peticiones de practica nuevas nunca vistas; Halo califico cada respuesta y los 238 fallos (con el error real de Halo para los 57 rechazos) se convirtieron en filas de entrenamiento. Destaca el uso del parser como recompensa verificable, un esquema de auto-juego con verificador determinista.

## Capacidades

- Generacion de configuraciones YAML para `halo launch sft` a partir de una descripcion en lenguaje natural.
- Razonamiento sobre ajustes dependientes: el adaptador practica ajustes junto al ajuste del que dependen.
- Reparacion de configuraciones rechazadas a partir del mensaje de error de Halo (soporta un turno de reparacion).
- Generacion de configuraciones para ajustes vistos y no vistos en entrenamiento (los no vistos incluyen dos o tres ajustes que ninguna peticion de entrenamiento escrita a mano pidio).
- Capacidades heredadas del modelo base: la model card reporta evaluaciones de MMLU, comprension lectora, seguimiento de instrucciones y llamadas a funciones escritas, lo que indica que el adaptador conserva parte de esas habilidades.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en el adaptador.

## Casos de uso

- Generacion de configuraciones de entrenamiento en pipelines internos: un desarrollador describe en ingles el SFT que quiere lanzar y el adaptador devuelve el YAML listo para `halo launch sft`, eliminando la consulta manual del manual de Halo.
- Asistente de linea de comandos para Halo: integrado en una CLI, el adaptador traduce una peticion en lenguaje natural a configuracion y, si Halo la rechaza, reutiliza el error para una segunda pasada de reparacion (la model card reporta 84,2 en ajustes vistos y 72,5 en no vistos con un turno de reparacion en modo greedy).
- Reparacion automatica de configuraciones fallidas: dado un YAML rechazado y el error real de Halo, el adaptador produce una version corregida; util en un bucle de reintento con verificador.
- Generacion de configuraciones para combinaciones de ajustes no vistas: el adaptador generaliza a ajustes que no aparecieron en las peticiones escritas a mano (67,2 de media en 120 peticiones no vistas).
- Prototipado rapido de experimentos de fine-tuning: para equipos que iteran sobre recetas de SFT, el adaptador acelera la escritura de configuraciones validas antes de consumir GPU.
- Evaluacion de tecnicas de auto-juego con verificador: el adaptador sirve como caso de estudio reproducible de entrenamiento donde un parser determinista actua como recompensa.
- Filtrado previo en herramientas de formacion: antes de lanzar un entrenamiento, el adaptador puede generar la configuracion y el parser de Halo validarla, reduciendo errores de sintaxis y de claves.

## Benchmarks y rendimiento

Evaluacion sobre 240 peticiones retenidas, con `bash loop_memory/score.sh <adapter or base> <seed>` en la imagen publica de Halo sobre una RTX PRO 6000, temperatura 0,3 y tres semillas de muestreo:

| Metrica | Inkling 2 Mini sin adaptar | Este adaptador (media, sd) |
|---|---|---|
| 240 peticiones resueltas | 0,0 | 74,3 (0,4) |
| Ajustes vistos, 120 peticiones | 0,0 | 81,4 (1,0) |
| Ajustes no vistos, 120 peticiones | 0,0 | 67,2 (0,9) |

Con un turno de reparacion (una configuracion rechazada vuelve con el error de Halo, una sola vez), en modo greedy: 84,2 en vistos y 72,5 en no vistos.

Ruido de entrenamiento, modo greedy, 240 peticiones: semilla de entrenamiento 1, 76,7; los mismos datos con semilla 0, 69,2. La ronda anterior al auto-juego puntuo 73,3 y 67,5 con esas dos semillas, y 55,0 en no vistos en ambas, frente a 70,0 y 59,2 aqui. Este adaptador es el mejor de dos semillas de entrenamiento, elegido sobre el conjunto de test; las puntuaciones del conjunto visto varian hasta 12 puntos entre semillas de entrenamiento.

Comprobacion general frente al modelo sin adaptar (mismas peticiones):

| Tarea | Base | Adaptador |
|---|---|---|
| Subconjunto MMLU | 75,0 | 79,7 |
| Comprension lectora | 93,7 | 93,0 |
| Seguimiento de instrucciones con reglas (40 items) | 95,0 | 92,5 |
| Llamadas a funciones escritas | 100 | 100 |

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el requisito real de VRAM lo marca el modelo base Inkling 2 Mini, cuyos parametros no se detallan en la informacion disponible.
- La evaluacion se realizo en una RTX PRO 6000, con temperatura 0,3 y tres semillas de muestreo.
- La model card menciona una comprobacion de lanzamiento con 18 configuraciones aceptadas: 7 entrenaron, 3 chocaron con limites de memoria de una tarjeta y 7 fueron rechazadas al lanzar (5 porque la peticion pedia algo que el modelo no puede hacer, 2 porque el LoRA no tenia modulos objetivo).
- No se dispone de datos de latencia ni throughput.
- Opciones de despliegue: la informacion solo documenta el flujo de Halo (`halo launch sft`) y la libreria PEFT; no se detallan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia interna, la model card compara el adaptador con el modelo base sin adaptar (Inkling 2 Mini) y con generaciones previas del propio bucle de entrenamiento, con los resultados recogidos en la seccion de benchmarks. No se dispone de datos de parametros, contexto ni licencia de posibles alternativas de la misma categoria.

## Limitaciones y advertencias

- El parser de Halo comprueba nombres, tipos, opciones y rechazos en tiempo de carga, pero no carga un modelo: una configuracion aceptada puede fallar despues al lanzar. En la comprobacion de 18 configuraciones aceptadas, 7 entrenaron, 3 chocaron con limites de memoria de una tarjeta y 7 fueron rechazadas al lanzar.
- Las configuraciones generadas omiten el marcador de respuesta de la familia (`assistant_message_template`), que la funcion de perdida por defecto de Halo necesita y que ninguna peticion nombra.
- Dos rechazos de la comprobacion de lanzamiento se debieron a que el LoRA no tenia modulos objetivo, algo que ninguna peticion nombra.
- Alrededor de un tercio de las peticiones con ajustes no vistos siguen siendo incorrectas, sobre todo configuraciones que Halo acepta pero que omiten un ajuste o eligen el valor equivocado.
- Solo admite peticiones en ingles y la superficie de configuracion de Halo 1.3.0.
- El adaptador se eligio como el mejor de dos semillas de entrenamiento sobre el conjunto de test, y las puntuaciones del conjunto visto varian hasta 12 puntos entre semillas; hay que esperar ruido de entrenamiento.
- El repositorio tiene 29 descargas y 0 likes en el momento de la consulta, y no consta pipeline declarado.
- Licencia Apache 2.0, sin restricciones adicionales documentadas para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/thestarmaker/inkling-2-mini-halo-config-writer
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/thestarmaker/halo-config-writer-data
- Repositorio de Halo: https://github.com/whitecircle/halo
