# qubix-ai/qubix-3.5-0.8b

## Resumen

Qubix 3.5 Vision es un empaquetado multimodal del modelo Qwen3.5-0.8B, publicado por la organizacion qubix-ai, orientado a dotar de percepcion visual a flujos de escritorio de Qubix. No se trata de un modelo entrenado desde cero: el repositorio redistribuye el modelo de lenguaje Qwen3.5-0.8B cuantizado a Q4_K_M junto con su proyector de vision correspondiente en F16, ambos en formato GGUF y obtenidos de unsloth/Qwen3.5-0.8B-GGUF. La unica diferencia respecto al original son metadatos de identidad del archivo GGUF (nombre, autor y organizacion reescritos a "Qubix 3.5" y "Qubix"), mientras que tensores, tokenizador y resto de campos se conservan sin cambios.

El modelo resuelve el problema de ejecutar inferencia imagen-texto en local, en CPU o GPU de consumo, con un peso combinado de apenas 737,5 MB (532,5 MB del modelo de lenguaje Q4_K_M y 205 MB del proyector F16). Es relevante ahora porque permite integrar comprension de imagenes en aplicaciones de escritorio sin depender de APIs externas, con soporte de llama.cpp y una pasarela compatible con la API de OpenAI.

El pipeline declarado es image-text-to-text, con 752.393.024 parametros almacenados segun los metadatos del Hub y licencia Apache-2.0 heredada del modelo base. El autor no publica datos de idiomas soportados ni resultados de evaluacion mas alla de una prueba de humo con una imagen de dos formas geometricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje Qwen3.5-0.8B (transformers) con proyector de vision multimodal; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 752.393.024 (metadatos del Hub, pesos completos); archivo cuantizado Q4_K_M de 532.517.216 bytes mas proyector F16 de 204.987.296 bytes |
| Parametros activos | No aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible como valor oficial; el lanzador `run.py` admite `--ctx-size` con 8192 en el ejemplo de uso |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; F16 para el proyector de vision |
| Idiomas soportados | No disponible (la ficha del Hub no los declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qubix3.5-q4_k_m.gguf` y `mmproj-F16.gguf`); etiquetado tambien con la libreria `transformers` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna ni el proceso de entrenamiento del modelo base: no se indican numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO. Lo que si se documenta es la estructura del empaquetado: un modelo de lenguaje Qwen3.5-0.8B cuantizado en Q4_K_M y un proyector de vision en F16 que debe cargarse como pareja del anterior. El autor indica que ambos GGUF proceden de unsloth/Qwen3.5-0.8B-GGUF y que los tensores (nombres, formas, tipos y bytes) se verificaron sin cambios frente a los archivos de origen.

La innovacion tecnica del repositorio es de integracion, no de modelado: se ajustan los metadatos de identidad GGUF (`general.name`, `general.author`, `general.organization`) conservando `general.basename` como `Qwen3.5-0.8B`, y se aporta un lanzador `run.py` que arranca `llama-server` con valores por defecto de 1024 tokens de imagen minimos y 2116 maximos. Se documenta que la plantilla de chat de Qwen3.5 puede colocar el razonamiento interno en el campo `reasoning_content` en lugar de `content`, por lo que para obtener respuestas directas de Qubix se recomienda desactivar el modo thinking mediante `chat_template_kwargs.enable_thinking = false`.

## Capacidades

- Generacion de texto conversacional en espanol e ingles como minimo practico, aunque los idiomas oficiales no estan declarados.
- Comprension de imagenes (image-text-to-text): el autor verifico que el modelo describe correctamente una imagen con un cuadrado rojo y un circulo azul.
- Razonamiento interno mediante etiquetas think de Qwen3.5, desactivable por peticion con `enable_thinking: false`.
- Entrada multimodal a traves de elementos `image_url` de la API compatible con OpenAI, aceptando URL o data URI.
- Servidor compatible con OpenAI (`/v1/chat/completions`) en `http://127.0.0.1:8080` por defecto.
- Ejecucion en CPU y descarga opcional a GPU con `--gpu-layers`.
- Compatibilidad con llama.cpp a partir de una version con soporte multimodal de Qwen3.5 (probado con el build b13368, version 1.2.0-dev, commit 7b923e60a, en Windows x64).
- Soporte de video no confirmado: la ruta de entrada de video o frames requiere una prueba de extremo a extremo que el autor declara no haber realizado.

## Casos de uso

- Automatizacion de escritorio asistida: el modelo interpreta capturas de pantalla enviadas por la capa de escritorio de Qubix y devuelve descripciones o decisiones; es adecuado porque el peso combinado de 703,4 MiB permite tenerlo residente en la misma maquina que controla la interfaz.
- Asistente local de accesibilidad: describir el contenido de imagenes o capturas para usuarios con discapacidad visual, ejecutandose integramente en CPU sin enviar datos a terceros.
- Clasificacion y triage de imagenes en local: etiquetar capturas, documentos escaneados o fotos en un pipeline por lotes usando `llama-server` como backend compatible con OpenAI, evitando costes de API.
- Prototipado rapido de aplicaciones multimodal: al exponer un endpoint compatible con OpenAI, permite sustituir llamadas a APIs comerciales por inferencia local en fases de desarrollo y pruebas.
- Extraccion de informacion de imagenes sencillas: lectura de formularios, diagramas o capturas para generar texto estructurado en herramientas internas, con la ventaja de una ventana configurable hasta 8192 tokens en el ejemplo del lanzador.
- Educacion y demostraciones tecnicas: ejecutar un modelo vision-language de menos de 1 GB en equipos modestos para explicar conceptos de cuantizacion GGUF y proyectores multimodales.
- Verificacion de flujos de agente visual: usar la respuesta del modelo como observacion intermedia en un bucle capturar-analizar-actuar, teniendo en cuenta que el modelo no ejecuta acciones por si mismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion documentada es una prueba de humo cualitativa: con una imagen que contiene un cuadrado rojo y un circulo azul, el modelo respondio "The image contains two shapes: a red square and a blue circle." en modo CPU con el build b13368 de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso combinado de los dos GGUF es de 737.504.512 bytes (703,4 MiB), por lo que la carga completa cabe holgadamente en cualquier GPU con 2 GB o mas de memoria libre, ademas del espacio para la cache KV segun el contexto elegido.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es sobrada. El autor prueba en CPU, no en GPU.
- Cabe en GPU de consumo: si, con amplio margen; el lanzador admite `--gpu-layers 99` para descargar todas las capas.
- Opciones de despliegue: llama.cpp mediante `llama-server` y el script `run.py` incluido; endpoint compatible con OpenAI. No se documentan recetas para vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se confirma que la generacion de texto completo en CPU en Windows x64 con el build indicado.
- Ajustes por defecto del lanzador: modo CPU, minimo de 1024 tokens de imagen, maximo de 2116 tokens de imagen, puerto 8080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qubix 3.5 Vision (qubix-ai) | 752.393.024 (pesos completos); Q4_K_M + proyector F16 = 703,4 MiB | No disponible (ejemplo de 8192 en el lanzador) | GGUF | Apache-2.0 | Hugging Face, 0 descargas y 0 likes en la informacion proporcionada |
| Qwen3.5-0.8B (Qwen) | Modelo base del anterior | No disponible en la informacion | No disponible en la informacion | Apache-2.0 (segun procedencia declarada) | Hugging Face (modelo original) |
| Qwen3.5-0.8B-GGUF (unsloth) | Mismo modelo cuantizado, fuente de los GGUF | No disponible en la informacion | GGUF | Apache-2.0 (segun procedencia declarada) | Hugging Face (fuente de los archivos) |

Los dos unicos modelos comparables citados en la documentacion son el modelo base de Qwen y la conversion GGUF de unsloth; Qubix 3.5 Vision se diferencia de ellos unicamente por los metadatos de identidad y por el lanzador `run.py`.

## Limitaciones y advertencias

- El propio autor aclara que es un proyecto de empaquetado de Qubix y no el modelo Qwen original; para los terminos autoritativos debe consultarse la model card y la licencia de Qwen.
- El modelo no mueve el cursor, no hace clic ni ejecuta comandos de escritorio: Qubix debe capturar la pantalla, pasar la imagen, actuar mediante su capa de escritorio y verificar el resultado por separado.
- La integracion con el escritorio de Qubix no ha sido probada ("Not yet tested"), por lo que no hay evidencia de precision de extremo a extremo.
- El soporte de video no se reclama y la ruta de entrada de video o frames no se ha evaluado; aunque se puedan muestrear frames, falta una prueba completa.
- La ventana de contexto oficial no esta declarada; el valor 8192 aparece solo como ejemplo de argumento del lanzador.
- Los idiomas soportados no estan documentados, lo que impide garantizar calidad multilingue fuera de lo observado en la prueba de humo.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas; al tratarse de un modelo de 0,8B de parametros, la fiabilidad en tareas visuales complejas debe validarse antes de usarlo en produccion.
- La plantilla de chat de Qwen3.5 puede desviar el razonamiento a `reasoning_content`; si no se desactiva el modo thinking, las respuestas pueden llegar vacias en el campo `content` al cliente.
- Compatibilidad de runtime dependiente de la version: hace falta un llama.cpp reciente con soporte multimodal de Qwen3.5; la prueba se realizo con un build concreto (b13368) en Windows x64.
- Licencia Apache-2.0: permite uso comercial, pero la procedencia de los pesos obliga a conservar las atribuciones del modelo base y de la conversion GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qubix-ai/qubix-3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Fuente de los GGUF: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
