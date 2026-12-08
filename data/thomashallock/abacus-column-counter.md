# thomashallock/abacus-column-counter

## Resumen

abacus-column-counter (joint-c2) es una red neuronal convolucional de 2,95 millones de parametros desarrollada por thomashallock que clasifica imagenes de abacos y determina, en una sola pasada, de que tipo de abaco se trata y cuantas columnas (o varillas) tiene. Concretamente distingue entre un abaco Abacus Studio impreso en 3D con entre 3 y 21 columnas y un soroban convencional 1/4 de 9, 11, 13, 15, 17, 19, 21, 23 o 27 varillas. Ademas devuelve un mapa de calor de 192 bins que marca la posicion de cada columna o varilla sobre un lienzo rectificado.

El modelo se entrena desde cero exclusivamente con dibujos renderizados de forma sintetica (Blender), sin pesos preentrenados ni fotografias reales, y se exporta a TensorFlow.js en un unico fichero de 11,8 MB que se ejecuta en el navegador del usuario. Ocupa la posicion intermedia en la cadena de vision de la aplicacion abaci.one: recibe la imagen rectificada que produce abacus-frame-finder (que localiza las cuatro esquinas del marco) y entrega los cortes de columna a abacus-column-reader, que lee el valor de cada columna.

Su relevancia practica es concreta: antes de este modelo, la aplicacion asumia que todo abaco tenia el numero de columnas configurado por el usuario y cortaba la imagen a intervalos regulares, lo que producia lecturas erroneas cuando el abaco real no coincidia con esa suposicion. Con joint-c2 el corte se hace sobre las columnas reales detectadas en la imagen. Es un modelo de nicho, pero ejemplifica bien el patron de modelos pequenos, on-device y entrenados con datos sinteticos para tareas de vision muy acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con encoder convolucional de cinco niveles (stride 32), decoder tipo U-net hasta stride 2, cabeza de mapa de calor 1D promediada en altura y cabeza de clasificacion (Dense 256 → 29) |
| Parametros totales | 2.950.446 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Entrada | tensor (N, 96, 384, 3), RGB 0-255, marco rectificado sobre lienzo normalizado en anchura con margenes laterales de 32 mm y 12 mm arriba y abajo |
| Salida | tensor (N, 221): 192 bins de mapa de calor + 29 clases (28 pares tipo/conteo + "can't count") |
| Tipos de cuantizacion | no disponible (los pesos publicados son f32 en TF.js) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TF.js GraphModel (`model.json` + `group1-shard1of1.bin`, 11,8 MB) y Keras 3 (`.keras`, 35,7 MB) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La red es una CNN puramente convolucional construida con capas estandar de Keras. Un encoder de cinco niveles reduce la resolucion hasta stride 32; un decoder tipo U-net la recupera hasta stride 2. Sobre esa representacion se calculan dos salidas: un mapa de calor unidimensional de 192 bins (promediado en altura) que localiza las columnas o varillas a lo largo del eje horizontal del lienzo, y una cabeza de clasificacion que combina las caracteristicas profundas aplanadas con el perfil de anchura mediante una capa Dense de 256 unidades que produce 29 logits. El mapa de calor importa tanto como el conteo, porque las posiciones que predice son las que centran el corte del lector de columnas posterior.

El entrenamiento se hizo desde cero, sin pesos preentrenados y sin fotografias: solo con dibujos renderizados de forma sintetica. La version 2 amplia el rango de la version 1 (que solo contaba abacos Studio de 3 a 21 columnas) para cubrir tambien sorobanes y para indicar el tipo. En el soroban la fila de cuentas queda por debajo de la cara superior del marco, de modo que en vision oblicua las varillas no coinciden con el punto donde tocan el marco; la version 2 se entreno para marcar las varillas donde realmente se ven. El lienzo tambien se amplio (margen lateral de 20 a 32 mm, anchura estimada hasta 760 mm). La model card no detalla el numero de tokens ni la composicion exacta del dataset, mas alla de indicar que son conjuntos de eleccion dibujados sobre renders sinteticos.

## Capacidades

- Clasificacion de tipo de abaco: distingue entre Abacus Studio (impreso en 3D) y soroban 1/4.
- Conteo de columnas o varillas: 3 a 21 para Studio; 9, 11, 13, 15, 17, 19, 21, 23 o 27 para soroban. Los conteos coincidentes entre tipos son clases distintas.
- Localizacion de columnas: mapa de calor de 192 bins que marca la posicion de cada columna o varilla sobre el lienzo rectificado.
- Abstencion explicita: clase "can't count" cuando la confianza es insuficiente.
- Inferencia en navegador: exportacion TF.js ejecutable on-device, sin servidor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de imagen puro.

## Casos de uso

