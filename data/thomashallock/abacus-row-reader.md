# thomashallock/abacus-row-reader

## Resumen

`abacus-row-reader (drawn-row-hang)` es una red neuronal convolucional de 2,8 millones de parametros (11,3 MB en formato TF.js) desarrollada por el usuario thomashallock que lee de una sola pasada todas las columnas de un abaco a partir de una imagen en escala de grises de la fila completa. Para cada columna predice si la cuenta del cielo (heaven) esta activada y cuantas cuentas de tierra (earth) lo estan, lo que permite reconstruir el numero entero representado. Es la tercera etapa del lector de camara de abaci.one, despues del localizador de marco (`abacus-frame-finder`) y del contador de columnas (`abacus-column-counter`), y sustituye desde el 23 de diciembre de 2026 al `abacus-column-reader`, que procesaba una columna cada vez.

El modelo es relevante por su enfoque de despliegue en navegador: se ejecuta en el cliente con TensorFlow.js sin servidor ni GPU dedicada, y se entreno exclusivamente con datos sinteticos generados con Blender. La version 3 (en produccion desde el 24 de diciembre de 2026) introduce una regla mas fina para las cuentas superiores que cuelgan parcialmente, mejora la precision en sorobanes y abacos impresos y aumenta la frecuencia con la que el modelo responde "no estoy seguro" ante columnas ocluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN), exportada como grafo TF.js y como modelo Keras 3 |
| Parametros totales | 2,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; clasificacion de imagen |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TF.js graph model (`model.json` + `group1-shard1of1.bin`), Keras 3 (`.keras`), entrada float32 en escala de grises |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional disenada para procesar la fila completa de un abaco de *n* columnas. La entrada tiene la forma `(N, 256, 48·(n+2), 1)` en float32, con valores en [0, 1] normalizados como gris/255: 48 pixeles por columna y una columna de margen en cada extremo. La red produce dos salidas: `(N, 1, n, 1)` con la probabilidad de que la cuenta del cielo este activada (ordenada de columna izquierda a derecha) y `(N, 1, n, 5)` con una softmax sobre 0 a 4 cuentas de tierra activas. El digito se calcula como `5·[heaven > 0.5] + argmax(earth)` y la confianza como `sqrt(abs(heaven − 0.5)·2·max(earth))` en el intervalo [0, 1]. La aplicacion acepta un fotograma solo si la confianza de **todas** las columnas es ≥ 0,5 y muestra un numero cuando tres lecturas coinciden.

El entrenamiento se realizo exclusivamente con renderizados sinteticos generados en Blender: ninguna fotografia real se uso como ejemplo de entrenamiento. El modelo se entreno originalmente en PyTorch y sus pesos se exportaron despues a Keras y a TF.js, con pesos identicos array por array. La version 3 modifica el etiquetado de las cuentas superiores: una cuenta del cielo que cuelga un quinto de su recorrido desde la barra se etiqueta como activada, entre un quinto y dos quintos como "no estoy seguro" y por encima de dos quintos como desactivada. Se incluye un fichero `soroban-cut.json` (`{"version": 1, "depth": [-0.12, 1.17]}`) que define el recorte de un soroban: el contorno detectado se estira lateralmente hasta que las columnas del Abacus Studio coinciden con las varillas del soroban y se amplia verticalmente un 12 % por encima del borde superior y un 17 % por debajo del inferior.

## Capacidades

- Clasificacion de imagen multiclase y multi-etiqueta sobre la fila completa de un abaco: predice de forma simultanea todas las columnas con un numero variable de columnas de entrada.
- Lectura de sorobanes 1/4 estandar y de los abacos impresos en 3D Abacus Studio.
- Cálculo interno de la confianza por columna con un umbral de aceptacion configurable por la aplicacion cliente.
- Gestion explicita de la incertidumbre: puede devolver "no estoy seguro" en lugar de forzar una prediccion cuando una cuenta queda ocluida o parcialmente oculta.
- Ejecucion 100 % en el navegador gracias a TensorFlow.js, sin necesidad de servidor ni de conexion continua.
- No realiza generacion de texto, razonamiento simbolico, codigo ni matemáticas internas: la conversion de cuentas a numero se delega en la logica de la aplicacion.

## Casos de uso

