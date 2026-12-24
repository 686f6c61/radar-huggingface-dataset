# prismane16/inkling2-mini-corrected-lens

## Resumen

Inkling2-mini-corrected-lens es un paquete de pesos de tipo "lente" (lens) de rango bajo, publicado por el usuario prismane16 en Hugging Face, destinado a leer estados internos de un modelo base llamado Inkling 2 Mini. No es un modelo de lenguaje autonomo: contiene tensores auxiliares (lectores, correcciones de baja dimension y compuertas) que se aplican sobre las visitas a las capas 12, 24, 29 y 43 a 47 del modelo base para proyectar estados ocultos hacia el espacio de logits y mejorar la lectura de ciertos tipos de informacion intermedia.

El repo agrupa tres versiones sucesivas del artefacto: `lens_p2_v9.safetensors`, `lens_p2_v10.safetensors` y `lens_p2_v11.safetensors`. Cada una anade o sustituye componentes especializados: v10 introduce mapas ridge para tokens que nombran objetos mantenidos en memoria (cosas "held in mind"), y v11 anade un lector con una capa oculta (2304 -> 1024 con GELU, salida sobre los numeros 0 a 399) para valores en curso de problemas aritmeticos paso a paso.

El resultado es relevante para investigacion en interpretabilidad y en evaluacion de razonamiento interno: permite inspeccionar el estado del modelo en puntos intermedios de la computacion sin acceso a los pesos completos del modelo base. El repo ocupa 1,0 GB y se distribuye bajo licencia MIT. Los parametros totales del modelo base y la arquitectura no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto de lectura sobre un modelo base; el lector de v11 es un MLP de 2304 a 1024 con GELU y salida de 400 clases) |
| Parametros totales | No disponible (repo de 1,0 GB con pesos de lente; no se indica el numero de parametros del modelo base ni de los tensores) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`lens_p2_v9.safetensors`, `lens_p2_v10.safetensors`, `lens_p2_v11.safetensors`) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura completa de modelo, sino un conjunto de lectores y correcciones que operan en visitas concretas a capas del modelo base Inkling 2 Mini: capas 12, 24, 29 y 43 a 47. En v11, las visitas 43 a 47 incorporan un lector con una capa oculta (`net_in`, `net_in_bias`, `net_out`) entrenado como clasificador de 2304 a 1024 con GELU y 400 clases (los numeros 0 a 399). El lector no lee el estado de la propia visita, sino el ultimo bloque terminado que recibe la lente en esas visitas (estado entrante en la visita 42, indicado por `net_from`), y su salida se suma a la correccion usada para problemas numericos paso a paso; `net_gate` identifica esa correccion y la compuerta que decide cuando aplicarla es la de v10.

El entrenamiento de v11 uso 54.999 lecturas de cadenas propias, tomadas un token despues del marcador de respuesta, con cada valor en curso puntuado como respuesta correcta con los demas valores en curso excluidos; 44.177 lecturas de sumas y cadenas sobre el marcador de respuesta se usaron para llevar las puntuaciones cerca de cero. Se retuvo cada duodecimo problema. La ultima capa se proyecto al espacio del modelo restando la puntuacion media sobre los numeros y multiplicando por la pseudoinversa ridge de las filas de unembedding de los 400 tokens numericos, con un factor de 3 elegido sobre los problemas retenidos. No se ajusto ningun item de benchmark publico.

En v10, las visitas 43 a 47 usan un mapa por visita (`held_down`, `held_up`, `held_bias`) que sustituye a la correccion de rango bajo usada cuando se pide al modelo mantener algo en mente mientras escribe otra cosa. El mapa es un ajuste ridge del estado a las direcciones de unembedding de los tokens que nombran lo retenido, truncado a sus 512 direcciones mayores y afinado durante 450 pasos. Se entrenó con 52.000 prompts propios que piden copiar una frase manteniendo de una a tres cosas (palabra secreta, objeto apreciado o plan de tres pasos), con 21.581 sustantivos de WordNet de una o dos palabras, de los cuales 16.658 se usaron para ajustar. Tres cuartas partes de las frases a copiar en los prompts posteriores son frases cortas de Simple English Wikipedia (CC BY-SA).

v9 reajusta a rango 128 la correccion usada para problemas numericos paso a paso en las visitas 43 a 47, rellenando con ceros las otras correcciones, y se entreno con 45.000 problemas numericos propios de dos a cuatro pasos y 22.995 sumas de dos pasos.

## Capacidades

- Lectura de valores en curso en cadenas de razonamiento aritmetico paso a paso, con un maximo de tres valores en curso por problema.
- Deteccion del objeto o palabra que el modelo mantiene en mente mientras copia una frase, mediante el mapa de v10.
- Correccion de logits para numeros en problemas de varios pasos, con compuerta condicional.
- Proyeccion de estados ocultos a direcciones de unembedding de un vocabulario restringido (400 tokens numericos en v11; cosas nombradas en v10).
- No es un modelo generativo: no produce texto por si mismo, requiere el modelo base Inkling 2 Mini.
- No dispone de tool calling, soporte de agentes ni capacidades multimodales.
- Multilingue: no disponible.

## Casos de uso

