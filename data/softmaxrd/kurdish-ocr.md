# SoftMaxRD/Kurdish-OCR

## Resumen

SoftMax Kurdish OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en kurdo sorani (ckb), desarrollado por SoftMax Research & Development mediante fine-tuning de Surya OCR 2.5 de Datalab. Se trata de un modelo vision-language de tipo image-text-to-text que funciona como lector de lineas: recibe una linea de texto recortada y devuelve su transcripcion, con la instruccion "OCR this block image to HTML.".

El modelo resuelve un problema concreto: el OCR generico de Surya cometia numerosos errores en kurdo sorani, especialmente en letras propias del alfabeto como ە (en lugar de ه) y en las marcas diacriticas de ڵ, ڕ, ێ y ۆ, ademas de partir palabras en la letra ە. Segun la model card, sobre 867 lineas reales de libros kurdos el modelo base alcanzaba un 79,28 % de precision por caracter y un 49,30 % por palabra, mientras que este fine-tuning sube a un 95,76 % por caracter y un 90,31 % por palabra, con 596 lineas perfectas frente a 171.

Con 689.356.864 parametros y un repositorio de 2,8 GB, el modelo esta pensado para casos donde prima la precision sobre la velocidad; el propio autor recomienda su variante SoftMax Kurdish OCR Tiny cuando el rendimiento o el despliegue en movil son prioritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (image-text-to-text), fine-tuning de Surya OCR 2.5; tag de arquitectura en el Hub: qwen3_5 |
| Parametros totales | 689.356.864 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | ckb (kurdo sorani), ar (arabe), en (ingles) |
| Licencia | datalab-openrail-m (campo license: other en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Surya OCR 2.5, un modelo vision-language de Datalab que lee lineas de texto a partir de una imagen recortada. SoftMax ha realizado un fine-tuning especifico para kurdo sorani sobre ese checkpoint, manteniendo el pipeline image-text-to-text y el formato de prompt de Surya. Los metadatos del Hub etiquetan la arquitectura como qwen3_5, aunque la model card no detalla la configuracion interna del transformer ni el numero de capas o dimensiones de atencion.

El entrenamiento se realizo con "muchas fuentes, tamanos, texto en negrita y calidades de escaneo" kurdas, usando texto disponible publicamente e imagenes de lineas generadas. La model card no especifica el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el ajuste del vocabulario y de la salida hacia las letras propias del sorani: se conserva ە en lugar de ه, se mantienen las marcas de ڵ, ڕ, ێ y ۆ y se evita la separacion de palabras en la letra ە. El modelo no incluye detector de lineas: el autor recomienda usar el detector de lineas de SoftMax Kurdish OCR Tiny para recortar las lineas antes de pasarlas al modelo.

## Capacidades

- Reconocimiento de texto impreso en kurdo sorani a partir de imagenes de lineas recortadas.
- Transcripcion de documentos con tipografias modernas, textos en negrita y escaneos de calidad variable, incluidos escaneos antiguos de maquina de escribir.
- Manejo correcto de las letras y diacriticos propios del sorani (ە, ڵ, ڕ, ێ, ۆ) y de la numeracion arabe-indu (١, ۲, etc.).
- Soporte declarado de arabe e ingles junto al kurdo, aunque el ajuste esta orientado al sorani.
- Flujo conversacional image-text-to-text con el prompt "OCR this block image to HTML.".
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento (thinking).

## Casos de uso

- Digitalizacion de libros kurdos: el modelo lee linea a linea paginas escaneadas de libros en sorani con precision por caracter del 95,76 % en lineas reales y hasta el 99,5 % en paginas limpias, lo que permite construir corpus de texto para bibliotecas digitales.
- Archivado de prensa historica: escaneos de calidad media como el ejemplo de 1992 (98,5 % de precision por caracter) se transcriben con suficiente fidelidad para indexar y buscar en hemerotecas.
- Extraccion de texto de material escolar: paginas impresas modernas a 300 dpi alcanzan un 99,9 % de precision por caracter y un 98,0 % por palabra, adecuado para digitalizar libros de texto y materiales didacticos.
- Pipeline OCR completo con deteccion de lineas: combinando el detector de lineas de SoftMax Kurdish OCR Tiny con este modelo se obtiene un sistema de OCR de extremo a extremo para documentos administrativos y formularios en sorani.
- Preservacion linguistica y creacion de datasets: la mejora de 5 veces menos errores por caracter frente a Surya OCR 2.5 facilita generar corpus anotados de kurdo sorani para entrenar otros modelos de lenguaje.
- Digitalizacion de actas y documentos parlamentarios: el ejemplo de calidad media muestra transcripcion de intervenciones parlamentarias, util para archivos legislativos en kurdo.
- Procesamiento de documentos bilingues kurdo-arabe: el soporte declarado de arabe permite abordar documentos que mezclan ambos idiomas, aunque la calidad en arabe no esta cuantificada en la model card.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 867 lineas reales de libros kurdos, comparando el modelo base y el fine-tuning con el mismo prompt y ajustes:

| Modelo | Precision por caracter | Precision por palabra | Lineas perfectas |
|---|---|---|---|
| Surya OCR 2.5 (antes) | 79,28 % | 49,30 % | 171 de 867 |
| SoftMax Kurdish OCR (despues) | 95,76 % | 90,31 % | 596 de 867 |

Resultados por calidad de imagen (tres imagenes reales de documento):

| Calidad | Imagen | Precision por caracter | Precision por palabra |
|---|---|---|---|
| Alta | pagina moderna de libro escolar, 300 dpi | 99,9 % | 98,0 % |
| Media | escaneo antiguo estilo maquina de escribir de 1992 | 98,5 % | 93,9 % |
| Baja | imagen pequena de 90 dpi con compresion JPEG fuerte | 100,0 % | 100,0 % |
| Media | | 99,5 % | 97,3 % |

Nota del autor: las puntuaciones ignoran las diferencias entre ڕ/ر y ڵ/ل, porque la impresion antigua no marca esos diacriticos de forma consistente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 689 millones de parametros en safetensors (2,8 GB de repositorio), la inferencia en precision completa requiere del orden de 1,5-3 GB de VRAM, y menos con cuantizacion, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo cabe en GPUs consumer de gama media, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, aunque no se confirma en la model card.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI); el uso previsto es via transformers, con la advertencia de usar transformers 5.17 porque en 5.18 o posterior el tokenizer puede gestionar mal el token de fin.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sorani | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoftMax Kurdish OCR | 689.356.864 | no disponible | 95,76 % caracter / 90,31 % palabra en 867 lineas | datalab-openrail-m | Hugging Face (SoftMaxRD/Kurdish-OCR) |
| Surya OCR 2.5 (base) | no disponible | no disponible | 79,28 % caracter / 49,30 % palabra en las mismas 867 lineas | datalab-openrail-m | Hugging Face / GitHub de Datalab |
| SoftMax Kurdish OCR Tiny | no disponible | no disponible | no disponible (el autor lo recomienda por velocidad, no por precision) | no disponible | Hugging Face, referenciado por el autor |

