# SkyWorldAI/Sky-Image-Base

## Resumen

Sky-Image-Base es un modelo de generacion de imagenes de difusion desarrollado por SkyWorldAI, entrenado desde cero con pesos propios y sin reutilizar otros modelos de imagen. Es un modelo de un tamano muy reducido (14,7 millones de parametros en su version v3), orientado a generar imagenes de 64x64 pixeles a partir de 24 etiquetas de sujeto concretas. El problema que aborda no es la generacion fotorrealista, sino la experimentacion con un modelo de difusion propio y autocontenido, de codigo y pesos abiertos bajo licencia MIT.

Su relevancia actual es limitada y de nicho: se trata de un proyecto en desarrollo incremental (v1 con 12 sujetos de dibujo simple; v3 con 24 sujetos) que el propio autor describe como experimental, con imagenes borrosas y simples. Los sujetos incluyen clases reconocibles (avion, pajaro, coche, gato, ciervo, perro, caballo, mono, barco, camion), clases de fondo o escena (cielo, espacio, estrellas, Egipto, esqueleto) y clases simbolicas (colores, numeros, texto, arbol, frutas: manzana, naranja, pera).

La version v3 incorpora una funcionalidad llamada "Rechecker", que segun el autor revisa la imagen tres veces y la edita para eliminar manchas y ruido; el propio autor la describe como en fase de pruebas. El modelo no esta pensado para produccion ni para comparacion con modelos de difusion de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion (image generation, noise-to-image), no disponible el detalle del backbone |
| Parametros totales | 14,7 millones (v3); version v1 no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible como modelo de texto; las etiquetas y el texto generado son en ingles |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch); ficheros `sky_image_base_v3.pt` y `sky_image_base.pt` |

Datos adicionales del repositorio: ID `SkyWorldAI/Sky-Image-Base`, tamano del repo 0,1 GB, creado el 17 de diciembre de 2026, ultima actualizacion el 22 de diciembre de 2026. No tiene pipeline declarado en Hugging Face y cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo se presenta en la model card como un modelo de difusion entrenado "from scratch" ("our own weights, no other image model inside"). La informacion disponible no detalla el tipo concreto de proceso de difusion (DDPM, DDIM o similar), el backbone (UNet o transformer) ni los datos de entrenamiento, numero de tokens o pasos.

El autor describe dos versiones: v1 (`sky_image_base.pt`) con 12 sujetos simples de estilo dibujo animado, y v3 (`sky_image_base_v3.pt`) con 14,7 millones de parametros y 24 etiquetas de sujeto, con imagenes de 64x64 pixeles. La innovacion declarada es el "Rechecker", un mecanismo de revision triple que edita la salida para reducir manchas y ruido; el autor indica que esta en pruebas. No consta informacion sobre RLHF, DPO ni datos de evaluacion de calidad.

## Capacidades

- Generacion de imagenes de 64x64 pixeles a partir de una etiqueta de sujeto, condicionada por 24 clases concretas.
- Sujetos disponibles: `airplane`, `bird`, `car`, `cat`, `deer`, `dog`, `horse`, `monkey`, `ship`, `truck`, `sky`, `text`, `apple`, `orange`, `pear`, `tree`, `space`, `skeleton`, `Egypt`, `stars`, `rocks`, `colours`, `numbers`, `unconditional`.
- Capacidad de generacion incondicional (`unconditional`).
- Funcionalidad de revision y edicion de la salida en tres pasadas ("Rechecker"), en pruebas.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso: no es un modelo de texto.
- No dispone de capacidades multilingues: las etiquetas son en ingles y la generacion de la etiqueta `text` produce texto ilegible segun el propio autor.
- Capacidades especiales: ninguna declarada fuera de la generacion de imagen y el "Rechecker".

## Casos de uso

