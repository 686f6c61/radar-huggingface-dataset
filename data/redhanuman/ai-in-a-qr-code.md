# Redhanuman/ai-in-a-qr-code

## Resumen

AI in a QR code es un proyecto de tiny-ML creado por el usuario de GitHub ixchio (publicado en Hugging Face bajo la cuenta Redhanuman) que demuestra que una IA entrenada de verdad puede caber entera dentro de un código QR impreso. Cada código QR contiene tanto los pesos de la red neuronal como la aplicación web que los ejecuta: al escanearlo con la cámara de un móvil, la página se descomprime y se ejecuta directamente en el navegador del teléfono, sin servidor y sin conexión más allá de la resolución del enlace.

El repositorio incluye dos modelos: un lector de dígitos manuscritos (una red densa de 4.450 pesos entrenada sobre MNIST con aumentación de datos) y un generador de nombres a nivel de carácter (2.389 pesos) acompañado de un tic-tac-toe con búsqueda minimax perfecta. Todo cabe en 2.900 y 2.544 bytes respectivamente, usando pesos cuantizados a 4 bits, compresión zlib (Zopfli) y codificación base64 tras el `#` de un enlace itty.bitty.site.

Es un proyecto relevante como demostración extrema de compresión de modelos y despliegue offline en navegador, más orientado a educación, divulgación y experimentación con tiny-ML que a producción. No es un modelo de lenguaje general: su alcance es clasificación de dígitos MNIST, generación de nombres por caracteres y lógica de juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa (MLP) para dígitos; modelo de lenguaje a nivel de carácter para nombres; minimax para tic-tac-toe |
| Parametros totales | 4.450 pesos (lector de dígitos) + 2.389 pesos (generador de nombres); tic-tac-toe no es una red neuronal |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4 caracteres de contexto más el estilo elegido (generador de nombres); no aplicable al lector de dígitos |
| Tipos de cuantizacion | 4 bits (almacenado como int8 en el rango -8 a 7, con escala por capa en los metadatos) |
| Idiomas soportados | no disponible (genera letras en inglés para nombres de mascotas, planetas y startups) |
| Licencia | MIT |
| Formato de pesos | safetensors (con las páginas HTML empquetadas en códigos QR vía itty.bitty.site) |

## Arquitectura y entrenamiento

El lector de dígitos es un perceptrón multicapa con entrada de 10×10 (100 valores en 0..1, correspondientes al trazo encajado en una rejilla), una capa oculta de 40 neuronas con ReLU y una salida de 10 clases, lo que suma 4.450 pesos. Se entrenó sobre MNIST más copias aumentadas inclinadas, estiradas, más gruesas y más finas, para que funcione también con dibujos a dedo en pantalla. Para la cuantización a 4 bits, el 86 % de la primera capa se puso a cero, lo que comprime muy bien con Zopfli.

El generador de nombres es un modelo de lenguaje a nivel de carácter con 2.389 pesos que recibe las últimas 4 letras más el estilo elegido (mascota, planeta o startup) y predice la siguiente letra. Se entrenó con unos 1.000 nombres de mascotas (datos de licencias caninas de Nueva York, CC0), 1.400 nombres de planetas, lunas, estrellas y asteroides, y 4.400 nombres de startups de Y Combinator (CC0). El tic-tac-toe no usa red neuronal: es búsqueda minimax clásica del árbol de juego, invencible por construcción. La innovación principal del proyecto no es la arquitectura sino el empaquetado: cada página se comprime con Zopfli, se codifica en base64 tras el `#` de un enlace itty.bitty.site (la parte posterior al `#` nunca se envía a ningún servidor) y cabe en un QR de versión 40 (177×177) o 37 (165×165), el máximo que soporta el estándar (2.953 bytes).

## Capacidades

- Clasificación de dígitos manuscritos en tiempo real, dibujados con el dedo en el navegador, mostrando la activación de sus 40 neuronas.
- Lectura de números de varias cifras: la página detecta cada mancha de tinta independiente, la lee y conserva el resultado si su confianza es al menos la mitad que la de leer el dibujo completo como un solo dígito.
- Generación de nombres a nivel de carácter en tres estilos: mascotas, planetas y startups.
- Tic-tac-toe con juego perfecto (minimax): imposible ganarle, el mejor resultado es empate.
- Ejecución 100 % en navegador, offline una vez cargada la página, sin servidor de inferencia.
- Visualización didáctica del funcionamiento interno de la red (neuronas disparando en vivo).

No soporta tool calling, agentes, razonamiento multi-paso, visión general ni audio; el pipeline etiquetado es image-classification.

## Casos de uso

- Divulgación y educación en IA: escanear un QR impreso y ver una red neuronal funcionando en vivo es una demo ideal para talleres, charlas o aulas, mostrando además las activaciones de las 40 neuronas ocultas.
- Prototipado de tiny-ML: el repositorio incluye todo el pipeline (preparación de datos, entrenamiento, construcción de la página, empaquetado y tests en navegador) en `code/`, útil como plantilla para entrenar modelos de pocos cientos de pesos y desplegarlos en QR.
- Reconocimiento de dígitos en formularios sencillos: leer números escritos a mano en dispositivos de bajo consumo sin conexión, dejando una pequeña separación entre cifras.
- Generación de nombres creativos offline: brainstorming de nombres de mascotas, planetas o startups en cualquier móvil sin app instalada.
- Juegos sin conexión: tic-tac-toe con adversario perfecto, embebido en un QR imprimible en un folleto o pegatina.
- Estudio de cuantización extrema: los pesos a 4 bits con sparsidad del 86 % en la primera capa son un caso de estudio práctico sobre cuánto se puede comprimir una red manteniendo 94,5 % de precisión en MNIST.
- Distribución de microaplicaciones sin servidor: el patrón itty.bitty.site permite repartir software funcional impreso en papel, útil donde no hay infraestructura de red fiable.