- Lectura asistida de abacos en el navegador: integrado en abaci.one, el modelo recibe la imagen rectificada de la camara del movil y entrega el tipo y el numero de columnas para que el lector posterior sepa donde cortar, sin depender de la configuracion del usuario.
- Digitalizacion de practicas de calculo con soroban: un usuario fotografia su soroban y la aplicacion identifica automaticamente si tiene 13, 17 o 27 varillas antes de leer el valor, lo que evita errores de corte en abacos distintos del configurado.
- Verificacion de fabricacion de abacos impresos en 3D: dado un render o foto rectificada de un Abacus Studio, el modelo confirma el numero de columnas del diseno, util como comprobacion automatica en un pipeline de control de calidad.
- Herramienta educativa de vision por computador: sirve como ejemplo autocontenido de red convolucional pequena (2,95 M de parametros) entrenada solo con datos sinteticos y desplegada en TF.js, reutilizable como caso de estudio.
- Preprocesado en cadenas de vision por etapas: actua como paso intermedio entre la deteccion de esquinas (abacus-frame-finder) y la lectura de columnas (abacus-column-reader), aportando la segmentacion geometrica que necesitan las etapas siguientes.
- Aplicaciones offline o de baja conectividad: al ejecutarse en el navegador con 11,8 MB de pesos, funciona sin backend y sin enviar imagenes a un servidor, lo que simplifica el cumplimiento de privacidad.
- Prototipado rapido de clasificadores de imagen de dominio acotado: el patron (render sintetico, entrenamiento desde cero, exportacion TF.js) es replicable para otras tareas de conteo o clasificacion geometrica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card. Son puntuaciones de desarrollo sobre los mismos dibujos usados para elegir el modelo; no hay puntuacion sobre conjunto reservado para esta version.

| Metrica | Valor | Verificado |
|---|---|---|
| Studio abacus, conteo correcto (desarrollo) | 98,1 % | No |
| Soroban, seguro y correcto sobre marcos encontrados (desarrollo) | 93,8 % | No |
| Seguro y erroneo, cualquiera de los dos tipos (desarrollo) | 0 % | No |

La logica de lectura de la aplicacion exige probabilidad de clase ≥ 0,95 y que exactamente ese numero de picos del mapa de calor sea ≥ 0,5; en caso contrario devuelve "not sure" y la aplicacion recurre al ajuste del usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: minimima; el modelo tiene 2,95 M de parametros y los pesos TF.js ocupan 11,8 MB en f32.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU mediante WebGL/WASM de TensorFlow.js. Cualquier GPU integrada o movil es suficiente.
- Cabe en GPU de consumo: si, con enorme margen; tambien en telefonos y navegadores de gama media.
- Opciones de despliegue: TensorFlow.js en navegador (`tf.loadGraphModel`), Keras 3 en Python para inferencia o reentrenamiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificacion de tipo y conteo de columnas de abacos).

## Limitaciones y advertencias

- Dominio muy restringido: solo reconoce abacos Studio (3-21 columnas) y sorobanes 1/4 con los conteos listados; cualquier otro tipo de abaco o conteo queda fuera de las clases.
- Entrenado exclusivamente con datos sinteticos: no hay evidencia en la model card de evaluacion sobre fotografias reales, por lo que el rendimiento en condiciones de camara reales (iluminacion, oclusion, desenfoque) no esta cuantificado.
- Puntuaciones de desarrollo, no de test reservado: los valores 98,1 % y 93,8 % se obtuvieron sobre los mismos dibujos usados para seleccionar el modelo, de modo que estan sesgados al alza. La version 1 conserva sus puntuaciones de test reservado en la etiqueta `v1-20261203`, pero esas no aplican a esta version.
- Dependencia de la etapa previa: el modelo asume una imagen ya rectificada por abacus-frame-finder; errores en la deteccion de esquinas degradan la entrada.
- Umbrales fijos en la aplicacion (probabilidad ≥ 0,95, picos ≥ 0,5, dos ejecuciones coincidentes): no son parametros del modelo y deben replicarse para obtener el mismo comportamiento.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se especifican restricciones adicionales.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si existe riesgo de clasificacion erronea con alta confianza fuera de la distribucion de entrenamiento; la clase "can't count" y el umbral de confianza mitigan parcialmente este riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomashallock/abacus-column-counter
- Pesos de la version 1: https://huggingface.co/thomashallock/abacus-column-counter/tree/v1-20261203
- Modelo previo (deteccion de marco): https://huggingface.co/thomashallock/abacus-frame-finder
- Modelo posterior (lectura de columnas): https://huggingface.co/thomashallock/abacus-column-reader
- Aplicacion abaci.one: https://abaci.one
- Generador de abacos Studio: https://abaci.one/create/abacus
- Codigo de vision de la aplicacion: https://github.com/antialias/abaci-one/tree/main/apps/web/src/lib/vision
