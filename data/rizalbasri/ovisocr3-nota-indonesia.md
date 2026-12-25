# rizalbasri/OvisOCR3-nota-indonesia

## Resumen

OvisOCR3-nota-indonesia es un modelo de vision-lenguaje especializado en extraccion estructurada de recibos (notas) indonesios. Lo publica rizalbasri como un LoRA fine-tune de ATH-MaaS/OvisOCR3 fusionado en los pesos base, y convierte una fotografia de un ticket en un objeto JSON con total, subtotal, impuesto, descuento y line items.

El modelo parte de una arquitectura qwen3_5 con pipeline image-text-to-text, licencia Apache 2.0 y un unico idioma declarado (indonesio). Su interes practico es que resuelve un problema muy concreto —normalizar montos impresos con separadores de miles indonesios y decidir que campo es el total pagadero— con una tasa de JSON valido del 100 % frente al 20 % del modelo base en el conjunto de test de CORD-v2.

Es relevante ahora porque demuestra que un ajuste pequeno y bien delimitado (664 recibos depurados) puede llevar una tarea de extraccion documental de calidad insuficiente a produccion, manteniendo la licencia permisiva y el formato de pesos safetensors compatible con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tag del Hub); pipeline image-text-to-text |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 3,4 GB) |
| Modelo base | ATH-MaaS/OvisOCR3 (LoRA fusionado en los pesos base) |
| Dataset de entrenamiento | naver-clova-ix/cord-v2 (CC BY 4.0), 664 recibos depurados |
| Libreria | transformers (`AutoModelForImageTextToText`, `AutoProcessor`) |

## Arquitectura y entrenamiento

El modelo se construye sobre ATH-MaaS/OvisOCR3, con tag de arquitectura `qwen3_5` y pipeline `image-text-to-text`: un modelo que procesa imagen y texto conjuntamente y genera texto. Se aplico un LoRA que posteriormente se fusiono en los pesos base, de modo que el repositorio final se puede cargar con `AutoModelForImageTextToText.from_pretrained` sin adaptadores separados.

El entrenamiento se realizo sobre 664 recibos depurados de CORD-v2 (CC BY 4.0). La depuracion consistio en eliminar los recibos cuyas etiquetas tambien aparecian en las particiones de validacion o de test, para evitar fuga de datos. El autor no documenta numero de tokens, composicion detallada del dataset, proceso de RLHF/DPO ni innovaciones tecnicas adicionales. La inferencia se recomienda en modo determinista (`do_sample=False`) y con `enable_thinking=False` en el chat template.

## Capacidades

- Lectura OCR de fotografias de recibos en indonesio y salida en JSON.
- Extraccion de los campos `total`, `subtotal`, `tax`, `discount` y `line_items` (descripcion, cantidad y total por linea).
- Normalizacion de importes con separadores de miles indonesios (por ejemplo, `16.000` se devuelve como `16000`).
- Uso de `null` para campos no impresos en el recibo.
- Desambiguacion del total pagadero frente a subtotal, efectivo entregado y cambio, guiada por el prompt.
- Generacion JSON-only en respuesta al prompt indicado.
- Capacidad multilingue: el unico idioma declarado es indonesio.
- Tool calling, function calling, agentes y capacidades de vision general no documentadas.

## Casos de uso

- Automatizacion contable de gastos: el modelo transforma la foto de un ticket en JSON con total, subtotal, impuesto y descuento, listo para insertarse en un libro de gastos sin transcripcion manual.
- Digitalizacion de line items para analitica de consumo: al devolver `description`, `quantity` y `total` por linea, permite agregar compras por producto y periodo en una base de datos.
- Verificacion de notas de venta en aplicaciones moviles: con salida JSON determinista y documentada, el cliente puede validar el total leido contra el importe mostrado en pantalla.
- Conciliacion de propinas y redondeo: al distinguir subtotal, impuesto y total, el sistema puede recalcular diferencias antes de liquidar con el proveedor.
- Integracion en pipeline de procesamiento masivo de archivos: el caracter determinista (`do_sample=False`) y la salida JSON-only facilitan el procesamiento por lotes con validacion posterior por esquema.
- Reclamaciones y devoluciones: la identificacion de line items con descripcion y precio simplifica extraer el articulo concreto reclamado sin intervencion humana.
- Control de calidad con revision humana: el modelo no ofrece puntuacion de confianza, por lo que encaja en flujos de doble verificacion donde el operador confirma los campos extraidos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 recibos de test de CORD-v2. La condicion "phone photo" corresponde a una version sintetica de tipo fotografia de movil, no a fotografias reales.

| Condicion | Metrica | Antes | Despues |
|---|---|---:|---:|
| original | JSON valido | 20,0 % | 100,0 % |
| original | total | 14,7 % | 98,9 % |
| original | subtotal | 18,8 % | 98,4 % |
| original | tax | 22,5 % | 100,0 % |
| original | discount | 0,0 % | 100,0 % |
| original | todos los precios de line items | 0,0 % | 90,0 % |
| phone photo | JSON valido | 20,0 % | 100,0 % |
| phone photo | total | 14,7 % | 94,7 % |
| phone photo | subtotal | 17,2 % | 98,4 % |
| phone photo | tax | 15,0 % | 97,5 % |
| phone photo | discount | 0,0 % | 100,0 % |
| phone photo | todos los precios de line items | 0,0 % | 88,0 % |

## Requisitos de hardware

- Parametros totales: 852.985.920 (unos 0,85 mil millones) en safetensors, con tamano de repo de 3,4 GB.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 0,85 B de parametros, la carga en precision reducida quepa previsiblemente en GPU de consumo, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El ejemplo del autor usa CUDA si esta disponible y CPU en caso contrario.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano de parametros es esperable en tarjetas de gama media y alta, pendiente de verificacion.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`, segun el codigo de la model card; se requiere `transformers[torch,vision]==5.25.0` y `accelerate`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| rizalbasri/OvisOCR3-nota-indonesia | 852.985.920 | no disponible | Apache 2.0 | OCR de recibos indonesios a JSON |
| ATH-MaaS/OvisOCR3 (base) | no disponible | no disponible | no disponible | OCR de recibos generico; JSON valido del 20 % frente al 100 % tras el ajuste |
| Alternativas de OCR estructurado | no disponible | no disponible | no disponible | no disponible en la informacion consultada |

## Limitaciones y advertencias

- El vendedor y la fecha no se entrenaron, por lo que esos campos no son fiables.
- El modelo no proporciona puntuacion de confianza: el autor recomienda revision humana del resultado.
- Los resultados de "phone photo" son sobre fotografias sinteticas, no sobre camaras reales; el rendimiento con fotos reales no esta documentado.
- La tasa de acierto en cuanto a todos los precios de line items es del 90,0 % en original y del 88,0 % en phone photo, inferior al resto de campos.
- El unico idioma declarado es indonesio; no hay evidencia de generalizacion a otros idiomas.
- La longitud de contexto, las cuantizaciones disponibles y el comportamiento en produccion no se documentan.
- El repositorio muestra 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- Riesgo de alucinacion en importes o lineas presentes en la imagen: no hay mecanismo de calibracion documentado.
- Dependencia de una version concreta de la libreria (`transformers[torch,vision]==5.25.0`), lo que puede complicar despliegues con versiones distintas.
- El prompt debe respetarse estrictamente (JSON-only, numeros sin separadores de miles, `null` para campos ausentes) para obtener la salida esperada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rizalbasri/OvisOCR3-nota-indonesia
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Dataset: https://huggingface.co/datasets/naver-clova-ix/cord-v2
