# zaltahir/kaptchaocr-medium-det

## Resumen

KaptchaOCR `ft-medium-det` es un modelo de deteccion de glifos disenado especificamente para resolver CAPTCHAs de tipo "click", en los que se dispersan caracteres sobre una imagen y se pide al usuario que los pulse en un orden determinado. El modelo no realiza deteccion de objetos generica: su unica funcion es localizar un cuadro delimitador alrededor de cada caracter individual, de modo que un modelo lector posterior pueda reconocer cada glifo y ordenar los clics correctamente. Lo desarrolla el autor `zaltahir` dentro del proyecto KaptchaOCR y se distribuye como un fichero ONNX de 59 MB bajo licencia Apache-2.0.

Tecnicamente es un fine-tune del detector mediano de PP-OCRv6 de PaddleOCR, que emplea la tecnica DB (differentiable binarization) para producir un mapa de probabilidad por pixel de "esto es texto", que luego se umbraliza para extraer cajas. El modelo parte de 20.000 imagenes sinteticas de 320x160 con caracteres en ingles y chino en disposicion dispersa, y se publica como un componente de un pipeline mayor (KaptchaOCR) que combina deteccion y reconocimiento.

Su relevancia es acotada pero concreta: frente al detector pequeno de la misma familia, ofrece cajas mucho mas ajustadas al glifo (F1@0.75 del 63,1 % frente al 50,5 %), a costa de unas cinco veces mas latencia. Es una pieza de infraestructura para automatizacion de CAPTCHAs, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DB (differentiable binarization) sobre detector PP-OCRv6 medium de PaddleOCR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye un unico fichero ONNX) |
| Idiomas soportados | Ingles y chino (caracteres en el conjunto de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`medium_det.onnx`), 59 MB |

## Arquitectura y entrenamiento

El modelo sigue el esquema DB de deteccion de texto: una red convolucional produce un mapa de probabilidad por pixel que indica si cada punto pertenece a texto; el pipeline de KaptchaOCR umbraliza ese mapa (con `thresh` 0,2 y `box_thresh` 0,4), aplica `unclip_ratio` 1,4 para expandir las regiones, filtra candidatos (`max_candidates` 3000, `nms_thr` 0,3, `score_thr` 0,1) y convierte cada region en una caja. La entrada es una imagen RGB con relleno hasta forma cuadrada.

El entrenamiento se realizo sobre el dataset `zaltahir/kaptchaocr-det`, compuesto por 20.000 imagenes sinteticas de 320x160 con caracteres ingleses y chinos en disposicion dispersa. La validacion se hizo sobre dos conjuntos (`val` y `val2`) de 200 imagenes cada uno. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO, algo que en un modelo de deteccion no resulta aplicable.

## Capacidades

- Deteccion de glifos individuales: localiza una caja por caracter en imagenes de CAPTCHA de tipo click con caracteres dispersos.
- Soporte de caracteres latinos y chinos, segun el conjunto de entrenamiento.
- Salida de cajas con umbrales configurables (DB) que permiten ajustar precision y recall.
- Integracion como componente de deteccion dentro del pipeline KaptchaOCR, junto con un modelo lector (`rec`).
- Ejecucion via ONNX Runtime, con despliegue en CPU o GPU segun el runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector de vision.

## Casos de uso

- Automatizacion de pruebas de accesibilidad: detectar los glifos de un CAPTCHA click para verificar que el componente de la aplicacion los renderiza y posiciona correctamente, sin intervencion manual en cada ejecucion.
- Investigacion sobre robustez de CAPTCHAs: usar el modelo como atacante de referencia para medir la resistencia de un esquema de CAPTCHA click propio y comparar variantes de diseno.
- Pipeline de resolucion de CAPTCHAs click: combinado con un modelo lector (`ft-small`), permite localizar cada caracter, reconocerlo y ordenar los clics; el modelo mediano se elige cuando la precision de la caja importa mas que la latencia.
- Extraccion de caracteres dispersos en imagenes sinteticas: cualquier tarea donde los glifos esten diseminados y un detector de lineas de texto (como PP-OCRv6 estandar) falle por agrupar toda la linea en una sola caja.
- Benchmarking de detectores: servir como referencia cuantitativa (F1@0.5, F1@0.75, IoU medio) frente a detectores genericos en tareas de glifos aislados.
- Procesamiento por lotes en servidor: al ejecutarse como ONNX, puede desplegarse en un servicio que reciba imagenes y devuelva cajas, con la latencia conocida (1.315 ms por imagen) para dimensionar la infraestructura.

