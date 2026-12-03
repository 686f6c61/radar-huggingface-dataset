# WAS/conditioning-stems

## Resumen

WAS/conditioning-stems no es un modelo generativo, sino una biblioteca de "stems" de condicionamiento precalculados para su uso con WAS Node Suite en ComfyUI. Un stem es un fragmento de prompt que ya ha sido procesado por un codificador de texto y guardado como fichero; al insertarlo en un prompt se evita reescribirlo y recodificarlo, lo que ahorra tiempo y garantiza consistencia en la representacion latente. El repositorio contiene 376 stems para MiniMax H3 (video) y 10 stems para MOSS-Image, organizados en carpetas que replican la estructura de `ComfyUI/models`.

El paquete esta pensado para flujos de generacion de video e imagen dentro de ComfyUI, con nodos especificos como Load Conditioning Stem y Conditioning Stem Builder. La relevancia practica esta en la reutilizacion de estilos visuales, movimientos de camara, ambientes sonoros y personajes sin necesidad de disponer del codificador de texto original ni de reejecutarlo en cada generacion. El tamano del repositorio es de 2,6 GB, coherente con tensores de condicionamiento de un codificador de 32B.

Cada stem solo funciona con el codificador de texto con el que fue creado: los de MiniMax H3 usan `qwen3vl_32b_minimax_h3` y los de MOSS-Image usan Qwen3.5 9B. La licencia es mixta y depende del codificador subyacente de cada carpeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (biblioteca de tensores de condicionamiento; no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mixta: MiniMax H3 Community License (carpeta minimax-h3-video) y Apache-2.0 (carpeta moss-image) |
| Formato de pesos | no disponible (ficheros de condicionamiento generados por el codificador de texto) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene pesos de un modelo entrenado, sino la salida ya codificada de dos codificadores de texto distintos. La carpeta `minimax-h3-video` contiene stems generados con `qwen3vl_32b_minimax_h3`, el codificador de MiniMax H3, y la carpeta `moss-image` contiene stems generados con Qwen3.5 9B. Cada stem es un tensor de condicionamiento guardado en disco que puede cargarse directamente en ComfyUI mediante los nodos de WAS Node Suite.

Los stems se crearon con los flujos de ejemplo "A library of preset conditioning stems" y "Conditioning stems for MOSS-Image" de WAS Node Suite; el autor indica que basta cambiar el texto y volver a ejecutar esos flujos para generar stems propios. La organizacion de la biblioteca de MiniMax H3 es la siguiente: 24 looks de animacion, 30 de artes fisicas (del linograbado al vitral), 40 de cine (pelicula, epoca y genero), 12 gradaciones de color, 25 esquemas de iluminacion, 15 estilos de actuacion, 25 comportamientos de camara, 20 reglas fisicas, 60 partituras musicales, 60 escenas, 40 ambientes sonoros, 15 estilos de grabacion de sonido, 9 personajes fotorrealistas y 3 estilizados. La biblioteca de MOSS-Image incluye 2 de iluminacion, 4 de looks y 4 de escenas.

## Capacidades

- Insercion de estilos visuales precalculados (animacion, artes fisicas, cine, color, iluminacion) en prompts de MiniMax H3 y MOSS-Image sin reescribirlos.
- Control de movimiento: estilos de actuacion, comportamiento de camara y reglas fisicas del mundo, con 60 stems en total en la carpeta `motion`.
- Definicion de escenas (60 lugares) descritos por disposicion, objetos y movimiento, sin color, luz ni desgaste superficial, de modo que los stems de look, color o iluminacion colocados al lado deciden el aspecto final.
- Sonido y musica: 60 partituras, 40 ambientes y 15 estilos de grabacion para prompts de video con audio.
- Personajes: 12 stems de personajes (9 fotorrealistas, 3 estilizados) que incluyen imagen de referencia; requieren el modelo ref2va.
- Modificadores de fuerza: sintaxis `<stem:nombre:0.5>` para aplicar un stem al 50 % y `<blend:primero|segundo:0.3>` para mezclar dos stems.
- Composicion por bloques en Conditioning Stem Builder: stems de la biblioteca, texto tecleado y mezclas de dos stems; solo el texto tecleado se codifica al ejecutar el nodo.
- Compatibilidad con cualquier codificador de texto, segun el autor, aunque cada stem solo funciona con el codificador con el que se guardo.

## Casos de uso

- Produccion de video con estilo cinematografico consistente: insertar un stem de `looks/cinema` y otro de `looks/lighting` en cada prompt permite mantener un mismo aspecto de pelicula a lo largo de una secuencia sin repetir la descripcion en cada generacion.
- Iteracion rapida de direccion de arte: el Conditioning Stem Builder permite intercambiar bloques de look y color manteniendo fija la escena, lo que agiliza la exploracion de variantes visuales en un mismo plano.
- Generacion de video con audio integrado: los 60 stems de musica, 40 de ambiente y 15 de estilo de sonido permiten fijar la atmosfera sonora de una escena de forma reutilizable.
- Control de camara y fisica en animatica: los stems de `motion/camera` y `motion/physics` definen comportamientos de camara y reglas del mundo reutilizables entre planos de una misma secuencia.
- Creacion de personajes recurrentes: los stems de `subjects` con imagen de referencia, combinados con el modelo ref2va, permiten mantener la identidad de un personaje entre generaciones.
- Prototipado de estilos para MOSS-Image: los 10 stems de imagen sirven como plantilla para demostrar que el flujo de stems funciona con cualquier codificador y para construir bibliotecas propias.
- Generacion de stems personalizados: reutilizar los flujos de ejemplo de WAS Node Suite para crear una biblioteca privada de estilos alineada con la identidad visual de un estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2,6 GB en disco; no requiere VRAM adicional para almacenar los stems, pero si la del modelo y el codificador de texto con el que se usen.
- Para MiniMax H3 se necesita el codificador `qwen3vl_32b_minimax_h3`, lo que implica requisitos de VRAM propios de un codificador de 32B; no se dispone de cifras concretas en la informacion proporcionada.
- Para MOSS-Image se necesita Qwen3.5 9B como codificador de texto.
- Despliegue mediante ComfyUI con WAS Node Suite instalado; los stems se colocan en `ComfyUI/models/conditioning_stems/`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible: no se han identificado en la informacion proporcionada bibliotecas comparables de stems de condicionamiento precalculados.

## Limitaciones y advertencias

- Un stem solo funciona con el codificador de texto con el que fue guardado; mezclar carpetas de MiniMax H3 y MOSS-Image en un mismo flujo producira resultados invalidos.
- La licencia es mixta: la carpeta `minimax-h3-video` queda sujeta a la MiniMax H3 Community License y la carpeta `moss-image` a Apache-2.0. El uso comercial debe revisarse por separado para cada carpeta.
- Los stems de personajes requieren el modelo ref2va; no funcionan con el modelo base.
- Las escenas se describen sin color, luz ni desgaste superficial de forma deliberada; el texto tecleado que nombre colores o luz prevalece sobre un stem de look colocado al lado, lo que puede alterar el resultado esperado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica, ya que el repositorio no es un modelo generativo.
- Dependencia de WAS Node Suite y de ComfyUI: los stems no son utiles fuera de ese ecosistema sin herramientas adicionales.
- El repositorio fue creado y actualizado el mismo dia (30 de noviembre de 2026) y no tiene likes; conviene verificar la integridad de los ficheros antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WAS/conditioning-stems
- WAS Node Suite (GitHub): https://github.com/WASasquatch/was-node-suite-comfyui
- ComfyUI (referencia de estructura de carpetas): no disponible en la informacion proporcionada
- Documentacion de MiniMax H3 Community License: no disponible en la informacion proporcionada
