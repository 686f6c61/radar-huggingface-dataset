# prithivMLmods/microsoft-Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B es un agente GUI multimodal de pesos abiertos desarrollado por Microsoft Sico, publicado el 4 de diciembre de 2026. Esta ficha cubre la version cuantizada en GGUF distribuida por el usuario prithivMLmods. El modelo parte de la base Qwen3.5-9B (ventana de contexto de 262.144 tokens) y se especializa en operar interfaces de Android: recibe capturas de pantalla junto con la instruccion de la tarea y el historial de pasos, y emite una traza de razonamiento, un resumen del paso y una accion estructurada en XML (click, type, scroll, navigate o answer) con coordenadas normalizadas en el rango [0, 1000].

Su relevancia radica en que aborda el problema del control de dispositivos moviles por parte de agentes autonomos con un modelo de tamano contenido (9B), lo que permite despliegue local o en hardware modesto. En el benchmark AndroidWorld de 116 tareas alcanza un 61,5 % de exito medio, lo que supone una mejora de 16,1 puntos porcentuales sobre su base Qwen3.5-9B (45,4 %). Se distribuye bajo licencia MIT junto con sus hermanos de 0,8B, 2B y 4B, y con el arnes de ejecucion ADB de Sico, de codigo abierto.

La version aqui descrita es la conversion a GGUF realizada por prithivMLmods, que incluye 18 ficheros de cuantizacion (desde IQ3_XS hasta BF16), un fichero de matriz de importancia (imatrix) y el proyector multimodal mmproj en BF16, pensados para su uso con llama.cpp y llama-cli. El modelo tiene 8.953.803.264 parametros reales segun los safetensors del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B) con encoder de vision y proyector congelados; capas de lenguaje adaptadas mediante LoRA SFT |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (heredada de Qwen3.5-9B) |
| Tipos de cuantizacion | BF16, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q4_K_M, Q5_0, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas imatrix y mmproj-bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal construido sobre Qwen3.5-9B. La parte de vision (encoder y proyector) permanece congelada durante el ajuste; solo se entrenan las capas del modelo de lenguaje mediante LoRA con supervision (SFT). El entrenamiento se realizo en 8 GPUs NVIDIA H20 y acumulo 89.577 ejemplos de trayectorias y de capacidades de UI modeladas como State Machine Graph (SMG). El proceso se estructuro en siete rondas de "Data-Model Co-Evolution", es decir, iteraciones en las que el modelo genera trayectorias que se filtran y reincorporan al conjunto de datos para la siguiente ronda.

La entrada combina la captura de pantalla de Android, la instruccion de la tarea y el historial de pasos; la salida es una traza de razonamiento, un resumen del paso y una llamada de herramienta en XML con la accion y las coordenadas normalizadas. La model card indica explicitamente que no se emplea decodificacion especulativa MTP. El arnes de ejecucion Sico ADB es de codigo abierto y permite desplegar el modelo con vLLM y Transformers.

## Capacidades

- Generacion de trazas de razonamiento antes de actuar (modo de razonamiento explicito en la salida).
- Comprension de capturas de pantalla de Android (vision-lenguaje) para localizar elementos de interfaz.
- Emision de acciones estructuradas en XML: click, type, scroll, navigate y answer, con coordenadas normalizadas en [0, 1000].
- Soporte de tool calling / function calling mediante el esquema XML de acciones.
- Razonamiento multi-paso con historial de acciones previas para tareas de varios turnos.
- Control de dispositivos Android a traves del arnes ADB de Sico.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de audio ni de generacion de codigo general fuera del contexto de agentes GUI.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo recibe capturas de la app bajo prueba y ejecuta secuencias de click, type y scroll para recorrer flujos de usuario de forma autonoma, reduciendo la escritura manual de scripts de UI testing.
- Asistencia a usuarios en movil: integrado en un agente que interpreta la pantalla y guia o ejecuta pasos (configurar ajustes, rellenar formularios) a partir de instrucciones en lenguaje natural, gracias a la salida estructurada de acciones.
- RPA movil en empresas: sustitucion de flujos de automatizacion basados en coordenadas fijas por un agente que localiza elementos visualmente y se adapta a cambios de layout, con el arnes ADB como capa de ejecucion.
- Investigacion en agentes computer-use: banco de pruebas reproducible sobre AndroidWorld para estudiar estrategias de razonamiento multi-paso y co-evolucion de datos, con pesos abiertos y licencia MIT.
- Despliegue en local o en el borde: las cuantizaciones de 4 a 6 bits (4,3-7,4 GB) permiten ejecutar el agente en estaciones de trabajo o servidores modestos con llama.cpp, sin depender de APIs externas.
- Evaluacion comparativa de modelos GUI: la familia de 0,8B, 2B, 4B y 9B permite medir el efecto del tamano y de las rondas de entrenamiento sobre la tasa de exito en tareas de interfaz.
- Generacion de datos sinteticos de interaccion: el modelo puede producir trayectorias etiquetadas (accion, coordenadas, resumen) que alimenten pipelines de entrenamiento de otros agentes GUI.

