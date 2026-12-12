# reiglabs/shellm-0.6B

## Resumen

SheLLM 0.6B es un adaptador LoRA experimental desarrollado por reiglabs (un equipo de dos personas) que convierte peticiones breves en ingles en comandos de shell de Linux. Se construye sobre Qwen/Qwen3-0.6B-Base mediante ajuste supervisado, con los pesos del modelo base congelados y adaptadores de rango 8. El objetivo del proyecto es explorar entrenamiento, tokenizacion, transformers, evaluacion funcional e ingenieria de inferencia en hardware de consumo.

El modelo resuelve una tarea concreta y acotada: traduccion de intencion en lenguaje natural a comandos de Linux para operaciones de sistema de ficheros y texto. No es un modelo conversacional de proposito general ni un asistente de administracion de sistemas; su interfaz prevista es request, comando generado y revision humana. La relevancia actual reside en su tamano reducido, su licencia Apache 2.0 y la publicacion completa de datos, codigo y arnes de evaluacion funcional, lo que lo hace util como caso de estudio reproducible de fine-tuning de bajo coste.

El checkpoint seleccionado es pilot-v4, epoca 2, con 103/112 (92,0 por ciento) en ShellBench v1 y 156/300 (52,0 por ciento) en ShellBench Extra v1. La mejora respecto a pilot-v3 es desigual: Extra gana 13 casos netos (39 nuevos aciertos, 26 regresiones) mientras v1 se mantiene igual. El proyecto declara debilidades persistentes en composicion de comandos y campos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con adaptadores LoRA de rango 8 sobre pesos base congelados |
| Parametros totales | Aproximadamente 0,6B (modelo base) mas adaptadores LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (entrada); salida en texto de comandos de shell Linux |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer causal de aproximadamente 600 millones de parametros, y aplica ajuste supervisado sobre adaptadores LoRA de rango 8 recien inicializados, manteniendo congelados los pesos del modelo base. La revision del base esta fijada en `da87bfb608c14b7cf20ba1ce41287e8de496c0cd`. El dataset de entrenamiento es una release propia denominada pilot-v4, compuesta por catalogos de intenciones editables y ejemplos renderizados de traduccion de shell. El entrenamiento mas reciente se registro el 2026-10-19 en zona horaria Europe/Budapest.

No se documenta el numero de tokens de entrenamiento ni la composicion detallada del dataset, ni si hubo RLHF o DPO. La innovacion metodologica destacable es el uso de evaluacion funcional con dos fixtures Docker por caso, y la seleccion de la epoca 2 mediante una muestra de validacion funcional fija y separada, ejecutada antes de correr cualquiera de los dos benchmarks. El archivo incluye ademas las epocas 1 y 3 junto con experimentos anteriores. No se emplean tecnicas como decodificacion especulativa ni attention linear; la release usa PyTorch, Transformers y PEFT.

## Capacidades

- Traduccion de peticiones breves en ingles a comandos de shell de Linux para operaciones cotidianas de sistema de ficheros y texto.
- Cobertura de temas como navegacion entre directorios, listado de ficheros, creacion y movimiento de ficheros y directorios, busqueda de contenido, lectura de texto, conteo, localizacion de ficheros y cambio de permisos.
- Generacion de texto orientada a comando unico; la composicion de comandos (pipelines, multi-paso, condicionales) es debil segun el propio autor.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles como entrada; la salida es texto de comandos.
- No se documentan modos especiales como thinking mode, vision ni audio.

## Casos de uso

