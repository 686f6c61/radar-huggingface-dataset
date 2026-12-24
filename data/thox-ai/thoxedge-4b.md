# Thox-ai/ThoxEdge-4B

## Resumen

ThoxEdge-4B es una distribucion empaquetada por THOX-ai sobre los pesos del modelo Qwen3-4B de Qwen, orientada a ejecucion local en dispositivos de borde (laptops y placas con 12 GB de RAM). No es un modelo entrenado por THOX: la propia model card indica que se trata de una configuracion derivada ("configuration-derived"), donde el repositorio contiene unicamente el empaquetado (Modelfile, manifest y un Knowledge Pack versionado), mientras que los pesos provienen del modelo base fijado por Ollama.

El modelo se distribuye como cuantizacion Q4_K_M en formato Ollama (2,50 GB, SHA256 `3e4cb141...`) y esta optimizado para despliegue local-first con llama.cpp/Ollama, con una ventana de contexto configurada de 32.768 tokens. Su relevancia actual radica en que ofrece una plantilla reproducible de asistente de borde con perfil de sistema y grounding mediante Knowledge Pack, validada en hardware concreto (placas Allwinner A733 con 12 GB de RAM, pico medido de 7.427 MB).

Esta ficha cubre una pagina que comparte exactamente los mismos pesos que `Thox-ai/thoxagent-core-4b`, con identico SHA256, diferenciandose unicamente en el nombre, el prompt de sistema y los ajustes de configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | ~4B |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (configurado para dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (heredada del modelo base; conservar el aviso Apache) |
| Formato de pesos | Ollama Modelfile / GGUF (tag `Thox-ai/thoxedge-4b:latest`, 2.497.280.480 B) |

## Arquitectura y entrenamiento

ThoxEdge-4B no implica entrenamiento propio por parte de THOX. Los pesos son los de Qwen/Qwen3-4B, un transformer de aproximadamente 4.000 millones de parametros. Sobre esos pesos, THOX aplica un perfil de sistema, un prompt de persona y un Knowledge Pack versionado generados mediante su flujo de empaquetado (THOX Model Release Kit / thox-mesh-model-factory). El resultado se publica como Modelfile de Ollama con la base fijada, de modo que Ollama descarga los pesos upstream del repositorio base.

Las evaluaciones publicadas (ejecutadas el 2026-12-03 con `ollama 0.40.17`, thinking activado, semilla por item y prompt de sistema plano, es decir, sustituyendo la persona propia de la pagina para medir pesos, plantilla y ajustes) se realizaron con 150 items por conjunto. La model card advierte de que no existe columna de comparacion contra el modelo base porque este no ha sido evaluado todavia, y que con 150 items la variacion aproximada es de +-4 puntos (+-7 con 50 items), por lo que cifras cercanas deben interpretarse como empates.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento activado mediante etiquetas think (thinking on en las evaluaciones publicadas).
- Resolucion de problemas matematicos de nivel escolar y preuniversitario (GSM8K, MATH niveles 1-4).
- Razonamiento de sentido comun y conocimiento general (ARC-Challenge).
- Soporte de function calling / tool calling nativo, con capacidad de abstenerse de invocar herramientas cuando ninguna aplicable (100% en el conjunto de no-llamada).
- Capacidad de grounding sobre un Knowledge Pack versionado incluido en el empaquetado (8/8 en la evaluacion cualitativa de grounding citada en la card anterior).
- Ejecucion en entorno local-first en CPU, sin dependencia de API remota.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente local para portatiles sin conexion: el modelo se ejecuta con `ollama run Thox-ai/thoxedge-4b` sobre 2,50 GB de pesos y un pico medido de 7.427 MB con contexto de 32.768 tokens, adecuado para flujos de trabajo donde los datos no deben salir del dispositivo.
- Atencion al cliente en modo offline: la ventana de 32.768 tokens permite mantener conversaciones multi-turno largas con historial completo en un equipo Allwinner A733 de 12 GB, sin coste de API.
- Automatizacion de tareas por voz o texto en dispositivos embebidos: el caso ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense) integra el modelo como backend de comprension en un asistente fisico de borde.
- Orquestacion de herramientas con llamada condicional: dado que el modelo acierta al no invocar herramientas cuando no aplican (100%), es apto para agentes que reciben un catalogo variable de funciones y deben decidir cuando actuar.
- Resolucion asistida de problemas de matematicas en herramientas educativas: 88,0% en GSM8K y 75,3% en MATH niveles 1-4 permiten usarlo como tutor de ejercicios con supervision humana, aunque la exactitud no es suficiente para correccion automatica sin revision.
- Clasificacion y respuesta a preguntas de conocimiento general: 88,7% en ARC-Challenge lo hace utilizable en chatbots de consulta sobre dominios cerrados del Knowledge Pack, con latencia totalmente local.
- Empaquetado de configuraciones reproducibles: el repositorio sirve como plantilla (Modelfile, manifest y knowledge pack) para que equipos produzcan variantes locales del mismo modelo base con distintos perfiles y packs de conocimiento.

## Benchmarks y rendimiento

Evaluacion estandar THOX (2026-12-03, 150 items por conjunto, `ollama 0.40.17`, thinking activado, semilla por item):