- Interpretabilidad de razonamiento aritmetico: usar el lector de v11 sobre el modelo base para inspeccionar en que punto del forward el estado interno codifica el valor en curso de una cadena de sumas o multiplicaciones, y comparar la legibilidad entre visitas.
- Evaluacion de mecanismos de memoria de trabajo: aplicar el mapa de v10 para medir si el modelo representa un objeto "retenido en mente" en las visitas 43 a 47 mientras copia texto, util para estudiar atencion a instrucciones y olvido de contexto.
- Diagnosticos de fallo en cadenas de varios pasos: como los valores segundo y tercero se leen peor, el artefacto sirve para localizar en que visita se pierde la informacion y ajustar prompts o estrategias de descomposicion.
- Investigacion de lentes y sondas: comparar el enfoque de lector ridge con truncado a 512 direcciones frente a sondas lineales entrenadas por separado para tokens retenidos en memoria.
- Auditoria de modelos en entrenamiento: comprobar si un checkpoint de Inkling 2 Mini ha aprendido a mantener valores intermedios de problemas numericos, usando los items propios del autor como conjunto de validacion.
- Experimentos de intervencion ligera: sustituir la correccion de numeros de v9 por la de v11 y medir el efecto sobre problemas de un solo paso (que empeora ligeramente segun el autor).

## Benchmarks y rendimiento

| Evaluacion (retirada del entrenamiento) | v10 | v11 | Tamano |
|---|---|---|---|
| Cadenas propias, primer valor en curso | 0,90 | 0,97 | no disponible |
| Cadenas propias, segundo valor | 0,50 | 0,58 | no disponible |
| Cadenas propias, tercer valor | 0,28 | 0,25 | no disponible |
| Benchmark publico, cadenas, primer valor | 0,900 | 0,950 | 120 items |
| Benchmark publico, cadenas, segundo valor | 0,44 | 0,72 | 25 items |
| Benchmark publico, sumas | 0,960 | 0,953 | 150 items |
| Problemas numericos leidos en el marcador de respuesta | 3 ganados, 4 perdidos | igual | 355 |
| Preguntas de un paso propias (tras el marcador) | 0,88 | 0,87 | 4.962 |

| Evaluacion (retirada del entrenamiento) | v9 | v10 | Tamano |
|---|---|---|---|
| Cosa retenida leida justo antes de la frase | 0,15 | 0,53 | 108 |
| Cosa retenida en el ultimo token de la frase | 0,15 | 0,40 | 108 |
| Cosa retenida en la tercera palabra | 0,02 | 0,07 | 108 |
| Cosa retenida en la sexta palabra | 0,04 | 0,10 | 108 |
| Pasajes que implican una cosa sin nombrarla | 0,58 | 0,64 | 340 |
| Preguntas sobre el usuario | 8 ganadas, 8 perdidas | igual | 140 |

## Requisitos de hardware

- No disponible la VRAM estimada: el repositorio pesa 1,0 GB, pero la carga completa depende del modelo base Inkling 2 Mini, cuyos pesos no se detallan en la informacion disponible.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; los pesos en safetensors requieren un script o framework de carga personalizado que integre las lentes con el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| prismane16/inkling2-mini-corrected-lens | no disponible | no disponible | MIT | Hugging Face, 0 descargas, 0 likes |
| Inkling 2 Mini (modelo base) | no disponible | no disponible | no disponible | referenciado en la model card, sin enlace |
| Alternativas de lentes o sondas comparables | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos o artefactos comparables en la informacion disponible.

## Limitaciones y advertencias

- Los valores segundo y posteriores de problemas largos se leen mal (0,58 y 0,25 en cadenas propias, 0,72 y menos en benchmark).
- Las sumas no se leen con estas lentes: un lector equivalente entrenado con sumas propias empeoro los resultados de benchmark (0,96 a 0,82) y se descarto.
- El lector sobre el estado de la propia visita, solo o sumado al actual, no mejoro los resultados.
- Algunas capacidades se degradan: problemas numericos de un paso pasan de 0,88 a 0,87; las preguntas sobre el usuario quedan en 8 ganadas y 8 perdidas de 140; el resto de tipos de pregunta casi no cambia.
- Los numeros del benchmark publico guiaron la eleccion entre variantes, lo que infla ligeramente los resultados de v11 y v10.
- El mapa de v10 no lee de forma fiable lo retenido cuando esta dentro de la frase; una sonda lineal independiente entrenada solo con lecturas intra-frase rinde entre el 1 % y el 6 % en el top ten.
- La correccion de rango bajo previa de v10 memorizaba los 592 objetos distintos usados en su ajuste (4 % a 10 % de acierto en el top ten para objetos no vistos).
- Licencia MIT: sin restricciones de uso comercial, pero sin garantias.
- No es un modelo utilizable por si solo; requiere integracion con Inkling 2 Mini y con la infraestructura de lecturas de estado de su autor.
- El repo tiene 0 descargas y 0 likes, y no se especifican los idiomas ni el pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/prismane16/inkling2-mini-corrected-lens
- Repositorio de origen del modelo base Inkling 2 Mini: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible
- Repositorio de codigo: no disponible
