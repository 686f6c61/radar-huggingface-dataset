# rimine/gemma4-26b-v61-r64-stage2-kkk-lora1-detector

## Resumen

`rimine/gemma4-26b-v61-r64-stage2-kkk-lora1-detector` es un adaptador LoRA (r=64) publicado por el usuario rimine sobre el modelo base `google/gemma-4-26B-A4B-it`, orientado a deteccion de anomalias industriales como detector. No se trata de un modelo independiente: es un fine-tuning mediante PEFT que modifica las siete proyecciones densas del transformer base y se distribuye en formato safetensors de 1,2 GB.

El adaptador se entrena en dos etapas (Stage-1 `v6.1 r=64` seguida de Stage-2 `v7.2`) con una receta que combina entropia cruzada, una perdida de regresion de cajas basada en GIoU/SmoothL1 ponderada sobre digitos suaves y una distancia EMD 1D, junto con LoRA+ y regularizacion L2-SP. El autor reporta metricas internas sobre un conjunto propio (`Test62-v5`, 62 imagenes y 56 cajas ground truth) con un Composite de 0,8770 y un Mean IoU de 0,6291 en vLLM 0.26.0 en FP8 sobre una RTX 6000 Ada.

Su relevancia es acotada pero concreta: demuestra un flujo de adaptacion de un modelo multimodal grande a una tarea de vision industrial de deteccion/inspeccion, con un consumo de VRAM moderado si se sirve el modelo base cuantizado. La ficha se basa unicamente en la informacion disponible en Hugging Face y en la model card; muchos metadatos (licencia, idiomas, pipeline) no estan declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal denso con mezcla de expertos (Gemma 4 26B-A4B); r=64 en las 7 proyecciones densas |
| Parametros totales | No disponible del adaptador; el modelo base es de 26B totales con 4B activos (segun nomenclatura A4B) |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No declarados por el autor; evaluado en FP8 en vLLM 0.26.0 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA); tamano del repo 1,2 GB; 410 tensores finitos no nulos, 283,65 MiB reportados por el autor |
| Modelo base | google/gemma-4-26B-A4B-it |
| Libreria | peft |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo base de tipo transformer multimodal con arquitectura MoE (26B parametros totales, 4B activos segun la nomenclatura A4B). El autor indica que el LoRA utiliza rango r=64 en las siete proyecciones densas y que los 410 tensores del adaptador son finitos y no nulos, con un peso de 283,65 MiB.

La receta de Stage-2 (`v7.2`) parte de forma directa de Stage-1 `v6.1 r=64` y aplica una alineacion exacta con las etiquetas think en modo "Think-OFF" (el autor referencia la cadena `<|channel>thought\n<channel|>`). La funcion de perdida combina entropia cruzada (CE) con un termino de 0,35 de GIoU/SmoothL1 sobre digitos suaves y un termino de 0,15 de distancia EMD 1D para la regresion de cajas. El optimizador usa LoRA+ con tasas diferenciadas (`lr_A=1e-6`, `lr_B=3e-6`), weight decay 0,0 y regularizacion L2-SP con lambda 0,02. El muestreo de datos es estratificado sin reemplazo, con aumento de datos en cuatro rotaciones de 90 grados (30 %), recortes y zooms seguros para cajas (30 %) y variaciones fotometricas realistas. El entrenamiento se realizo en 16 pasos con tamano de batch efectivo 8, segun la model card.

## Capacidades

- Deteccion y localizacion de anomalias industriales: produce cajas delimitadoras y puntuaciones asociadas sobre imagenes, evaluadas con IoU, F1 de alarma y precision especifica.
- Razonamiento multimodal heredado del modelo base Gemma 4 26B-A4B-it (vision + texto), aunque el adaptador esta especializado en la tarea de deteccion.
- Alineacion con etiquetas think del modelo base en modo "Think-OFF", segun reporta el autor.
- Generacion de texto, codigo y matematicas: capacidades del modelo base, no verificadas de forma independiente sobre el adaptador.
- Tool calling y funcionamiento como agente: capacidad del modelo base, no documentada especificamente para el adaptador.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inspeccion visual en linea de produccion: el adaptador recibe imagenes de producto y devuelve cajas con defectos anomales; su evaluacion sobre `Test62-v5` (62 imagenes, 56 cajas) con Mean IoU 0,6291 y L50 0,8037 indica que es usable en un bucle de control de calidad con umbral de alarma ajustable.
- Triaje en cinta transportadora: uso de la salida F1 de alarma (0,9792 reportado) para derivar automaticamente las piezas a revision humana o retirar lotes con defectos; la latencia de 0,78 s/imagen en RTX 6000 Ada en FP8 es compatible con lineas de 1 a 2 imagenes por segundo.
- Monitorizacion de procesos con camaras fijas: deteccion de objetos fuera de posicion o deformaciones mediante cajas; el modelo puede servir en un servicio vLLM 0.26.0 con batching continuo.
- Auditoria batch de archivos historicos: reanotacion de un archivo de imagenes industriales para generar etiquetas iniciales de cajas, con revision posterior de los casos de baja confianza (L10 0,9346 sobre 50 de 56 cajas sugiere un recall razonable a umbral IoU 0,10).
- Integracion en pipelines de vision: el adaptador PEFT puede cargarse sobre el modelo base en un servidor de inferencia y exponerse mediante una API HTTP; util para equipos que ya tienen infraestructura vLLM y quieren anadir una tarea de deteccion sin entrenar un detector dedicado.
- Prototipado de nuevas clases de defecto: dado que el adaptador es pequeno (283,65 MiB) y el modelo base es reutilizable, se puede continuar el fine-tuning con LoRA de bajo rango para nuevas lineas de produccion, aplicando la receta documentada (LoRA+, L2-SP, GIoU/EMD).