- Prototipado y experimentacion docente con modelos de difusion: permite a estudiantes o investigadores ensenar y ejecutar un pipeline de difusion completo desde cero sin depender de modelos de gran tamano; su reducido peso (14,7 M de parametros, repo de 0,1 GB) facilita ejecutarlo en cualquier GPU y comprender el ciclo completo de ruido a imagen.
- Generacion de miniaturas o sprites de 64x64 para pruebas de interfaz: al generar imagenes cuadradas pequenas con etiquetas simples (gato, coche, pajaro), se pueden usar como placeholders en pruebas de UI, maquetas de juegos o formularios sin depender de activos finales.
- Evaluacion de tecnicas de refinado de salida: el "Rechecker" (revision y edicion en tres pasadas) puede usarse como caso de estudio para probar metodos de post-procesado y reduccion de artefactos en modelos de difusion de baja capacidad.
- Clasificacion y generacion condicionada por etiqueta: al incluir 24 etiquetas concretas, el modelo permite experimentar con condicionamiento por clase y comparar la calidad entre sujetos, como ejercicio de analisis de sesgo y de capacidad del modelo por categoria.
- Benchmark de entrenamiento desde cero: como referencia de un modelo de difusion entrenado sin transferencia de otros modelos, sirve para medir coste computacional y calidad alcanzable a escala muy pequena en 64x64.
- Generacion incondicional de imagenes abstractas: la etiqueta `unconditional` permite obtener muestras sin condicionamiento y estudiar la distribucion aprendida frente a las muestras condicionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica valoracion cualitativa la ofrece el propio autor en la model card: imagenes borrosas y simples, no fotorrealistas; las formas de coche y arbol son debiles; numeros y texto aparecen ilegibles (`garbled`); las categorias esqueleto, Egipto, espacio y estrellas son las mas claras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; con 14,7 millones de parametros en formato `.pt`, el modelo es muy ligero y debe caber holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: al no publicar el autor requisitos, se infiere que cualquier GPU consumer (incluso de gama baja o integrada) es suficiente; no se dispone de datos concretos para A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, cualquier GPU consumer, por el tamano de pesos (repo de 0,1 GB).
- Opciones de despliegue: no se documentan en la informacion disponible; los pesos en `.pt` implican carga con PyTorch. No consta soporte de vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre modelos comparables en la documentacion facilitada. Por su naturaleza de experimento "from scratch" de 14,7 millones de parametros y 64x64 pixeles, el modelo no se encuadra en la misma categoria que los modelos de difusion de uso general.

## Limitaciones y advertencias

- Calidad muy limitada: el autor advierte explicitamente de que las imagenes son borrosas y simples, no fotorrealistas, y que no se parecen a Sky Image v1.
- Sujetos debiles: las formas de coche y arbol son deficientes; los numeros y el texto aparecen ilegibles, por lo que la etiqueta `text` no es fiable.
- Alta probabilidad de artefactos (manchas y ruido): el "Rechecker" se presenta como funcionalidad en pruebas para mitigarlos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; con 24 etiquetas y un modelo tan pequeno es esperable que la distribucion de las clases no sea uniforme, pero no se documenta.
- Riesgo de alucinacion: no aplica como modelo de texto, pero la generacion de la clase `text` y `numbers` produce contenido incorrecto.
- Restricciones de licencia: MIT, lo que permite uso comercial y modificacion con atribucion y aviso de licencia; no obstante, el propio autor advierte de la calidad limitada, por lo que no es apto para produccion sin evaluacion propia.
- Modelo de imagen, no de texto: no soporta peticiones textuales, agentes ni tool calling; las etiquetas estan en ingles.
- Advertencia para produccion: la funcionalidad "Rechecker" esta en pruebas y el autor aplica "honest limits still apply"; no se recomienda su uso en un sistema productivo.
- El repositorio no declara pipeline en Hugging Face ni tiene descargas o likes, lo que indica falta de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SkyWorldAI/Sky-Image-Base
- Repositorio de pesos, carpeta `samples/`: referenciada en la model card del mismo repositorio (no se proporciona URL independiente)
- No se han encontrado otros enlaces relevantes (papers, blogs, repos o demos) en la informacion disponible.
