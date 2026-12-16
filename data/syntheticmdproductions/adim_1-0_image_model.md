# SyntheticMDProductions/ADiM_1.0_Image_Model

## Resumen

ADiM 1.0 es un modelo experimental de generacion de imagenes texto-a-imagen desarrollado por SyntheticMDProductions. Genera imagenes de 128 x 128 pixeles a partir de un prompt en ingles y una semilla, mediante flow matching en espacio de pixeles con un backbone convolucional tipo U-Net. Con 3.296.867 parametros y 99.000 pasos de entrenamiento acumulados, el modelo captura de forma consistente la paleta de color y la disposicion general de una escena, aunque los objetos individuales pueden quedar ambiguos.

El modelo es relevante como caso de estudio de entrenamiento de difusion/flow matching a escala muy reducida: demuestra que con menos de 3,3 millones de parametros se puede obtener condicionamiento semantico basico por palabras, a costa de una resolucion muy baja (128 x 128) y de una codificacion de texto muy simple (suma de embeddings de palabra, sin encoder contextual). Su distribucion es un checkpoint PyTorch (`.pt`) acompanado de scripts de inferencia (`engine.py`, `desktop.py`), sin licencia declarada y con soporte exclusivo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching en espacio de pixeles con backbone convolucional tipo U-Net |
| Parametros totales | 3.296.867 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por suma de embeddings de palabra, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (checkpoint en precision nativa `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

ADiM 1.0 emplea flow matching en espacio de pixeles: durante el entrenamiento aprende el campo de velocidad que transporta ruido hacia una imagen. El backbone es una U-Net convolucional, y el muestreo se realiza con 40 pasos de Euler usando los pesos en bruto del checkpoint, sin destilacion ni pasos reducidos documentados. La resolucion de salida es de 128 x 128 pixeles.

El condicionamiento textual se construye sumando embeddings de palabra aprendidos, sin encoder contextual tipo transformer. Esto implica que reordenar las mismas palabras deja el vector de condicionamiento invariante: el modelo no modela orden ni relaciones espaciales explicitas. El entrenamiento acumula 99.000 pasos; la model card menciona que parte de las imagenes usadas en el fine-tuning estaban con padding, lo que explica los bordes negros presentes en algunas muestras. No se documentan datos sobre numero de tokens, composicion del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen a 128 x 128 pixeles a partir de prompts en ingles y una semilla fija.
- Reproducibilidad por semilla: la misma semilla con distintos prompts mantiene la disposicion general de la escena y permite comparar cambios de objeto o color.
- Captura de paleta de color y layout de escena en descripciones simples.
- Condicionamiento por palabras clave: cambiar un termino (por ejemplo, "bus" por "bicycle") modifica la generacion manteniendo el resto del contexto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision de entrada, audio ni capacidades multimodales mas alla de texto a imagen.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Experimentacion educativa con flow matching: el modelo permite estudiar el ciclo completo de entrenamiento e inferencia de un modelo generativo en espacio de pixeles con menos de 3,3 millones de parametros, ejecutable en CPU o CUDA sin requisitos de memoria significativos.
- Generacion de miniaturas y placeholders: para prototipado de interfaces o datasets sinteticos de baja resolucion donde 128 x 128 es suficiente y se prioriza coste computacional casi nulo.
- Estudio de condicionamiento textual debil: util para investigar el efecto de la suma de embeddings de palabra frente a encoders contextuales, comparando como cambia la salida al reordenar o sustituir terminos.
- Pruebas de reproducibilidad y evaluacion cualitativa con semillas fijas: la API `generate(Path("ADiM 1.0.pt"), prompt, seed=N)` permite generar pares controlados prompt-semilla para analisis comparativo.
- Generacion de fondos y texturas de escena: la consistencia de paleta y layout lo hace adecuado para variaciones de color y ambiente en escenas simples, no para objetos detallados.
- Integracion en pipelines de investigacion sobre destilacion o reduccion de pasos: al usar 40 pasos de Euler con pesos en bruto, sirve como linea base para experimentos de muestreo acelerado.
- Aplicaciones de baja latencia en entornos sin GPU: el checkpoint corre en CPU mediante PyTorch, adecuado para demos locales o entornos con recursos muy limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta evaluaciones cualitativas con semillas 1, 2 y 3 sobre prompts de vehiculos en una calle, senalando que la disposicion de la calle persiste entre prompts y que las ruedas y cuadros de bicicleta son dificiles de distinguir.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint tiene 3.296.867 parametros, por lo que en fp32 ocupa aproximadamente 13 MB, mas el coste de activaciones a 128 x 128.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA disponible; tambien funciona en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer, incluidas integradas con soporte CUDA, y en CPU.
- Opciones de despliegue: script propio `engine.py` (funcion `generate`) y aplicacion de escritorio `desktop.py` con Tkinter; requiere Python 3.10 y los paquetes `torch`, `numpy` y `pillow`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponible. El muestreo usa 40 pasos de Euler, lo que sugiere inferencia muy rapida en GPU y viable en CPU, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa de categoria, ADiM 1.0 se situa en la liga de modelos texto-a-imagen experimentales de resolucion muy baja (128 x 128) y parametros en el orden de millones, muy por debajo de los modelos de difusion de produccion (que operan a 512-1024 px con cientos de millones o miles de millones de parametros). No se indica comparativa con alternativas concretas.

| Modelo | Parametros | Resolucion | Contexto textual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADiM 1.0 | 3.296.867 | 128 x 128 | Suma de embeddings de palabra | no disponible | Checkpoint `.pt` en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resolucion de salida muy baja (128 x 128), insuficiente para la mayoria de aplicaciones de produccion.
- Condicionamiento textual por suma de embeddings de palabra: el modelo no captura orden de palabras ni relaciones espaciales; reordenar el mismo prompt no cambia la salida.
- Dificultad para controlar formas precisas de objetos, anatomia fina y relaciones espaciales, segun la propia model card.
- Ambiguedad de objetos individuales: la escena y la paleta son consistentes, pero los objetos concretos pueden no distinguirse.
- Artefactos de borde negro en algunas muestras, atribuidos al padding de las imagenes de fine-tuning.
- Sesgos conocidos: no documentados; al ser un modelo experimental con dataset no descrito, no se puede evaluar su cobertura ni sus sesgos.
- Riesgo de alucinacion visual: no aplica en el sentido textual, pero la generacion puede producir objetos inexistentes o mal formados por la debilidad del condicionamiento.
- Idioma: solo ingles; prompts en otros idiomas no estan soportados.
- Licencia no disponible: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue.
- Caveat de produccion: el codigo de escritorio incluye un archivo batch de Windows con la ruta de Python local del autor; hay que usar la instalacion propia de Python.
- Modelo experimental con 0 descargas en el momento de la consulta y 6 likes; madurez y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SyntheticMDProductions/ADiM_1.0_Image_Model
- Imagen de portada citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/6a7b38663b0d863e582892fa/KFMbNEM6qMptIXRJ-dD8R.jpeg
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