- Sugerencia de comandos en herramientas locales de terminal: el modelo recibe una peticion corta en ingles y devuelve un comando candidato que el usuario revisa antes de ejecutar; encaja por su tamano reducido y su enfoque en una sola tarea.
- Educacion y ensenanza de Linux: util como generador de ejemplos de comandos para operaciones basicas de ficheros y texto, con revision docente del resultado.
- Investigacion sobre composicion de comandos: el repositorio incluye catalogos de intenciones y arnes de evaluacion funcional, lo que permite reproducir experimentos y medir regresiones por capacidad.
- Fine-tuning supervisado adicional: los adaptadores sirven como punto de partida para reentrenar con datos verificados de forma independiente en dominios concretos.
- Pruebas de ingenieria de inferencia en hardware de consumo: al ser un adaptador sobre un base de 0,6B, permite experimentar con cuantizacion, latencia y despliegue en equipos modestos.
- Generacion de borradores en documentacion tecnica: producir comandos de ejemplo para guias de operaciones de ficheros, siempre con validacion manual antes de publicar.
- Evaluacion comparativa de metodos de ajuste: el proyecto publica mediciones y graficas por epoca, lo que facilita contrastar variantes de LoRA y seleccion de checkpoints.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| ShellBench v1 | Functional accuracy (%) | 91,96 (103/112) |
| ShellBench Extra v1 | Functional accuracy (%) | 52,0 (156/300) |

Desglose parcial en ShellBench Extra v1 segun el autor: cobertura de pipelines 10/32, cobertura multi-paso 9/18 y cobertura condicional 6/13. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 0,6B parametros en el base, la huella es reducida y cabe holgadamente en GPUs de consumo, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible; el proyecto menciona inferencia en hardware de consumo como objetivo, sin listar modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del base, aunque no se confirma con mediciones publicadas.
- Opciones de despliegue: PyTorch, Transformers y PEFT segun la model card. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Interfaz local: el repositorio incluye `chat.py` como interfaz interactiva.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3-0.6B-Base (misma arquitectura y tamano, licencia del base no detallada en esta ficha) y se diferencia de este por el ajuste LoRA especifico para traduccion a shell. No se conocen en la informacion disponible otras alternativas de traduccion ingles-shell del mismo tamano con las que comparar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Composicion de comandos debil: en ShellBench Extra v1, pipelines 10/32, multi-paso 9/18 y condicionales 6/13.
- Regresiones documentadas respecto a pilot-v3 en creacion de directorios y ordenacion, pese a la mejora neta en Extra.
- Los campos (fields) siguen siendo un punto debil segun el propio autor.
- Riesgo de alucinacion: los resultados funcionales no establecen competencia en todas las herramientas ni entornos de Linux.
- Uso fuera de alcance: conversacion de proposito general, administracion de sistemas sin restricciones, PowerShell de Windows, otros dialectos de shell, automatizacion en produccion sin revision y ejecucion autonoma con permisos elevados.
- La interfaz prevista exige revision humana del comando generado; el modelo no conoce el directorio de trabajo, el estado del shell ni el contenido del sistema de ficheros.
- Idioma: solo ingles como entrada; no se documenta soporte de castellano ni de otras lenguas.
- Licencia Apache 2.0 para los adaptadores, elegida por reiglabs; conviene verificar los terminos del modelo base Qwen3-0.6B-Base para uso comercial combinado.
- Modelo experimental con 0 descargas y 2 likes en el momento de la consulta; madurez y soporte limitados.
- No hay paper dedicado ni demo alojada documentada para esta release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reiglabs/shellm-0.6B
- Arbol de ficheros y checkpoints: https://huggingface.co/reiglabs/shellm-0.6B/tree/main
- Informe pilot-v4: https://huggingface.co/reiglabs/shellm-0.6B/tree/main/reports/2026-10-19-pilot-v4-functional-dev-lora
- Codigo, datos y benchmarks en GitHub: https://github.com/matyas-toth/shellm
- Notebook del experimento pilot-v4: https://github.com/matyas-toth/shellm/blob/master/docs/pilot-v4-pipelines-fields-and-functional-selection.md
- Interfaz local `chat.py`: https://github.com/matyas-toth/shellm/blob/master/chat.py
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Discusiones del modelo: https://huggingface.co/reiglabs/shellm-0.6B/discussions
- Issues del proyecto: https://github.com/matyas-toth/shellm/issues
- Perfil del autor: https://huggingface.co/reiglabs