## Benchmarks y rendimiento

Datos reportados por el autor sobre su conjunto interno `Test62-v5` (62 imagenes, 56 cajas ground truth), evaluados en vLLM 0.26.0 en FP8 con entrada de 560 pixeles:

| Metrica | Valor (v7.2) | Delta vs v7.1 | Delta vs v7.0 |
|---|---|---|---|
| Composite | 0,8770 | +0,85 pp | +3,01 pp |
| L50 | 0,8037 (43/56) | no disponible | +5,14 pp |
| L10 | 0,9346 (50/56) | +1,87 pp | +3,55 pp |
| Mean IoU | 0,6291 | +1,42 pp | +3,88 pp |
| Alarm F1 | 0,9792 | +1,08 pp | +1,08 pp |
| OK Spec | 1,000 (0 falsos positivos OK) | no disponible | no disponible |
| Spurious IoU=0 | 0 | no disponible | no disponible |
| Latencia caliente | 0,78 s/imagen (RTX 6000 Ada, 560 FP8) | no disponible | no disponible |

No se han publicado resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores son internas del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- Modelo base: 26B parametros totales, 4B activos. En BF16 requiere aproximadamente 52 GB de VRAM para pesos; en FP8, unos 26 GB; en cuantizacion de 4 bits, unos 13 GB. El adaptador LoRA anade 283,65 MiB.
- GPU recomendadas para el modelo base: A100 80 GB, H100 80 GB, RTX 6000 Ada 48 GB (configuracion usada por el autor en FP8 con 560 px), L40S 48 GB. En consumer, una RTX 4090 de 24 GB puede alojar el base en FP8 o 4 bits, con margen limitado para KV cache e imagenes.
- Adaptador unicamente: 1,2 GB de repo, cabe en cualquier GPU consumer, pero necesita el modelo base para ejecutarse.
- Opciones de despliegue: vLLM (version 0.26.0 usada por el autor, con cuantizacion FP8), asi como otros servidores compatibles con PEFT/Gemma 4 (TGI, llama.cpp/Ollama solo si el modelo base tiene soporte GGUF, no confirmado).
- Latencia y throughput: 0,78 s/imagen en caliente en una RTX 6000 Ada con FP8 y entrada 560 px, segun el autor. No hay datos de throughput por lote.

## Comparativa con modelos similares

No hay datos publicados que permitan comparar este adaptador con alternativas de la misma categoria de forma homogenea. La comparativa siguiente es informativa:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rimine/gemma4-26b-v61-r64-stage2-kkk-lora1-detector (este) | LoRA r=64 sobre base 26B-A4B | no disponible | Composite 0,8770, Mean IoU 0,6291 (conjunto privado del autor) | no disponible | Hugging Face, 22 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales, 4B activos | no disponible | no disponible | Gemma (terminos de Google; no confirmado por el autor) | Hugging Face |
| Detectores especializados de anomalias industriales (p. ej. PatchCore, EfficientAD) | 0,01-0,1B | no aplica | dependiente del dataset (MVTec AD, VisA), no comparable | varian | ampliamente disponibles |

## Limitaciones y advertencias

- Las metricas (Composite 0,8770, L50 0,8037, Mean IoU 0,6291, Alarm F1 0,9792) provienen de un conjunto interno de solo 62 imagenes y 56 cajas; no hay validacion en datasets publicos como MVTec AD o VisA, por lo que la generalizacion a otras lineas de produccion no esta demostrada.
- La licencia no esta declarada en la model card ni en la metadata de Hugging Face; el uso comercial del adaptador queda sujeto, como minimo, a los terminos del modelo base `google/gemma-4-26B-A4B-it`, que el autor no explicita.
- El adaptador depende obligatoriamente del modelo base; no es un modelo autonomo.
- No se informan idiomas soportados, contexto ni pipeline; estos metadatos faltan y deben asumirse como no verificados.
- Riesgo de alucinacion: el modelo base es un LLM multimodal; en la tarea de deteccion, el riesgo se traslada a falsos positivos y cajas espurias, mitigado parcialmente por los valores reportados de OK Spec 1,000 y Spurious IoU=0, no verificados de forma independiente.
- La receta de entrenamiento es muy especifica (etiquetas think en modo Think-OFF, mezcla GIoU/SmoothL1/EMD, LoRA+, L2-SP); un uso fuera de esa configuracion de inferencia puede degradar las metricas.
- Solo 22 descargas y 1 like en el momento de la consulta: adopcion muy baja.
- La cuantizacion FP8 en vLLM puede introducir diferencias frente a BF16; no hay estudios de robustez reportados.

## Enlaces

- Hugging Face: https://huggingface.co/rimine/gemma4-26b-v61-r64-stage2-kkk-lora1-detector
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se encontraron papers, blogs, repositorios ni demos adicionales en la informacion disponible.
