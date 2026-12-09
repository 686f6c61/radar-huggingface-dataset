# thomashallock/abacus-column-reader

## Resumen

abacus-column-reader es una red neuronal convolucional de 332.000 parametros (1,3 MB en formato TensorFlow.js) desarrollada por thomashallock que clasifica una unica columna de un abaco a partir de una imagen en escala de grises de 64 × 128 pixeles. Devuelve la probabilidad de que la cuenta celestial este activa y una distribucion softmax sobre el numero de cuentas terrestres activas (0 a 4), lo que combinado da el digito 0-9 de esa columna. Es la ultima etapa del lector de camara del sitio abaci.one, tras un localizador de marco y un contador de columnas.

La version 2 (drawn-slots-sor2) anade soporte para sorobanes ademas de los abacos Studio impresos en 3D, y lo hace sin empeorar de forma medible el rendimiento en estos ultimos. El modelo incorpora una compuerta de legibilidad entrenada sobre las caracteristicas congeladas del lector que permite rechazar columnas tapadas por una mano o que no son columnas de abaco, sin necesidad de cambiar la aplicacion cliente.

El modelo se entreno exclusivamente con dibujos renderizados de forma sintetica (nunca con fotografias reales) y esta pensado para inferencia en el navegador del movil. Es relevante como ejemplo de pipeline de vision por computadora extremadamente compacto para un dominio muy especifico, con despliegue en dispositivo y rechazo integrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) exportada como grafo de TensorFlow.js, entrenada en Keras 3 |
| Parametros totales | 332.000 (0,332 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imagen 64 × 128 × 1) |
| Tipos de cuantizacion | no disponible (pesos float32 en TF.js; el autor no documenta otras cuantizaciones) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagen, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorFlow.js graph model (`model.json` + `group1-shard1of1.bin`); tambien Keras 3 (`.keras`) |

## Arquitectura y entrenamiento

El modelo es una CNN compacta que recibe tensores de forma `(N, 128, 64, 1)` en float32 normalizados (gris / 255) y produce dos salidas: `output_0` con forma `(N, 1)` para la probabilidad de la cuenta celestial activa y `output_1` con forma `(N, 5)` con la softmax sobre 0-4 cuentas terrestres activas. El digito se calcula como `5 · [heaven ≥ 0,5] + argmax(earth)` y la confianza como `sqrt(|heaven − 0,5| · 2 · max(earth))`, en el rango [0, 1].

El entrenamiento utilizo unicamente datos sinteticos: dibujos renderizados de abacos Studio y 57.921 varillas de soroban dibujadas, cortadas exactamente como lo hace la aplicacion movil. No se uso ninguna fotografia real como ejemplo de entrenamiento; las imagenes reales se emplearon en fases anteriores del linaje para elegir la receta y para verificar el modelo antes de publicarlo. La innovacion tecnica destacable es la compuerta de legibilidad: una cabeza separada `g = P(columna legible)` entrenada sobre las caracteristicas congeladas del lector y plegada en las salidas mediante `heaven' = 0,5 + (heaven − 0,5)·g²` y `earth' = earth·g² + (1 − g²)/5`. Asi, una columna tapada produce heaven ≈ 0,5 y una distribucion terrestre plana, con confianza cercana a cero.

El corte de soroban se define en el archivo `soroban-cut.json` con un rango de profundidad `[-0,12, 1,17]` respecto al contorno encontrado, un rango que cubre donde caen los extremos de las varillas en el 98 % de los dibujos de entrenamiento (percentiles 1 a 99). Este archivo pertenece a estos pesos y debe leerse, no codificarse de forma fija.

## Capacidades

- Clasificacion de imagen de una columna de abaco o varilla de soroban en un digito 0-9.
- Deteccion de la cuenta celestial (activa/inactiva) y conteo de cuentas terrestres (0-4).
- Rechazo integrado de columnas no legibles (tapadas por una mano o que no son una columna de abaco) mediante la compuerta de legibilidad.
- Salida de confianza calibrada en [0, 1] para cada columna, usada por la aplicacion para aceptar o rechazar un fotograma.
- Soporte de dos tipos de abaco: Studio (impreso en 3D) y soroban.
- Inferencia en el navegador del movil mediante TensorFlow.js (on-device).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, capacidades de agente ni capacidades multilingues.

