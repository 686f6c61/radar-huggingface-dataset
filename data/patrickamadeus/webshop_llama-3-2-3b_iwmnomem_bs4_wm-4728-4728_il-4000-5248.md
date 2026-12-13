# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4000.5248` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus. No se trata de un modelo nuevo con arquitectura propia, sino de un checkpoint de pesos derivado del modelo instructivo de 3B parametros de Meta, entrenado en el contexto de un proyecto de investigacion sobre "experiencia imaginada" (imagined-experience), segun se deduce del identificador del repositorio y de la referencia al repositorio de GitHub del autor.

El nombre del repositorio codifica el setup experimental: `IWM` (probablemente un brazo de entrenamiento), `bs4` (batch size 4), `WM.4728.4728` e `IL.4000.5248`, ademas de la mencion a "webshop", que sugiere que el entrenamiento se realizo sobre el entorno WebShop, un benchmark de agentes para tareas de compra en linea. El checkpoint corresponde al paso 4.000 de un schedule de 5.248 pasos y solo contiene pesos, no el estado del optimizador.

Es relevante por su caracter de artefacto de investigacion reproducible: incluye un directorio `resume/` con la configuracion exacta de entrenamiento, hashes de datasets y el commit de git. No obstante, no es un modelo pensado para produccion ni para uso general, y su model card no documenta capacidades, evaluaciones ni detalles de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 (3,6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la del modelo base Llama 3.2 3B es 131.072 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 4.000 de 5.248 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `Llama-3.2-3B-Instruct`: un transformer decoder-only denso de aproximadamente 3,6 mil millones de parametros. No se introduce ninguna modificacion arquitectonica conocida; el checkpoint es un ajuste fino del modelo instructivo de Meta. La model card no detalla hiperparametros de arquitectura (numero de capas, dimension oculta, cabezas de atencion), por lo que se remiten a la ficha oficial del modelo base.

En cuanto al entrenamiento, la informacion disponible indica que se trata del paso 4.000 de un schedule de 5.248 pasos, con batch size 4 y un identificador de run `srrwsabnomem` y brazo `IWM`, en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El contexto "webshop" y el nombre del proyecto apuntan a entrenamiento de agentes en el entorno WebShop, posiblemente con tecnicas de "experiencia imaginada" (world models o imagined rollouts). No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO. El repositorio incluye `resume/` con la configuracion exacta, hashes de datasets y commit de git, lo que facilita la reproducibilidad, pero esos datos no se reproducen en la model card.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Llama 3.2 3B Instruct, aunque el fine-tune puede haber desplazado su distribucion hacia tareas de agente en WebShop.
- Codigo y matematicas: capacidades propias del modelo base de 3B, sin evaluacion especifica en la informacion disponible.
- Tool calling / function calling: no documentado en la model card; el modelo base Llama 3.2 Instruct soporta plantillas de tool calling, pero no se confirma que este fine-tune las preserve.
- Agentes y razonamiento multi-paso: el contexto de entrenamiento (WebShop) sugiere especializacion en tareas de agente con interaccion con entorno, aunque no se aportan detalles ni evaluaciones.
- Capacidades multilingues: no disponibles; no se documentan idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion en aprendizaje de agentes: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de "experiencia imaginada" en tareas de compra en WebShop, gracias al directorio `resume/` con configuracion, hashes y commit.
- Reproduccion de experimentos: al incluir la configuracion exacta y el commit de git, permite replicar el entrenamiento hasta el paso 4.000 y comparar con otros brazos del mismo proyecto.
- Analisis de checkpoints intermedios: al ser un paso intermedio (4.000 de 5.248), es util para estudiar la evolucion del aprendizaje y la estabilidad del entrenamiento.
- Fine-tuning posterior en entornos de agente: puede servir como inicializacion para tareas de navegacion web o compra simulada, aunque sin garantias de calidad fuera del dominio de entrenamiento.
- Evaluacion comparativa de metodos de entrenamiento: util para comparar el brazo `IWM` con otras variantes del proyecto `imagined-experience` en el mismo entorno.
- Docencia y experimentacion con modelos de 3B: su tamano permite ejecutarlo en hardware de consumo para estudiar comportamientos de agentes, siempre que se acepten las limitaciones de un checkpoint de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 7,2 GB solo para pesos (3,6B parametros x 2 bytes), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 4 GB; en 4 bits, en torno a 2-2,5 GB (estimaciones teoricas, no verificadas en la informacion proporcionada).
- GPU recomendadas: para fp16, una GPU con al menos 12-16 GB (RTX 4080/4090, A10, L4); para cuantizacion 4/8 bits, GPUs de consumo con 6-8 GB (RTX 3060, RTX 4060 Ti).
- Cabe en GPU de consumo: si, en cuantizaciones de 4 u 8 bits, aunque no se documentan ficheros GGUF en el repositorio.
- Opciones de despliegue: al estar en safetensors, es compatible con vLLM, TGI, Transformers y, previa conversion, llama.cpp/Ollama. No se proporcionan recetas de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (webshop_Llama-3.2-3B_IWMnomem) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigacion, paso 4.000/5.248 |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 tokens (segun ficha oficial de Meta) | llama3.2 | Hugging Face, ampliamente usado | Modelo base instructivo, con evaluaciones publicas |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |
| Gemma-2-2B-it | 2,6B | 8.192 tokens | Gemma Terms | Hugging Face | Alternativa de Google, menor contexto |

Los datos del modelo base y de los comparables provienen del conocimiento general; la informacion proporcionada no incluye comparativas oficiales para este checkpoint.

## Limitaciones y advertencias

- Modelo de investigacion sin evaluacion publicada: no hay benchmarks, por lo que se desconoce su calidad real en tareas generales o de agente.
- Riesgo de alucinacion: inherente a los modelos de 3B y potencialmente acentuado por un fine-tune especializado en un dominio concreto (WebShop).
- Sesgos: no documentados; se heredan los del modelo base Llama 3.2, sin analisis especifico.
- Limitaciones de idioma: no se documentan idiomas soportados; el entrenamiento en WebShop probablemente sea en ingles.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones de uso comercial, requisitos de atribucion y restricciones de uso aceptable; es necesario revisar los terminos antes de cualquier despliegue.
- Checkpoint intermedio: al ser el paso 4.000 de 5.248, no es el modelo final del schedule y puede presentar un rendimiento inferior al de un checkpoint completado.
- Sin estado del optimizador: solo se publican pesos; reanudar el entrenamiento exacto requiere el estado que se conserva en la maquina de entrenamiento.
- Fecha de creacion futura (2026-12-12) en los metadatos: conviene verificar la autenticidad y procedencia del repositorio antes de usarlo.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.4000.5248
- Repositorio de GitHub del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
