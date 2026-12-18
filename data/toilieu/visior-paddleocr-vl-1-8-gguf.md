# toilieu/visior-paddleocr-vl-1.8-GGUF

## Resumen

Visior PaddleOCR-VL-1.8 GGUF es la distribucion cuantizada en formato llama.cpp de toilieu/visior-paddleocr-vl-1.8, un modelo vision-lenguaje compacto (aproximadamente 0,9 B de parametros) bilingue ingles-japones derivado de PaddlePaddle/PaddleOCR-VL-1.8. Su proposito concreto es convertir capturas de pantalla Full HD (1920x1080, reescaladas a 960x540) en JSON estructurado de elementos de interfaz, con coordenadas de clic y vinculacion de etiquetas externas a controles.

El modelo congela el codificador visual NaViT y el proyector multimodal de PaddleOCR-VL-1.8 y afina el decodificador ERNIE-4.5-0.3B para extraer puntos de clic con dos tokens y para resolver la asociacion etiqueta-a-control (por ejemplo, "Name:" hacia el campo de texto contiguo, o pares label=value). El resultado es una salida muy compacta que reduce entre un 40 y un 49 % los tokens generados frente al modelo base y acelera la inferencia entre 1,47 y 1,51 veces.

Su relevancia practica esta en que cabe en GPUs de gama baja: con llama-server y cuantizacion Q4_K_M el consumo total estimado es de unos 1.546 MB de VRAM, lo que permite ejecutar automatizacion de interfaz y grounding de GUI en una RTX 3050 de 6 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal: codificador visual NaViT congelado + proyector multimodal + decodificador ERNIE-4.5-0.3B |
| Parametros totales | 466.654.208 (metadatos del Hub; ~0,47 B en el decodificador, ~0,9 B descrito en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4.096 tokens (valor usado en los comandos de llama-server; no se documenta una ventana mayor) |
| Tipos de cuantizacion | Q4_K_M para el decodificador; F16 para el proyector mmproj |
| Idiomas soportados | Ingles y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue un esquema estandar de vision-lenguaje: una torre visual NaViT procedente de PaddleOCR-VL-1.8, congelada junto con su proyector multimodal (exportada como mmproj-visior-paddleocr-vl-1.8-F16.gguf, 841 MB), alimenta a un decodificador ERNIE-4.5-0.3B. Durante el ajuste fino solo se entrena el decodificador, con el objetivo especifico de extraer puntos de clic mediante dos tokens y de vincular etiquetas externas a controles de interfaz.

La salida no es texto libre: el modelo emite lineas con un codigo de tipo de elemento (B boton, I input, L enlace, C toggle, T texto) y coordenadas normalizadas en el rango 0-999 mediante etiquetas LOC, lo que permite un parseo determinista con expresiones regulares en menos de 1 ms. El modelo base PaddleOCR-VL-1.8 esta documentado en arXiv:2612.04209 y se distribuye bajo Apache 2.0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Conversion de capturas de pantalla a JSON estructurado con tipo de elemento, coordenadas normalizadas y texto.
- Grounding de interfaz (GUI grounding) para automatizacion de UI: localizacion de botones, campos de entrada, enlaces, toggles y textos.
- Extraccion de puntos de clic con dos tokens, lo que reduce la longitud de salida y la latencia.
- Vinculacion de etiquetas externas a controles: asociacion de un texto de etiqueta al campo o control contiguo y extraccion de pares label=value en inputs y toggles.
- Capacidad bilingue ingles-japones en la extraccion de texto de interfaz.
- Inferencia multimodal imagen-texto compatible con el endpoint /v1/chat/completions de llama-server (formato OpenAI).
- No se documenta soporte de tool calling, agentes multi-paso, modo de razonamiento explicito ni procesamiento de audio.

## Casos de uso

- Automatizacion de UI de escritorio y web: el modelo recibe una captura 1080p reescalada a 960x540 y devuelve los elementos clicables con coordenadas convertidas a la resolucion original, lo que permite dirigir clics de un bot de automatizacion sin selectores DOM.
- Rellenado de formularios: con la vinculacion label-a-control, el modelo asocia "Name:" al campo de texto adyacente y devuelve el par label=value, de modo que un pipeline puede escribir valores en los inputs correctos.
- Testing end-to-end de aplicaciones: integrado en un runner de pruebas, permite verificar que los controles esperados aparecen en pantalla y localizar su posicion para ejecutar acciones, con F1 del 100 % en los conjuntos sinteticos evaluados.
- Asistentes de accesibilidad: conversion de pantallas en representaciones JSON legibles por lectores de pantalla o agentes conversacionales, gracias a la extraccion de etiquetas y tipos de control.
- Procesamiento de capturas en japones: extraccion de texto y controles de interfaces en japones con una precision reportada de 99,85 % en find_text a click y 99,62 % en label a control.
- Despliegue en hardware de gama baja: con ~1.546 MB de VRAM en Q4_K_M, cabe en una RTX 3050 de 6 GB, lo que habilita automatizacion local en equipos de sobremesa o portatiles sin GPU de datacenter.
- Extraccion de datos de paneles y dashboards: el modelo devuelve los textos y controles visibles en formato JSON, util para monitorizacion o scraping de aplicaciones sin API.

## Benchmarks y rendimiento

Evaluacion sobre 50 capturas 1080p no vistas, con Q4_K_M en RTX 3070 y sin cache:

| Conjunto | Tiempo E2E real (3070) | Estimado RTX 3050 6GB | Velocidad de decodificacion | find_text a click | label a control | Valor rellenado | F1 de todos los elementos |
|---|---|---|---|---|---|---|---|
| Ingles | 384 ms | ~882 ms | 561 tok/s | 100,0 % | 100,0 % | 100,0 % | 100,0 % |
| Japones | 477 ms | ~1.124 ms | 536 tok/s | 99,85 % | 99,62 % | 100,0 % | 100,0 % |

Frente a PaddlePaddle/PaddleOCR-VL-1.8 sin modificar (modo Spotting sobre las mismas 100 pantallas), visior-enja-Q4_K_M reduce los tokens de salida entre un 40 y un 49 %, es entre 1,47 y 1,51 veces mas rapido y eleva la precision de clic en la vinculacion label a control del 0,0 % al 99,6-100,0 %.

## Requisitos de hardware

- VRAM estimada: ~1.546 MB en llama-server con -fa on -ctk q8_0 -ctv q8_0 -c 4096 y cuantizacion Q4_K_M (decodificador de 287 MB + proyector F16 de 841 MB).
- GPU recomendadas: RTX 3070 (evaluacion real reportada) y RTX 3050 de 6 GB (objetivo de diseno, con tiempos estimados de ~882 ms en ingles y ~1.124 ms en japones).
- Cabe en GPU de consumo: si, en tarjetas con 6 GB de VRAM o mas.
- Opciones de despliegue: llama.cpp mediante llama-server, con carga directa desde Hugging Face (-hf) o con archivos locales (-m y --mmproj); el endpoint expuesto es compatible con el formato de chat completions de OpenAI.
- Latencia y throughput: 384 ms E2E en ingles y 477 ms en japones en RTX 3070, con 561 y 536 tok/s de decodificacion respectivamente, sin cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Visior PaddleOCR-VL-1.8 GGUF (Q4_K_M) | ~0,47 B (metadatos Hub) | 4.096 tokens | 384-477 ms E2E en 3070; 99,62-100 % en label a control | Apache 2.0 | GGUF en Hugging Face |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | no disponible | no disponible | Reduce 40-49 % menos tokens que Visior; 0,0 % en label a control externo | Apache 2.0 | Hugging Face |
| toilieu/visior-paddleocr-vl-1.8 (no cuantizado) | ~0,9 B segun model card | no disponible | Version de la que deriva esta cuantizacion | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Validado unicamente sobre disenos de interfaz sinteticos en 1080p en ingles y japones; para cobertura real de web y escritorio conviene un ajuste fino adicional con capturas del dominio.
- El contexto operativo documentado es de 4.096 tokens; no se garantiza el manejo de capturas con gran densidad de elementos.
- Solo soporta ingles y japones; no hay evaluacion en castellano ni en otros idiomas.
- La resolucion de entrada se reduce a 960x540, por lo que textos muy pequenos en pantallas densas pueden perderse.
- Riesgo de alucinacion en la extraccion de texto y coordenadas no cuantificado en la informacion disponible.
- La cifra de parametros totales del Hub (466.654.208) no coincide con el "~0,9B" mencionado en la model card; conviene verificar el tamano real antes de planificar recursos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, siempre que se conserve el aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/toilieu/visior-paddleocr-vl-1.8-GGUF
- Modelo base afinado: https://huggingface.co/toilieu/visior-paddleocr-vl-1.8
- Modelo base original: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Paper: https://arxiv.org/abs/2612.04209