- **Digitalizacion de sorobanes fisicos en la web**: el modelo se integra junto a `abacus-frame-finder` y `abacus-column-counter` en un pipeline de camara que rectifica la imagen, detecta las columnas y lee la fila completa; el usuario obtiene el numero en pantalla sin enviar imagenes a servidor.
- **Aplicacion didactica de aritmetica con abaco**: una aplicacion en navegador puede mostrar el numero que representa un abaco fisico colocado ante la camara y compararlo con la respuesta del alumno, usando el flag de incertidumbre para avisar cuando una cuenta esta tapada.
- **Verificacion automatica de ejercicios manuales**: en un contexto de clase o tutoria, el modelo sirve para comprobar lo que un estudiante ha colocado en un abaco imprimido (Abacus Studio) con precision declarada del 95,7 % en ese tipo de piezas.
- **Control de calidad en fabricacion de abacos impresos**: un operario o una estacion de vision puede fotografiar cada pieza y comprobar que las cuentas quedan en la posicion esperada antes de empaquetar, sin infraestructura de servidor.
- **Integracion en herramientas sin conexion**: al pesar 11,3 MB en TF.js y ejecutarse en el cliente, es adecuado para aplicaciones web progresivas y demos que deben funcionar offline o en entornos con conectividad limitada.
- **Base para tareas de vision de DOMINIO especifico**: sirve de referencia metodologica para entrenar modelos de lectura de instrumentos analogicos con datos sinteticos generados en Blender y evaluar la brecha entre render y fotografia real.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|---|
| Numero entero correcto, sorobanes (cadena completa: finder + counter + reader) | Renderizados retenidos de sorobanes en vista completamente despejada, 484 imagenes, evaluados una sola vez | Accuracy | 76,4 % (370 de 484) |
| Numero entero correcto, abacos impresos Studio (cadena completa) | Renderizados retenidos de abacos Studio en vista completamente despejada, 117 imagenes, evaluados una sola vez | Accuracy | 95,7 % (112 de 117) |

Ambas mediciones corresponden a la cadena completa de la aplicacion, no unicamente a este modelo. El autor indica ademas que el modelo **falla** la comprobacion realizada con fotografias reales, aunque estas no se cuantifican en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,8 millones de parametros en float32 el peso del modelo es de 11,3 MB, por lo que la huella de memoria es muy reducida (del orden de decenas de MB con activaciones).
- GPU recomendadas: no aplica; el modelo esta pensado para inferencia en CPU via TF.js dentro del navegador. Cualquier GPU es suficientemente potente.
- Cabe en GPU de consumo: si, incluso integradas; el cuello de botella real es la latencia de JavaScript/WebGL/WebGPU en el cliente, no el calculo.
- Opciones de despliegue: TensorFlow.js graph model en navegador; Keras 3 (`.keras`) para Python; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abacus-row-reader` (este) | 2,8 M | Fila completa de n columnas, 256 × 48·(n+2) en gris | Lectura simultanea de todas las columnas | Apache 2.0 | Hugging Face + abaci.one |
| `abacus-column-reader` (autor) | no disponible | Una columna por inferencia | Lectura columna a columna | Apache 2.0 | Hugging Face |
| `abacus-column-counter` (autor) | no disponible | Marco rectificado | Deteccion y contaje de columnas (etapa previa) | Apache 2.0 | Hugging Face |
| `abacus-frame-finder` (autor) | no disponible | Fotograma completo | Localizacion del marco (etapa previa) | Apache 2.0 | Hugging Face |

No se identifican modelos publicos comparables de lectura de abacos en la informacion disponible. Las tres alternativas listadas son complementarias (etapas distintas del mismo pipeline) mas que sustitutos directos.

## Limitaciones y advertencias

- Entrenado unicamente con datos sinteticos de Blender: el autor reconoce que el modelo **no supera** la comprobacion con fotografias reales. La brecha render-real es el principal riesgo para produccion.
- Las cifras de precision del 76,4 % (sorobanes) y 95,7 % (abacos Studio) corresponden a la cadena completa y a renderizados sinteticos en vista despejada, no a fotografias ni a escenas con oclusion.
- Precision menor en sorobanes (76,4 %) que en abacos impresos Studio (95,7 %): la forma y proporciones del soroban real generan mas errores.
- La confianza proviene directamente de las salidas de la red y no esta calibrada de forma explicita; la aplicacion impone un umbral de 0,5 por columna y una regla de tres lecturas coincidentes para mitigar falsos positivos.
- Puede adivinar cuando solo el extremo cercano de una columna esta oculto, segun indica la propia model card.
- Requiere la etapa previa de rectificacion (finder + counter) para construir la entrada canónica; errores en esas etapas se propagan al resultado final.
- No soporta texto, idiomas ni generacion: no es un modelo de lenguaje y no debe evaluarse como tal.
- Licencia Apache 2.0: permite uso comercial y modificacion, sin restricciones de atribucion salvo las condiciones estandar de la licencia. No se documentan clausulas adicionales.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero el sesgo de dominio sintetico hacia los modelos de abaco de Abacus Studio y el soroban 1/4 es evidente.

## Enlaces

- Hugging Face: https://huggingface.co/thomashallock/abacus-row-reader
- Version 2 (tag): https://huggingface.co/thomashallock/abacus-row-reader/tree/v2-20261223
- Version 1 (tag): https://huggingface.co/thomashallock/abacus-row-reader/tree/v1-20261223
- Etapa previa, contador de columnas: https://huggingface.co/thomashallock/abacus-column-counter
- Etapa previa, localizador de marco: https://huggingface.co/thomashallock/abacus-frame-finder
- Modelo anterior por columna: https://huggingface.co/thomashallock/abacus-column-reader
- Aplicacion: https://abaci.one
- Generador de abacos impresos (Abacus Studio): https://abaci.one/create/abacus
