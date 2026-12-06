# ununununununununununununununununununun/vit-base-breast-cancer-phi-lattice-v2

## Resumen

vit-base-breast-cancer-phi-lattice-v2 es una version cuantizada a 4 bits del modelo Falah/vit-base-breast-cancer, un Vision Transformer de 85,8 millones de parametros especializado en clasificacion de imagenes histopatologicas de cancer de mama. El modelo lo publica el usuario ununununununununununununununununununun y aplica una tecnica propia de cuantizacion denominada phi-lattice v2, que sustituye los pesos originales en FP32 por indices empaquetados de 4 bits con un codebook compartido y escalas por grupo.

La relevancia del modelo reside en su eficiencia: reduce la huella de memoria de 327,3 MiB (FP32) a 46,3 MiB, un ahorro de 7,06x, manteniendo un 100 % de coincidencia Top-1 con el modelo original en las pruebas reportadas. Ademas incluye un kernel Triton fusionado de LUT-GEMM para las 72 capas lineales del transformer, lo que permite inferencia en GPU con bajo consumo de VRAM.

El repositorio incluye el archivo empaquetado de 4 bits, un loader independiente con tres modos de carga (low_vram_4bit, triton_4bit y unrolled_fp32), el kernel Triton y un fallback en safetensors en FP32 para uso con AutoModel estandar. La licencia es Apache 2.0 y el modelo base es un fine-tune de un ViT-base para clasificacion binaria o multiclase de tejido mamario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-base), 12 capas, 72 capas lineales |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | 4 bits (phi-lattice v2), 3 bits (phi-lattice v2), FP32 (fallback unrolled) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fallback FP32), .pt empaquetado 4 bits (vit_phi_v2_packed_4bit.pt) |
| Tamano del repositorio | 0,4 GB |
| Tamano del checkpoint 4 bits | 44,8 MiB (46,9 MB) |
| Huella en RAM/VRAM (4 bits) | 46,33 MiB |
| Huella en RAM/VRAM (FP32) | 327,30 MiB |
| Modelo base | Falah/vit-base-breast-cancer |
| Pipeline | image-classification |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo ViT-base con 85,8 millones de parametros, derivado mediante fine-tune del checkpoint Falah/vit-base-breast-cancer. La arquitectura sigue el esquema estandar de ViT: parcheo de la imagen, proyeccion lineal, bloques de atencion multi-cabeza y capas feed-forward, con 72 capas lineales en total. El modelo base fue entrenado para clasificacion de imagenes histopatologicas de cancer de mama; no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal es la cuantizacion phi-lattice v2, una variante de cuantizacion por codebook con escalas por grupo que empaqueta los pesos en indices de 4 bits. Los pesos se almacenan en un archivo .pt que contiene un codebook compartido, tensores protegidos (no cuantizados) y capas con indices empaquetados, escalas y sesgos. El repositorio incluye un kernel Triton fusionado de LUT-GEMM que acelera las 72 capas lineales cuyos canales de entrada cumplen K % 64 == 0. La decodificacion de los indices se realiza mediante operaciones de mascara de bits (nibble bajo y alto) y multiplicacion por escalas, con reconstruccion exacta del tensor original.

## Capacidades

- Clasificacion de imagenes histopatologicas de cancer de mama: el modelo esta especializado en la tarea de image-classification sobre tejido mamario.
- Inferencia en 4 bits con bajo consumo de memoria: 46,33 MiB de RAM/VRAM frente a 327,30 MiB en FP32.
- Tres modos de carga: low_vram_4bit (CPU/GPU con bajo consumo), triton_4bit (kernel GPU fusionado) y unrolled_fp32 (fallback estandar con AutoModel).
- Compatibilidad con transformers: el fallback en safetensors permite cargar el modelo con AutoModelForImageClassification y AutoImageProcessor.
- Kernel Triton LUT-GEMM: aceleracion de las capas lineales en GPU.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo de vision puro.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Analisis de biopsias digitalizadas: el modelo clasifica imagenes histopatologicas de tejido mamario en entornos de patologia digital, donde el bajo consumo de memoria permite desplegarlo en estaciones de trabajo con GPU modesta.
- Despliegue en entornos con VRAM limitada: con 46,33 MiB de huella, el checkpoint 4 bits cabe en GPUs de gama baja o incluso en CPU, lo que facilita su uso en laboratorios sin infraestructura de alto rendimiento.
- Precribado en pipelines de investigacion: integrado en flujos de analisis por lotes de laminas histologicas, el modelo puede actuar como primer filtro para priorizar casos que requieran revision por un patologo.
- Prototipado rapido en investigacion oncologica: el loader independiente y el fallback en safetensors permiten a investigadores cargar el modelo en pocas lineas y evaluar su comportamiento sobre sus propios datasets.
- Educacion y docencia en IA medica: el repositorio incluye un descompresor minimo de 15 lineas que ilustra el funcionamiento de la cuantizacion por codebook, util para cursos sobre eficiencia de modelos.
- Evaluacion comparativa de tecnicas de cuantizacion: el modelo sirve como referencia para comparar phi-lattice v2 frente a cuantizacion uniforme y phi-lattice v1 en terminos de SQNR y MSE de logits.
- Integracion en sistemas de apoyo a la decision: con la licencia Apache 2.0, puede incorporarse en herramientas de software medico como componente de clasificacion, siempre con validacion clinica independiente.

