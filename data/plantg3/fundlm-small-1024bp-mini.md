# PlantG3/FunDLM-Small-1024bp-Mini

## Resumen

FunDLM-Small-1024bp-Mini es un adaptador LoRA para clasificación binaria de secuencias de ADN de 1.024 pares de bases (bp), desarrollado por PlantG3 y publicado junto con el artículo de FunDLM. El adaptador distingue ventanas de ADN de cromosomas mini (cromosomas accesorios o supernumerarios, etiqueta 1) frente a cromosomas core (etiqueta 0) en hongos del género *Pyricularia*, el patógeno causante del añublo del arroz. Se construye sobre el modelo de lenguaje de ADN fúngico FunDLM-Small-1024bp, un transformer bidireccional de tipo Caduceus con backbone de espacio de estados Mamba-2.

El modelo base emplea 24 capas con dimensión de modelo 768 y 88 millones de parámetros únicos, con compartición de parámetros entre la hebra directa y la reversa complementaria. Sobre esa base se aplica un adaptador LoRA de rango 8 (alpha 32, dropout 0,1) sobre las proyecciones `in_proj` y `out_proj` de Mamba, entrenado durante 27.000 pasos sobre 13,6 millones de ventanas de entrenamiento.

Su relevancia práctica radica en que los cromosomas mini de hongos fitopatógenos portan genes efector de virulencia, y detectarlos automáticamente a partir de ensamblajes genómicos permite priorizar regiones de interés en estudios de patogenicidad. El adaptador generaliza a aislamientos no vistos durante el ajuste fino, con un AUROC de 0,986 sobre un conjunto de test de 162.080 ventanas procedentes de cuatro aislamientos retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caduceus: transformer bidireccional con backbone Mamba-2 y compartición de parámetros reverso-complementaria (RCPS); adaptador LoRA sobre el modelo base |
| Parametros totales | 88 M en el modelo base (parámetros únicos); el adaptador LoRA añade un subconjunto no especificado en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 bp (longitud máxima de entrada; ventanas de exactamente 1.024 bp) |
| Tipos de cuantizacion | No disponible (pesos base en bfloat16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | No aplica (modelo de secuencias de ADN; alfabeto ACGT, caracteres no ACGT se mapean a `[UNK]`) |
| Licencia | MIT |
| Formato de pesos | `adapter_model.safetensors` (LoRA), `pytorch_model.bin` (base), código custom en Python (`modeling_caduceus.py`, `modeling_rcps.py`) |

## Arquitectura y entrenamiento

El modelo base FunDLM-Small-1024bp es un Caduceus: un transformer bidireccional que sustituye la atención por bloques Mamba-2 y aplica compartición de parámetros entre la hebra directa y su reverso complementario (RCPS), lo que impone simetría biológica y reduce el número de parámetros efectivos. Consta de 24 capas con `d_model` 768 y 88 millones de parámetros únicos. El adaptador LoRA (r=8, alpha=32, dropout=0,1) se inserta en las proyecciones `in_proj` y `out_proj` de los bloques Mamba; es importante no fusionar el adaptador con `merge_and_unload()`, ya que las ramas directa y reverso-complementaria llevan pesos LoRA separados y la fusión altera las predicciones.

El ajuste fino se realizó sobre 13.655.061 ventanas de entrenamiento y 718.688 de validación, extraídas de seis ensamblajes de *Pyricularia* (70-15, B71Ref2, MZ5-1-6, LpKY97, O135 y TF05), los mismos usados para entrenar MiniC. Las secuencias core y mini se trocearon con distintos tamaños de paso para equilibrar las clases, y se eliminaron ventanas con alineamiento confiable a secuencia compartida entre ambos compartimentos. Se usó AdamW con learning rate 1e-4, decaimiento coseno, 2.700 pasos de warm-up, weight decay 0,01, clipping de gradiente 1,0, precisión bfloat16 y semilla 42, con 16 ventanas por dispositivo y 32 pasos de acumulación (512 ventanas por paso de optimización) durante 27.000 pasos, una pasada completa sobre los datos.

## Capacidades

- Clasificación binaria de ventanas de ADN de 1.024 bp en cromosoma core (0) o cromosoma mini (1), con salida de probabilidad vía softmax.
- Detección de secuencia mini-cromosómica en aislamientos no vistos durante el ajuste fino (validado en Br62, G239, O137 y JP37).
- Procesamiento por lotes mediante el script `examples/05_predict.py` del repositorio FunDLM, que acepta un CSV con columna `sequence` y devuelve una columna `probability`.
- Manejo de secuencias con caracteres no ACGT, que se mapean al token `[UNK]` del tokenizer.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador de secuencias, no un modelo generativo de propósito general.
- Capacidades multilingües no aplicables; el dominio de entrada es exclusivamente nucleotídico.

## Casos de uso

- Anotación de ensamblajes fúngicos: pasar ventanas deslizantes de 1.024 bp por el clasificador para localizar regiones mini-cromosómicas y delimitar candidatos a cromosomas accesorios en genomas de *Pyricularia* recién ensamblados.
- Priorización de genes efector: las regiones identificadas como mini-cromosómicas pueden inspeccionarse después para localizar genes efector de virulencia, acelerando el cribado en estudios de patogenicidad.
- Control de calidad de ensamblajes: detectar contaminación o mezcla de compartimentos genómicos comparando la proporción de ventanas clasificadas como mini frente a lo esperado para la especie.
- Genómica comparativa de aislamientos: aplicar el clasificador a múltiples aislamientos y comparar los perfiles de probabilidad para estudiar la conservación o plasticidad de los cromosomas mini entre cepas.
- Filtrado previo a análisis filogenético: excluir ventanas mini-cromosómicas antes de construir alineamientos, evitando que secuencias repetitivas y pobre en genes distorsionen las filogenias.
- Investigación en evolución de genomas fúngicos: cuantificar la fracción de genoma mini-cromosómico por aislamiento como variable explicativa en estudios de adaptación y patogenicidad.
- Integración en pipelines bioinformáticos: el script de predicción por lotes sobre CSV permite encadenar el clasificador con herramientas de anotación existentes sin escribir código adicional.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test retenido de 162.080 ventanas no solapadas de 1.024 bp procedentes de cuatro aislamientos no usados en el ajuste fino (Br62, G239, O137 y JP37), de las cuales 4.551 (2,8%) son mini-cromosómicas.

| Metrica | Valor |
|---|---|
| AUROC | 0,986 |
| Average precision (AP) | 0,884 |
| Precision (umbral 0,5) | 0,886 |
| Recall (umbral 0,5) | 0,828 |
| F1 (umbral 0,5) | 0,856 |

No se han publicado en la información disponible resultados comparativos frente a otros clasificadores de cromosomas mini.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 88 M de parámetros en bfloat16 (aproximadamente 0,18 GB de pesos) más el adaptador LoRA; con activaciones para lotes pequeños cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y kernels de Mamba compilados; una RTX 3060, RTX 4090, A100 o H100 son suficientes. El cuello de botella es la compilación de `mamba_ssm` y `causal_conv1d`, no la memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; también puede ejecutarse en CPU convirtiendo el modelo a `float()` y omitiendo el bloque de autocast.
- Opciones de despliegue: PyTorch con `transformers==4.49.0`, `peft==0.14.0` y `datasets==3.3.2`, más `mamba_ssm` y `causal_conv1d` instalados con `--no-build-isolation`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el procesamiento por lotes de 16 ventanas por dispositivo se usó durante el entrenamiento, lo que da una referencia orientativa de la carga por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FunDLM-Small-1024bp-Mini | 88 M (base) + LoRA | 1.024 bp | Clasificación core/mini en *Pyricularia* | MIT | Hugging Face |
| FunDLM-Small-1024bp (base) | 88 M | 1.024 bp | Modelo de lenguaje de ADN fúngico | No disponible en la información | Hugging Face |
| MiniC | No disponible | No disponible | Clasificación de cromosomas mini (referencia de entrenamiento) | No disponible | No disponible |

No se dispone de datos de rendimiento de MiniC ni de otros clasificadores comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Dominio restringido: el adaptador se entrenó exclusivamente con secuencias de *Pyricularia*; su comportamiento en otros géneros fúngicos o en eucariotas no está validado.
- Longitud fija: solo acepta ventanas de exactamente 1.024 bp; secuencias más largas deben trocearse y secuencias más cortas se rellenan, lo que puede degradar la predicción.
- Desequilibrio de clases: solo el 2,8% de las ventanas del test son mini-cromosómicas, por lo que la precisión reportada debe interpretarse en ese régimen; en conjuntos con proporciones distintas el rendimiento puede variar.
- No fusionar el adaptador: llamar a `merge_and_unload()` altera las predicciones porque las ramas directa y reverso-complementaria tienen pesos LoRA separados.
- Dependencia de kernels: requiere `mamba_ssm` y `causal_conv1d` compilados; la instalación puede fallar en entornos sin CUDA o con versiones de PyTorch incompatibles.
- Riesgo de falsos positivos en regiones repetitivas: los cromosomas mini son ricos en repeticiones, y secuencias repetitivas de otras regiones podrían clasificarse erróneamente como mini.
- Caracteres no ACGT: se mapean a `[UNK]`, lo que puede introducir ruido en secuencias con ambigüedades o enmascaramientos.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía alguna sobre el rendimiento en producción; el autor no documenta calibración de probabilidades más allá del umbral 0,5.
- Sin datos de sesgo ni evaluación de robustez frente a errores de ensamblaje en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PlantG3/FunDLM-Small-1024bp-Mini
- Modelo base: https://huggingface.co/gnikesh/FunDLM-Small-1024bp
- Repositorio FunDLM: https://github.com/gnikesh/FunDLM
- Script de predicción por lotes: https://github.com/gnikesh/FunDLM/blob/main/examples/05_predict.py
- Instrucciones de instalación de PlantCAD2 (referencia de entorno): https://github.com/plantcad/plantcad/blob/main/docs/local-install.md
