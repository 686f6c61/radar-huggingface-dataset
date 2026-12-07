# thomashallock/abacus-frame-finder

## Resumen

abacus-frame-finder (variante joint-s3b) es un par de redes convolucionales pequenas desarrolladas por thomashallock que localizan un abaco dentro del encuadre de la camara de un telefono movil y devuelven las cuatro esquinas de su marco, ordenadas, con el lado de las cuentas superiores (heaven) arriba, junto con una probabilidad de "aqui hay un abaco". El modelo forma parte de la primera etapa del lector de camara del proyecto abaci.one y se complementa con abacus-column-counter y abacus-column-reader.

La version 2 amplia el alcance de la version 1: reconoce tanto abacos impresos en 3D del modelo Abacus Studio (de 3 a 21 columnas) como sorobanes convencionales de tipo 1/4 (de 9 a 27 varillas). Se distribuye como modelos TF.js de 9,5 MB en total, pensados para ejecucion en el navegador y en dispositivo, con pesos float32.

La caracteristica mas destacable es que se entreno exclusivamente con dibujos renderizados en Blender, sin usar ni una sola fotografia real. Esto lo convierte en un caso interesante de aprendizaje con datos sinteticos aplicado a vision por computador en produccion, con licencia Apache 2.0 y despliegue activo en abaci.one desde el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales (MobileNet V2 como base, segun tags), par find + refine |
| Parametros totales | 1,49 M (find) + 0,91 M (refine) = 2,40 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen 192x320) |
| Tipos de cuantizacion | float32 (unico formato publicado) |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TF.js graph model (.json + .bin) y Keras 3 (.keras) |

## Arquitectura y entrenamiento

El sistema consta de dos etapas. La red `find` recibe el fotograma de 720x1280 reducido a 180x320 y centrado en un lienzo de 192x320 en RGB 0-255 (la propia red reescala a [-1, 1]) y produce una salida de 15361 elementos: cuatro mapas de calor de esquinas de 80x48 (superior izquierda, superior derecha, inferior derecha, inferior izquierda, segun la orientacion del abaco con el lado heaven arriba) mas un logit de presencia. La red `refine` recibe un recorte de 64x64 alrededor de cada esquina, obtenido a traves de la homografia actual con un margen de ±0,30 de la profundidad del abaco, y devuelve un mapa de calor de 32x32 del que se toma el soft argmax. `refine` se ejecuta dos veces.

El entrenamiento se realizo integramente con datos sinteticos: renders en Blender de las piezas imprimibles del Abacus Studio (3 a 21 columnas, colores de marco y cuentas aleatorios, con y sin marcadores y texto opcionales) y de sorobanes construidos proceduralmente (9 a 27 varillas, multiples formas de cuentas y estilos de marco), colocados sobre escritorios inventados con desorden, manos y luces. La variante s3b reentrena unicamente las redes de refinamiento (close-up) sobre la mezcla de dibujos de Studio y soroban, mientras que `find` es la red s3a sin cambios. No se menciona uso de RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Deteccion de presencia de abaco en el encuadre con umbral de 0,9 sobre la sigmoide del logit "here".
- Localizacion de las cuatro esquinas del marco del abaco, ordenadas y con orientacion inferida por la red (un mapa por esquina nombrada), sin necesidad de logica externa de "arriba".
- Soporte de dos familias de abaco: Abacus Studio (3 a 21 columnas) y soroban 1/4 (9 a 27 varillas).
- Refinamiento iterativo de esquinas mediante recortes close-up y soft argmax.
- Ejecucion en navegador y en dispositivo mediante TensorFlow.js, sin backend remoto.
- Entrada de imagen RGB con preprocesado definido (redimensionado y letterboxing a 192x320).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Lectura de abacos por camara en el navegador: el modelo actua como primera etapa del lector de abaci.one, localizando el marco antes de pasar a abacus-column-counter y abacus-column-reader, todo en el dispositivo.
- Aplicaciones educativas de soroban: permite a un alumno apuntar con el movil a un soroban fisico y obtener la region del marco para su posterior lectura de cuentas, sin instalar apps nativas.
- Digitalizacion de ejercicios en aula: con el umbral de 0,9, el modelo descarta imagenes sin abaco (413 de 419 escritorios vacios en el conjunto de desarrollo), lo que reduce falsos positivos en capturas masivas.
- Herramientas de vision aumentada: las cuatro esquinas ordenadas permiten calcular la homografia del marco y superponer informacion o resaltados sobre el abaco en tiempo real.
- Control de calidad en fabricacion de abacos: verificacion de que la pieza capturada corresponde a un abaco Studio o soroban y extraccion de su geometria de marco para inspeccion.
- Demostraciones web sin servidor: al pesar 9,5 MB en TF.js y ejecutarse en el navegador, sirve para prototipos y demos interactivas sin coste de infraestructura de inferencia.
- Filtrado previo en pipelines de vision: como etapa de descarte barata antes de modelos mas costosos de lectura de cuentas, ahorrando computo en fotogramas sin abaco.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (puntuaciones de desarrollo; los dibujos usados para elegir el modelo no constituyen una prueba retenida):