## Benchmarks y rendimiento

Los datos de la model card comparan el modelo base FP32 con tres variantes de cuantizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) al tratarse de un modelo de vision.

| Metodo | Huella | SQNR pesos 4 bits | MSE logits 4 bits | SQNR pesos 3 bits | MSE logits 3 bits | Coincidencia Top-1 vs FP32 |
|---|---:|---:|---:|---:|---:|---:|
| Baseline FP32 | 327,3 MiB | Referencia | 0,00000 | Referencia | 0,00000 | 100,0 % |
| Uniforme estandar | 46,3 MiB | 18,87 dB | 0,00033 | 11,80 dB | 0,00603 | 100,0 % |
| phi-lattice v1 | 46,3 MiB | 18,60 dB | 0,00047 | 12,52 dB | 0,00143 | 100,0 % |
| phi-lattice v2 (este repo) | 46,3 MiB | 19,51 dB | 0,00028 | 12,77 dB | 0,00134 | 100,0 % |

El modelo phi-lattice v2 obtiene un SQNR de pesos de 19,51 dB en 4 bits y 12,77 dB en 3 bits, con un MSE de logits de 0,00028 en 4 bits y 0,00134 en 3 bits. En 3 bits, el error de logits es 4,5 veces menor que con cuantizacion uniforme.

## Requisitos de hardware

- VRAM estimada para inferencia: 46,33 MiB en modo 4 bits (low_vram_4bit o triton_4bit); 327,30 MiB en modo FP32.
- GPU recomendadas: cualquier GPU compatible con Triton para el modo triton_4bit; el modo low_vram_4bit funciona en CPU y en GPU de gama baja.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna, dado el reducido tamano del checkpoint de 4 bits.
- Opciones de despliegue: phi_loader.py con modos low_vram_4bit, triton_4bit y unrolled_fp32; AutoModelForImageClassification con el fallback safetensors; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| vit-base-breast-cancer-phi-lattice-v2 | 85,8 M | no aplica | 46,3 MiB (4 bits) | Apache 2.0 | Hugging Face |
| Falah/vit-base-breast-cancer (base FP32) | 85,8 M | no aplica | 327,3 MiB | no disponible | Hugging Face |
| Cuantizacion uniforme 4 bits del mismo ViT | 85,8 M | no aplica | 46,3 MiB | no disponible | no disponible como repo independiente |
| phi-lattice v1 del mismo ViT | 85,8 M | no aplica | 46,3 MiB | no disponible | no disponible como repo independiente |

No se dispone de informacion sobre otros modelos comparables de clasificacion de cancer de mama con los que contrastar rendimiento, contexto o licencia.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificacion de imagenes histopatologicas de cancer de mama; no es un modelo de proposito general ni genera texto.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre su composicion demografica o clinica.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, con implicaciones clinicas graves.
- No debe usarse como herramienta diagnostica autonoma sin validacion clinica independiente y supervision medica.
- La cuantizacion a 4 bits introduce un error de reconstruccion (SQNR 19,51 dB, MSE de logits 0,00028) que, aunque no altera la coincidencia Top-1 en las pruebas reportadas, puede afectar a casos limite no evaluados.
- El modo triton_4bit requiere GPU compatible con Triton; el modo low_vram_4bit puede ser mas lento en CPU.
- La licencia Apache 2.0 permite uso comercial, pero el uso medico puede estar sujeto a regulaciones adicionales (por ejemplo, marcado CE o aprobacion de la FDA) no cubiertas por la licencia.
- No se dispone de informacion sobre idiomas ni sobre el preprocesamiento exacto de las imagenes mas alla del preprocessor_config.json incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ununununununununununununununununununun/vit-base-breast-cancer-phi-lattice-v2
- Modelo base: https://huggingface.co/Falah/vit-base-breast-cancer
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
