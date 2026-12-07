# Valen-Team/Valen-4B-ONNX

## Resumen

Valen-4B-ONNX es la distribucion en formato ONNX del modelo multimodal Valen-4B, desarrollado por Valen-Team. Se trata de un modelo de 4.000 millones de parametros orientado a la toma de decisiones estructuradas sobre texto, imagen y video: en lugar de generar texto libre, devuelve categorias, probabilidades si/no y puntuaciones de confianza para tareas como enrutamiento de tickets, cribado de imagenes de producto o etiquetado de video. La version ONNX elimina la dependencia de PyTorch y Transformers en inferencia, lo que permite desplegarlo como servicio Python sobre CPU o embebido en aplicaciones Node.js mediante los SDK oficiales.

El modelo se publica bajo licencia Apache 2.0 y soporta ingles y chino. Su interes practico radica en que convierte un modelo multimodal en un componente de decision determinista y ligero de integrar: los pesos descargados pueden ejecutarse en cache sin conexion y los datos de entrada se procesan localmente. El repositorio ocupa 48,9 GB e incluye los componentes de vision ademas de las variantes de precision.

La model card advierte de que existe una version posterior, Valen-Decision-1.5-4B-ONNX, y de que las variantes GGUF Q4 y Q5 no superaron los controles de calidad, por lo que solo se recomiendan F32 y Q8_0. La informacion publica no detalla la arquitectura interna ni los datos de entrenamiento, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles internos no publicados) |
| Parametros totales | 4B (aproximadamente 4.000 millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX q8-mlp (cuantizacion de capas MLP); variantes F32 y Q8_0 en el ecosistema Valen; GGUF Q4/Q5 descartados por calidad |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 48,9 GB, incluye componentes de vision); el modelo base Valen-4B se distribuye en pesos nativos y existen variantes GGUF en el ecosistema |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la documentacion disponible. La model card lo describe como un modelo multimodal de tipo image-text-to-text con soporte de video, orientado a la toma de decisiones y a la salida estructurada, e incluye la etiqueta `valen_qwen`, que sugiere una base derivada de la familia Qwen, aunque este extremo no se confirma explicitamente. El pipeline declarado es image-text-to-text y el modelo acepta tanto el formato de peticion Decisions como SystemOne.

Tampoco se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona evaluaciones nativas en la pagina del modelo base Valen-4B, pero no reproduce sus resultados. La innovacion principal de esta distribucion es el empaquetado ONNX con runtime propio: la inferencia en Python usa ONNX Runtime sin PyTorch ni Transformers, lo que reduce dependencias y permite ejecucion offline desde cache.

## Capacidades

- Decision multimodal sobre texto, imagen y video: devuelve categorias, probabilidades si/no y puntuaciones de confianza.
- Salida estructurada orientada a integracion en pipelines (enrutamiento, cribado, etiquetado).
- Procesamiento de imagenes y video como entrada, ademas de texto.
- Soporte de los formatos de peticion Decisions y SystemOne.
- Capacidades conversacionales segun la etiqueta `conversational` del repositorio.
- Soporte multilingue limitado a ingles y chino.
- Ejecucion local sin conexion una vez descargados los pesos, con procesamiento local de las entradas.
- Integracion mediante SDK oficial de Python y de JavaScript/Node.js.
- Soporte de aceleracion por GPU mediante ONNX CUDA en Python.
- No se documenta soporte explicito de tool calling ni de razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica el texto entrante en categorias con probabilidad asociada, lo que permite dirigir cada ticket al equipo adecuado y aplicar politicas de incertidumbre cuando la confianza es baja. La model card incluye un tutorial especifico de ticket routing.
- Cribado de imagenes de producto: se envian imagenes al modelo para decidir si cumplen los criterios de catalogo (categoria, aceptacion si/no) antes de publicarlas, con la ventaja de que el procesamiento ocurre localmente.
- Etiquetado de video: el modelo asigna etiquetas y puntuaciones a fragmentos de video, util para moderacion, catalogacion de archivos multimedia o generacion de metadatos. La model card documenta un flujo de video tagging.
- Servicio Python en CPU sin GPU: al ejecutarse con ONNX Runtime sin PyTorch, puede desplegarse en servidores modestos; la model card cifra el pico de memoria RSS en CPU para texto en 14,74 GiB para la variante de 4B.
- Inferencia embebida en aplicaciones Node.js: el SDK de JavaScript permite integrar las decisiones dentro de un backend o herramienta de escritorio sin levantar un servicio Python separado.
- Procesamiento offline con requisitos de privacidad: al poder ejecutarse desde cache sin conexion y procesar las entradas localmente, encaja en entornos donde los datos no deben salir de la infraestructura.
- Filtrado previo en pipelines de datos: uso como clasificador de primera etapa para descartar o priorizar elementos antes de pasarlos a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las evaluaciones del modelo base nativo (Valen-4B) y a la pagina de validacion del cookbook, pero no reproduce cifras en esta ficha.