## Casos de uso

- Lectura de abacos en aplicaciones educativas: un movil apuntado a un abaco infantil lo convierte en el numero que el nino ha configurado, usando el modelo como ultima etapa tras el localizador de marco y el contador de columnas.
- Digitalizacion de sorobanes en el aula: el modelo lee varillas de soroban con el mismo cortador que los abacos Studio, de modo que la aplicacion no necesita un segundo pipeline de corte.
- Reconocimiento en dispositivo sin conexion: al ejecutarse como grafo de TF.js de 1,3 MB, permite clasificar columnas en el navegador sin enviar imagenes a un servidor, lo que reduce latencia y preserva la privacidad.
- Filtrado de fotogramas invalidos en captura de camara: la compuerta de legibilidad rechaza columnas tapadas o irrelevantes, de modo que la aplicacion solo acepta un fotograma cuando todas las columnas superan confianza 0,5 en tres fotogramas consecutivos coherentes.
- Verificacion de lecturas en herramientas de autoaprendizaje de calculo con abaco: la salida de confianza por columna permite marcar lecturas dudosas para revision manual.
- Prototipado de lectores de instrumentos de conteo analogicos: la receta (CNN pequena, datos sinteticos, compuerta de rechazo plegada) sirve como plantilla para otros dominios de clasificacion de columnas con imagenes de baja resolucion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (puntuaciones de desarrollo; los dibujos usados para elegirlos formaron parte del conjunto de desarrollo y no hay puntuacion en conjunto reservado para esta version):

| Metrica | Valor |
|---|---|
| Precision por varilla de soroban (digito por varilla, desarrollo) | 95,0 % |
| Precision de numeros completos leidos correctamente en soroban (desarrollo) | 69,8 % |
| Precision de numeros completos leidos correctamente en abaco Studio (desarrollo) | 92,4 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el modelo pesa 1,3 MB en TF.js y 1,4 MB en Keras, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en el navegador del movil mediante WebGL/WebGPU de TensorFlow.js. En servidor, cualquier GPU (A100, H100, RTX 4090) es sobredimensionada para esta carga.
- Cabe en GPU consumer: si, en todas; tambien en CPU y en dispositivos moviles.
- Opciones de despliegue: TensorFlow.js en navegador (`tf.loadGraphModel`), Keras 3 en Python, y conversion a otros runtimes si se necesita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de columnas de abaco o soroban con los que establecer una comparativa de parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado exclusivamente con dibujos renderizados; no se uso ninguna fotografia real como ejemplo de entrenamiento, lo que puede limitar la generalizacion a condiciones de iluminacion, camara o fondo no representadas en los renders.
- Las puntuaciones publicadas son de desarrollo, no de un conjunto reservado; los propios dibujos de desarrollo se usaron para elegir el modelo, por lo que pueden estar optimistas.
- La precision de numeros completos en soroban (69,8 %) es notablemente inferior a la de abaco Studio (92,4 %), lo que limita su uso fiable en sorobanes completos.
- El corte de soroban depende del archivo `soroban-cut.json`; codificar el rango de profundidad de forma fija o usar un lector sin ese archivo (rango 0 a 1) provoca errores en vistas inclinadas, como que un 5 se lea como 0.
- La compuerta de rechazo solo retiene los digitos; no corrige lecturas erroneas de columnas legibles.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Riesgo de alucinacion no aplicable en el sentido habitual; el riesgo equivalente es la clasificacion erronea con confianza alta en imagenes fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomashallock/abacus-column-reader
- Pesos de la version 1: https://huggingface.co/thomashallock/abacus-column-reader/tree/v1-20261203
- Localizador de marco: https://huggingface.co/thomashallock/abacus-frame-finder
- Contador de columnas: https://huggingface.co/thomashallock/abacus-column-counter
- Aplicacion abaci.one: https://abaci.one
- Generador de abacos Studio: https://abaci.one/create/abacus
