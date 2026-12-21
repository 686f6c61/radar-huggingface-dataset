# strangelab/BiRefNet-matting-FP16-ComfyUI

## Resumen

BiRefNet-matting-FP16-ComfyUI es un paquete de pesos en formato FP16 de un solo archivo, empaquetado por el usuario strangelab, que adapta el modelo de segmentación y matting BiRefNet-matting de ZhengPeng7 para su uso directo en ComfyUI como nodo de eliminación de fondos. El objetivo es facilitar la generación de máscaras alfa de alta calidad (matting de bordes suaves) en flujos de trabajo de ComfyUI sin necesidad de instalar el modelo original completo ni configurar dependencias adicionales.

El modelo resuelve el problema de separar el sujeto del fondo en imágenes fotorrealistas, incluyendo detalles finos como pelo, pelaje y bordes semitransparentes, algo que los modelos de segmentación binaria no capturan bien. Es relevante porque reduce el peso del checkpoint a unos 444 MB (frente a los 884 MB del modelo original en FP32) manteniendo una precisión de matting prácticamente idéntica, lo que facilita su despliegue en equipos con recursos limitados.

La ficha se basa en la información publicada en Hugging Face y en los resultados declarados por el autor en el model-index, que comparan distintas variantes sobre el conjunto AIM-500 de nobg.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (red de segmentación de doble referencia con atención bilateral), según el modelo base ZhengPeng7/BiRefNet-matting |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (checkpoint único de 444.473.596 bytes); el modelo base original en FP32 ocupa 884.878.856 bytes |
| Idiomas soportados | no disponible (modelo de imagen, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo deriva de ZhengPeng7/BiRefNet-matting y conserva la arquitectura BiRefNet, una red de segmentación diseñada para tareas de alta resolución y matting de bordes suaves mediante mecanismos de atención bilateral y referencias duales entre ramas de segmentación y detalle. El paquete publicado por strangelab no reentrena el modelo: es una conversión a FP16 y un empaquetado en un único archivo safetensors orientado al ecosistema ComfyUI (librería declarada: diffusion-single-file).

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si el modelo base empleó RLHF o DPO, ya que la model card publicada no detalla el proceso de entrenamiento. La única información de evaluación disponible son las métricas declaradas por el autor sobre el conjunto AIM-500 de nobg, comparando el paquete compacto de matting con el blueprint de ComfyUI, el modelo original en FP32, y las variantes V2 Lite DIS5K, V2 DIS5K y V2 HRSOD, ejecutadas en ComfyUI 0.49.0 a 1024 píxeles, FP32, CPU Apple M4 con seis hilos.

## Capacidades

- Generación de máscaras alfa (alpha matting) para eliminación de fondos en imágenes fotorrealistas.
- Segmentación de sujetos con bordes suaves, adecuada para pelo, pelaje, ropa y objetos semitransparentes.
- Integración directa como nodo en ComfyUI mediante archivo safetensors de un solo componente.
- Procesamiento de imágenes a resolución 1024 píxeles en las pruebas declaradas.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión para mask-generation.
- No se declaran modos especiales como thinking, visión adicional o audio.

## Casos de uso

- Eliminación de fondos en producción fotográfica: el modelo genera máscaras alfa con error MAE global de 0,005078 en el paquete compacto sobre las 16 fotos del conjunto de evaluación, lo que permite sustituir fondos de retratos y productos con calidad de matting.
- Flujos de trabajo en ComfyUI para diseño gráfico: al ser un archivo safetensors único de 444 MB, se carga como nodo de mask-generation sin dependencias externas, integrándose en pipelines de composición de imágenes.
- Recorte de animales y mascotas: el paquete está orientado explícitamente a cutouts de animales y objetos; en el subconjunto de animales (4 fotos) obtiene un MAE de alfa suave de 0,08934, el mejor de los subconjuntos evaluados.
- Procesamiento por lotes en equipos con recursos limitados: la versión FP16 reduce el peso a la mitad respecto al modelo original (444 MB frente a 884 MB) con un MAE de 0,110422 frente a 0,110428 del original sobre las 39 fotos de selección, lo que permite desplegarlo en estaciones de trabajo sin GPU dedicada.
- Automatización de catálogos de e-commerce: generación masiva de recortes con fondo transparente para fichas de producto, usando el nodo de ComfyUI dentro de un pipeline de procesamiento de imágenes.
- Integración en aplicaciones de edición de vídeo o fotografía: el modelo puede alimentar etapas de composición donde se requiere una máscara alfa precisa antes de aplicar efectos o reemplazos de fondo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre AIM-500 (nobg), ComfyUI 0.49.0 a 1024, FP32, CPU Apple M4 con seis hilos. Los valores de MAE son menores cuanto mejor es el resultado; los tiempos son la mediana en caliente.

Conjunto de 39 fotos de selección:

| Variante | Tamano (bytes) | Soft alpha MAE | Whole alpha MAE | Mediana (s) |
|---|---|---|---|---|
| Compact matting (este paquete) | 444.473.596 | 0,110422 | 0,009509 | 7,373 |
| Original matting (FP32) | 884.878.856 | 0,110428 | 0,009511 | 7,589 |
| ComfyUI blueprint | 444.473.596 | 0,128624 | 0,014310 | 7,603 |
| V2 Lite DIS5K | 70.840.762 | 0,280189 | 0,039442 | 3,019 |
| V2 DIS5K | 624.812.706 | 0,287903 | 0,041369 | 8,210 |
| V2 HRSOD | 624.812.706 | 0,310858 | 0,042626 | 8,559 |

Conjunto de 16 fotos adicionales sin grupo transparente dedicado:

| Variante | Tamano (bytes) | Soft alpha MAE | Whole alpha MAE | Mediana (s) |
|---|---|---|---|---|
| Compact matting | 444.473.596 | 0,125290 | 0,005078 | 7,776 |
| ComfyUI blueprint | 444.473.596 | 0,136237 | 0,005801 | 7,566 |

Desglose por subconjunto (4 fotos cada uno) en las 16 fotos adicionales:

| Subconjunto | Compact matting (soft MAE) | ComfyUI blueprint (soft MAE) |
|---|---|---|
| Retrato | 0,127798 | 0,115863 |
| Animal | 0,089340 | 0,099962 |
| Opaco | 0,165973 | 0,177464 |
| Otros-STM | 0,118048 | 0,151661 |

Otros datos declarados: en las 16 fotos adicionales, el paquete compacto obtiene menor error suave que el blueprint en 11 de ellas; en las 39 fotos de selección, en 26. Con el plugin ComfyUI-RMBG a 1024, FP16 y Metal en Apple M4, las máscaras alfa de 8 bits son idénticas al matting original en 39 de 39 fotos. Con el nodo nativo, las máscaras idénticas al original son 0 de 39.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 444 MB en FP16, por lo que la memoria necesaria para los pesos es inferior a 1 GB, a la que hay que sumar la memoria de activaciones a 1024 píxeles.
- GPU recomendadas: no se especifican; las pruebas declaradas se ejecutaron en CPU Apple M4 con seis hilos, lo que indica que el modelo es viable sin GPU dedicada.
- Cabe en GPU de consumo: sí, por el tamaño reducido del checkpoint; no se detallan modelos concretos.
- Opciones de despliegue: ComfyUI (nodo nativo y plugin ComfyUI-RMBG), mediante archivo safetensors de un solo componente; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: mediana en caliente de 7,373 s (compacto) y 7,589 s (original) sobre 39 fotos en CPU Apple M4; 7,776 s (compacto) y 7,566 s (blueprint) sobre 16 fotos. No se declara throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tamano | Soft alpha MAE (39 fotos) | Whole alpha MAE (39 fotos) | Mediana (s) | Licencia |
|---|---|---|---|---|---|
| BiRefNet-matting-FP16-ComfyUI (compacto) | 444 MB | 0,110422 | 0,009509 | 7,373 | MIT |
| BiRefNet-matting original (FP32) | 884 MB | 0,110428 | 0,009511 | 7,589 | MIT |
| ComfyUI blueprint | 444 MB | 0,128624 | 0,014310 | 7,603 | no disponible |
| BiRefNet V2 Lite DIS5K | 70,8 MB | 0,280189 | 0,039442 | 3,019 | no disponible |
| BiRefNet V2 DIS5K | 624,8 MB | 0,287903 | 0,041369 | 8,210 | no disponible |
| BiRefNet V2 HRSOD | 624,8 MB | 0,310858 | 0,042626 | 8,559 | no disponible |

El paquete compacto iguala en precisión al modelo original FP32 con la mitad de tamaño y un tiempo ligeramente inferior, y supera claramente al blueprint de ComfyUI y a las variantes V2 en las métricas declaradas, a costa de un tiempo de inferencia mayor que V2 Lite DIS5K.

## Limitaciones y advertencias

- Sesgos conocidos: no se declaran sesgos específicos en la información disponible; al ser un modelo de segmentación, puede fallar en escenas con fondos complejos o sujetos poco contrastados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de máscaras incorrectas en imágenes ambiguas; el error suave es mayor en el subconjunto de objetos opacos (0,165973).
- Limitaciones de contexto o idioma: no aplica idioma; la evaluación declarada se realizó a 1024 píxeles y no se documenta el comportamiento a otras resoluciones.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantías; conviene revisar la licencia del modelo base ZhengPeng7/BiRefNet-matting.
- Caveats para producción: las métricas del model-index están marcadas como no verificadas (verified: false) y proceden del propio autor; las pruebas se hicieron en CPU Apple M4, por lo que el rendimiento en GPU no está documentado. Con el nodo nativo de ComfyUI las máscaras de 8 bits no coinciden exactamente con el matting original (0 de 39), mientras que con el plugin ComfyUI-RMBG sí (39 de 39), lo que puede afectar a la reproducibilidad entre flujos.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/BiRefNet-matting-FP16-ComfyUI
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet-matting
- Conjunto de evaluación AIM-500 (nobg): https://huggingface.co/datasets/nobg/AIM-500
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