Datos de recursos medidos que si aparecen en la model card:

| Metrica | Valor |
|---|---|
| Descarga completa FP32 | 18,253 GB |
| Pico de RSS en CPU (texto, Linux) | 14,74 GiB |
| Tamano del repositorio ONNX | 48,9 GB |

Las cifras de memoria corresponden a texto y excluyen vision; imagenes, video y entradas largas requieren mas memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card prioriza el despliegue en CPU y no publica cifras de VRAM.
- Memoria RAM en CPU: pico medido de 14,74 GiB para texto en la variante de 4B, sin contar vision.
- GPU recomendadas: no disponibles; se menciona soporte de ONNX CUDA en Python para despliegue en GPU, sin modelos concretos.
- Cabe en GPU de consumo: no confirmado; el enfasis del autor esta en CPU y en el runtime ONNX.
- Opciones de despliegue: SDK de Python (`valen-sdk[onnx]`) con ONNX Runtime, SDK de JavaScript para Node.js, ONNX CUDA para GPU; el ecosistema Valen ofrece ademas runtime personalizado para GGUF en C++ sobre Linux y soporte de SGLang/vLLM para pesos nativos.
- Latencia y throughput: no disponibles; la model card indica explicitamente que no promete rendimiento no medido.

## Comparativa con modelos similares

La informacion disponible no permite una comparativa con modelos de terceros, ya que no se publican benchmarks ni detalles de arquitectura. La comparacion mas directa es con las otras variantes de la propia familia Valen:

| Modelo | Parametros | Descarga FP32 | Pico RSS CPU (texto) | Enfoque |
|---|---|---|---|---|
| Valen-0.8B-ONNX | 0,8B | 3,505 GB | 2,76 GiB | Prototipos locales; variante WebGPU para navegador |
| Valen-2B-ONNX | 2B | 8,948 GB | 5,98 GiB | Evaluacion con mayor presupuesto de memoria |
| Valen-4B-ONNX | 4B | 18,253 GB | 14,74 GiB | Estaciones de trabajo y servidores que priorizan calidad |
| Valen-Decision-1.5-4B-ONNX | 4B | no disponible | no disponible | Version posterior recomendada por el autor |

Comparativa con modelos de terceros de la misma categoria: no disponible.

## Limitaciones y advertencias

- Version superada: la model card indica que Valen-Decision-1.5 ya esta publicado y recomienda la variante 1.5 para nuevos proyectos.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- No se publican detalles de arquitectura, datos de entrenamiento ni benchmarks, lo que dificulta evaluar sesgos y calidad de forma independiente.
- Riesgo de alucinacion y calibracion de probabilidades no documentado; las decisiones con confianza baja deberian tratarse con politicas de incertidumbre explicitas, como sugiere el cookbook.
- Las cuantizaciones GGUF Q4 y Q5 no superaron los controles de calidad del autor; solo se recomiendan F32 y Q8_0.
- El paquete GGUF precompilado 0.1.0 no compila soporte directo de video; las pruebas historicas de video con compilacion desde fuente no cualifican el paquete precompilado.
- No se reclama soporte en llama.cpp u Ollama oficiales sin modificaciones.
- La validacion P1 se limita a imagenes fijas sobre el binario precompilado exacto con 0.8B Q8_0; ese alcance no se extiende a otros tamanos.
- El tamano de archivo no equivale al requisito de RAM; imagenes, video y entradas largas incrementan el consumo de memoria.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las notas de licencia de medios y dependencias que menciona el cookbook.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-4B-ONNX
- Modelo base: https://huggingface.co/Valen-Team/Valen-4B
- Version posterior: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-ONNX
- Variante 0.8B: https://huggingface.co/Valen-Team/Valen-0.8B-ONNX
- Variante 2B: https://huggingface.co/Valen-Team/Valen-2B-ONNX
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Demo web y API gratuita: https://valen-team.github.io/
- Cookbook: https://valen-team.github.io/cookbook/
- Guia de seleccion de version: https://valen-team.github.io/docs/valen/choosing/
- Validacion y rendimiento: https://valen-team.github.io/cookbook/validation/
- Evaluaciones del modelo base: https://huggingface.co/Valen-Team/Valen-4B#evaluation