No se dispone de datos de otros modelos OCR comparables en kurdo sorani en la informacion proporcionada.

## Limitaciones y advertencias

- Es un lector de lineas: requiere recortar previamente cada linea; no detecta lineas por si mismo (se sugiere el detector de SoftMax Kurdish OCR Tiny).
- Lineas muy danadas o muy tenues pueden leerse mal.
- Advertencia tecnica del autor: detener la generacion en el token de fin; con transformers 5.18 o posterior el tokenizer puede gestionarlo mal, por lo que recomienda transformers 5.17.
- Las metricas ignoran las diferencias entre ڕ/ر y ڵ/ل, por lo que la precision real en textos que si marcan esos diacriticos puede ser inferior a la reportada.
- La calidad en arabe e ingles esta declarada pero no cuantificada; el ajuste esta orientado al sorani.
- Licencia Datalab OpenRAIL-M con restricciones de uso basadas en el uso; es necesario revisar el archivo LICENSE antes de un uso comercial.
- El modelo no esta respaldado por Datalab; es un fine-tuning de terceros.
- Riesgo de alucinacion en lineas con ruido o tipografias no vistas: al ser un modelo generativo, puede producir caracteres plausibles pero incorrectos.
- No se documentan sesgos conocidos ni el numero de tokens de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/SoftMaxRD/Kurdish-OCR
- Repositorio de Surya OCR (Datalab): https://github.com/datalab-to/surya
- Modelo base: datalab-to/surya-ocr-2.5 (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Licencia: archivo LICENSE del repositorio (Datalab OpenRAIL-M)
