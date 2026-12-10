# olaverse/YellowMIST-Switch-1.0-OA

## Resumen

YellowMIST-Switch-1.0-OA es un modelo de identificacion de idioma a nivel de palabra, disenado especificamente para texto con cambio de codigo (code-switching), es decir, mensajes que alternan entre varios idiomas dentro de una misma frase. Lo desarrolla Olaverse Labs y forma parte de la familia YellowMIST, una coleccion de modelos diminutos pensados para ejecutarse en dispositivo ("on-device"). Esta variante concreta cubre 17 idiomas de los grupos de escritura griega, hebrea, georgiana, armenia y thaana, mas una etiqueta `other` para numeros, puntuacion y simbolos.

El modelo se construye sobre `olaverse/YellowMIST-Encoder-15M-OA`, un encoder de caracteres de 15 millones de parametros, afinado con una etiqueta por caracter que luego se promedia por palabra. Al operar a nivel de caracter, no depende de un tokenizador y resiste bien erratas, jerga o marcas diacriticas ausentes. Su tamano (15.020.706 parametros, repo de 0,2 GB) lo hace apto para inferencia en CPU mediante ONNX Runtime, sin GPU.

Es relevante para aplicaciones multilingues de bajo recurso donde la deteccion de idioma convencional falla: identificacion de idioma por palabra en entornos con recursos limitados, moderacion de contenido, enrutado de texto a traductores o analitica linguistica. La licencia Apache 2.0 permite uso comercial sin restricciones de peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres tipo transformer (base: YellowMIST-Encoder-15M-OA) |
| Parametros totales | 15.020.706 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (segun la model card) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en precision original |
| Idiomas soportados | 17: aii, div, ell, grc, hbo, heb, hye, hyw, kat, nqo, pnt, rmn, syc, syr, tzm, xmf, ydd (mas `other`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de 15M de parametros afinado para clasificacion de tokens (token-classification) con una etiqueta por caracter, que despues se agrega promediando por palabra. Al leer caracteres en lugar de subpalabras, evita los fallos de tokenizacion en lenguas con ortografias irregulares o poco normalizadas. La inferencia se realiza con ONNX Runtime sobre CPU, y la libreria `yellowmist` selecciona automaticamente la region de escritura adecuada para cada idioma.

El entrenamiento consistio en 6000 pasos de 64 ejemplos. Cada ejemplo empalma tramos de palabras de dos idiomas del grupo en fronteras de palabra; el idioma principal aporta alrededor del 65% de las palabras y el secundario suele ser una lingua franca (ingles, frances, espanol, portugues, arabe, ruso, hindi o suajili cuando el grupo la incluye). Un 30% de los ejemplos son monolingues para que el modelo aprenda a no detectar cambios inexistentes. Todo el texto de entrenamiento proviene del corpus YellowMIST; los conjuntos LinCE se usan solo como test. No se documentan fases de RLHF ni DPO.

## Capacidades

- Identificacion de idioma a nivel de palabra en texto con cambio de codigo.
- Deteccion de puntos de cambio de idioma (switch points) dentro de una frase.
- Robustez ante erratas, jerga y diacriticos ausentes gracias al modelado a nivel de caracter.
- Etiquetado de numeros, puntuacion y simbolos bajo la clase `other`.
- Restriccion opcional a un subconjunto de idiomas (`langs`) para mejorar la precision.
- Parametro de sensibilidad (0-1) para ajustar cuantos cambios detecta.
- Ejecucion en dispositivo (on-device) en CPU via ONNX Runtime.
- Soporte de Python y JavaScript/Node mediante la libreria `yellowmist`.
- No soporta tool calling, agentes ni vision; es un modelo de clasificacion, no generativo.

## Casos de uso

- Enrutado de texto multilingue: dado un mensaje mixto, identificar la lengua de cada palabra para dirigir fragmentos a traductores o motores de busqueda especificos por idioma. Su granularidad por palabra lo hace adecuado cuando la frase entera mezcla idiomas.
- Moderacion de contenido: detectar el idioma de cada tramo de un comentario para aplicar filtros o politicas por lengua, incluso en textos que alternan entre una lengua local y una lingua franca.
- Analitica linguistica: medir la proporcion de cambio de codigo en corpus de redes sociales o foros, usando la salida por palabra para calcular estadisticas de mezcla.
- Normalizacion previa a TTS/ASR: segmentar por idioma un texto mixto antes de sintetizar voz, de modo que cada tramo se pronuncie con el modelo fonetico correcto.
- Procesamiento en dispositivo sin conectividad: al ejecutarse en CPU con ONNX int8 y ocupar 0,2 GB, encaja en aplicaciones moviles o de escritorio que necesitan identificar idioma sin enviar datos a la nube.
- Preprocesado para pipelines de NLP de bajo recurso: etiquetar por idioma corpus de lenguas como georgiano, armenio o thaana antes de entrenar modelos especificos, aprovechando que la licencia Apache 2.0 permite uso comercial.
- Extraccion de terminos prestados: identificar palabras de una lingua franca incrustadas en texto de una lengua local para estudios lexicos o para construir diccionarios de prestamos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre texto mixto sintetico (documentos no vistos en entrenamiento, empalmando tramos de dos parrafos reales en fronteras de palabra):

| Metrica | Valor |
|---|---|
| Precision por palabra (word accuracy) | 92,6% |
| F1 de puntos de cambio (switch-point F1) | 0,967 |

No se han publicado resultados sobre conjuntos de code-switching reales para este grupo de idiomas en la informacion disponible; la model card indica que el test sintetico es el unico disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo int8 ONNX ocupa del orden de decenas de MB y el repo completo 0,2 GB.
- GPU recomendadas: no aplica; el diseno es para CPU.
- Cabe en cualquier consumer GPU y, sobre todo, en CPU de movil o escritorio.
- Opciones de despliegue: ONNX Runtime (recomendado), libreria `yellowmist` (Python/JS/CLI), exportacion a ONNX desde PyTorch para entrenamiento.
- Latencia y throughput: no disponible en la informacion proporcionada; el limite practico es de aproximadamente 250 caracteres por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-OA | 15M | ~250 caracteres | Identificacion de idioma por palabra (code-switching) | Apache 2.0 | On-device, CPU, 17 idiomas |
| fastText lid.176 | no disponible | documento | Identificacion de idioma por documento | MIT | No orientado a cambio de codigo intra-frase |
| GlotLID | no disponible | documento | Identificacion de idioma por documento | Apache 2.0 | Cobertura amplia, no por palabra |
| Modelos de LinCE | no disponible | frase | Code-switching (tareas especificas) | variable | Conjuntos usados como test por YellowMIST |

La comparativa con alternativas de identificacion por palabra en estos idiomas concretos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El code-switching real es mas desordenado que el texto empalmado: cambios dentro de una palabra, prestamos y lenguas fuera del grupo reducen la precision respecto al 92,6% sintetico.
- Ventana de aproximadamente 250 caracteres por llamada; textos mas largos requieren troceado.
- Solo cubre 17 idiomas de los grupos griego, hebreo, georgiano, armenio y thaana; otras lenguas se etiquetan como `other` o generan errores.
- Riesgo de confusion en palabras compartidas entre lenguas del mismo grupo o con alfabetos similares.
- Es un modelo de clasificacion, no generativo: no produce texto ni razonamiento.
- Para maxima precision conviene restringir `langs` a los idiomas que el usuario escribe realmente.
- La model card apunta a un repositorio nuevo (`olaverse/YellowMIST-Switch-1.0`, carpeta `OA/`); este repo se mantiene por compatibilidad con versiones antiguas de la libreria.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus YellowMIST si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-OA
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Switch-1.0
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-OA
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Paquete Dew: https://pypi.org/project/dew-lm/
