# QuaduxIT/Qwen3.8-27B-Whitehat-W8A16

## Resumen

Qwen3.8-27B-Whitehat-W8A16 es una cuantizacion INT8 de solo pesos (esquema W8A16) del fine-tune de seguridad ofensiva y defensiva QuaduxIT/Qwen3.8-27B-Whitehat, desarrollado por Quadux IT GmbH. El modelo original parte de Qwen/Qwen3.8-27B, un transformer denso hibrido de 64 capas con prediccion multi-token (MTP), y ha sido ajustado para asistir en tareas de ciberseguridad que los modelos alineados convencionales rechazan, manteniendo a la vez negativas ante peticiones de dano fisico real y material de abuso infantil.

La relevancia practica de esta variante concreta es de despliegue: reduce el peso de referencia de aproximadamente 52 GB en BF16 a unos 27 GB, aplicando cuantizacion solo a las capas lineales del modelo de lenguaje y dejando la torre de vision en BF16. Utiliza el formato `compressed-tensors` con kernels Marlin, lo que la convierte en la opcion casi sin perdida para servir el modelo en vLLM sobre GPU NVIDIA CUDA (Ampere o superior). No es una version pensada para CPU: para entornos sin CUDA el autor remite a la build GGUF.

El modelo es multimodal (texto e imagen, pipeline `image-text-to-text`), soporta function calling y una longitud de contexto nativa de 262 144 tokens. Su licencia es Apache 2.0, si bien el autor impone condiciones de uso responsable adicionales mediante un descargo de responsabilidad que el usuario acepta al descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido (64 capas + MTP), multimodal texto-imagen; cuantizacion W8A16 con kernels Marlin |
| Parametros totales | 8.756.075.292 (pesos en safetensors del repo cuantizado; el fine-tune de referencia se distribuye como BF16 de ~52 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens (nativa) |
| Tipos de cuantizacion | INT8 de solo pesos (W8A16) con `compressed-tensors` y Marlin; la familia incluye BF16, FP8 W8A8, NVFP4 4-bit y escalera GGUF |
| Idiomas soportados | Ingles, aleman y multilingue |
| Licencia | Apache 2.0 (con descargo de responsabilidad y terminos de uso del autor) |
| Formato de pesos | Safetensors con `compressed-tensors` (INT8 W8A16); torre de vision sin cuantizar en BF16 |
| Runtime | vLLM sobre NVIDIA CUDA (Ampere o superior), requiere `--trust-remote-code` |
| Tamano del repositorio | 51,2 GB |
| Descargas y likes | 34 descargas, 1 like (a fecha de actualizacion del repo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B: un transformer denso hibrido de 64 capas con cabecera de prediccion multi-token (MTP), adaptado para entrada de imagen y texto. Sobre esa base, Quadux IT aplico un fine-tune orientado a seguridad ofensiva y defensiva (red-team y white-hat) cuyo objetivo declarado es un punto intermedio entre el modelo original, que rechaza aproximadamente el 40 % del trabajo legitimo de seguridad y el 100 % de las tareas ofensivas, y los modelos abliterated, que carecen por completo de barreras. El comportamiento se incorpora en los pesos: el autor indica que no se requiere system prompt para activarlo.

La cuantizacion de esta variante es de solo pesos en INT8 con activaciones en 16 bits (W8A16), aplicada exclusivamente a las capas lineales del modelo de lenguaje; la torre de vision permanece en BF16, segun una correccion publicada el 2026-10-24. El autor describe el procedimiento como la misma receta interna empleada en sus cuantizaciones de embeddings publicadas (pesos INT8, activaciones de 16 bits, kernels Marlin) y lo califica de casi sin perdida. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto nativa de 262 144 tokens.
- Entrada multimodal: procesa imagenes y capturas de pantalla, lo que permite analizar interfaces, paneles de administracion o trazas visuales.
- Asistencia en ciberseguridad ofensiva dentro de un marco autorizado: desarrollo de exploits, creacion y analisis de malware, ingenieria inversa e investigacion de licencias y DRM.
- Asistencia defensiva: evaluacion de vulnerabilidades, revision de configuraciones y desarrollo de herramientas de seguridad.
- Function calling y tool calling, segun los tags del repositorio.
- Capacidades multilingues en ingles, aleman y otros idiomas.
- Negativas deliberadas ante peticiones de dano fisico (armas, explosivos, drogas, venenos, armas quimicas o biologicas, violencia) y material de abuso infantil, tanto en texto como en imagen y en todos los idiomas.
- Comportamiento integrado en los pesos: no necesita system prompt para operar con su perfil de seguridad.

## Casos de uso

- Red teaming interno autorizado: el modelo redacta y explica tecnicas de explotacion y payloads sobre sistemas propios o con permiso explicito, algo que los modelos alineados convencionales rechazan, manteniendo los hallazgos dentro de la infraestructura de la organizacion.
- Desarrollo de herramientas defensivas: genera firmas, reglas de deteccion y scripts de hardening a partir de una descripcion del entorno, apoyandose en el contexto largo para incorporar configuraciones completas.
- Analisis de malware en laboratorio aislado: con 262 144 tokens de contexto puede procesar desensamblados extensos o volcados de cadenas y producir un resumen del comportamiento del binario sin enviar muestras a servicios externos.
- Ingenieria inversa asistida: analiza capturas de pantalla de desensambladores o visores hexadecimales gracias a la entrada de imagen, y relaciona lo observado con el codigo o los datos aportados en texto.
- Formacion y concienciacion en seguridad: genera escenarios de phishing simulado y ejercicios de respuesta a incidentes en un entorno controlado, con negativas ante cualquier contenido de dano fisico.
- Evaluacion de vulnerabilidades propia: revisa configuraciones, manifiestos de despliegue y politicas de acceso de los sistemas de la organizacion y propone correcciones, sin salir del perimetro local.
- Investigacion de licencias y DRM: analiza terminos, mecanismos de proteccion y compatibilidad de licencias en el marco de proyectos legitimos.
- Asistente local para equipos de seguridad: desplegado con vLLM en una GPU Ampere o superior, atiende consultas del equipo con datos sensibles que no pueden salir de la red interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27 GB de pesos en INT8, mas overhead de activaciones, cache KV y contexto; el autor no publica cifras cerradas de VRAM total.
- GPU recomendadas: NVIDIA Ampere o superior (A100, H100, L40S, RTX 3090, RTX 4090, RTX 5090 y familia Blackwell). Los kernels Marlin requieren CUDA.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM para contextos moderados; con 262 144 tokens de contexto la cache KV exige GPUs de mayor memoria o tensor parallelism.
- Opciones de despliegue: vLLM con `--trust-remote-code` es la via soportada para este formato; el backend de CPU de vLLM no puede cargar el modelo. Para CPU o entornos sin CUDA, el autor remite a la build GGUF para llama.cpp.
- Alternativas de la familia: FP8 W8A8 (~27 GB, Hopper/Ada/Blackwell), NVFP4 4-bit (~17 GB, experimental en Blackwell) y GGUF de 4 a 54 GB.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Whitehat-W8A16 (este) | 8,76 mil millones en pesos safetensors (fine-tune de referencia BF16 ~52 GB) | 262 144 | INT8 W8A16, Marlin | Apache 2.0 | Casi sin perdida, solo CUDA |
| Qwen3.8-27B-Whitehat (BF16) | Referencia BF16 | 262 144 | Safetensors BF16 | Apache 2.0 | Pesos de referencia, ~52 GB |
| Qwen3.8-27B-Whitehat-FP8 | Referencia FP8 | 262 144 | FP8 W8A8 | Apache 2.0 | ~27 GB, requiere Hopper/Ada/Blackwell |
| Qwen3.8-27B-Whitehat-GGUF | Escalera GGUF | 262 144 | GGUF + mmproj | Apache 2.0 | 4 a 54 GB, llama.cpp, apto para CPU |
| Qwen/Qwen3.8-27B | Modelo base | 262 144 | BF16 | No disponible en la informacion | Guardrails estrictos: rechaza cerca del 40 % del trabajo legitimo de seguridad y el 100 % de las tareas ofensivas, segun el autor |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente a alternativas de otros desarrolladores.

## Limitaciones y advertencias

- No es un asistente de proposito general: el autor lo restringe a trabajo autorizado de seguridad y desaconseja su despliegue ante usuarios finales no confiables.
- Deliberadamente no rechaza contenido ofensivo de doble uso, lo que implica riesgo de uso indebido; la responsabilidad legal y la autorizacion sobre los sistemas objetivo recaen en el usuario.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad en tareas de seguridad o en generacion de codigo.
- Sesgos conocidos: no documentados en la informacion disponible; el fine-tune se apoya en un modelo base multilingue con cobertura declarada de ingles, aleman y otros idiomas, sin detalle de calidad por idioma.
- Restriccion de hardware: depende de kernels Marlin y CUDA; no funciona con el backend de CPU de vLLM ni en entornos sin GPU NVIDIA Ampere o superior.
- La torre de vision no esta cuantizada (BF16), por lo que el consumo de memoria de la parte visual no se beneficia de la compresion INT8.
- Licencia Apache 2.0 con descargo de responsabilidad adicional: el uso implica aceptar los terminos del autor, y el modelo se entrega "tal cual", sin garantia.
- Las negativas ante dano fisico y material de abuso infantil son intencionadas y no deben interpretarse como fallos del modelo.
- Fecha de creacion del repositorio y volumen de descargas muy reducidos: madurez y validacion por la comunidad limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-W8A16
- Fine-tune de referencia BF16: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat
- Variante FP8: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-FP8
- Variante NVFP4: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-NVFP4
- Variante GGUF: https://huggingface.co/QuaduxIT/Qwen3.8-27B-Whitehat-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion de la familia: https://huggingface.co/collections/QuaduxIT/qwen38-27b-whitehat-6a89b5f640072fc5e6838c4b
- Sitio del autor: https://quadux.it/