## Benchmarks y rendimiento

Los resultados publicados en la model card, medidos ejecutando la propia página en Chrome (no en Python):

| Test | Resultado |
|---|---|
| Dígitos individuales, test set estándar de MNIST (10.000 muestras) | 94,5 % |
| Números de dos cifras compuestos con dígitos de test MNIST (2.000) | 86 % exactos |
| Números de tres cifras compuestos igual (1.000) | 82 % exactos |
| Tic-tac-toe, todas las partidas posibles contra humano (681) | 0 perdidas |

No hay comparativas con otros modelos publicadas en la información disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: la inferencia se ejecuta en JavaScript en el navegador de cualquier smartphone moderno; los modelos son de miles de pesos.
- Consumer GPU: irrelevante; cualquier dispositivo con navegador es suficiente.
- Para entrenar o replicar el proyecto, no se especifican requisitos; el tamaño de los modelos sugiere que cualquier equipo de escritorio es suficiente.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI. Las opciones son: escanear el QR (requiere que itty.bitty.site sea alcanzable en el momento del escaneo), abrir directamente `app/digits.html` o `app/names_game.html` en cualquier navegador, o cargar los safetensors en Python con la librería safetensors.
- El repo ocupa 0,0 GB según Hugging Face; el contenido dentro de cada QR es de 2.900 y 2.544 bytes.
- Advertencia de uso: los códigos QR son muy densos y deben imprimirse con al menos 10 cm de lado para que un móvil los lea con fiabilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Despliegue |
|---|---|---|---|---|---|
| Redhanuman/ai-in-a-qr-code | 4.450 + 2.389 pesos | 4 caracteres (nombres) | Dígitos MNIST, generación de nombres, tic-tac-toe | MIT | QR impreso / navegador offline |
| MLP pequeña típica en MNIST (p. ej. tutorial de PyTorch, 784-128-10) | ~101.500 pesos | no disponible | Clasificación MNIST | variable | Python / navegador |
| nanoGPT (modelo de caracteres de Karpathy, config shakespeare-char) | ~10 M parametros | ~256 tokens | Generación de texto a nivel de carácter | MIT | Python / GPU |

Comparado con alternativas, este proyecto no compite en capacidad sino en tamaño: es varios órdenes de magnitud menor que cualquier otra red entrenada comparable, a costa de un alcance de tarea muy limitado. No hay otras model cards de modelos dentro de un QR conocidas para una comparativa más directa (no disponible).

## Limitaciones y advertencias

- Dígitos desordenados, muy pequeños o que se tocan entre sí fallan con más frecuencia que las cifras de los tests publicados; hay que dejar un hueco entre dígitos.
- La precisión de 94,5 % en MNIST queda lejos del estado del arte (>99 % con CNNs), consecuencia directa de la entrada de 10×10 y los 4.450 pesos.
- El generador de nombres tiene un contexto de solo 4 letras y aprendió de listas de unos miles de nombres: la calidad y variedad de los nombres es limitada y puede reproducir patrones de los datos de entrenamiento.
- El escaneo del QR requiere que itty.bitty.site sea alcanzable en ese momento; solo las páginas del directorio `app/` funcionan sin él.
- Los códigos QR deben imprimirse a mínimo 10 cm; en tamaño menor la lectura por cámara no es fiable.
- Sesgos: el generador de startups aprendió de nombres de empresas de Y Combinator (agosto de 2025), por lo que hereda los sesgos de ese ecosistema; los nombres de estrellas proceden de un dataset con raíces árabes (CC BY-SA 4.0), lo que puede condicionar su estilo.
- Riesgo de alucinación: no aplicable en el sentido de LLM, pero la clasificación puede dar resultados erróneos con confianza aparente; la heurística multi-dígito descarta lecturas poco fiables.
- Licencia MIT: sin restricciones para uso comercial del código y los pesos; ojo con los datos de entrenamiento de terceros (star-names con CC BY-SA 4.0 exige atribución y compartir igual si se reutilizan esas listas, que no están incluidas en el repo).
- Proyecto con 0 descargas y 0 likes en el momento de la ficha: sin comunidad de mantenimiento verificable; el repositorio se creó el 8 de diciembre de 2026.

## Enlaces

- Model card: https://huggingface.co/Redhanuman/ai-in-a-qr-code
- Demo en vivo (Space): https://huggingface.co/spaces/Redhanuman/ai-in-a-qr-code
- Autor del proyecto (GitHub): https://github.com/ixchio
- Mecanismo de empaquetado itty.bitty.site: https://github.com/alcor/itty-bitty
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Dataset de nombres de estrellas: https://huggingface.co/datasets/ExhiboArt/star-names-with-arabic-roots
- Dataset de startups (Y Combinator): https://huggingface.co/datasets/jeffboudier/yc-companies-august-2025
- Corpus de nombres (mascotas, planetas): https://github.com/dariusk/corpora
