# thestarmaker/inkling-2-mini-halo-config-writer

## Resumen

Inkling 2 Mini, Halo config writer es un adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario thestarmaker (con @samshapley como lider de equipo) para la competicion Halo en la pista `ft-inkling`. El adaptador resuelve un problema muy concreto: traducir una descripcion en ingles de un entrenamiento SFT a un fichero de configuracion YAML valido para el comando `halo launch sft` de la herramienta Halo. No es un modelo de proposito general, sino un especialista en generacion de configuraciones cuyo arbitro es el propio parser de Halo.

La relevancia es acotada pero interesante como caso de estudio: demuestra como un modelo pequeno con un adaptador LoRA de rango 64 puede pasar de resolver 0 de 240 peticiones (modelo base sin tocar) a resolver 74,3 de media con el adaptador, gracias a un bucle de entrenamiento en el que la propia herramienta valida cada respuesta y los errores se convierten en filas de entrenamiento. La arquitectura subyacente es la del modelo base Inkling-2-Mini, del que esta ficha no dispone de especificaciones detalladas mas alla de que el adaptador se aplica sobre "la torre de texto" (text tower) de atencion.

El adaptador se distribuye con licencia Apache 2.0, en formato safetensors compatible con PEFT, con un tamano de repositorio de 0,1 GB. Su ambito es estrictamente el ingles y la superficie de configuracion de Halo 1.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; rango 64, alpha 128, aplicado a la atencion de la torre de texto |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0,1 GB en repositorio; los parametros del modelo base no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (filas de entrenamiento empaquetadas a 4096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles unicamente (peticiones en ingles; superficie de configuracion de Halo 1.3.0) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre las capas de atencion de la torre de texto del modelo base Inkling-2-Mini. El entrenamiento se realizo con Halo SFT, con learning rate 1e-4 y schedule coseno, 3 epocas, filas empaquetadas de 4096 tokens, en una sola GPU y con semilla 1. La receta completa esta en `loop_memory/configs/writer-final.yaml` y las filas de entrenamiento en el dataset `samuelshapley/halo-config-writer-data`.

La innovacion principal es el bucle de datos: Halo actua como juez en cada paso. Las filas provienen de peticiones de practica redactadas a partir del manual de Halo y de configuraciones de ejemplo, generadas por el Inkling 2 Mini sin tocar y por Claude (mostrandole solo el manual y los ejemplos); de configuraciones que Halo rechazo y se completaron a partir de su propio mensaje de error; de filas de reparacion que emparejan una configuracion erronea con el error real de Halo; y de ajustes practicados junto con el ajuste del que dependen. En la ultima ronda, el modelo entrenado intento 2000 peticiones de practica nuevas, Halo califico cada respuesta y los 238 fallos (con el error real de Halo para los 57 rechazos) se convirtieron en filas de entrenamiento. No se menciona RLHF ni DPO; es SFT supervisado con validacion automatica.

## Capacidades

- Generacion de configuraciones YAML para el comando `halo launch sft` a partir de una descripcion en lenguaje natural.
- Cumplimiento estricto de nombres, tipos y opciones validas que exige el parser de Halo.
- Reparacion de configuraciones rechazadas: con un turno de reparacion (la configuracion rechazada vuelve junto con el error de Halo), mejora de 74,3 a 84,2 en peticiones vistas y de 67,2 a 72,5 en no vistas en modo greedy.
- Generalizacion a ajustes no vistos: cada peticion no vista incorpora dos o tres ajustes que ninguna peticion de entrenamiento escrita a mano solicito, practicados mediante peticiones generadas desde el manual de Halo.
- Razonamiento y codigo generales del modelo base preservados en gran medida (MMLU subset 79,7, comprension lectora 93,0, seguimiento de instrucciones 92,5, llamadas a funcion escritas 100).
- No soporta tool calling como capacidad destacada del adaptador; las llamadas a funcion solo aparecen como metrica de no degradacion del modelo base.
- Sin capacidades multimodales, de audio ni modo thinking documentadas.

## Casos de uso

- Generacion de configuraciones de entrenamiento SFT: un ingeniero describe en ingles el entrenamiento que quiere lanzar y el adaptador devuelve el YAML que `halo launch sft` acepta, evitando consultar el manual de Halo para cada clave y valor.
- Asistente dentro de pipelines de CI: integrar el adaptador como paso previo a `halo launch sft` para que las configuraciones generadas por otros sistemas se validen y corrijan automaticamente antes de consumir GPU.
- Autoreparacion de configuraciones: cuando Halo rechaza una configuracion, reenviarla junto con el mensaje de error al adaptador para obtener una version corregida, aprovechando su entrenamiento especifico en filas de reparacion.
- Formacion de nuevos usuarios de Halo: el adaptador traduce descripciones coloquiales a configuraciones validas, lo que sirve como capa de onboarding para quien no conoce la superficie de configuracion de Halo 1.3.0.
- Generacion de variantes de configuracion: a partir de una descripcion base, producir configuraciones con ajustes alternativos (por ejemplo, distintos tamanos de lote o learning rates) que el parser acepte, para comparar experimentos.
- Banco de pruebas de herramientas de validacion: usar el adaptador como generador de configuraciones validas e invalidas para testear el propio parser de Halo y sus mensajes de error.
- Prototipado rapido de recetas de ajuste fino: describir en una frase el experimento deseado y obtener una configuracion de partida que luego se revisa a mano, reduciendo el tiempo hasta el primer `halo launch sft`.

## Benchmarks y rendimiento

Resultados sobre 240 peticiones reservadas, evaluadas con `bash loop_memory/score.sh <adapter or base> <seed>` en la imagen publica de Halo sobre una RTX PRO 6000, temperatura 0,3 y tres semillas de muestreo:

| Metrica | Inkling 2 Mini sin tocar | Este adaptador (media, sd) |
|---|---|---|
| Las 240 peticiones resueltas | 0,0 | 74,3 (0,4) |
| Ajustes vistos, 120 peticiones | 0,0 | 81,4 (1,0) |
| Ajustes no vistos, 120 peticiones | 0,0 | 67,2 (0,9) |

Con un turno de reparacion (configuracion rechazada devuelta con el error de Halo, una vez), en modo greedy: vistos 84,2; no vistos 72,5.

Ruido de entrenamiento, greedy, las 240 peticiones: este adaptador (semilla de entrenamiento 1) 76,7; los mismos datos con semilla 0, 69,2. La ronda anterior a la autopractica puntuo 73,3 y 67,5 con las mismas dos semillas, y 55,0 en no vistos con ambas, frente a 70,0 y 59,2 aqui.

Comprobacion general contra el modelo sin tocar (mismos prompts):

| Tarea | Modelo base | Adaptador |
|---|---|---|
| Subconjunto MMLU | 75,0 | 79,7 |
| Comprension lectora | 93,7 | 93,0 |
| Seguimiento de instrucciones calificado por reglas (40 items) | 95,0 | 92,5 |
| Llamadas a funcion escritas | 100 | 100 |

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el requisito real de VRAM lo determina el modelo base Inkling-2-Mini, cuyas especificaciones no estan disponibles en la informacion proporcionada.
- La evaluacion oficial se ejecuto en una RTX PRO 6000 con la imagen publica de Halo.
- El entrenamiento del adaptador se realizo en una sola GPU con filas empaquetadas de 4096 tokens.
- No se dispone de datos de latencia ni throughput.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, se carga con la libreria `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- No hay informacion sobre si el modelo base cabe en GPU de consumo; no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre adaptadores comparables en la misma categoria (generacion de configuraciones para Halo). La unica comparacion documentada es contra el modelo base sin adaptar:

| Modelo | Tipo | Peticiones resueltas (240) | Ajustes no vistos | Licencia |
|---|---|---|---|---|
| Inkling 2 Mini sin tocar | Modelo base | 0,0 | 0,0 | no disponible |
| Este adaptador (LoRA) | Adaptador SFT | 74,3 (media) | 67,2 (media) | Apache 2.0 |

## Limitaciones y advertencias

- El parser de Halo comprueba nombres, tipos, opciones y rechazos en tiempo de carga, pero no carga un modelo. En una prueba de lanzamiento de 18 configuraciones aceptadas (3 pasos de entrenamiento en una GPU, fuente de datos sustituida), 7 entrenaron, 3 chocaron con limites de memoria de una tarjeta y 7 fueron rechazadas al lanzar: 5 porque la peticion pedia algo que ese modelo no puede hacer y 2 porque el LoRA no tenia modulos objetivo, algo que ninguna peticion nombra.
- Las configuraciones omiten el marcador de respuesta de la familia (`assistant_message_template`), que la perdida por defecto de Halo necesita y que ninguna peticion nombra.
- Alrededor de un tercio de las peticiones con ajustes no vistos siguen siendo erroneas, sobre todo configuraciones que Halo acepta pero que omiten un ajuste o eligen el valor equivocado.
- Solo acepta peticiones en ingles y solo cubre la superficie de configuracion de Halo 1.3.0.
- El adaptador fue elegido entre dos semillas de entrenamiento sobre el conjunto de test; las puntuaciones en el conjunto visto varian hasta 12 puntos entre semillas de entrenamiento, lo que indica sensibilidad al azar del entrenamiento.
- Riesgo de alucinacion en claves o valores no cubiertos por el manual o los ejemplos de Halo; no hay datos sobre sesgos.
- Sin garantias de que una configuracion aceptada por el parser produzca un entrenamiento exitoso en hardware real.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene su propia licencia, no disponible en esta informacion.

## Enlaces

- Hugging Face: https://huggingface.co/thestarmaker/inkling-2-mini-halo-config-writer
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/samuelshapley/halo-config-writer-data
- Repositorio de Halo: https://github.com/whitecircle/halo
