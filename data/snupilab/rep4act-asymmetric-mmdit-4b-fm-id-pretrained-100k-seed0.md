# snupilab/Rep4Act-Asymmetric-MMDiT-4B-FM-ID-Pretrained-100k-seed0

## Resumen

Rep4Act-Asymmetric-MMDiT-4B-FM-ID-Pretrained-100k-seed0 es un modelo de robótica publicado por el laboratorio snupilab en Hugging Face, etiquetado con los descriptores `actiondit`, `rep4act` y `pretraining`. Se trata de un modelo de difusión para acciones (Action DiT) basado en una arquitectura multimodal DiT asimétrica, con un checkpoint preentrenado sobre 100.000 pasos o muestras (según la nomenclatura del identificador) y semilla 0. El sufijo "FM-ID" sugiere un preentrenamiento de tipo flow matching o forward model sobre un conjunto de datos identificado como "ID", aunque la model card no está disponible para confirmarlo.

El modelo cuenta con 5.840.181.793 parámetros en sus pesos completos (aproximadamente 5,8 mil millones, pese a la denominación "4B" del identificador) y un repositorio de 19,7 GB en formato safetensors. Su relevancia radica en que se enmarca en la línea de modelos de política robótica basados en difusión, un área donde los DiT multimodales están desplazando a los transformers autoregresivos para generar trayectorias y acciones continuas. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

La información pública disponible es muy limitada: no se especifican licencia, idiomas, longitud de contexto ni detalles del dataset de entrenamiento. Esta ficha recoge únicamente los datos verificables del Hub y marca explícitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action DiT (Diffusion Transformer) multimodal asimetrica, segun tags `actiondit` y `rep4act` |
| Parametros totales | 5.840.181.793 (~5,8B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 19,7 GB |
| Pipeline | robotics |
| Acceso | restringido (gated) |
| Semilla | seed0 |
| Preentrenamiento | 100k (segun identificador) |

## Arquitectura y entrenamiento

La arquitectura se describe en los metadatos como un Action DiT, es decir, un Diffusion Transformer orientado a la generacion de acciones, combinado con un esquema multimodal asimetrico (MMDiT). En este tipo de diseños, las modalidades de entrada (por ejemplo, observaciones visuales y estado del robot) se procesan con ramas de distinta capacidad o numero de bloques, y se fusionan en un tronco comun que predice el campo de velocidad o el ruido de la accion. El identificador incluye "FM", que en la literatura de difusion suele referirse a flow matching, y "ID", que podria aludir a un dataset concreto de identificacion o manipulacion, aunque no hay informacion publicada que lo confirme.

No se dispone de datos sobre el numero de tokens o trayectorias de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste por preferencias o refuerzo. Tampoco consta informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, destilacion, etc.). El checkpoint corresponde al paso o conjunto de 100.000 y a la semilla 0 dentro de una familia de experimentos de preentrenamiento de Rep4Act.

## Capacidades

- Generacion de acciones y trayectorias roboticas mediante difusion (Action DiT).
- Procesamiento multimodal asimetrico, presumiblemente con entradas visuales y de estado, segun la nomenclatura MMDiT.
- Preentrenamiento de tipo flow matching ("FM"), orientado a modelar distribuciones continuas de accion.
- Capacidad de servir como base para ajuste posterior (fine-tuning) en tareas de manipulacion o control.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el modelo no es de lenguaje natural).
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Politica de manipulacion robotica en simulacion: el modelo puede actuar como politica de difusion que genera secuencias de acciones continuas a partir de observaciones, integrándose en entornos como Isaac Gym, MuJoCo o robosuite tras el ajuste correspondiente.
- Preentrenamiento base para fine-tuning en brazos roboticos: al ser un checkpoint preentrenado de 100k pasos, sirve como inicializacion para tareas especificas de pick-and-place o ensamblaje, reduciendo el coste de entrenamiento desde cero.
- Investigacion en modelos de difusion para control: util para comparar variantes asimetricas de MMDiT frente a DiT simetricos en la generacion de acciones, gracias a la disponibilidad de la semilla 0 como referencia reproducible.
- Generacion de demostraciones sinteticas: el modelo puede muestrear trayectorias plausibles que se usen como datos aumentados para entrenar politicas mas ligeras o para imitation learning.
- Evaluacion de arquitecturas multimodales en robotica: permite estudiar el efecto de la asimetria entre ramas visual y de estado en el rendimiento de la politica.
- Despliegue en lazo cerrado en bancos de prueba: con la infraestructura adecuada (GPU con suficiente VRAM), puede ejecutarse como politica de control en tiempo real en entornos simulados antes de transferir a hardware fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 23,4 GB solo para pesos (5,84B x 4 bytes), mas activaciones y buffers de difusion.
- VRAM estimada en bf16/fp16: aproximadamente 11,7 GB para pesos, mas activaciones; en la practica se recomienda al menos 16-24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; para fp32 se requiere A100 40 GB o superior.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16, siempre que el presupuesto de activaciones lo permita; en GPUs de 16 GB puede requerir cuantizacion o descarga de modulos.
- Opciones de despliegue: al ser un modelo de robotica en safetensors, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza mediante PyTorch y el codigo de inferencia del proyecto Rep4Act (no publicado en el Hub).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rep4Act-Asymmetric-MMDiT-4B-FM-ID-Pretrained-100k-seed0 | ~5,8B | no disponible | Action DiT multimodal | no disponible | gated en HF |
| Diffusion Policy (Chi et al.) | ~10-100M | no aplica | Politica de difusion CNN/Transformer | codigo abierto (MIT en el repo original) | GitHub |
| pi0 (Physical Intelligence) | ~3B | no disponible | VLA (flow matching) | no disponible | no disponible |
| OpenVLA | ~7B | no disponible | VLA autoregresivo | licencia abierta (Llama-based) | HF |

La comparativa es aproximada: no hay datos publicados de rendimiento para el modelo de snupilab que permitan una comparacion cuantitativa con Diffusion Policy, pi0 u OpenVLA. La principal diferencia estructural es el uso de un MMDiT asimetrico con ~5,8B de parametros, un tamano considerablemente mayor que las Diffusion Policy clasicas y en linea con los VLA actuales.

## Limitaciones y advertencias

- La model card no esta disponible: se desconocen los datos de entrenamiento, la composicion del dataset y las metricas de evaluacion.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor; el acceso restringido implica condiciones adicionales que deben aceptarse en el Hub.
- Riesgo de alucinacion en el sentido de generar trayectorias fisicamente invalidas: como todo modelo de difusion para acciones, puede producir movimientos no realistas fuera de la distribucion de entrenamiento.
- Sesgos desconocidos: al no publicarse la composicion del dataset, no es posible evaluar sesgos de entorno, objeto o morfologia robotica.
- Longitud de contexto e historial de observaciones no disponibles: se desconoce si el modelo soporta memoria temporal o solo observaciones instantaneas.
- El identificador "4B" no coincide con los 5,84B de parametros declarados en los metadatos del Hub; conviene verificar el conteo real antes de planificar recursos.
- No hay codigo de inferencia ni configuracion publicados en el repositorio, lo que dificulta la reproducibilidad.
- El checkpoint corresponde a una unica semilla (seed0) y a 100k pasos; no hay evidencia de convergencia ni de comparacion con otras semillas.

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/Rep4Act-Asymmetric-MMDiT-4B-FM-ID-Pretrained-100k-seed0
- Repositorio del autor en Hugging Face: https://huggingface.co/snupilab
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