| Metrica | Valor |
|---|---|
| Abacus Studio, vista completa, encontrado correctamente (desarrollo) | 97,1 % |
| Soroban, vista completa, encontrado correctamente (desarrollo) | 93,7 % |
| Imagenes sin abaco rechazadas (desarrollo) | 98,6 % |

No se han publicado resultados de benchmarks adicionales ni puntuaciones sobre conjuntos retenidos en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador o dispositivo mediante TensorFlow.js; el bundle TF.js completo ocupa 9,5 MB (5,8 MB find + 3,6 MB refine), por lo que cabe holgadamente en memoria de un telefono moderno.
- No requiere GPU dedicada: esta pensado para ejecucion en CPU o WebGL/WebGPU del navegador.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU, dado el reducido numero de parametros (2,40 M en total).
- Despliegue recomendado con TensorFlow.js en el navegador; los modelos Keras 3 (.keras) permiten exportacion a otros runtime si se necesita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de esquinas de abaco ni de keypoint detection especifica para este dominio.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (renders de Blender); el comportamiento sobre fotografias reales no esta cuantificado en la informacion disponible.
- Las puntuaciones publicadas son de desarrollo y no de un conjunto retenido; el propio autor indica que no hay puntuacion retenida para esta version.
- El umbral de 0,9 es mas conservador que la regla anterior (0,641): rechaza 8 de 659 dibujos de abaco validos (1,2 %), 6 de ellos con una esquina oculta.
- Limitado a las dos familias de abaco entrenadas (Abacus Studio de 3 a 21 columnas y soroban 1/4 de 9 a 27 varillas); otros tipos o rangos pueden no detectarse.
- Depende de un preprocesado concreto (redimensionado a 180x320, letterboxing a 192x320, RGB 0-255); desviarse de el puede degradar el rendimiento.
- El umbral debe leerse de `finder.json`, no codificarse de forma fija, para mantener coherencia con los pesos.
- Sin capacidades de lenguaje ni multilingues; no apto para tareas de texto.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan garantias ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomashallock/abacus-frame-finder
- Pesos de la version 1: https://huggingface.co/thomashallock/abacus-frame-finder/tree/v1-20261203
- Modelo complementario abacus-column-counter: https://huggingface.co/thomashallock/abacus-column-counter
- Modelo complementario abacus-column-reader: https://huggingface.co/thomashallock/abacus-column-reader
- Proyecto abaci.one: https://abaci.one
- Creador de abacos Abacus Studio: https://abaci.one/create/abacus
- Paper de referencia MobileNet V2 (arXiv:1801.04381): https://arxiv.org/abs/1801.04381