| Prueba | Base Qwen3-4B | ThoxEdge-4B |
|---|---|---|
| GSM8K (exactitud) | no medido | 88,0% |
| MATH niveles 1-4 (exactitud) | no medido | 75,3% |
| ARC-Challenge (exactitud) | no medido | 88,7% |
| Tool calls: llamada nativa realizada | no medido | 41,8% |
| Tool calls: coincidencia exacta | no medido | 29,5% |
| No llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| GSM8K: tokens de respuesta (mediana) | no medido | 1.045 |
| MATH: tokens de respuesta (mediana) | no medido | 1.438 |
| ARC: tokens de respuesta (mediana) | no medido | 970 |

Datos de rendimiento adicionales de la card anterior (no re-medidos para esta pagina): 15,19 tok/s en generacion de texto largo en CPU (medido el 2026-11-01), huella de 3,89 GB y grounding 8/8.

## Requisitos de hardware

- Peso del archivo: Q4_K_M de 2,50 GB (2.497.280.480 bytes).
- RAM pico medida en contexto de 32.768 tokens: 7.427 MB, por lo que se recomienda un equipo con al menos 8 GB de RAM libre; los dispositivos soportados declaran 12 GB.
- Hardware validado: placas Allwinner A733 con 12 GB de RAM (dispositivos ThoxMini y ThoxClip) en CPU.
- GPU dedicada: no disponible (la informacion publicada corresponde a despliegue en CPU; no se documenta soporte ni requisitos de VRAM en GPU).
- Opciones de despliegue: Ollama (`Thox-ai/thoxedge-4b:latest`), con base GGUF compatible con llama.cpp.
- Rendimiento medido: 15,19 tok/s en texto largo en CPU; no disponible el rendimiento en GPU ni la latencia por peti cion.
- Peso de cuantizacion alternativa: no se publican otros tamanos (Q4_K_M es la unica cuantizacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| ThoxEdge-4B (esta ficha) | ~4B | 32.768 | Apache-2.0 | GGUF / Ollama | Configuracion THOX sobre Qwen3-4B; evaluacion propia THOX |
| Thox-ai/thoxagent-core-4b | ~4B | no disponible | Apache-2.0 | GGUF / Ollama | Mismos pesos (SHA256 identico), distinto nombre y prompt de sistema |
| Base Qwen3-4B | 4B | no disponible en la informacion proporcionada (Qwen3-4B base admitia ventana mayor, pero no se documenta aqui) | no disponible | safetensors / GGUF | Sin evaluacion en los conjuntos THOX (columna base no medida) |

No se dispone de otras alternativas de la misma categoria con resultados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por THOX: las mejoras declaradas provienen de la configuracion (perfil de sistema y Knowledge Pack), no de ajuste fino de pesos.
- El rendimiento en tool calling es bajo en coincidencia exacta (29,5%) y moderado en llamada nativa (41,8%); no se recomienda su uso en agentes con esquemas de herramientas estrictos sin validacion adicional.
- Solo idioma ingles: la etiqueta de lenguaje es `en` y no se documenta soporte multilingue, por lo que no es recomendable para castellano u otros idiomas.
- Riesgo de alucinacion inherente a un modelo de ~4B; las cifras de exactitud (88% en GSM8K, 88,7% en ARC) no garantizan fiabilidad en dominios no evaluados.
- Variabilidad estadistica: los conjuntos son de 150 items (+-4 puntos) o 50 items (+-7 puntos), medidos en un unico PC; diferencias pequenas entre configuraciones no son significativas.
- La evaluacion de grounding (8/8) y el rendimiento de 15,19 tok/s provienen de la card anterior y no fueron re-medidos para esta pagina.
- Licencia Apache-2.0 heredada del modelo base: es necesario conservar el aviso de copyright Apache; los elementos propiedad de THOX (perfil de sistema, knowledge pack y empaquetado) se rigen por sus propios terminos, no detallados.
- El repositorio no contiene los pesos: unicamente el empaquetado. Es necesario confiar en Ollama para la descarga de los pesos desde la base fijada.
- Los valores de contexto (32.768 tokens) corresponden a la configuracion THOX para dispositivos, no necesariamente a la maxima de la arquitectura base.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxEdge-4B
- Modelo relacionado (mismos pesos): https://ollama.com/Thox-ai/thoxagent-core-4b
- Repositorio de empaquetado: https://huggingface.co/Thox-ai/ThoxEdge-4B/tree/main (Modelfile, manifest, Knowledge Pack)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Recursos graficos de la card: https://huggingface.co/Thox-ai/ThoxEdge-4B/resolve/main/assets/thoxedge-4b-badges.png, https://huggingface.co/Thox-ai/ThoxEdge-4B/resolve/main/assets/thoxedge-4b-stack.png, https://huggingface.co/Thox-ai/ThoxEdge-4B/resolve/main/assets/devices.png, https://huggingface.co/Thox-ai/ThoxEdge-4B/resolve/main/assets/thoxedge-4b-accuracy.png, https://huggingface.co/Thox-ai/ThoxEdge-4B/resolve/main/assets/thoxedge-4b-tools.png, https://huggingface.co/Thox-ai/ThoxEdge-4B/resolve/main/assets/thoxedge-4b-tokens.png