## Benchmarks y rendimiento

Evaluado sobre 400 imagenes sinteticas recien generadas con 1.800 caracteres (ingles y chino, disposicion dispersa):

| Metrica | Valor |
|---|---|
| Recall@0.5 | 97,9 % |
| Precision@0.5 | 93,5 % |
| F1@0.5 | 95,7 % |
| F1@0.75 | 63,1 % |
| IoU medio | 0,769 |
| Latencia media | 1.315 ms por imagen |

Comparativa con el modelo pequeno de la misma familia y con detectores genericos:

| Modelo | Tamano | F1@0.5 | F1@0.75 | Tiempo por imagen |
|---|---:|---:|---:|---:|
| `ft-small-det` | 9,5 MB | 95,8 % | 50,5 % | 270 ms |
| `ft-medium-det` (este) | 59 MB | 95,7 % | 63,1 % | 1.315 ms |
| PP-OCRv6 estandar (detectores) | no disponible | 12-32 % | no disponible | no disponible |
| ddddocr | no disponible | 57,5 % | no disponible | no disponible |

Advertencia del autor: las imagenes de prueba son sinteticas y del mismo generador que los datos de entrenamiento; en CAPTCHAs click reales cabe esperar cifras inferiores.

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero ONNX ocupa 59 MB, por lo que la huella de memoria es reducida y cabe en GPU de gama baja o incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 en adelante) deberia bastar, aunque no hay datos de rendimiento por GPU.
- Cabe en GPU de consumo: si, dado el tamano del modelo; la latencia reportada (1.315 ms) no indica la GPU empleada.
- Opciones de despliegue: ONNX Runtime (libreria declarada), servidor y CLI de KaptchaOCR (`kaptchaocr --det --det-path medium_det.onnx`).
- Latencia y throughput: 1.315 ms por imagen segun el autor; el throughput no se detalla.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | F1@0.5 | F1@0.75 | Licencia |
|---|---:|---|---:|---:|---|
| `ft-medium-det` | 59 MB | DB sobre PP-OCRv6 medium | 95,7 % | 63,1 % | Apache-2.0 |
| `ft-small-det` | 9,5 MB | DB sobre PP-OCRv6 small | 95,8 % | 50,5 % | Apache-2.0 |
| PP-OCRv6 estandar | no disponible | Detector de lineas de texto | 12-32 % | no disponible | Apache-2.0 |
| ddddocr | no disponible | OCR/CAPTCHA generico | 57,5 % | no disponible | no disponible |

La comparativa se limita a los datos publicados por el autor; no hay cifras de otros detectores especializados en glifos dispersos.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con imagenes sinteticas del mismo generador; el rendimiento en CAPTCHAs click reales sera previsiblemente inferior.
- No es un detector de objetos generico: no localiza coches, autobuses ni semaforos, pese a la etiqueta `object-detection`.
- La deteccion es solo la mitad del pipeline: en el flujo completo, aproximadamente el 88 % de los caracteres latinos y el 78 % de los chinos se leen correctamente despues de la deteccion (sin prompt; con prompt mejora).
- Cobertura limitada a caracteres ingleses y chinos del conjunto de entrenamiento; otros alfabetos no estan garantizados.
- Licencia Apache-2.0 permite uso comercial, pero el modelo deriva de PP-OCRv6 (PaddleOCR, Apache-2.0); conviene revisar las condiciones de la obra derivada.
- Riesgo de alucinacion no aplica en sentido textual, pero si de falsos positivos (cajas sobre regiones que no son caracteres, con precision@0.5 del 93,5 %) y de falsos negativos (recall@0.5 del 97,9 %).
- Sin datos publicados sobre sesgos, cuantizacion ni rendimiento fuera del dominio sintetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaltahir/kaptchaocr-medium-det
- Modelo pequeno de la familia: https://huggingface.co/zaltahir/kaptchaocr-small-det
- Dataset de entrenamiento: https://huggingface.co/datasets/zaltahir/kaptchaocr-det
- Repositorio KaptchaOCR (libreria, servidor, CLI y cliente Python): https://github.com/ozalt/kaptchaocr
- Coleccion de modelos y datasets KaptchaOCR: https://huggingface.co/collections/zaltahir/kaptchaocr
- Benchmark completo (metodo, tablas, graficas): https://github.com/ozalt/kaptchaocr/blob/main/benchmarks/README.md
- PaddleOCR (modelo base PP-OCRv6): https://github.com/PaddlePaddle/PaddleOCR