## Benchmarks y rendimiento

| Benchmark | Sico-GUI-9B | Qwen3.5-9B (base) | Mejora |
|---|---|---|---|
| AndroidWorld (116 tareas, tasa de exito media) | 61,5 % | 45,4 % | +16,1 pp |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ3_XS 4,3 GB; IQ3_S 4,42 GB; IQ3_M 4,47 GB; Q3_K_S 4,26 GB; Q3_K_M 4,68 GB; Q3_K_L 5,03 GB; IQ4_XS 5,26 GB; Q4_0 5,31 GB; Q4_K_S 5,36 GB; IQ4_NL 5,47 GB; Q4_K_M 5,68 GB; Q5_0 6,31 GB; Q5_K_S 6,31 GB; Q5_K_M 6,49 GB; Q6_K 7,36 GB; Q8_0 9,53 GB; BF16 17,9 GB. Hay que sumar el proyector multimodal mmproj-bf16 (922 MB).
- GPU recomendadas: A100 o H100 para BF16 y despliegue con vLLM; RTX 4090 (24 GB) para Q6_K, Q8_0 y BF16 con margen; RTX 3090 o 4080 (16-24 GB) para cuantizaciones de 5-6 bits.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con cuantizaciones IQ3 o Q3, y de forma holgada en 12-16 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp y llama-cli (formato nativo de estos ficheros), vLLM y Transformers para el modelo base, y el arnes Sico ADB para la ejecucion de acciones en Android. No se documenta soporte explicito de Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GUI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B | 8,95B | 262.144 tokens | 61,5 % en AndroidWorld | MIT | Pesos abiertos (GGUF y safetensors) |
| Qwen3.5-9B (base) | 9B | 262.144 tokens | 45,4 % en AndroidWorld | no disponible en la informacion | Pesos abiertos |
| Sico-GUI-4B | 4B (aproximado) | no disponible | no disponible | MIT | Pesos abiertos |
| Sico-GUI-2B | 2B (aproximado) | no disponible | no disponible | MIT | Pesos abiertos |
| Sico-GUI-0.8B | 0,8B (aproximado) | no disponible | no disponible | MIT | Pesos abiertos |

No se dispone de datos de benchmarks de los modelos hermanos ni de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para interfaces Android; su uso en escritorio, iOS u otras plataformas no esta validado.
- Idioma limitado al ingles: las instrucciones en castellano pueden degradar la precision de las acciones.
- Riesgo de alucinacion en la localizacion de elementos: las coordenadas normalizadas pueden apuntar a zonas incorrectas de la pantalla, especialmente en interfaces no vistas durante el entrenamiento.
- Sesgos no documentados: la model card no detalla analisis de sesgos ni evaluaciones de robustez frente a pantallas adversarias.
- La tasa de exito del 61,5 % implica que cerca de cuatro de cada diez tareas fallan; en produccion se requiere supervision, reintentos y mecanismos de recuperacion.
- El proceso de cuantizacion GGUF puede degradar la precision de las acciones respecto al modelo en BF16; las cuantizaciones de 3 bits son las mas expuestas.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B, no detalladas en la informacion disponible.
- La fecha de creacion del repositorio (diciembre de 2026) y el reducido numero de descargas sugieren una validacion comunitaria todavia escasa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/prithivMLmods
- Benchmark AndroidWorld: no disponible en la informacion proporcionada
- Arnes Sico ADB: no disponible enlace directo en la informacion proporcionada
